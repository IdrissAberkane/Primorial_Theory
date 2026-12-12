#!/usr/bin/env python3
"""Finite integer checks for CH01. Run python3 -B Certificates/ch01_words.py.

Words are chronological, in u=(x+1)/2. Formal addresses allow C(1)=1.
Reduced root-1 counts separately discard that loop. A stopping decoder
reads the last letter first, so an overshoot is at the left of the word.
"""
from functools import lru_cache
from itertools import product
from math import gcd


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


def execute(word, u):
    """Check all prefixes independently of the composed congruence."""
    for letter in word:
        if letter == 'A':
            if u % 3:
                return None
            u = 2*u//3
        elif letter == 'C':
            if u % 3 != 1:
                return None
            u = (4*u-1)//3
        else:
            u = 4*u-1
    return u


# Each triple (M,D,d) means u -> (M*u-d)/D.
LETTER = {'A': (2, 3, 0), 'C': (4, 3, 1), 'V': (4, 1, 1)}


@lru_cache(None)
def affine(word):
    if not word:
        return 1, 1, 0
    m, d, offset = affine(word[:-1])
    a, b, shift = LETTER[word[-1]]
    return a*m, b*d, a*offset + d*shift


def addresses(m, d, offset):
    return offset*pow(m, -1, d) % d, -offset*pow(d, -1, m) % m


def decode(code):
    """Return None if the last available bit cannot finish a letter."""
    require(code > 0, code)
    m = 1 << (code.bit_length()-1)
    y = code-m
    reverse = []
    while m > 1:
        if y % 2 == 0:
            letter, y, m = 'A', 3*y//2, m//2
        elif m < 4:
            return None
        elif y % 4 == 1:
            letter, y, m = 'C', (3*y+1)//4, m//4
        else:
            letter, y, m = 'V', (y+1)//4, m//4
        reverse.append(letter)
        y %= m
    return ''.join(reversed(reverse))


