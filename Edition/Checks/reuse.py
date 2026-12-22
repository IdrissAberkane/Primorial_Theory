"""Finite accounting checks. The limiting statements are not inferred from examples."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod, isqrt, comb
from pathlib import Path
import xml.etree.ElementTree as ET


def primes(p):
    return [q for q in range(2, p+1) if all(q % k for k in range(2, isqrt(q)+1))]


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def at_zero():
    ps = primes(23)
    wheel = prod(ps)
    rows = {}
    true_pairs = set()
    for x in range(25, 529):
        if gcd(x*x-1, wheel) == 1:
            true_pairs.add(x)
        if gcd(x-1, wheel) != 1 or gcd(x+1, 6) != 1:
            continue
        if any((x+1) % (q*q) == 0 for q in ps):
            continue
        if any(x+1 == q*r for q in ps for r in ps):
            continue
        rows[x] = {q for q in ps if (x+1) % q == 0}
    assert true_pairs <= rows.keys() and len(true_pairs) == 21
    assert len(rows) == 36 and rows[384] == {5,7,11}
    assert {len(s) for s in rows.values()} == {0,1,3}
    for previous in subsets(ps[2:]):
        left = [s for s in rows.values() if s.isdisjoint(previous)]
        a1 = sum(sum(q in s for s in left) for q in ps)
        a2 = sum(sum({q,r} <= s for s in left) for q,r in combinations(ps,2))
        assert 3*(len(left)-a1)+2*a2 == 3*len(true_pairs)
        assert 3*len(left)-4*a1+sum(len(s)**2 for s in left) == 3*len(true_pairs)
        if not previous:
            assert (len(left),a1,a2) == (36,17,3)
        if previous == (5,):
            assert (len(left),a1,a2) == (29,8,0)


def squares():
    for ps in ((2,3,5,7), (2,5,7), (3,7)):
        p = {q:F(1 if q==2 else 2,q) for q in ps}
        V = prod(1-p[q] for q in ps)
        for D in (3,11,45,210):
            # One rational taper to check the identities, including vanishing weights.
            g = {s:max(F(0),F(D-prod(s),D)) for s in subsets(ps)}
            weights = {s:V*prod(p[q]/(1-p[q]) for q in s) for s in g}
            a = sum(weights[s]*g[s] for s in g)
            total = 0
            correction = {q:0 for q in ps}
            for x in range(prod(ps)):
                hit = {q:int(x*x % q == 1) for q in ps}
                A = sum(g[s]*prod((p[q]-hit[q])/(1-p[q]) for q in s) for s in g)
                U = (V*A/a)**2
                assert (1-sum(hit.values()))*U <= int(not any(hit.values())) <= U
                total += U
                for q in ps:
                    correction[q] += hit[q]*U
            assert total/prod(ps) == V*sum(weights[s]*g[s]**2 for s in g)/a**2
            for q in ps:
                cost = sum(weights[s]*(g[s]-g[tuple(sorted(s+(q,)))])**2 for s in g if q not in s)
                assert correction[q]/prod(ps) == V*p[q]*cost/a**2


def shells():
    # For every two disjoint sides, a large chosen prime cannot serve twice.
    ps = primes(701)
    for x in (1002, 6030, 10020):
        labels = {}
        for J in (4,8,16,32,64):
            for sign in (-1,1):
                for j in range(J+1, 2*J+1):
                    y=x+sign*j
                    if y%6:
                        continue
                    for q in ps:
                        if (y*y-1)%q:
                            continue
                        for z in labels.get(q,()):
                            assert (y-z)*((y-z)**2-4)%q == 0 and q <= 5*J
                        labels.setdefault(q,[]).append(y)
    assert any(len(s)>1 for s in labels.values())
    # Optimal capped assignment when all names pay equal numbers on every side.
    for n in range(1,17):
        for k in range(1,n+1):
            supports = [{(i+j)%n for j in range(k)} for i in range(n)]
            assert all(len(s)==k for s in supports)
            assert all(sum(i in s for s in supports)==k for i in range(n))


def curve():
    alpha = F(100,427)
    svg = ET.parse(Path(__file__).resolve().parents[1]/'Figures'/'reuse.svg')
    points = {F(n.get('data-u')):F(n.get('cy')) for n in svg.iter() if n.get('data-u')}
    assert set(points)=={F(1,2),1}
    for u, y in points.items():
        assert abs(360-285*(1-(alpha/u)**2)-y) < F(1,1000)
    assert round(float((1-alpha)**2),5) == .58646


if __name__ == '__main__':
    at_zero()
    squares()
    shells()
    curve()
    print('PASS | 128 prior lists, three degrees, square identities, root differences and reuse curve')
