"""Exact finite checks for Chapter 27 I–II. Run with assertions enabled.

All logarithmic comparisons are made after exponentiating in base two.
The tests concern finite reference laws and sieve survival on shared
addresses. They decide neither primality nor the Primorial Conjecture.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod


def power_cost(counts, law):
    """Return 2^(n D₂(Q || law)) for empirical Q with n draws, or None for infinity."""
    n = sum(counts)
    assert n > 0 and len(counts) == len(law) and sum(law) == 1
    if any(c and not p for c, p in zip(counts, law)):
        return None
    return prod((Q(c, n)/p)**c for c, p in zip(counts, law) if c)


def conditioning():
    u = tuple(Q(i, 12) for i in (1, 2, 3, 6))
    t = sum(u[:2])
    v = (u[0]/t, u[1]/t, 0, 0)
    assert t == Q(1, 4) and v == (Q(1, 3), Q(2, 3), 0, 0)
    assert power_cost((1, 2, 0, 0), u) == 4**3
    assert power_cost((1, 0, 0, 0), u) == 12
    assert power_cost((1, 0, 0, 0), v) == 3

    # All pairs of laws with denominator six on three atoms. A nonempty
    # null event is distinct from an empty demand with no candidate Q.
    rows = [r for r in product(range(7), repeat=3) if sum(r) == 6]
    finite = singular = null = 0
    for weights in rows:
        u = tuple(Q(w, 6) for w in weights)
        for mask in product((False, True), repeat=3):
            t = sum(p for p, keep in zip(u, mask) if keep)
            if t:
                v = tuple(p/t if keep else 0 for p, keep in zip(u, mask))
                chosen = tuple(w if keep else 0 for w, keep in zip(weights, mask))
                assert power_cost(chosen, u) == (1/t)**sum(chosen)
                assert power_cost(chosen, v) == 1
                if t == 1:
                    assert u == v
            candidates = 0
            for counts in rows:
                if any(c and not keep for c, keep in zip(counts, mask)):
                    continue
                candidates += 1
                direct = power_cost(counts, u)
                if not t:
                    assert direct is None
                    null += 1
                    continue
                extra = power_cost(counts, v)
                if direct is None:
                    assert extra is None
                    singular += 1
                    continue
                assert direct == extra / t**6 and extra >= 1
                assert (extra == 1) == (tuple(Q(c, 6) for c in counts) == v)
                finite += 1
            assert bool(candidates) == any(mask)
    print(f"PASS conditioning | {finite} finite, {singular} singular with positive "
          f"event mass, {null} null-event demands")


def refinements():
    lifts = 0
    for n in range(1, 9):
        for factor in range(1, 8):
            for mask in range(1 << n):
                hits = sum((mask >> (i % n)) & 1 for i in range(factor*n))
                assert Q(hits, factor*n) == Q(mask.bit_count(), n)
                lifts += 1
    powers = 0
    for t in sorted({Q(i, n) for n in range(1, 25) for i in range(1, n+1)}):
        for r in range(1, 33):
            power = t**r
            j = (power.denominator // power.numerator).bit_length() - 1
            assert Q(1, 2**(j+1)) < power <= Q(1, 2**j)
            if t == Q(3, 4) and r == 5:
                assert j == 2 and power == Q(243, 1024)
            powers += 1
    print(f"PASS uniform lifts {lifts} | dyadic sandwiches {powers}")


def local_counts(primes):
    # For p odd, shifts equal to 0, ±2 and the other p−3 shifts give
    # p−2, p−3 and p−4 choices. At p=3 the third class is empty.
    hist = Counter({1: 1})
    for p in primes:
        classes = ((0, 1), (1, 1)) if p == 2 else ((p-2, 1), (p-3, 2), (p-4, p-3))
        new = Counter()
        for old, multiplicity in hist.items():
            for value, count in classes:
                if count:
                    new[old*value] += multiplicity*count
        hist = new
    return hist


def twin_sieve():
    shifts = 0
    for mask in range(32):
        primes = [p for i, p in enumerate((2, 3, 5, 7, 11)) if (mask >> i) & 1]
        m = prod(primes)
        starts = {x for x in range(m) if gcd(x*(x+2), m) == 1}
        hits = [sum((x+h) % m in starts for x in starts) for h in range(m)]
        assert len(starts) == prod(p-len({0, 2 % p}) for p in primes)
        for h, count in enumerate(hits):
            assert count == prod(p-len({k % p for k in (0, 2, h, h+2)}) for p in primes)
            assert count == hits[-h]
        assert Counter(hits) == local_counts(primes)
        assert sum(hits) == len(starts)**2
        shifts += m
        if m == 210:
            assert [hits[h] for h in (0, 6, 2)] == [15, 3, 0]
            assert {x for x in starts if (x+6) % m in starts} == {11, 101, 191}
            hist = dict(sorted(Counter(hits).items()))
            assert hist == {0: 175, 3: 8, 4: 4, 5: 2, 6: 8, 8: 4, 9: 4, 10: 2, 12: 2, 15: 1}
            print(f"PASS modulo 210 | overlap: multiplicity {hist}")
    print(f"PASS twin sieve | {shifts} shifts over all 32 divisors of 2310")


def primorial_minimum():
    """CH27.PROP002. Obtain every overlap by counting ordered differences."""
    primes = (2, 3, 5, 7, 11)
    shifts = allowed = 0
    for stop in range(2, len(primes)+1):
        m = prod(primes[:stop])
        starts = [x for x in range(m) if gcd(x, m) == gcd(x+2, m) == 1]
        counts = Counter((y-x) % m for x in starts for y in starts)
        ratio = [Q(m*counts[h], len(starts)**2) for h in range(m)]
        assert all((value == 0) == (h % 6 != 0) for h, value in enumerate(ratio))
        target = 6*prod(1-Q(4, (q-2)**2) for q in primes[2:stop])
        assert min(ratio[::6]) == ratio[6 % m] == target > Q(98, 45)
        shifts += m
        allowed += len(ratio[::6])

    partial = Q(1)
    endpoints = range(3, 1002, 2)
    for k in endpoints:
        partial *= 1-Q(4, k*k)
        assert partial == Q(k+2, 3*k)
        if k >= 7:
            # k=7 corresponds to q=9, which never enters the prime product.
            assert 6*partial/(1-Q(4, 49)) > Q(98, 45)
    print(f"PASS primorial minimum | {shifts} shifts, {allowed} multiples of 6, "
          f"{len(endpoints)} odd product endpoints")


def events():
    pairs = tables = sharp = quadruples = 0
    for n in range(1, 9):
        masks = range(1 << n)
        seen = set()
        for a, b in product(masks, repeat=2):
            t, u, v = a.bit_count(), b.bit_count(), (a & b).bit_count()
            d = (a ^ b).bit_count()
            assert abs(t-u) <= d == t+u-2*v
            assert ((~a) ^ (~b)).bit_count() == d
            assert (a | b).bit_count() == t+u-v
            if min(t, u):
                # The strongest bound uses the largest feasible lower mass.
                low = min(t, u)
                assert max(t, u) <= low + min(d, n-low)
            seen.add((t, u, v))
            pairs += 1
        expected = set()
        for t, u in product(range(n+1), repeat=2):
            for v in range(max(0, t+u-n), min(t, u)+1):
                cells = (v, t-v, u-v, n-t-u+v)
                assert min(cells) >= 0 and sum(cells) == n
                expected.add((t, u, v))
        assert seen == expected
        tables += len(seen)
        # Attainment for every grid lower mass and every disagreement cap.
        for low, cap in product(range(1, n+1), range(n+1)):
            ratios = [Q(max(t, u), min(t, u)) for t, u, v in seen
                      if min(t, u) >= low and t+u-2*v <= cap]
            assert max(ratios) == 1 + Q(min(cap, n-low), low)
            sharp += 1
        if n <= 4:
            for a, b, c, e in product(masks, repeat=4):
                cap = (a ^ c).bit_count() + (b ^ e).bit_count()
                assert ((a & b) ^ (c & e)).bit_count() <= cap
                assert ((a | b) ^ (c | e)).bit_count() <= cap
                quadruples += 1
    print(f"PASS events | {pairs} ordered pairs, {tables} joint tables, "
          f"{sharp} sharp bounds, {quadruples} Boolean quadruples")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    conditioning()
    refinements()
    twin_sieve()
    primorial_minimum()
    events()
