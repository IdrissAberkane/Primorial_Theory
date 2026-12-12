"""Finite CRT overshoot checks. Integer products and rational angles only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, isqrt, prod


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def primes_through(bound):
    sieve = bytearray([1]) * (bound + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            for m in range(p*p, bound + 1, p):
                sieve[m] = 0
    return [p for p, flag in enumerate(sieve) if flag]


def budget(axes, hits, value):
    """Compare with the cheapest equally large subset of this ordered row."""
    charge = prod(hits)
    minimum = prod(axes[:len(hits)])
    require(value != 0 and value % charge == 0 and minimum <= charge <= abs(value),
            axes[:4], len(axes), hits, charge, minimum, value)


def fixed_and_powers(n, axes, counts):
    for a in (-7, -1, 0, 1, 3, 10):
        hits = [q for q in axes if n % q == a % q]
        if n == a:
            require(hits == axes, n, a)
            counts['zero residual'] += 1
            continue
        budget(axes, hits, n-a)
        counts['fixed'] += 1
        # Every level up to the relative cutoff is tested separately.
        # Compare with truncating the valuation of n-a at the last eligible level.
        charge, depth = 1, 0
        for q in axes:
            powers, z, v = [], abs(n-a), 0
            m = q
            while m*m <= n:
                powers.append(m)
                m *= q
            while z % q == 0:
                v += 1
                z //= q
            seen = [m for m in powers if n % m == a % m]
            e = min(v, len(powers))
            require(seen == powers[:e], n, a, q, powers, e, seen)
            charge *= max(seen, default=1)
            depth += len(seen)
            counts['power levels'] += len(powers)
        require(2**depth <= charge and (n-a) % charge == 0, n, a, depth, charge)
        counts['power profiles'] += 1

    # A hit at one of three targets can depend on the prime.
    targets = (-1, 2, 5)
    if n not in targets:
        value = prod(n-t for t in targets)
        hits = [q for q in axes if any(n % q == t % q for t in targets)]
        require(hits == [q for q in axes if value % q == 0], n, value, hits)
        budget(axes, hits, value)
        counts['lists'] += 1

    # A polynomial congruence with no linear factors over the integers.
    hits = [q for q in axes if ((n % q)**2 + (n % q) + 1) % q == 0]
    budget(axes, hits, n*n+n+1)
    counts['polynomials'] += 1


def grid(n, axes, counts):
    for b, a in [(1, 0), (2, 1), (3, -1), (5, 137), (7, 8191)]:
        require(gcd(b, a) == 1, b, a)
        x = b*n - a
        for R in (0, 1, 2, 4):
            if abs(x) <= R:
                require(all(abs(x - q*0) <= R for q in axes), n, b, a, R)
                counts['zero in window'] += 1
                continue
            w = 2*R + 1
            # Starting with n mod q, use the distance to the nearest multiple
            # of q. This avoids computing k for the full input n.
            hits = []
            for q in axes:
                r = (b * (n % q) - a) % q
                if min(r, q-r) <= R:
                    hits.append(q)
            terms = [abs(x-r) for r in range(-R, R+1)]
            value = prod(terms)
            require(hits == [q for q in axes if value % q == 0], n, b, a, R, hits)
            budget(axes, hits, value)
            large = [q for q in hits if q > w]
            ordinary = [q for q in axes if q > w]
            reduced = comb(abs(x) + R, w)
            require(factorial(w) * reduced == value <= (abs(x) + R)**w,
                    n, b, a, R, reduced, value)
            budget(ordinary, large, reduced)
            counts['grid windows'] += 1
            counts['negative grid centres'] += int(x < 0)
            counts['discounted hits'] += len(large)


def sharpness(counts):
    eligible = primes_through(31)
    for k in range(len(eligible)+1):
        low = prod(eligible[:k])
        for sub in combinations(eligible, k):
            require(low <= prod(sub), low, sub)
            counts['subsets'] += 1
    # q² ≤ n is the inclusive convention. The strict one agrees at these
    # nonsquares. At the first two primorials the row omits some factors.
    primes = primes_through(isqrt(prod(eligible)-1))
    for k in range(3, len(eligible)+1):
        P = prod(eligible[:k])
        n = P-1
        axes = [q for q in primes if q*q <= n]
        hits = [q for q in axes if n % q == q-1]
        require(hits == eligible[:k] and prod(hits) == n+1, n, hits)
        require(axes[k]*P > n+1 if len(axes) > k else len(axes) == k, n)
        require(all(q*q < n for q in axes), n)
        budget(axes, hits, n+1)
        if n == 209:
            row = [n % q for q in axes]
            mean = sum(Fraction(r, q) for r, q in zip(row, axes))/len(axes)
            require(axes == [2,3,5,7,11,13] and row == [1,2,4,6,0,1], axes, row)
            print(f'209 | residues {row} | exact centrality {mean}')
        print(f'{eligible[k-1]}# - 1 = {n} | {k} pegged out of {len(axes)}')
        counts['primorials'] += 1


def main():
    counts = Counter()
    primes = primes_through(64)
    for n in range(1, 4097):
        axes = [q for q in primes if q*q <= n]
        fixed_and_powers(n, axes, counts)
        if n <= 1024:
            grid(n, axes, counts)
    sharpness(counts)
    # Product over all levels would overcharge. Even the discounted product
    # requires the characteristic to exceed the number of consecutive terms.
    require(8 % (2*4*8) != 0 and all(8 % m == 0 for m in (2,4,8)), 'layers')
    require(prod([1,2,3]) % 3 == 0 and comb(3,3) % 3 != 0, 'factorial')
    print('PASS | exact CRT expenditure', dict(counts))


if __name__ == '__main__':
    main()
