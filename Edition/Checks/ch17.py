#!/usr/bin/env python3
"""Independent exact checks for Chapter 17. Uses the standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in compositions(n-i, k-1):
                yield (i,) + tail


def balanced(n, k):
    if k == 0:
        assert n == 0
        return []
    q, r = divmod(n, k)
    return [q+1] * r + [q] * (k-r)


def jumps(v):
    return sum(abs(x-v[i-1]) for i, x in enumerate(v)) // 2


def voids():
    checked = 0
    for q in range(2, 8):
        for n in range(1, 7):
            histograms = list(compositions(n, q))
            for mask in range(1, (1 << q)-1):
                keep = [i for i in range(q) if mask >> i & 1]
                width = max(t for i in keep for t in range(1, q)
                            if all((i+j) % q in keep for j in range(t)))
                optimal_jumps = n
                for d in (x for x in range(1, q) if q % x == 0):
                    available = [sum(i % d == a for i in keep) for a in range(d)]
                    minima = {}
                    for v in histograms:
                        if sum(v[i] for i in keep) != n:
                            continue
                        optimal_jumps = min(optimal_jumps, jumps(v))
                        p = tuple(sum(v[a::d]) for a in range(d))
                        sq = sum(x*x for x in v)
                        tv = sum(abs(q*x-n) for x in v)
                        a, b = minima.get(p, (sq, tv))
                        minima[p] = min(a, sq), min(b, tv)
                    for p, pair in minima.items():
                        cells = [x for a, l in zip(p, available) for x in balanced(a, l)]
                        cells += [0] * (q-len(cells))
                        assert pair == (sum(x*x for x in cells), sum(abs(q*x-n) for x in cells))
                        checked += 1
                assert optimal_jumps == (n+width-1)//width
    print("Fixed-parent integer void minima and cyclic jumps", checked)


def component_cost():
    checked = 0
    for ls in product(range(1, 5), repeat=3):
        for t in (F(), F(1, 2), F(3, 2), F(5, 2), F(7, 2)):
            w = [max(F(), l-t) for l in ls]
            if not sum(w):
                continue
            heights = [x/sum(w)/l for l, x in zip(ls, w)]
            price = sum(heights)
            best = sum(l*h*h for l, h in zip(ls, heights))
            for n in (6, 10):
                for candidate in compositions(n, len(ls)):
                    actual = [F(x, n*l) for x, l in zip(candidate, ls)]
                    if sum(actual) <= price:
                        assert sum(l*h*h for l, h in zip(ls, actual)) >= best
                        checked += 1
    v = [3, 3, 3, 0, 1, 0, 0, 0]
    assert F(jumps(v), sum(v)) == F(2, 5)
    assert 8 * F(sum(x*x for x in v), sum(v)**2) - 1 == F(31, 25)
    print("Component energy comparisons", checked)


def acv_holes():
    # One outside triple gets two conditional rows. Enumerate all row pairs.
    rows = list(compositions(6, 3))
    minima = {}
    for p, s in product(rows, repeat=2):
        densities = [x+y for x, y in zip(p, s)]  # scaled by 6
        h = densities.count(0)
        cost = sum((x-2)**2 for x in p+s)  # scaled by 12Q
        excess = sum(max(0, x-6) for x in densities)
        a, b = minima.get(h, (cost, excess))
        minima[h] = min(a, cost), min(b, excess)
    assert minima == {0: (0, 0), 1: (12, 0), 2: (48, 6)}
    checked = 0
    for b in (2, 6):
        best = {}
        for requests in product(range(3), repeat=b):
            cost = sum(minima[n][0] for n in requests)
            excess = sum(minima[n][1] for n in requests)
            h = sum(requests)
            a, z = best.get(h, (cost, excess))
            best[h] = min(a, cost), min(z, excess)
        for h, row in best.items():
            assert row == (12*(h+2*max(h-b, 0)), 6*max(h-b, 0))
            checked += 1
    print("ACV conditional row pairs and pooled hole budgets", len(rows)**2, checked)


def radial():
    # Use integer vertex histograms and exact order differences, no transforms.
    checked = 0
    for p, max_a in ((2, 7), (3, 5), (5, 3)):
        for a in range(2, max_a+1):
            for k in range(1, a):
                m = p**k
                masses = [F()] * a
                total = F()
                for subset in combinations(range(a), k):
                    weight = F(1, p**sum(subset))
                    total += weight
                    vertices = [sum(d*p**j for j, d in zip(subset, digits))
                                for digits in product(range(p), repeat=k)]
                    assert len(set(vertices)) == m
                    previous = F()
                    for i in range(1, a+1):
                        q = p**i
                        counts = Counter(x % q for x in vertices)
                        c = F(q * sum(z*z for z in counts.values()), m*m) - 1
                        b = (c-previous)/(q-q//p)
                        assert b == (0 if i-1 in subset else F(1, p**sum(j < i for j in subset)))
                        masses[i-1] += weight * b
                        previous = c
                        checked += 1
                assert all(x/total == F(p**a//m-1, p**a-1) for x in masses)
    print("Prime-power order multipliers and weighted averages", checked)


def mirrors():
    checked = 0
    for q in range(2, 6):
        for a, b in product(compositions(3, q), repeat=2):
            x = [q*v-3 for v in a]
            y = [q*v-3 for v in b]
            for weight in (1, 2):
                baseline = sum(abs(v) for v in x) + weight * sum(abs(v) for v in y)
                paid = sum(abs(x[i]+weight*y[(c-i) % q]) for i in range(q) for c in range(q))
                saving = sum(min(abs(u), weight*abs(v)) for u in x for v in y if u*v < 0)
                assert q*baseline - paid == 2*saving
                assert (saving > 0) == bool(any(x) and any(y))
                checked += 1
    print("Mirror average TV identities", checked)


def rotation():
    checked = 0
    for m in range(1, 18):
        for b in range(1, m+1):
            if gcd(m, b) != 1:
                continue
            for t in range(1, 2*m+1):
                counts = Counter((b*i) % m for i in range(t))
                scores = [sum(abs(counts[i]-counts[(i-d) % m]) for i in range(m))
                          for d in range(m)]
                assert max(scores) == scores[(b*t) % m] == 2*min(t % m, -t % m)
                checked += 1
    print("Sharp orbit TV multipliers", checked)


def edge_table():
    # Keep only integer residues, with precision decreasing after each X.
    # Each decimal digit in the expected triples is one count in order 0,1,2.
    expected = [
        (1, "001", 1, "100"), (1, "001", 2, "011"), (1, "010", 2, "200"),
        (1, "100", 3, "022"), (2, "020", 3, "112"), (2, "101", 3, "030"),
        (2, "010", 3, "102"), (2, "100", 3, "101"), (3, "201", 3, "010"),
        (3, "001", 3, "100"), (3, "100", 4, "112"), (4, "121", 4, "210"),
        (4, "120", 4, "001"), (4, "101", 4, "010"), (4, "010", 4, "001")
    ]
    for backwards in (0, 1):
        q = 3**17
        states = [(5, 0)]
        for m in range(1, 17):
            children = []
            for x, spent in states:
                for e in range(5-spent):
                    z = pow(4, -1-e if backwards else e, 3*q)
                    y = (z*x+(z-1)//3) % q
                    if y % 3:
                        mult = 2 if y % 3 == 2 else 4
                        children.append((((mult*y-1)//3) % (q//3), spent+e))
            states = children
            q //= 3
            if m == 1:
                continue
            best = min(c for x, c in states)
            counts = Counter((x-backwards) % 3 for x, c in states if c == best)
            triple = "".join(str(counts[i]) for i in range(3))
            assert (best, triple) == expected[m-2][2*backwards:2*backwards+2]
            assert len(set(triple)) > 1
    print("Nonuniform minimizing edge histograms", 2*len(expected))


def graph_bounds():
    # Enumerate all graphs on four primes and orders. Count the earlier traces.
    edges = list(combinations(range(4), 2))
    tested = 0
    for mask in range(1 << len(edges)):
        graph = [frozenset(e) for j, e in enumerate(edges) if mask >> j & 1]
        orders = list(permutations(range(4)))

        def width(order):
            return max(sum(frozenset((v, u)) in graph for u in order[:j])
                       for j, v in enumerate(order))

        d = min(map(width, orders))
        core_degree = max(min(sum(frozenset((v, u)) in graph for u in sub)
                              for v in sub)
                          for n in range(1, 5) for sub in combinations(range(4), n))
        assert d == core_degree
        for order in orders:
            if width(order) != d:
                continue
            for j, v in enumerate(order):
                traces = {frozenset()} | {e.intersection(order[:j]) for e in graph if v in e}
                assert len(traces) <= d+1
                tested += 1
    # In 48ths of a turn, each rounding error has modulus <=1.
    for p, q in product(range(24), repeat=2):
        aligned = [h for h in (0, 12, 24, 36) if -6 <= (2*(p-q)+h+24) % 48 - 24 <= 6]
        assert aligned
        for h in aligned:
            assert all(abs((2*(p-q)+h+error+24) % 48 - 24) <= 8 for error in range(-2, 3))
    # exp(16/5)>24, so 16/5 bounds the natural logarithm from above.
    assert sum(F(16, 5)**k / factorial(k) for k in range(12)) > 24
    for d, a in ((2000, 3), (40000, 5)):
        assert a*F(16, 5) < F(d, 2*4**a)
    # Verify the repeated-prime trace count formula by enumeration.
    for d, h in product(range(6), range(1, 7)):
        assert sum(1 for _ in compositions(h-1, d+1)) == comb(d+h-1, h-1)
    print("Minimum-degeneracy trace checks and rounded edge pairs", tested, 24**2)


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    for test in (voids, component_cost, acv_holes, radial, mirrors, rotation,
                 edge_table, graph_bounds):
        test()


if __name__ == "__main__":
    main()
