#!/usr/bin/env python3
"""Finite checks for CUT. Integer and rational tests except the Fourier bound."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, pi, prod, sqrt


def subsets(n):
    for k in range(n + 1):
        yield from combinations(range(n), k)


def primitive(w):
    # All starts, including wrapped intervals.
    d = F(sum(w), len(w))
    prefixes = [F(0)]
    for bit in w:
        prefixes.append(prefixes[-1]+bit-d)
    return max(prefixes)-min(prefixes)


def shared():
    for ns in [(4, 6), (8, 6, 12), (4, 16, 9), (2, 4, 8), (6, 6, 10)]:
        M = lcm(*ns)
        Q = lcm(*(gcd(u, v) for u, v in combinations(ns, 2)))
        assert Q*prod(n//gcd(Q, n) for n in ns) == M
        for b in range(1, M+1):
            ms = [n//gcd(b, n) for n in ns]
            assert (b % Q == 0) == all(gcd(u, v) == 1 for u, v in combinations(ms, 2))
        for seed in range(5):
            menus = [{(seed*i+j) % n for j in range(1+i % 3)}
                     for i, n in enumerate(ns)]
            g = [int(all(t % n not in a for n, a in zip(ns, menus))) for t in range(M)]
            for r in range(Q):
                h = 1
                for n, a in zip(ns, menus):
                    b = gcd(n, Q)
                    h *= 1-F(sum((t-r) % b == 0 for t in a), n//b)
                assert h == F(sum(g[r::Q]), M//Q)
            coeff = {}
            for J in subsets(len(ns)):
                for v in product(*(menus[i] for i in J)):
                    if all((v[i]-v[j]) % gcd(ns[J[i]], ns[J[j]]) == 0
                           for i, j in combinations(range(len(J)), 2)):
                        D = lcm(*(ns[i] for i in J))
                        coeff[D] = coeff.get(D, 0)+(-1)**len(J)
            d = sum(F(z, D) for D, z in coeff.items())
            assert d == F(sum(g), M)
            for L in range(1, M+1):
                # Combining equal denominators of the same subset parity
                # is unnecessary. Use the full number of compatible selections.
                cost = sum(F(max(L % D, D-L % D), D) for J in subsets(len(ns))
                           if L % (D := lcm(*(ns[i] for i in J)))
                           for v in product(*(menus[i] for i in J))
                           if all((v[i]-v[j]) % gcd(ns[J[i]], ns[J[j]]) == 0
                                  for i, j in combinations(range(len(J)), 2)))
                assert max(abs(sum((g+g)[s:s+L])-L*d) for s in range(M)) <= cost
    for m in range(1, 21):
        g = [0, 1]*m
        w = [1+z for z in g]
        assert sum(t*(2*x-1) for t, x in zip(w, g)) == m
        assert sum(abs(a-b) for a, b in zip([0]+w, w+[0])) == 2*m+2


def folds():
    for ns in [(3,), (4,), (2, 3), (3, 4)]:
        M = prod(ns)
        for mask in product(*(range(1, 2**n) for n in ns)):
            g = [all(b >> (t % n) & 1 for n, b in zip(ns, mask)) for t in range(M)]
            b = next(j for j in range(1, M+1) if g[j:]+g[:j] == g)
            for L in range(1, M+1):
                s = [sum((g+g)[a:a+L]) for a in range(M)]
                for j in range(M):
                    error = max(abs(s[i]-s[i-j]) for i in range(M))
                    assert (error == 0) == (L % b == 0 or j % b == 0)
                    assert error <= min(L % b, -L % b, j % b, -j % b, sum(g[:b]), b-sum(g[:b]))
    f = [x % 4 == 0 or x % 6 == 1 for x in range(12)]
    assert f[4:]+f[:4] != f and f[6:]+f[:6] != f
    assert all(sum((f+f)[t:t+6]) == sum((f+f)[t+4:t+10]) for t in range(12))


def conditional():
    for A, B in ((1, 5), (2, 3), (3, 2)):
        M = A*B
        for g in product((0, 1), repeat=M):
            counts = [sum(g[r::A]) for r in range(A)]
            balanced = all(g[r+A*s] == (s+1)*k//B-s*k//B for r, k in enumerate(counts)
                           for s in range(B))
            for L in range(1, M+2):
                u, v = divmod(L, A)
                # Compare both sides after scaling by A B^2.
                rhs = sum(2*n*(B-x)*x for k in counts for n, x in
                          ((A-v, u*k % B), (v, (u+1)*k % B)))
                lhs = sum(abs(sum(B*g[t % M]-k for t in range(a, a+L) if t % A == r))
                          for a in range(M) for r, k in enumerate(counts))
                assert lhs >= rhs and (not balanced or lhs == rhs)
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        primes = [q for q in range(2, p+1) if all(q % j for j in range(2, q))]
        d = prod(F(q-1, q) for q in primes)
        I = list(range(p+1, p*p))
        signed = sum((-1)**(t+1)*(int(gcd(t, prod(primes)) == 1)-d) for t in I)
        actual = sum(all(t % j for j in range(2, t)) for t in I)
        assert signed == actual+d


def sparse():
    for ns, tab in [((3, 7, 31), ({0}, {0}, {0})),
                    ((3, 4, 5), ({1}, {0}, {3})),
                    ((3, 4, 5), ({1, 2}, {0, 2}, {3})),
                    ((3, 4, 5), (set(), set(), set()))]:
        M = prod(ns)
        R = sum(map(len, tab))
        g = [all(t % n not in a for n, a in zip(ns, tab)) for t in range(M)]
        d = F(sum(g), M)
        def K(X):
            return sum(prod(len(tab[i]) for i in J) for J in subsets(len(ns))
                       if prod(ns[i] for i in J) <= X)
        e = 0
        for X in range(1, 23):
            e = max(e, *(abs(sum((g+g)[t:t+X])-X*d) for t in range(M)))
            assert e <= (1+R)*K(X)-1
            if max(map(len, tab)) <= 1:
                assert float(e)+1e-12 >= float(d)*sqrt(K(X)-1)/(2*pi)
        if M == 651:
            assert d == F(120, 217) and K(21) == 4
            continue
        for A in range(1, 8):
            P = lcm(A, M)
            means = [F(sum(g[t % M] for t in range(r, P, A)), P//A) for r in range(A)]
            for X in range(A, A+12):
                for a in range(P):
                    rows = [F(0)]*A
                    for t in range(a, a+X):
                        rows[t % A] += g[t % M]-means[t % A]
                    assert sum(map(abs, rows)) <= 3*A*(1+R)*K(X//A)


def angles():
    for n in range(9, 250):
        primes = [q for q in range(2, int(sqrt(n))+1) if all(q % k for k in range(2, q))]
        N = len(primes)
        for T in (1, 2, 3, 12, 251):
            first = sum(F((n+T)//q-(n-T-1)//q, 2)+max(0, F(1, 2)-F(T, q))
                        for q in primes)/N
            second = F(1, 2)-sum(F(T, q) for q in primes if min(n % q, -n % q) > T)/N
            unsigned = sum(abs(F(n % q, q)-F(1, 2)) for q in primes)/N
            assert unsigned <= second <= first
            if n == 49 and T == 1:
                assert first == F(349, 420) and second == F(1, 2)


if __name__ == "__main__":
    shared()
    folds()
    conditional()
    sparse()
    angles()
    print("cuts ok: shared moduli, folds, conditional cuts, prime parity, sparse products, radii")
