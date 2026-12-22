"""Finite checks for the prefix argument and local counting steps in the forest.

No odd multiperfect witness is assumed. The prefix tests use the exact rational
ratio a/b = sigma(N)/N, with the denominator b paid in the separation bound.
Taking b = 1 gives the assertion used for an integral multiplier.
"""

from bisect import bisect_right
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


def order_at_two(n):
    return (n & -n).bit_length() - 1


def prefixes():
    primes = (3, 5, 7, 13)
    s = len(primes)
    seen = 0
    above = 0
    for lengths in product(range(2, 6), repeat=s):
        pairs = tuple(zip(primes, lengths))
        entries = [(p, p**m) for p, m in pairs]
        values = [(1, Fraction(p, p - 1),
                   Fraction(sum(p**j for j in range(m)), p**(m - 1)))
                  for p, m in pairs]
        target = prod(v[-1] for v in values)
        a, b = target.numerator, target.denominator
        assert b % 2 == 1
        for state in product(range(3), repeat=s):
            if min(state) == 2:
                continue
            # 0 = unopened, 1 = prime read, 2 = prime and power read.
            R = prod((v[d] for v, d in zip(values, state)), start=Fraction(1))
            D = prod(z for pair, d in zip(entries, state) for z in pair[:d])
            u = min(z for pair, d in zip(entries, state) for z in pair[d:])
            assert R.denominator <= D
            if 1 in state:
                assert (order_at_two(R.numerator) - order_at_two(R.denominator)
                        < order_at_two(a))
            else:
                assert R < target
            assert abs(R - target) * b * D >= 1
            if u > 6 * s:
                assert abs(R - target) * u <= 6 * target * s
            assert u <= 6 * a * s * D
            seen += 1
            above += R > target
        for m in set(lengths):
            ordinary = [p for p, length in pairs if length == m]
            r = s - len(ordinary)
            assert min(ordinary) <= (6 * a * s)**(4**r)
            # Exact multiplicative version of the second bound in (13z).
            assert 3**max(lengths) <= (6 * a * s * prod(primes)**(m+1))**(2**r)
    assert 0 < above < seen
    R = Fraction(3, 2) * Fraction(5, 4) * Fraction(13, 12)
    assert R == Fraction(65, 32) > 2 > R * Fraction(26, 27)
    assert order_at_two(13 * 31 * 14) == 1
    print(f'PASS {seen} proper prefix states, including {above} above target')


def small_divisors():
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
    checked = 0
    largest = 0
    for exps in ((1,) * 10, (2,) * 10, (12, 8, 3, 2, 1, 1, 1, 1, 1, 1)):
        ds = [1]
        for p, e in zip(primes, exps):
            ds = [d * p**j for d in ds for j in range(e+1)]
        ds.sort()
        assert len(ds) == len(set(ds)) == prod(e+1 for e in exps)
        largest = max(largest, len(ds))
        for cut in (3, 5, 11):
            small = [p for p in primes if p <= cut]
            n = len(primes) - len(small)
            for power in range(1, 41):
                limit = 2**power
                u = 0
                while (cut + 1)**(u + 1) <= limit:
                    u += 1
                bound = (1 + power)**len(small) * comb(n + u, u)
                assert bisect_right(ds, limit) <= bound
                checked += 1
    print(f'PASS {checked} small-divisor bounds, up to {largest} divisors')


def primes_through(n):
    return [p for p in range(2, n+1)
            if all(p % j for j in range(2, isqrt(p)+1))]


def groups():
    # q need not be a support prime to test the count of possible roots.
    receivers = primes_through(281)[2:]
    tests = removed = kept = 0
    for m in (9, 45, 105, 3**20 * 5**8 * 7 * 11):
        exceptions = (21, 55, 121, 3**9 * 7**5 * 13)
        lengths = (m,) + exceptions
        pairs = [set() for _ in lengths]
        for q in receivers:
            if any(n % q == 0 for n in lengths):
                continue
            divisors = [gcd(n, q-1) for n in lengths]
            hs = [(q-1)//g for g in divisors]
            scores = []
            for i, (n, g, h) in enumerate(zip(lengths, divisors, hs)):
                hits = sum(pow(a, n, q) == 1 for a in range(2, q))
                assert hits == g-1
                scores.append(Fraction(hits, q-1))
                t = n//g
                assert (t, h) not in pairs[i]
                pairs[i].add((t, h))
                assert q == 1 + (n//t)*h and gcd(t, h) == 1
                assert t * q <= 2 * n * h
                tests += 1
            # s is a cube so the detector threshold is integral.
            for root in (2, 3, 4, 5):
                s = root**3
                if min(hs[1:]) <= root:
                    removed += 1
                else:
                    kept += 1
                    score = (s-len(exceptions))*scores[0] + sum(scores[1:])
                    assert score <= Fraction(s, hs[0]) + Fraction(len(exceptions), root)
        # For a fixed complementary divisor the multipliers are distinct.
        # Summing their reciprocals costs at most one harmonic sum.
        for group in pairs:
            max_h = max(h for _, h in group)
            harmonic = sum(Fraction(1, h) for h in range(1, max_h + 1))
            partial = sum(Fraction(1, h) for _, h in group)
            assert partial <= len({t for t, _ in group}) * harmonic
    assert removed and kept
    print(f'PASS {tests} root counts, {removed} detector exclusions, {kept} retained')


def payment_checks():
    primes = primes_through(103)[1:]
    joint = shortened = 0
    for m in (9, 15, 21, 25, 27, 45, 63, 75, 81, 105):
        B = isqrt(m)
        assert (B+1)**2 > m
        for q in primes:
            t = m // gcd(m, q-1)
            depths = []
            for p in primes:
                if p == q:
                    continue
                repunit = (p**m-1)//(p-1)
                paid = 1
                while repunit % (paid * q) == 0:
                    paid *= q
                excess = paid // gcd(paid, m)
                if excess > 1:
                    depths.append((p, excess))
                if m % q and paid > 1:
                    for d in range(2, t+1):
                        if t % d == 0:
                            assert ((p**(m//d)-1)//(p-1)) % paid == 0
                            shortened += 1
            for (p, a), (r, b) in combinations(depths, 2):
                assert min(a, b) <= (p*r)**B
                joint += 1
    assert joint and shortened
    print(f'PASS {joint} pairs of payments, {shortened} preserved prime powers')


if __name__ == '__main__':
    prefixes()
    small_divisors()
    groups()
    payment_checks()
