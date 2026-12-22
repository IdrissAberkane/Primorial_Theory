"""Exact finite checks for the prime-band menus and the reduced Fourier sieve."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod


def subsets(P):
    return (S for k in range(len(P)+1) for S in combinations(P, k))


def primes(N):
    ok = [False, False] + [True]*(N-1)
    for p in range(2, isqrt(N)+1):
        if ok[p]:
            for n in range(p*p, N+1, p):
                ok[n] = False
    return [p for p in range(N+1) if ok[p]]


def bands(a, primes):
    T = {}
    for q in primes:
        if a % q == 0:
            continue
        labels = {b for d in range(1, isqrt(q+1)+1) if (q+1) % d == 0
                  for b in (d, (q+1)//d) if (b+1) % a == 0}
        T[q] = {-b % q for b in labels}
        assert 0 not in T[q] and len(labels) == len(T[q]) < q-1
    counts = [0, 0, 0]
    for Q in (3, 7, 10, 20):
        x = Q**3  # delta = 1/6
        for q in T:
            if not x < q <= 2*x:
                continue
            small = {b for b in range(a-1, Q+1, a) if q % b == b-1}
            large = {(q+1)//d for d in range(1, Q//a+1)
                     if gcd(d+1, a) == 1 and (q+d+1) % (a*d) == 0}
            middle = {b for b in range(Q+1, min(q+1, 3*a*x//Q)+1)
                      if (b+1) % a == 0 and (q+1) % b == 0 and a*((q+1)//b) > Q}
            parts = (small, middle, large)
            assert all(b > Q for b in large)
            assert sum(map(len, parts)) == len(T[q])
            assert {-b % q for s in parts for b in s} == T[q]
            for i, s in enumerate(parts):
                counts[i] += len(s)
    assert min(counts) > 0
    return T, counts


def fourier(T):
    P = [q for q in T if T[q]][:3]
    checks = 0
    for S in subsets(P):
        d = prod(S)
        u = prod(len(T[q]) for q in S)
        v = prod(q-len(T[q]) for q in S)
        # c_d(j) by CRT. Its autocorrelation sum on survivors is the
        # reduced-frequency energy. Use integer-scaled contrast B.
        c = [prod(q*(j % q == 0)-1 for q in S) for j in range(d)]
        B = [prod(len(T[q])-q*(j % q in T[q]) for q in S) for j in range(d)]
        assert sum(b*b for b in B) == d*u*v
        for interval in (range(-37, 59), range(199, 236), range(d)):
            R = [n for n in interval if all(n % q not in T[q] for q in S)]
            M = len(R)
            E = sum(c[(n-m) % d] for n in R for m in R)
            A = [sum(c[(n-j) % d] for n in R) for j in range(d)]
            aa = sum(h*h for h in A)
            ab = sum(h*b for h, b in zip(A, B))
            assert aa == d*E and ab == d*u*M and ab*ab <= aa*d*u*v
            assert E*v >= u*M*M
            if len(interval) == d:
                assert M == v and E*v == u*M*M
            checks += 1
    return checks


def tilt(T):
    P = [q for q in T if T[q]][:9]
    theta = {q: F(len(T[q]), q-len(T[q])) for q in P}
    w = {prod(S): prod(theta[q] for q in S) for S in subsets(P)}
    # Tilt by 1/d. Check the partition function, first moment and a
    # lower bound for truncation via the exact first-moment tail bound.
    Z = prod(1+theta[q]/q for q in P)
    mu = prod((1+theta[q])/(1+theta[q]/q) for q in P)
    assert sum(F(h, d) for d, h in w.items()) == Z
    assert sum(w.values()) == Z*mu
    for D in (10, 100, 1000):
        mass = sum(F(h, d) for d, h in w.items() if d <= D)
        truncated = sum(h for d, h in w.items() if d <= D)
        assert 0 < Z*(1-mu/D) <= mass <= truncated <= D*mass
    return len(w)


if __name__ == "__main__":
    ps = primes(2*20**3)
    for numerator in (4, 5):
        menus, split = bands(numerator, ps)
        print(numerator, len(menus), "menus, small/middle/large", split,
              "Fourier", fourier(menus), "tilted terms", tilt(menus))