def strip(m, d, offset, moduli):
    """Verify translation on the two residual indices for every lift.

    These are integral congruence tests. Negative inputs are allowed here.
    Projection onto raw output mod R is full only when gcd(M,R)=1.
    """
    a, beta = addresses(m, d, offset)
    origin, rem = divmod(m*a-offset, d)
    shift, rem2 = divmod(origin-beta, m)
    require(rem == rem2 == 0, m, d, offset)
    for r in moduli:
        indices, residues = set(), set()
        for t in range(r):
            u = a + d*t
            y, rem = divmod(m*u-offset, d)
            require(rem == 0 and y == beta + m*(t+shift), u, m, d, offset)
            canonical = y % (m*r)
            indices.add((canonical-beta)//m)
            residues.add(y % r)
            inverse, rem = divmod(d*canonical+offset, m)
            require(rem == 0 and inverse % (d*r) == u, u, r, 'inverse')
        require(len(indices) == r, m, d, r, 'strip')
        require(len(residues) == r//gcd(m, r), m, d, r, 'raw output')


def acv_words(max_letters):
    codes, reduced = set(), set()
    tested = 0
    for length in range(max_letters+1):
        for letters in product(LETTER, repeat=length):
            word = ''.join(letters)
            m, d, offset = affine(word)
            a, beta = addresses(m, d, offset)
            code = m+beta
            require(code not in codes and decode(code) == word, word, code)
            codes.add(code)
            # One positive representative per input class, including d for 0.
            for u in range(1, d+1):
                y = execute(word, u)
                require((y is not None) == (u % d == a), word, u, 'legality')
                if y is not None:
                    require(y > 0 and d*y == m*u-offset and y % m == beta, word, u)
            tested += d
            endpoint = execute(word, 1)
            if endpoint is not None and not word.startswith('C'):
                require(endpoint not in reduced, word, endpoint, 'reduced collision')
                reduced.add(endpoint)
            strip(m, d, offset, (1, 2, 3, 4, 6, 9, 12))

            # A full V-clock from u=1, followed by 9 equally spaced launches.
            modulus = 9*d
            x = 1
            hits = []
            for t in range(d):
                if x % d == a:
                    hits.append(x)
                x = (4*x-1) % modulus
            require(len(hits) == 1, word, 'launch')
            # V^d(x) = 4^d*x - (4^d-1)/3. Retain the extra factor 3.
            factor = pow(4, d, 3*modulus)
            x, outputs = hits[0], set()
            for _ in range(9):
                outputs.add(execute(word, x or modulus) % 9)
                x = (factor*x-(factor-1)//3) % modulus
            require(len(outputs) == 9, word, 'daughter phases')
    witness = 'VAVVAAAVC'
    require(execute(witness, 1) == 41 and decode(2**14+41) == witness, witness)
    print(f'ACV | {len(codes)} formal words, {tested} input classes, '
          f'{len(reduced)} distinct reduced endpoints from u=1')
    print(f'Witness | {witness}, code {2**14+41}, u=41, x=81')


def decoder_partition(bits):
    # Prepending the last decoded letter builds every exact-cost family.
    exact = [('',)]
    f = lambda n: (2**(n+1)+(-1)**n)//3
    for n in range(1, bits+1):
        exact.append(tuple(l+w for l, (m, _, _) in LETTER.items()
                           if (cost := m.bit_length()-1) <= n for w in exact[n-cost]))
        over = tuple(l+w for l in 'CV' for w in exact[n-1])
        require(len(exact[n]) == f(n) and len(over) == 2*f(n-1), n, 'counts')
        size = 2**n
        cover = [None]*(2*size)
        for word in exact[n]+over:
            m, d, offset = affine(word)
            _, beta = addresses(m, d, offset)
            require(decode(m+beta) == word, n, word, 'code')
            for j in range(beta, 2*size, m):
                require(cover[j] is None, n, j, 'overlap')
                cover[j] = word
        require(None not in cover, n, 'uncovered')
        for j in range(size):
            first, second = cover[j], cover[j+size]
            word = decode(size+j)
            if first == second:
                require(word == first, n, j, 'exact decode')
            else:
                require(word is None and first[1:] == second[1:]
                        and {first[0], second[0]} == {'C', 'V'}, n, j, 'overshoot')
    print(f'Decoder | n=1..{bits}, final level {len(exact[bits])} exact, '
          f'{len(over)} overshoots, {len(cover)} covered residues')


def check_isometry(values, q):
    """Every prime-power projection detects exactly the same index classes."""
    require(sorted(values) == list(range(q)), q, 'cycle')
    for p in (2, 3):
        h = p
        while q % h == 0:
            block = [x % h for x in values[:h]]
            require(len(set(block)) == h and
                    all(x % h == block[i % h] for i, x in enumerate(values)),
                    q, h, 'valuation')
            h *= p


def clocks():
    cases = 0
    for b, root, i, j in product((13, 25), (-3, 0, 1, 17), range(5), range(4)):
        q = 2**i * 3**j
        if q == 1:
            continue
        for d in (1, 2, 3, 6, 12, 18):
            # The legal suffix is w(x)=(b*x-1)/d. Work modulo d*q
            # before division, so reduction preserves the quotient modulo q.
            x = root % (d*q)
            times, values = [], []
            for t in range(d*q):
                num = b*x-1
                if num % d == 0:
                    times.append(t)
                    values.append(num//d % q)
                x = num % (d*q)
            require(x == root % (d*q) and times == list(range(times[0], d*q, d)),
                    b, root, d, q, 'clock return and spacing')
            check_isometry(values, q)
            cases += 1
    print(f'Clocks | {cases} tests for B=13,25, including 2^4 * 3^3')


if __name__ == '__main__':
    acv_words(7)
    decoder_partition(13)
    # Composite carrier 10, input primes 3 and 7. The first map has
    # a=1, beta=99 and shift -1. This is a signed algebraic example.
    for offset in (121, 3, -2113):
        strip(100, 21, offset, (1, 2, 3, 5, 6, 7, 10, 12, 21, 60, 210))
    clocks()
    print('PASS | exact finite congruence checks')
