"""Finite audit of the introductory examples and the local angular exponents."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, isqrt, log


def wheel():
    N = 30030
    f = [int(gcd(a, N) == 1) for a in range(N)]
    assert sum(f) == 5760
    assert sum(gcd(a, 2310) == 1 for a in range(N)) == 6240
    columns = Counter(sum(f[a::210]) for a in range(210))
    assert columns == {0: 162, 120: 48}
    assert all(sum(gcd(a+210*j, 2310) == 1 for j in range(143)) == 130
               for a in range(210) if gcd(a, 210) == 1)
    # Independent moving counts via partial sums, including the final wrap.
    sums = [0]
    for v in f+f[:210]:
        sums.append(sums[-1]+v)
    all_rows = [sums[j+210]-sums[j] for j in range(N)]
    rows = all_rows[::210]
    assert [rows.count(i) for i in range(36, 45)] == [1, 2, 6, 38, 32, 36, 22, 4, 2]
    assert [(j, r) for j, r in enumerate(rows) if r in (36, 44)] == [(70, 44), (71, 36), (72, 44)]
    assert [all_rows.count(i) for i in range(36, 45)] == [2, 100, 1196, 6240, 9980, 8412, 3452, 568, 80]
    assert sum(v == 36 for v in all_rows) == 2
    assert [210//q % q for q in (2, 3, 5, 7)] == [1, 1, 2, 2]
    assert [30//q % q for q in (2, 3, 5)] == [1, 1, 1]
    assert 59*509 == N+1
    twin = [int(gcd(a*(a+2), 210) == 1) for a in range(210)]
    ext = twin + twin
    assert [a for a in range(210) if not sum(ext[a:a+29])] == [72, 108]
    assert Counter(sum(ext[a:a+30]) for a in range(210)) == {1: 36, 2: 108, 3: 66}
    assert 30*2**14 < comb(30, 6) <= 30*2**15
    assert 2**19 < comb(30, 6) <= 2**20
    return N, len(rows), sum(twin)


def ramsey():
    edges = list(combinations(range(6), 2))
    masks = [sum(1 << edges.index(e) for e in combinations(t, 2))
             for t in combinations(range(6), 3)]
    hist = Counter(sum((colour & t) in (0, t) for t in masks)
                   for colour in range(1 << len(edges)))
    assert min(hist) == 2
    return sum(hist.values()), hist[2]


def terminal():
    N = 100110
    h = isqrt(N)//4
    primes = [q for q in range(N-h+1, N+1) if all(q % k for k in range(2, isqrt(q)+1))]
    assert primes == [100043, 100049, 100057, 100069, 100103, 100109]
    assert all(20*(N*N % q) < q for q in primes)
    assert F(len(primes), 27)-F(1, 20) == F(31, 180)
    assert len(primes) >= h/(2*log(N))
    # Verify both endpoint conventions by the exact unwrapped comparison.
    for q in primes:
        j = N-q
        for r in (0, N-1, N, 2*N):
            assert (N*N+r)*N == (N+j)*q*N + r*q + j*(N*j+r)
            assert j*(N*j+r)*(N-h) <= (h*h+2*h)*q*N
    return h, len(primes)


def exponents():
    # log_X Y = y, log_X H = l, log_X M = m. Check corners as all
    # exponents are affine. Allow eta=0 at the closed limiting endpoint.
    checks = 0
    for eta in (F(0), F(1, 100)):
        sigma = eta/2
        l = F(2, 3)+eta
        spans = [(4, l, F(4, 5)), (3, F(4, 5), F(9, 10)), (2, F(9, 10), F(1))]
        for d, lo, hi in spans:
            power = F(2**d-2, 2**(d-2))
            for y in (lo, hi):
                # Type I derivative of order three with m <= y/3.
                for m in (0, y/3):
                    a = 2+3*m-4*y
                    assert a+sigma <= -eta and a+3*(l-m) >= eta
                for m in (y/2, 2*y/3):
                    # Type II, shift exponent between l-m-sigma and l-m.
                    a = 2+l-2*y-d*m
                    assert a+sigma <= -eta
                    assert a-sigma+power*(l-y+m) >= eta
                    assert m-l <= -eta
                    checks += 1
    return checks


if __name__ == "__main__":
    print("wheel, rows, twin starts", wheel())
    print("two-colourings, sharp cases", ramsey())
    print("terminal width, primes", terminal())
    print("derivative corners", exponents())
