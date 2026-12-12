"""CH09. Exact checks for physical prefixes, suffix volumes and the two radii."""
from itertools import product
from math import comb, factorial
from collections import Counter


def check(p):
    if not p:
        raise ArithmeticError('CH09 radius certificate failed')


def rails(root, word, height):
    # Half-coordinate. At root 1 the initial V is obligatory for k > 0.
    ceiling = root << height
    start = 3 if root == 1 and word else root

    def go(u, i):
        if i == len(word):
            rail = []
            while u <= ceiling:
                rail.append(u)
                u = 4*u-1
            if rail:
                yield rail
            return
        # A legal continuation can shrink by at most (2/3) per X.
        left = len(word) - i
        while u * 2**left <= ceiling * 3**left:
            a = 2*u if word[i] == 'A' else 4*u-1
            if a % 3 == 0:
                yield from go(a//3, i+1)
            u = 4*u-1

    yield from go(start, 0)


def sections():
    cases = cells = words = nonempty = 0
    check(2**158 < 3**100 < 2**159)
    for k in range(5):
        d = k + 1
        for word, root, h in product(product('AC', repeat=k), (1, 2, 3, 7), (15, 23, 31, 39)):
            m = n = 0
            counts = Counter()
            for rail in rails(root, word, h):
                m += 1
                n += len(rail)
                counts.update(u % 9 for u in rail)
            cases += 1
            words += n
            nonempty += m
            c = word.count('C')
            I = int(root == 1 and k > 0)
            # 200T = 100(H-c) + 100 k lambda - 100 I log_2(3).
            lo = 100*(h-c)+58*k-159*I
            hi = 100*(h-c)+59*k-158*I
            # Verify slightly stronger volume comparisons by rounding inward.
            if lo > 400*d:
                check((hi-400*d)**d <= 200**d * 3**k * factorial(d) * n)
            check(200**d * 3**k * factorial(d) * n <= (lo+800*d)**d)
            check(200**k * 3**k * factorial(k) * m <= (lo+800*d)**k)
            for q in (3, 9):
                occ = [sum(counts[j] for j in range(b, 9, q)) for b in range(q)]
                check(sum(occ) == n)
                check(all(abs(q*r-n) <= m*(q-1) for r in occ))
                check(2*sum(abs(q*r-n) for r in occ) <= m*(q*q-1))
                cells += q
    print('PASS | radius sections, nonempty rails, addresses and residue cells',
          cases, nonempty, words, cells)


def split_check():
    # The m-th order statistic for delta = 1/4. Its tail is exactly a
    # finite binomial sum at p = m/d + delta/4 = 9/16 for the cases below.
    for d in (64, 128, 256, 512, 1024):
        b = sum(comb(d, j)*9**j*7**(d-j) for j in range(d//2))
        check(b*b * 11**(d//64) < 16**(2*d) * 4**(d//64))
    a = 4096
    check(b*(a+4)**d * 11**6 < (16*(a-2))**d * 4**6)
    # e lies between 8/3 and 11/4 by its series and a geometric tail.
    check(2**18 * 3**13 < 8**13)
    check(28**2*13*16 < 2**18)
    check((326*36+7)*25 < 68*4320)  # 326/120 = sum through 1/5!\n    check(68**7 * 5**4 < 29**4 * 25**7)
    check(2*2**2 < 3**2)  # 2(2+sqrt(2)) < 7
    print('PASS | five exact binomial tails and the enlarged simplex at dimension 1024')


def heights(j):
    k = 2**j
    # Working tolerance 1/100 modulo 3. ceil(log_2(k+1)) = j+1.
    a = max(2**18, 1024*(j+1)**2, 600)
    return 2+5*k+6*max(2*k*k, 50*(k+1)), 2+k+4*a*(k+1)


def compare():
    for j in range(81):
        old, new = heights(j)
        check((new < old) == (j >= 17))
    old, new = heights(24)
    check((old, new) == (3377699804413954, 42949692297218))
    check(78*new < old < 79*new)
    print('PASS | 81 radius comparisons, old and new sufficient heights at depth 2^24', old, new)


if __name__ == '__main__':
    sections()
    split_check()
    compare()
