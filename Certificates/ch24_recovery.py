"""Finite tests for (1)–(8). Signed tables, minimal cubes and exact spans."""
from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def levels(qs, t):
    for k in range(t+1):
        for S in combinations(qs, k):
            yield prod(S)


def rows(v, qs, t):
    return [sum(v[j::m]) for m in levels(qs, t) for j in range(m)]


def cylinder_tests():
    ntests = hidden = 0

    def classified(coords, values, t):
        sites = [p for p, v in zip(coords, values) if v]
        signs = [v for v in values if v]
        axes = []
        for col in zip(*sites):
            assert len(set(col)) <= 2
            if len(set(col)) == 2:
                pattern = tuple(int(x != col[0]) for x in col)
                if pattern not in axes:
                    axes.append(pattern)
        assert len(axes) == t+1
        codes = list(zip(*axes))
        assert len(set(codes)) == 2**(t+1)
        assert all(v == signs[0]*(-1)**sum(u) for v, u in zip(signs, codes))

    # Levels are literal subsets of distinct CRT clocks, with the
    # zero readings outside each embedded box omitted from the test.
    for shape, t, lim in [((2, 3), 1, 2), ((2, 2, 2), 1, 1),
                          ((2, 2, 3), 2, 1)]:
        coords = list(product(*(range(n) for n in shape)))
        cuts = []
        for S in combinations(range(len(shape)), t):
            for pattern in product(*(range(shape[i]) for i in S)):
                cuts.append(tuple(j for j, p in enumerate(coords)
                                  if tuple(p[i] for i in S) == pattern))
        for v in product(range(-lim, lim+1), repeat=len(coords)):
            if sum(v) or not any(v):
                continue
            n = sum(bool(x) for x in v)
            eps = max(abs(sum(v[i] for i in cut)) for cut in cuts)
            if not eps:
                assert min(sum(x > 0 for x in v), sum(x < 0 for x in v)) >= 2**t
                if n == 2**(t+1):
                    classified(coords, v, t)
                    hidden += 1
            if n < 2**(t+1):
                # Using only exact-order readings strengthens the finite test.
                assert sum(abs(x) for x in v) <= 2*(2**(n-1)-1)*eps
                ntests += 1
    assert hidden > 0
    return ntests, hidden


def cube(qs, h):
    Q = prod(qs)
    v = [0]*Q
    for bits in product([0, 1], repeat=len(h)):
        site = sum(b*t for b, t in zip(bits, h)) % Q
        assert v[site] == 0
        v[site] = (-1)**sum(bits)
    assert not any(rows(v, qs, len(h)-1))
    return v


def shortest_cube():
    qs = [5, 7, 11]
    Q = prod(qs)
    edge = [Q//q for q in qs]
    first = cube(qs, edge)
    assert [i for i, count in enumerate(first) if count > 0] == [0, 90, 112, 132]
    assert [i for i, count in enumerate(first) if count < 0] == [35, 55, 77, 167]
    counts = Counter()
    for steps in product(*(range(e, Q, e) for e in edge)):
        v = cube(qs, steps)
        places = [i for i, count in enumerate(v) if count]
        gaps = [b-a for a, b in zip(places, places[1:]+[Q])]
        span = Q-max(gaps)
        if span == 167:
            assert all(min(j, Q-j) == e for j, e in zip(steps, edge))
        counts[span] += 1
    assert min(counts) == 167 and counts[167] == 8
    return sum(counts.values())


def multiply(v, k):
    out = list(v)+[0]*k
    for i, a in enumerate(v):
        out[i+k] -= a
    return out


def first_polynomial():
    # The inclusion and exclusion product before making the lcm monic.
    top = [1]
    for k in [1, 35, 55, 77]:
        top = multiply(top, k)
    v = top[:146]
    for k in [5, 7, 11]:
        for j in range(k, len(v)):
            v[j] += v[j-k]
    # Check every coefficient of numerator, including the tail lost
    # from the truncated series used for the quotient.
    back = v[:]
    for k in [5, 7, 11]:
        back = multiply(back, k)
    assert back == top and v[-1] == -1
    v = [-c for c in v]
    assert not any(rows(v, [5, 7, 11], 2))
    assert Counter(v) == {1: 27, -1: 27, 0: 92}
    assert v[0] == -1 and v[145] == 1
    return v


def rank(qs, t):
    # A nonzero minor modulo 1009 is nonzero over the rationals. A column
    # is the vector of all indicator readings of one nonnegative integer.
    p = 1009
    assert all(p % d for d in range(2, 32))
    orders = list(levels(qs, t))
    M = sum(prod(q-1 for q in S) for k in range(t+1)
            for S in combinations(qs, k))
    assert all(gcd(r, s) == 1 for r, s in combinations(qs, 2))
    basis = {}
    for j in range(M+1):
        col = {(m, j % m): 1 for m in orders}
        while col:
            pivot = min(col)
            if pivot not in basis:
                inv = pow(col[pivot], -1, p)
                basis[pivot] = {k: a*inv % p for k, a in col.items()}
                break
            c = col[pivot]
            for k, a in basis[pivot].items():
                val = (col.get(k, 0)-c*a) % p
                if val:
                    col[k] = val
                else:
                    col.pop(k, None)
        assert len(basis) == min(j+1, M)
    return M


def span_checks():
    v = first_polynomial()
    assert rank([5, 7, 11], 2) == len(v)-1 == 145
    n = 1
    for qs in [[2, 3, 5], [4, 5, 9], [2, 3, 5, 7], [2, 3, 5, 7, 11]]:
        for t in range(min(3, len(qs))):
            rank(qs, t)
            n += 1
    return n


if __name__ == '__main__':
    s, c = cylinder_tests()
    print(f'PASS CH24 A | {s} stability tests, {c} minimal signed tables, '
          f'{shortest_cube()} cube spans, {span_checks()} rank thresholds, '
          '54 active coefficients at span 145, 8 sites at span 167')
