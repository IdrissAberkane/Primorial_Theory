"""Shifted logarithm and endpoint checks for SIEVE.THM004 and CELL.COR001.

The input saving, prime remainders and asymptotic induction require the
written proof. The checks here apply to the profile before its error, and
test finite wheels independently of the size threshold in that proof.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import ceil, floor, gcd, prod


# a is the multiplier of sqrt(x) and b is the shift of log(x).
# d is a lower bound for the scaled main profile alone at log(x) >= 200.
A, B, D = Q(6), Q(18, 5), Q(1, 16)
PRIMES = (2, 3, 5, 7, 11, 13, 17)


def exp_lower(t):
    """Truncated positive Taylor series, used in place of rounded logs."""
    assert 0 < t <= 2
    term = total = Q(1)
    for k in range(1, 9):
        term *= t/k
        total += term
    return total


def shifted_profile(a, b, d):
    # For L = log(x) >= 200, u = log(a+1/sqrt(x)) <= log(a+2^-100).
    # If t exceeds this u, the positive gap g = b-2u pays for the stated
    # coefficient even at the inclusive endpoint z=a sqrt(x)+1.
    assert 1 <= a <= 6 and 0 < b <= 4 and d > 0
    t = (4*b - d*(1+b/200)**2)/8
    assert t == Q(57340919, 32000000)
    assert a + Q(1, 2**100) < exp_lower(t)
    gap = b-2*t
    assert gap > 0 and 4*gap == d*(1+b/200)**2
    # s-1=(R+g)/(R-g) with R=L+b. Then
    # (L²/R)·2 log(s-1) >= 4g·(L/R)² >= 4gap/(1+b/200)² = d.
    # This uses log((1+h)/(1-h)) >= 2h for 0 <= h < 1.
    for l in (200, 201, 1000, 10**8):
        r = l+b
        for u in (Q(0), t):
            g = b-2*u
            s = r/(Q(l, 2)+u)
            assert 2 < s <= 3 and 0 < g < r
            assert s-1 == (r+g)/(r-g)
            assert 4*g*(l/r)**2 >= d


def contraction():
    # For v >= 3, (v/(v-1))^(1/100) <= (3/2)^(1/100) < 201/200.
    # The unshifted factor 49/50 is checked in sieve.py. The added
    # allowances here are for the prime measure and the other errors.
    assert 3 * 200**100 < 2 * 201**100
    assert Q(49, 50)*Q(201, 200) + Q(1, 200) + Q(1, 100) < 1
    assert exp_lower(Q(1)) > 2  # child log R drops by at most log(2) < 1


def cell_endpoints(a):
    """Test every CRT leaf at the first integer H allowing P at this depth."""
    paths = leaves = 0
    missed = []
    for j in range(1, 5):
        for i, p in enumerate(PRIMES, 1):
            h = ceil(p**(j+2)/a**2)
            assert (h-1)*a**2 < p**(j+2) <= h*a**2
            for k in range(min(i, j)+1):
                for queries in combinations(PRIMES[:i], k):
                    d = prod(queries)
                    length = Q(h, d)
                    assert d <= p**j and p**2 <= a**2*length
                    # At a large endpoint the integer floor alone need
                    # not preserve the cutoff on an earlier prime.
                    old = [q for q in PRIMES[:i] if q not in queries]
                    if old and old[-1]**2 > a**2*floor(length):
                        missed.append((j, h, old[-1], d))
                    # All phases of the common shift for the chosen axes.
                    # n=c+Dt lies in [0,H) exactly for -c/D <= t < (H-c)/D.
                    n, rem = divmod(h, d)
                    total = 0
                    for c in range(d):
                        size = ceil(Q(h-c, d))-ceil(Q(-c, d))
                        assert size == n + int(c < rem)
                        total += size
                    assert total == h
                    paths += 1
                    leaves += d
    return paths, leaves, missed


def unit_gaps(a):
    """Compare every integral start with the successive gaps in the wheel."""
    starts = voids = 0
    period = 1
    for p in PRIMES:
        period *= p
        sites = [int(gcd(i, period) == 1) for i in range(period)]
        units = [i for i in range(period) if sites[i]]
        gaps = [b-c for c, b in zip(units, units[1:]+[units[0]+period])]
        assert sum(gaps) == period
        h = ceil((p/a)**2)
        assert 1 <= h <= period and (h-1)*a**2 < p**2 <= h*a**2
        # A gap g between units accounts for (g-h)_+ empty h-site starts.
        count = sum(sites[:h])
        empty = mass = 0
        for i in range(period):
            mass += count
            empty += int(count == 0)
            count += sites[(i+h) % period] - sites[i]
        assert count == sum(sites[:h]) and mass == h*len(units)
        assert empty == sum(max(g-h, 0) for g in gaps)
        assert (empty == 0) == (max(gaps) <= h)
        starts += period
        voids += empty
    return starts, voids


if __name__ == "__main__":
    contraction()
    shifted_profile(A, B, D)
    print("PASS | shifted contraction, profile at multiplier", A, "with shift", B)
    paths, leaves, missed = cell_endpoints(A)
    assert missed == [(1, 1, 3, 2), (1, 1, 2, 3), (1, 4, 3, 5)]
    print("PASS |", paths, "paths,", leaves, "residue cells,",
          len(missed), "threshold cases where the floor alone is too small")
    starts, voids = unit_gaps(A)
    assert (starts, voids) == (543098, 43043)  # The spacing assertion requires sufficiently large x.
    print("PASS |", starts, "unit starts,", voids, "finite voids")
