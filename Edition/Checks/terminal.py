"""Small independent exhaustive checks for the terminal capacity and rank proofs."""
from fractions import Fraction as F
from itertools import product
from random import Random


def compare(rows, cap):
    # Rows are (incidence bit mask, demand, unit price). Enumerate assignments.
    n, m = len(rows), len(cap)
    sites = range(m)
    choices = [[s for s in range(1<<m)
                if s & ~mask == 0 and s.bit_count() <= e] for mask,e,w in rows]
    def deficit(B):
        demand = sum(e for i,(_,e,_) in enumerate(rows) if B>>i&1)
        return demand - sum(min(cap[v],sum(mask>>v&1 for i,(mask,_,_) in
                    enumerate(rows) if B>>i&1)) for v in sites)
    subsets = list(range(1<<n))
    d = list(map(deficit,subsets))
    cut = (1<<n)-1
    for B in subsets:
        if d[B]==max(d):
            cut &= B
    assert d[cut]==max(d)
    prices = sorted(set([0]+[r[2] for r in rows]))
    feasible = []
    for assignment in product(*choices):
        if all(sum(s>>v&1 for s in assignment)<=cap[v] for v in sites):
            feasible.append([e-s.bit_count() for s,(_,e,_) in zip(assignment,rows)])
    conditions = []
    for I in subsets:
        minimum = min(sum(t for i,t in enumerate(loss) if I>>i&1) for loss in feasible)
        assert minimum == max(d[J] for J in subsets if not J & ~I)
        assert minimum == max(d[J] for J in subsets if not J & ~(I & cut))
        if I in (5,6,9,10):  # one row each from {0,1} and {2,3}
            value = min(sum(t*rows[i][2] for i,t in enumerate(loss) if I>>i&1)
                        for loss in feasible)
            upper = 0
            for lo,hi in zip(prices,prices[1:]):
                S = sum(1<<i for i,(_,_,w) in enumerate(rows) if I>>i&1 and w>=hi)
                upper += (hi-lo)*max(d[J] for J in subsets if not J & ~S)
            assert upper == value
            conditions.append(value)
    def trial(y):
        B = [sum(sorted([min(w,y[v]) for v in sites if mask>>v&1]+[w]*e)[:e])
             for mask,e,w in rows]
        return max(B[:2])+max(B[2:])-sum(a*b for a,b in zip(cap,y))
    assert max(map(trial,product(prices,repeat=m))) == max(conditions)


def ranks(weights, D):
    # Optimize the integer problem directly, without sorting ratios.
    possible = [(sum(h*h for h in hs),sum(a*h for a,h in zip(weights,hs)))
                for hs in product(range(D+1),repeat=len(weights))]
    inc = [(a,2*h+1) for a in weights for h in range(D)]
    slopes = {F(0)} | {a/b for a,b in inc}
    for V in range(len(weights)*D*D+1):
        exact = max(price for size,price in possible if size<=V)
        bound = min(t*V+sum(max(0,a-b*t) for a,b in inc) for t in slopes)
        assert 0 <= bound-exact <= max(weights)


def collisions():
    for z,centre,q,a,r,b in [(1000,178602,983,678,997,140),
                              (5000,635730,4987,2380,4999,856),
                              (8192,54118710,8161,3120,8179,6447)]:
        assert centre%6==0 and z<centre-1<centre+1<=z*z
        assert all((centre+s)%p for p in range(2,z+1) for s in (-1,1))
        assert (centre-a)%q in (1,q-1) and (centre-b)%r in (1,r-1)
    for k in range(1,8):
        for h in range(50):
            assert (4*k-2)*max(h-k,0) <= h*(h-1)


if __name__ == '__main__':
    rng = Random(130639)
    for _ in range(240):
        compare([(rng.randrange(8),rng.randrange(5),rng.randrange(6))
                 for i in range(4)], [rng.randrange(4) for j in range(3)])
    for den in ([1,2,3,4],[2,2,3,5],[2,2,5,5],[3,3,3,4]):
        ranks([F(1,j) for j in den],4)
    collisions()
    print('PASS 240 alternative families, 260 square budgets and three physical collisions.')
