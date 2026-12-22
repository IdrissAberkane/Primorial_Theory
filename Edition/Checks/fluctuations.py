"""Exact comparisons of pair kernels with literal rotations and step costs."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from pathlib import Path


def weights(clocks):
    for bits in product((False, True), repeat=len(clocks)):
        d = prod(n for n, b in zip(clocks, bits) if b)
        w = prod((Q(n-2, n) for n, b in zip(clocks, bits) if not b), start=Q(1))
        yield d, w


def pairs(clocks):
    m = prod(clocks)
    a = [int(all(t % n != i % n for i, n in enumerate(clocks))) for t in range(m)]
    density = Q(sum(a), m)
    s = [0]*m
    turns = list(weights(clocks))
    sv = sa = Q(0)
    for l in range(1, m+1):
        for i in range(m):
            s[i] += a[(i+l-1) % m]
        v = Q(sum(x*x for x in s), m) - (l*density)**2
        h = Q(sum((s[(i+l) % m]-x)**2 for i, x in enumerate(s)), m)
        assert v == sum(w*Q((l % d)*(-l % d), d*d) for d, w in turns)
        assert h == sum(2*w*Q(min(l % d, -l % d), d) for d, w in turns)
        assert 2*v <= h <= 4*v
        sv += v
        sa += h
        t = sum(w for d, w in turns if d <= l)
        b = sum(w*Q(min(d, l), max(d, l)) for d, w in turns)
        err = 2*b + sum(w/(d*d) for d, w in turns if d <= l)
        assert max(abs(sv/l-t/6), abs(sa/l-t/2)) <= err
        assert v <= t/4+b and h <= t+2*b


def step_costs(clocks):
    # Every step has the same reductions as its gcd with the full product.
    reductions = [b for b in range(1, prod(clocks)+1) if prod(clocks) % b == 0]
    def count(c, x):
        return sum(d <= x for d, w in weights(c))
    for x in [1, 2, 4, 6, 8, 12, 21, 33, 75, 120, prod(clocks)]:
        best = 2**len(clocks)
        for b in reductions:
            rem = [m//gcd(m, b) for m in clocks if b % m]
            best = min(best, count(rem, x))
            tail = sorted(clocks)
            cost = 1
            while tail and cost*tail[0] <= b:
                cost *= tail.pop(0)
            assert count(tail, x) == best


def polylines():
    # Coordinates of the two curves in the reading figure, including both endpoints.
    for field in ('variance', 'adjacent'):
        pts = []
        for l in range(85):
            def arc(d):
                t = Q(l % d, d)
                return t*(1-t) if field == 'variance' else 2*min(t, 1-t)
            v = sum(w*arc(d) for d, w in weights((3, 7, 31)))
            assert 0 <= v < 3
            pts.append(f'{72+9*l},{380-100*float(v):.2f}')
        yield ' '.join(pts)


if __name__ == '__main__':
    for c in [(2,), (6, 5), (3, 8, 5), (4, 9, 7), (3, 7, 31), (2, 3, 5, 7)]:
        pairs(c)
    for c in [(8, 9, 5, 7), (3, 4, 25), (2, 5, 9, 7, 11)]:
        step_costs(c)
    path = Path(__file__).resolve().parents[1]/'Figures'/'noise.svg'
    assert all(f'points="{line}"' in path.read_text() for line in polylines())
    print('PASS 1,265 literal rotation lengths, both kernels, three families of step budgets and both plotted curves')
