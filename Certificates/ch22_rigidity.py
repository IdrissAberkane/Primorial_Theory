"""Finite tests for (57)–(64), independent of the figure code."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from collections import Counter
from cmath import pi, exp


def subsets(qs):
    for k in range(1, len(qs)+1):
        yield from combinations(qs, k)


def sharp_inverse():
    cases = 0
    for qs in subsets([2, 3, 5, 7, 11, 13]):
        Q = prod(qs)
        row = [prod(2-q for q in qs if x % q == 0) for x in range(Q)]
        median = 0 if 2 in qs else 1
        assert sum(row) == 1
        assert sum(x < median for x in row)*2 <= Q and sum(x > median for x in row)*2 <= Q
        expected = prod(2*q-3 for q in qs)-prod(q-2 for q in qs)
        assert sum(abs(x-median) for x in row) == expected
        if Q <= 230:
            g = [(x > median)-(x < median) for x in row]
            adjustment = F(-sum(g), g.count(0))
            g = [x or adjustment for x in g]
            assert sum(g) == 0 and max(map(abs, g)) == 1
            h = [sum(v*g[(x+a) % Q] for x, v in enumerate(row)) for a in range(Q)]
            assert h[0] == max(map(abs, h)) == expected
            units = [x for x in range(Q) if gcd(x, Q) == 1]
            assert all(sum(h[(x+a) % Q] for x in units) == g[a]*len(units) for a in range(Q))
        cases += 1
    return cases


def box():
    """Compare enumerated variances with frequency products for asymmetric menus."""
    cases = 0
    qs = [2, 3, 5]
    M = prod(qs)
    units = [i for i in range(M) if gcd(i, M) == 1]
    sub = list(subsets(qs))
    for nus in [(1, 1, 1), (1, 1, 2), (1, 2, 3)]:
        allowed = [all(n % q >= nu for q, nu in zip(qs, nus)) for n in range(M)]
        rho = F(sum(allowed), M)
        for lengths in [(2, 3), (3, 5), (4, 8), (6, 10)]:
            for steps in [(1, 1), (3, 2), (5, 6), (0, 5)]:
                obs = F(0)
                for s, t in product(units, repeat=2):
                    offsets = [(s*steps[0]*i+t*steps[1]*j) % M
                               for i, j in product(range(lengths[0]), range(lengths[1]))]
                    count = [sum(allowed[(x-a) % M] for x in offsets) for a in range(M)]
                    obs += sum((F(v, len(offsets))/rho-1)**2 for v in count)
                obs /= M*len(units)**2
                predicted = 0
                for S in sub:
                    D = prod(S)
                    term = prod(F(nu, q-nu) for q, nu in zip(qs, nus) if q in S)
                    for length, v in zip(lengths, steps):
                        d = D//gcd(D, v)
                        modes = [h for h in range(d) if gcd(d, h) == 1]
                        term *= sum(abs(sum(exp(2j*pi*h*j/d) for j in range(length)))**2
                                    for h in modes)/(length*length*len(modes))
                    predicted += term
                assert abs(float(obs)-predicted) < 1e-10
                cases += 1
    return cases


def integer_floor():
    n = 0
    for P in [6, 30, 210]:
        divs = [x for x in range(2, P+1, 2) if P % x == 0]
        for L in range(1, 2*P+2):
            values = [sum(gcd(a+i, P) == 1 for i in range(L)) for a in range(P)]
            mean = F(sum(values), P)
            r = mean % 1
            var = F(sum(x*x for x in values), P)-mean**2
            assert (max(values)-min(values) <= 1) == (var == r*(1-r))
            if L % P in (1, P-1):
                assert var == r*(1-r)
            for d in range(1, min(P, 8)):
                sample = Counter(i*d % P for i in range(L))
                counts = [sum(v for x, v in sample.items() if gcd(x-a, P) == 1) for a in range(P)]
                good = all(max(c)-min(c) <= 1 for c in
                           ([sum(v for x, v in sample.items() if x % D == j) for j in range(D)]
                            for D in divs))
                assert (max(counts)-min(counts) <= 1) == (good and var == r*(1-r))
                n += 1
    assert F(4*8, 30)*F(37, 120) == F(74, 225)
    return n


def rounding_lengths():
    # Piecewise-concave lower bound for distance at least 1/35.
    terms = {1: F(1), 3: F(1, 3), 5: F(3, 5), 7: F(5, 7), 15: F(1, 5)}
    points = {F(1, 35), F(1, 2)}
    for d in terms:
        points.update(F(i, d) for i in range(1, d//2+1))
    def score(x):
        return sum(w*(d*x % 1)*(1-d*x % 1) for d, w in terms.items())
    assert len(points) == 12 and min(map(score, points)) == F(356, 1225)
    assert 2*F(9, 11)*F(4, 25) > F(1, 4)
    # Check every length by sliding the interval on small products.
    n = 0
    for M in [2, 6, 30, 210, 2310]:
        prefix = [0]
        for j in range(2*M):
            prefix.append(prefix[-1] + int(gcd(j, M) == 1))
        for L in range(M):
            vals = [prefix[a+L]-prefix[a] for a in range(M)]
            z = min(L, M-L)
            assert (max(vals)-min(vals) <= 1) == (z <= 2 or (M == 30 and z == 6))
            n += 1
    # Evaluate the integer variance sum at every length through p=13.
    qs = [3, 5, 7, 11, 13]
    M = 2*prod(qs)
    phi = prod(q-1 for q in qs)
    divisors = [(1, M)]
    for S in subsets(qs):
        d = prod(S)
        divisors.append((d, (M//d)*prod(q-2 for q in S)))
    for L in range(M):
        r = (phi*L) % M
        total = sum(w*((d*L) % M)*(M-((d*L) % M)) for d, w in divisors)
        assert (total == M*r*(M-r)) == (min(L, M-L) <= 2)
        n += 1
    return n


def last_address():
    P = 210
    phi = 48
    density = F(phi*209, P)
    results = []
    for d in range(P):
        if gcd(d, P) != 1:
            continue
        samples = [(i+d*j) % P for i in range(11) for j in range(19)]
        counts = [sum(gcd(x-a, P) == 1 for x in samples) for a in range(P)]
        variance = F(sum(n*n for n in counts), P)/density**2-1
        results.append((variance, d, min(counts), max(counts)))
    assert min(results) == (F(27, 349448), 11, 47, 48)
    assert max(results) == (F(8143, 524172), 209, 34, 58)
    return len(results)*P


if __name__ == '__main__':
    print(f'PASS CH22 H | {sharp_inverse()} sharp constants, {box()} ensemble identities, {integer_floor()} rounding tests, {rounding_lengths()} lengths, {last_address()} shift counts')
