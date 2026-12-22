"""Independent finite checks for Chapter 21. Run with python3 -B ch21.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, cos, gcd, pi, prod, sin, sqrt


def subsets(items):
    return [s for k in range(len(items) + 1) for s in combinations(items, k)]


def tv(hist, length, cells):
    return F(sum(abs(hist[j] * cells - length) for j in range(cells)),
             2 * length * cells)


def projection():
    tested = 0
    for ps in ((2, 3, 5), (3, 7, 11), (2, 3, 5, 7)):
        M = prod(ps)
        hist = {prod(s): Counter() for s in subsets(ps)}
        for L in range(1, 2 * M + 3):
            for R in hist:
                hist[R][(L - 1) % R] += 1
            r = min(L % M, (-L) % M)
            for k in range(1, len(ps) + 1):
                products = [prod(s) for s in combinations(ps, k)]
                W = max(tv(hist[R], L, R) for R in products)
                B = max(products)
                assert W == max(F((r % R) * ((-r) % R), L * R) for R in products)
                if r <= (2 * sqrt(2) - 2) * B:
                    assert W == F(r * (B - r), L * B)
                tested += 1
    assert F(2 * 5, 212 * 7) == F(5, 742)
    for p in (13, 31, 53, 101, 431):
        for X in (p + 1, 2 * p, p * p + 1, p ** 3, p ** 4):
            k = 1
            while p ** (4 * k) < X ** 5:
                k += 1
            assert X ** 2 >= p ** k and X ** 5 <= p ** (4 * k)
    return tested


def spectrum():
    tested = 0
    for ps in ((2, 3, 5), (2, 3, 5, 7)):
        P = prod(ps)
        for omitted in subsets(ps):
            m = prod(omitted)
            D = P // m
            if D == 1:
                continue
            active = [q for q in ps if q not in omitted]
            # Enumerate smooth factors to a cutoff. The missing tail is
            # bounded by the unrestricted sum of squares above the cutoff.
            smooth = [1]
            for q in omitted:
                initial = tuple(smooth)
                z = q
                while z <= 500:
                    smooth.extend(z * a for a in initial if z * a <= 500)
                    z *= q
            phi_m = prod(q - 1 for q in omitted)
            for L in range(1, P + 1):
                U = sum((-1) ** (len(active) - len(s)) *
                        (L % prod(s)) * ((-L) % prod(s)) for s in subsets(active))
                score = pi ** 2 * phi_m * U / (2 * P * P)
                main = phi_m / (m * m) * sum((sin(pi * a * L / D) / a) ** 2
                                                for a in smooth)
                assert -1e-10 <= score - main <= (1 / ps[-1] + 1 / 500) / m + 1e-10
                tested += 1
    return tested


def placement():
    tested = 0
    for q in (3, 5, 7, 11):
        for j, k in product(range(q), range(q + 1)):
            hist = Counter(sum((i + a) % q < k for i in range(j)) for a in range(q))
            lo, hi = max(0, j + k - q), min(j, k)
            expected = Counter({lo: q})
            if hi > lo:
                expected = Counter({lo: 1 + abs(q - j - k), hi: 1 + abs(j - k)})
                expected.update({i: 2 for i in range(lo + 1, hi)})
            assert expected == hist
            tested += 1
    hist = Counter(sum((a + i) % q < k for q, k in ((5, 2), (7, 3))
                       for i in range(9)) for a in range(35))
    assert hist == Counter({9: 6, 8: 10, 7: 13, 6: 6})
    for q in (3, 5, 7):
        for cells in subsets(range(q)):
            j = len(cells)
            steps = {e for e in range(1, q) if any(
                {(r + e * i) % q for i in range(j)} == set(cells) for r in range(q))}
            for d in range(1, q):
                actual = all(q * sum((a + d * t) % q < k for t in cells)
                             < j * k + q for a in range(q) for k in range(q + 1))
                predicted = j in (0, 1, q - 1, q) or any(
                    (j * e * d) % q in (1, q - 1) for e in steps)
                assert actual == predicted
                tested += 1
    return tested


def fourth_moment():
    tested = 0
    primes = (3, 5, 7, 11)
    scale = prod(primes)
    for k in (1, 2, 3):
        q = 4
        for a, d in ((0, 1), (12, -1), (8, 13)):
            for idx in product(primes, repeat=4):
                Q = prod(set(idx))
                def value(t):
                    n = a + d * t
                    return prod(int((n % p) * q < k * p) * p - ((k * p + q - 1) // q)
                                for p in idx)
                if tuple(sorted(idx)) != idx:
                    continue
                vals = [value(t) for t in range(Q)]
                if any(idx.count(p) == 1 for p in idx):
                    assert sum(vals) == 0
                for L in (3, 10, 113, scale + 1):
                    assert abs(Q * sum(vals[:L % Q]) - (L % Q) * sum(vals)) <= Q * sum(map(abs, vals))
                    tested += 1
    return tested


def records():
    tested = 0
    assert min(sum(gcd(a + t, 15) == 1 for t in range(8)) for a in range(15)) == 3
    for ps in ((2, 3), (3, 5), (2, 3, 5)):
        P = prod(ps)
        for marks in product(*[range(q + 1) for q in ps]):
            labels = [tuple(n % q if n % q < v else -1 for q, v in zip(ps, marks))
                      for n in range(P)]
            counts = Counter(labels)
            def error(a, L):
                actual = Counter(labels[(a + i) % P] for i in range(L))
                return sum(max(L * c - P * actual[key], 0) for key, c in counts.items())
            for L in (1, 2, 4, P // 2, P - 1, P, P + 1):
                r = min(L % P, (-L) % P)
                bound = sum(F(c) * max(0, 1 - F(L, prod(q for q, x in zip(ps, key) if x >= 0)))
                            for key, c in counts.items())
                observed = sum(error(a, L) for a in range(P))
                assert F(observed, L * P) >= bound
                assert observed == sum(error(a, r) for a in range(P))
                tested += 1
    return tested


def expenditure():
    tested = 0
    for h in range(6):
        E = h + 4
        for R in (1, 3):
            L = R * 2 ** h
            P = R * 2 ** E
            for K in range(1, 6):
                labels = []
                for i in range(P):
                    n = 1 + 2 * i
                    waits = []
                    for _ in range(K):
                        z = 3 * n + 1
                        g = (z & -z).bit_length() - 1
                        waits.append(g)
                        n = z >> g
                    labels.append((i % R, tuple(waits)) if sum(waits) <= E else None)
                target = Counter(labels)
                # Compare only the cells of total <= E. Tail is treated separately.
                target.pop(None, None)
                assert all(c == 2 ** (E - sum(key[1])) for key, c in target.items())
                observed = 0
                for a in range(P):
                    actual = Counter(labels[(a + i) % P] for i in range(L))
                    observed += sum(max(L * c - P * actual[key], 0) for key, c in target.items())
                exact = sum(F(comb(e - 1, K - 1), 2 ** e) * (1 - F(1, 2 ** (e - h)))
                            for e in range(max(h + 1, K), E + 1))
                assert F(observed, L * P ** 2) == exact
                tested += 1
    assert F(1, 16 * 9) + F(4, 16 * 3) == F(13, 144)
    assert F(5, 16) - F(13, 144) == F(2, 9)
    return tested


def leaves():
    tested = 0
    for Q in (2, 3, 4):
        for cap in ((7, 5, 4), (0, 4, 5), (1, 2, 3)):
            for n in range(1, 1 + sum(cap)):
                target = [n * w for w in (2, 1, 1)]
                denom = 4 * Q
                gains = sorted([max(0, min(denom, z - denom * (l // Q)))
                                for z, c in zip(target, cap) for l in range(c)], reverse=True)
                def overlap(allocation):
                    return sum(min(z, denom * ((w + Q - 1 - i) // Q))
                               for z, w in zip(target, allocation) for i in range(Q))
                best = max(overlap(alloc) for alloc in product(*(range(c + 1) for c in cap))
                           if sum(alloc) == n)
                assert best == sum(gains[:n])
                if Q == 3 and n == 16:
                    assert 1 - F(best, denom * n) == F(7, 48)
                tested += 1
    return tested


def continuous():
    tested = 0
    ps = (3, 5, 7)
    P = prod(ps)
    for L, a in product((7, 9, 15, 23, 105, 121, 380), range(P)):
        hits = Counter((a + t) % q * (P // q) for q in ps for t in range(L))
        z = hits[0]
        low, high, count = 0, 0, 0
        for x in range(P):
            F0 = count * P - len(ps) * L * x
            low = min(low, F0)
            count += hits[x]
            high = max(high, F0 + P * hits[x])
            if x:
                # Use integer prefix counts on complete grids versus the
                # reflected sawtooth, including ticks lying at the cut.
                left = sum(((q * x + P - 1) // P) * (P // q) - x for q in ps)
                right = sum(((q * (P - x)) % P) * (P // q) for q in ps)
                assert left * P == right
                assert abs(F0 - L * left) <= P * sum(q // 4 + 1 for q in ps)
        assert high - low >= P * z
        if L == 105:
            assert high - low == P * z
        tested += 1
    return tested


def collisions():
    tested = 0
    for ps in ((5,), (3, 5), (2, 3, 5)):
        R = prod(ps)
        for u, v in product(range(1, 6), repeat=2):
            weights = Counter((u * s + v * t) % R for s in range(2) for t in range(2))
            if R == 5 and u == v == 1:
                assert F(5 * sum(n*n for n in weights.values()) - 16, 64) == F(7, 32)
            def C(m):
                return sum(c * d for x, c in weights.items() for y, d in weights.items() if (x-y) % m == 0)
            for ss in subsets(ps)[1:]:
                D = prod(ss)
                total = sum((-1) ** (len(ss)-len(sub)) * prod(sub) * C(prod(sub))
                            for sub in subsets(ss))
                measured = sum(c * d * cos(2 * pi * a * (x-y) / D) for a in range(D)
                               if gcd(a, D) == 1 for x, c in weights.items() for y, d in weights.items())
                assert abs(total - measured) < 1e-8
                tested += 1
    return tested


def half_period_menu():
    primes = (2, 3, 5, 7, 11, 13)
    def key(n):
        return tuple(n % q if n % q < 2 else -1 for q in primes)
    half = Counter(map(key, range(15015)))
    full = Counter(map(key, range(30030)))
    assert sum(abs(2 * half[r] - v) for r, v in full.items()) == 2 * 383
    assert sum(v for r, v in full.items() if min(r) >= 0 and not half[r]) == 32
    signed = Counter()
    for (odd, *rest), count in half.items():
        signed[tuple(rest)] += (-1)**odd * count
    variation = [sum(abs(v) for r, v in signed.items() if 5 - r.count(-1) == k)
                 for k in range(6)]
    assert variation == [1, 10, 96, 136, 108, 32]
    return variation


if __name__ == "__main__":
    for check in (projection, spectrum, placement, fourth_moment, records,
                  expenditure, leaves, continuous, collisions, half_period_menu):
        print(check.__name__, check())
