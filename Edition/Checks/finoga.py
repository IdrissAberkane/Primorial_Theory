"""Exact integer checks for the two mirrors, the boundary and the weighted telescope."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, prod


def mirrors(rows):
    q = len(rows)
    n = sum(rows)
    twice = [sum(abs(rows[x]-rows[(2*t-x)%q]) for x in range(q)) for t in range(q)]
    spread = sum(abs(a-b) for a,b in combinations(rows,2))
    assert 2*spread == sum(twice)
    if n:
        assert (twice.count(0) > 1) == (min(rows) == max(rows))
        assert 2*(max(rows)-min(rows)) <= sum(sorted(twice)[:2])
    return spread, twice


def all_clocks():
    cases = 0
    for q,r in ((3,6),(5,4),(7,3)):
        for row in product(range(r),repeat=q):
            n = sum(row)
            if not n:
                continue
            spread,twice = mirrors(row)
            cheapest = sum(sorted(twice)[:2])
            for k in range(1,q):
                for event in combinations(range(q),k):
                    mass = sum(row[i] for i in event)
                    deviation = abs(q*mass-n*k)
                    assert deviation <= spread
                    assert 2*deviation <= k*(q-k)*cheapest
                    if mass == n:
                        assert spread == (q-k)*n+sum(abs(row[a]-row[b]) for a,b in combinations(event,2))
                    cases += 1
            variation = sum(abs(row[i]-row[i-1]) for i in range(q))
            assert 2*spread <= (q*q//4)*variation
    return cases


def count(centres, q):
    row = [0]*q
    for x in centres:
        row[x%q] += 1
    return row


def charges(start,length,order):
    rows = [x for x in range(start+1,start+length+1) if x%6==0]
    prediction = len(rows)*prod(F(q-2,q) for q in order)
    terms, costs = [], []
    for i,q in enumerate(order):
        row = count(rows,q)
        n = len(rows)
        later = prod(F(r-2,r) for r in order[i+1:])
        rows = [x for x in rows if x%q not in (1,q-1)]
        assert n-len(rows) == row[1]+row[-1]
        terms.append((n-len(rows)-F(2*n,q))*later)
        costs.append(F(mirrors(row)[0],q)*later)
    actual = [x for x in range(start+1,start+length+1) if gcd(x*x-1,6*prod(order))==1]
    assert rows == actual and sum(terms) == prediction-len(rows)
    assert all(abs(s) <= b for s,b in zip(terms,costs))
    return terms,sum(costs)


def wheel():
    units = [u for u in range(210) if gcd(u,210)==1]
    twin = {x for x in range(210) if gcd(x*x-1,210)==1}
    stabilizer = [u for u in units if {u*x%210 for x in twin} == twin]
    assert len(units)==48 and len(twin)==15 and len(stabilizer)==8
    assert all((u*u)%210 == 1 for u in stabilizer)
    assert len({gcd(x,210) for x in range(210)})==16
    assert 30 in twin and 120 not in twin and 30*11 % 210==120
    for x in range(210):
        assert {u*x%210 for u in units} == {y for y in range(210) if gcd(x,210)==gcd(y,210)}
    assert mirrors([0,1,0,0,0,0,1]) == (10,[0,2,4,4,4,4,2])
    assert charges(72,18,[5,7]) == ([F(-1,7),F(10,7)],F(16,7))
    assert charges(72,18,[7,5]) == ([F(24,35),F(21,35)],F(64,35))
    for a in range(210):
        assert any((x%210) in twin for x in range(a+1,a+31))
        for h in (6,18,30,40,210):
            for order in permutations((5,7)):
                charges(a,h,order)
    for q in (3,5,7,11,13):
        for d in range(1,q):
            for n in range(1,3*q+1):
                assert mirrors(count(range(-8,-8+n*d,d),q))[0] == n%q*(q-n%q)


def subset_prices():
    # Compare the subset recurrence with every full order of four tests.
    for a,h in ((72,18),(8,40),(1,34),(11,19),(45,377),(88,6)):
        Q = frozenset((5,7,11,13))
        weights = {frozenset():F(0)}
        for size in range(1,5):
            for s in combinations(sorted(Q),size):
                S = frozenset(s)
                edge = []
                for q in s:
                    P = S-{q}
                    rows = [x for x in range(a+1,a+h+1) if gcd(x*x-1,6*prod(P))==1]
                    cost = F(mirrors(count(rows,q))[0],q)*prod(F(r-2,r) for r in Q-S)
                    edge.append(weights[P]+cost)
                weights[S] = min(edge)
        assert weights[Q] == min(charges(a,h,order)[1] for order in permutations(Q))


if __name__ == '__main__':
    wheel()
    subset_prices()
    print('FINOGA | 210 origins, both orders, 4-prime minima and',all_clocks(),'weighted event tests.')
