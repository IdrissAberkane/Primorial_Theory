"""Finite allocation and two-prime weights. No floating point input.

The prices below are whole paired readings before the physical strike,
not extra demand after the strike, nor a signed maximum. The asymptotic
sieve, population and polynomial-height hypotheses are separate.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt


def prime(q):
    return q >= 2 and not any(q % k == 0 for k in range(2, isqrt(q) + 1))


def physical():
    z = 43
    sites = set(range(48, z*z, 6))
    H = len(sites)
    primorial = 1
    rows = {}
    weight = {}
    for q in filter(prime, range(5, z+1)):
        primorial *= q
        R = len(sites)
        cohorts = [set() for _ in range(q)]
        for v in sites:
            for endpoint in v-1, v+1:
                cohorts[endpoint % q].add(v)
        assert sum(map(len, cohorts)) == 2*R
        if primorial > z:
            assert 10*(R-len(cohorts[0]))*q >= 7*H*q.bit_length()
            M = max(map(len, cohorts))
            rows[q] = (R, {a: b for a,b in enumerate(cohorts) if len(b) == M})
            for v in cohorts[0]:
                weight[v] = F(1,R)
        sites -= cohorts[0]
    assert len(sites) == 50 and len(weight) == 77 and len(rows) == 10
    for v in sites:
        weight[v] = F(1,len(sites))
    W = sum(x*x for x in weight.values())
    assert W <= F(2,len(sites)) - F(1,len(weight))
    return rows, weight


def allocation(rows, weight, phases):
    B = {q: rows[q][1][a] for q,a in phases.items()}
    y = {q: F(len(b),rows[q][0]) for q,b in B.items()}
    S = sum(y.values())
    d = Counter(v for b in B.values() for v in b)
    V = sum(n*n for n in d.values())
    Vq = {q: sum(d[v] for v in b) for q,b in B.items()}
    assert sum(Vq.values()) == V
    # Draw a site proportional to d². Two uniform draws there
    # have a symmetric joint table with marginal Vq / V.
    joint = {(q,r):len(B[q]&B[r]) for q in B for r in B}
    assert all(joint[q,r] == joint[r,q] for q,r in joint)
    assert all(sum(joint[q,r] for r in B) == Vq[q] for q in B)
    distortion = sum((y[q]/S-F(Vq[q],V))**2/F(Vq[q],V) for q in B)
    charged = 0
    for q,b in B.items():
        assert all(F(1,rows[q][0]) <= weight[v] for v in b)
        debit = y[q]**2 / Vq[q]
        assert debit <= sum(weight[v]**2/d[v] for v in b)
        charged += debit
    assert charged == S*S/V*(1+distortion)
    assert S*S/V <= charged <= sum(weight[v]**2 for v in d)
    # Merge every pair of rows in turn. The exact decrease is the
    # weighted variance within the merged cell.
    for q in B:
        for r in B:
            if q >= r:
                continue
            u,v = Vq[q],Vq[r]
            loss = y[q]**2/u+y[r]**2/v-(y[q]+y[r])**2/(u+v)
            assert loss == F(u*v,u+v)*(y[q]/u-y[r]/v)**2 >= 0
    return tuple(Vq.values()), S*S/V, charged


def pivot(rows, weight):
    p = {}
    for a in 6,11:
        phases = {17:a,31:8,37:8}
        v,w,t = allocation(rows, weight, phases)
        B = [rows[q][1][b] for q,b in phases.items()]
        assert [len(b) for b in B] == [12,6,5]
        assert [rows[q][0] for q in phases] == [88,55,53]
        assert Counter(Counter(x for b in B for x in b).values()) == {1:19,2:2}
        assert not B[1]&B[2]
        if a == 6:
            assert v == (14,6,7)
            assert B[0]&B[2] == {192,1452} and not B[0]&B[1]
        else:
            assert v == (14,7,6)
            assert B[0]&B[2] == {1302} and B[0]&B[1] == {1032}
        p[a] = w,t
    assert p[6][0] == p[11][0]
    assert p[6][1]-p[11][1] == (F(6,55)**2 - F(5,53)**2)/42 > 0
    assert tuple(round(t*10**8) for t in (p[6][0],p[6][1],p[11][1])) == (427630,458311,451166)


def kernels():
    # A finite analogue of keeping both prime weights and paying once
    # for the error. Remote bands do not require new allowances.
    qlist = tuple(filter(prime, range(11,54)))
    levels = tuple((53//q).bit_length()-1 for q in qlist)
    # Base-two logarithms here make the finite bins exact by division.
    h = [[F(1,q*r*(1+i+j)**2) if q != r else F(0)
          for r,j in zip(qlist,levels)] for q,i in zip(qlist,levels)]
    k = tuple(map(sum,h))
    unit = {i: sum(F(1,q) for q,j in zip(qlist,levels) if i == j) for i in set(levels)}
    assert sum(k) <= sum(u*u*(F(1,i+1)+F(1,(i+1)**2)) for i,u in unit.items())
    # Constant mass in each cell. The full quadratic form loses exactly
    # one half the ordered sum of the squared differences.
    tests = 0
    for t in product((F(0),F(1,2),F(1)), repeat=len(unit)):
        x = tuple(t[i] for i in levels)
        square = sum(m*v*v for m,v in zip(k,x))
        pair = gap = F(0)
        for row,u in zip(h,x):
            for m,v in zip(row,x):
                pair += m*u*v
                gap += m*(u-v)**2
        assert square-pair == gap/2 >= 0
        assert pair <= sum(t[i]**2*u*u*(F(1,i+1)+F(1,(i+1)**2)) for i,u in unit.items())
        tests += 1
    return tests


if __name__ == '__main__':
    rows,weight = physical()
    pivot(rows,weight)
    count = 0
    for picks in product(*(a for R,a in rows.values())):
        allocation(rows,weight,dict(zip(rows,picks)))
        count += 1
    assert count == 256
    print('PASS | 256 pretest peak lists, 11520 mergers, two reflected phases and',
          kernels(), 'weighted kernels')
