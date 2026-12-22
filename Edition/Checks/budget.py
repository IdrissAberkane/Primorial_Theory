"""Exact finite checks for the interval tariffs. Python 3, standard library.
The asymptotic assertions and the interpolation argument have separate proofs.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod


def gap(a, m):
    return max(y-x-1 for x, y in zip(a, a[1:]+[a[0]+m]))


def finite():
    cases = sharp = 0
    for qs in [(2,), (5,), (3, 5), (4, 5), (3, 7), (5, 7), (2, 3, 5), (3, 4, 5), (2, 3, 7)]:
        m = prod(qs)
        w = [m//q for q in qs]
        best = {}
        for sets in product(*[range(1, 1 << q) for q in qs]):
            u = tuple(bin(a).count('1') for a in sets)
            mass = sum(a*b for a, b in zip(u, w))
            positions = [t for t in range(m) if all(
                (a >> (t % q)) & 1 for a, q in zip(sets, qs))]
            assert len(positions) == prod(u)
            g = gap(positions, m)
            assert g+1 <= max(0, m-mass)+sum(w)
            best[u] = max(g, best.get(u, 0))
            cases += 1
        for u, g in best.items():
            mass = sum(a*b for a, b in zip(u, w))
            if mass <= m:
                assert g == m-1-mass+sum(w)
                sharp += 1
    print('All choices of physical residue sets:', cases, 'sharp count profiles:', sharp)


def reader_examples():
    qs = [5, 7, 11]
    w = [385//q for q in qs]
    for u in product(*[range(1, q+1) for q in qs]):
        mass = sum(b*t for b, t in zip(w, u))
        cap = max(385-mass, 0)+sum(w)-1
        for mode in [0, 1]:
            sets = [{(a*(b if mode else 1)) % q for a in range(t)}
                    for b, q, t in zip(w, qs, u)]
            hits = [n for n in range(385) if all(
                n % q in s for s, q in zip(sets, qs))]
            assert len(hits) == prod(u)
            g = gap(hits, 385)
            assert g <= cap
            if mass <= 385 and mode:
                assert g == cap
            if u == (2, 2, 2):
                assert g == (98, 217)[mode]
                if mode:
                    assert hits == [0, 35, 55, 77, 90, 112, 132, 167]
    print('Reader examples: 385 profiles, two arrangements each.')


def two_clocks():
    cases = 0
    for q in range(2, 38):
        for n in range(q+1, 56):
            if gcd(q, n) != 1:
                continue
            for s in range(1, q):
                c = F(q-s, q)
                t = n - (n//q*s + min(s, n % q))
                assert t >= max(c*q, c*(n-s))
                d = c*(1-F(t, n))
                assert 64*d <= 25
                assert s+t-d*(q+n) >= F(7*q, 64)
                cases += 1
    for q in range(2, 17):
        for L in range(q, 4*q+1):
            v, r = divmod(L, q)
            for s in range(q):
                hits = min(L, v*s+min(s, r))
                R = s+L-hits
                x, w = F(s, q), F(r, q)
                penalty = (1-x)*(x-w) if w <= x else x*(w-x)
                assert R == (1-x)*L+q*(x*x+penalty)
                assert hits == sum(j % q < s for j in range(L))
                if q <= 9:
                    assert hits == max(sum(j % q in A for j in range(L))
                                       for A in combinations(range(q), s))
                cases += 1
    for a, b in [(1, 4), (1, 2), (7, 9), (4, 13)]:
        for q in range(3, 200):
            u = (a*q)//b+1
            if a*q % b == b-1:
                assert b*u-a*q == 1
                assert ((b-a)**2*(q+b)-(b-a)**2*q) % b == 0
    u, q = 1, 1
    one = []
    for _ in range(24):
        assert u*u+u*q-q*q == 1
        one.append((u, q))
        u, q = u+q, u+2*q
        assert (2*u-q, q-u) == one[-1]
    assert [pair for pair in one if pair[1] < 500] == [
        (u, q) for q in range(1, 500) for u in range(1, q+1) if u*u+u*q-q*q == 1]
    print('Two-clock bounds, including endpoints:', cases, 'norm-one steps:', len(one))


def angles():
    count = full = 0
    for qs in [(7, 5, 3), (17, 13, 11), (43, 41, 37, 31), (107, 103, 101),
               (503, 499, 491), (1231, 1207, 1183, 1159)]:
        assert all(gcd(x, y) == 1 for x, y in combinations(qs, 2))
        m = len(qs)
        for N, w in product((8, 29, 100, 240), (F(1, 4), F(2, 3), F(1), F(4, 3), F(2))):
            h = w/m
            E = F(N*(qs[0]-qs[-1]), qs[-1]**2)
            for theta in (F(0), F(1, 13), F(1, 3), F(7, 8)):
                starts = [theta+i*h for i in range(m)]
                menus = [{r for r in range(q) if (F(r, q)-start) % 1 < h}
                         for q, start in zip(qs, starts)]
                for q, A in zip(qs, menus):
                    assert len(A) <= q*h+1
                for n in range(N):
                    if (F(n, qs[0])-theta) % 1 < w-E:
                        assert any(n % q in A for q, A in zip(qs, menus))
                        count += 1
                if w-E >= 1:
                    full += 1
                    assert all(any(n % q in A for q, A in zip(qs, menus)) for n in range(N))
    assert full
    print('Covered points in angular joins:', count, 'complete covers:', full)


def logarithms():
    # log 2 = 2 atanh(1/3), positive series with geometric upper tail.
    partial = sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(10))
    upper = partial + F(2, 21*3**21)*F(9, 8)
    harmonic = sum(F(1, i) for i in range(1, 4097))
    assert partial > F(693, 1000)
    assert harmonic - (12*upper+F(1, 4096)) > F(577, 1000)
    assert F(1693, 1000)*sum(F(577, 1000)**j/factorial(j) for j in range(6)) > 3
    for z in range(2, 24):
        X = z**3
        primes = [n for n in range(2, X+1) if all(n % d for d in range(2, isqrt(n)+1))]
        small = [q for q in primes if q <= z]
        remaining = {n for n in range(1, X+1) if all(n % q for q in small)}
        expected = {1} | {q for q in primes if q > z}
        for q in primes:
            if z < q <= isqrt(X):
                expected.update(q*r for r in primes if q <= r <= X//q)
        assert remaining == expected
    print('Rational sign and 22 prime-product censuses passed.')


if __name__ == '__main__':
    finite()
    reader_examples()
    two_clocks()
    angles()
    logarithms()
