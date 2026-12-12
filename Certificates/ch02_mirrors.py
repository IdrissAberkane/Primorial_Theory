#!/usr/bin/env python3
"""Finite integer checks of CH02. Run python3 -B Certificates/ch02_mirrors.py.

For the progression a+d*i, 0 <= i < L, compare the direct reflected histogram
at modulus Q*R to independent counts in the reduced index coordinates.
The mirror replaces the Q-coordinate by c-x for c=2*a+d*(L-1) and holds the
R-coordinate fixed. Q,R may include prime powers or the trivial factor 1.
All losses are integer numerators L*TV. Both orientations of a split are tested.
"""
from fractions import Fraction
from functools import lru_cache
from math import gcd


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


def splits(limit):
    """All ordered coprime pairs with positive product at most limit."""
    for q in range(1, limit+1):
        for r in range(1, limit//q+1):
            if gcd(q, r) == 1:
                yield q, r


@lru_cache(None)
def addresses(q, r):
    # Enumerate ordinary residues. No CRT inversion or row formula is used here.
    book = {(x % q, x % r): x for x in range(q*r)}
    require(len(book) == q*r, 'CRT', q, r)
    return book


def direct(q, r, a, d, length):
    """Explicit pushforward, squared difference and ordered-pair overlap."""
    book = addresses(q, r)
    c = 2*a + d*(length-1)
    n = q*r
    visits = [0]*n
    for i in range(length):
        visits[(a+d*i) % n] += 1
    image = [0]*n
    complement = [0]*n
    for (u, v), x in book.items():
        image[book[(c-u) % q, v]] = visits[x]
        complement[book[u, (c-v) % r]] = visits[x]
    require(image == complement and sum(image) == length,
            'complementary mirrors', q, r, a, d, length)
    diffs = [abs(x-y) for x, y in zip(visits, image)]
    require(max(diffs) <= 1 and sum(diffs) % 2 == 0,
            'two adjacent counts on the invariant coset', q, r, a, d, length)
    loss = sum(diffs)//2
    pairs = sum(x*y for x, y in zip(visits, image))
    require(loss == sum(x*x for x in visits)-pairs,
            'quadratic identity', q, r, a, d, length)
    return loss, pairs


def triangular(h, t):
    """Number of ordered pairs in [0,h) with ordinary sum t."""
    return max(0, h-abs(t-(h-1)))


def row_overlap(q, r, size):
    """Concatenate the intersections on the R rows of the residual interval."""
    inverse = pow(r, -1, q) if q > 1 else 0
    total = 0
    for u in range(min(r, size)):
        h = 1 + (size-1-u)//r
        shift = ((size-1-2*u)*inverse) % q
        total += triangular(h, shift) + triangular(h, shift+q)
    return total


def diamond(q, r, size):
    """Write x+y-(size-1)=q*i and x-y=r*j. Count compatible integer pairs."""
    if not size:
        return 0
    radius = size-1
    total = 0
    # Positive absolute coordinates count twice, one for each sign.
    for i in range(radius//q+1):
        rest = radius-q*i
        for j in range(rest//r+1):
            if (rest-r*j) % 2 == 0:
                total += (2 if i else 1)*(2 if j else 1)
    return total


@lru_cache(None)
def pair_coefficients(q, r, bound):
    """Coefficients of (1+z^q)(1+z^r)/((1-z^q)(1-z^r)(1-z^2))."""
    values = [1] + [0]*(bound-1)
    for k in (q, r):
        for i in range(bound-1, k-1, -1):
            values[i] += values[i-k]
    for k in (q, r, 2):
        for i in range(k, bound):
            values[i] += values[i-k]
    return values


def fixed_count(q, size):
    """Solutions to 2*x = size-1 mod q for 0 <= x < size."""
    if size % 2:
        # The central solution recurs in both directions every q/gcd(q,2).
        return 1 + 2*((size//2)//(q//gcd(q, 2)))
    if q % 2 == 0:
        return 0
    # The doubled distances are odd multiples of q strictly below size.
    return 2*((size+q-1)//(2*q))


@lru_cache(None)
def overlap(q, r, size):
    n = q*r
    matched = row_overlap(q, r, size)
    loss = size-matched
    require(matched == diamond(q, r, size) == row_overlap(r, q, size),
            'diamond and reflected rows', q, r, size)
    require(loss == (n-size)-row_overlap(q, r, n-size),
            'complementary intervals', q, r, size)
    if 0 < size <= r:
        require(matched == fixed_count(q, size), 'short window', q, r, size)
        if q % 2:
            require(q*matched <= size+q, 'odd short bound', q, r, size)
    zero = (size in (0, 1, n-1) or min(q, r) == 1
            or (min(q, r) == 2 and size % 2 == 1))
    require((loss == 0) == zero, 'zero classification', q, r, size)
    h = min(size, n-size)
    odd = min(m for m in (q, r) if m % 2)
    require(0 <= loss <= h and (loss == h) == (h % 2 == 0 and h <= odd),
            'maximum loss', q, r, size)
    return matched


def check(q, r, a, d, length):
    loss, pairs = direct(q, r, a, d, length)
    # The index period on the occupied coset can be smaller than q*r.
    q0, r0 = q//gcd(d, q), r//gcd(d, r)
    period = q0*r0
    full, size = divmod(length, period)
    matched = overlap(q0, r0, size)
    require(loss == size-matched, 'TV numerator', q, r, a, d, length)
    require(pairs == full**2*period+2*full*size+matched,
            'ordered pairs', q, r, a, d, length)
    # Coefficient at L-1 checks the unreduced length independently.
    bound = 1 << (length-1).bit_length()
    require(pairs == pair_coefficients(q0, r0, bound)[length-1],
            'series', q, r, a, d, length)
    return loss


def check_intervals():
    cases = short = zeros = 0
    for q, r in splits(48):
        for a in (0, -13):
            period_sum = 0
            for length in range(1, 2*q*r+2):
                loss = check(q, r, a, 1, length)
                if length <= q*r:
                    period_sum += loss
                if length <= r:
                    require(loss == length-fixed_count(q, length),
                            'fixed points only', q, r, a, length)
                    short += 1
                cases += 1
                zeros += loss == 0
            require(6*period_sum == (q*q-1)*(r*r-1), 'one period of losses', q, r, a)
    return cases, short, zeros


def check_progressions():
    cases = nonunits = constant = 0
    for q, r in splits(20):
        n = q*r
        # A complete residue system of steps, including zero and negatives.
        for d in range(-(n//2), n-n//2):
            q0, r0 = q//gcd(q, d), r//gcd(r, d)
            period_sum = 0
            for length in range(1, 2*n+2):
                loss = check(q, r, 11, d, length)
                if length <= q0*r0:
                    period_sum += loss
                cases += 1
                nonunits += gcd(d, n) != 1
                constant += d == 0
            require(6*period_sum == (q0*q0-1)*(r0*r0-1),
                    'one period on the occupied coset', q, r, d)
    return cases, nonunits, constant


def examples():
    # The ordered keys include every divisor of the indicated primorial.
    for p, n, expected in (
            (5, 30, (0, 10, 6, 8, 8, 6, 10, 0)),
            (7, 210, (0, 42, 28, 34, 36, 32, 32, 36, 36, 32, 32, 36, 34, 28, 42, 0))):
        length = p*p-p
        divisors = [q for q in range(1, n+1) if n % q == 0]
        losses = tuple(check(q, n//q, p+1, 1, length) for q in divisors)
        require(losses == expected, p, losses, 'Legendre window')
        print(f'I_{p} | Q and TV | ' + ', '.join(
            f'{q} → {Fraction(loss, length)}' for q, loss in zip(divisors, losses)))
    require(check(3, 10, 0, 1, 10) == 6, 'short example')
    require(check(4, 9, -7, -6, 8) == 2, 'nonunit example')
    require(check(8, 9, 17, 0, 69) == 0, 'constant example')


if __name__ == '__main__':
    examples()
    intervals, short, zeros = check_intervals()
    progressions, nonunits, constant = check_progressions()
    print(f'PASS | {intervals} intervals, {short} short, {zeros} invariant | '
          f'{progressions} progressions, {nonunits} nonunit, {constant} step zero')
