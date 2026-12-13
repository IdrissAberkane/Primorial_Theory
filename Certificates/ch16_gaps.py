"""Finite comparisons for CH16 D. Enumerate addresses before using any gap test."""
from itertools import combinations_with_replacement, product
from math import gcd


def require(test):
    if not test:
        raise ArithmeticError('CH16 gap check failed')


def catalogue():
    cases = cuts = 0
    for M, m in product(range(1, 9), range(1, 7)):
        profiles = {tuple(((i+1)*m+b)//M-(i*m+b)//M for i in range(M))
                    for b in range(M)}
        for x in combinations_with_replacement(range(M), m):
            cases += 1
            base = tuple(x.count(i) for i in range(M))
            hits = [0]*M
            distances = [[x[(i+k)%m] + M*((i+k)//m) - x[i] for i in range(m)]
                         for k in range(1, 2*m+2)]
            optimal = all(max(row) == (k*M+m-1)//m for k, row in enumerate(distances, 1))
            require(optimal == (base in profiles))
            balanced = True
            for L in range(1, 2*M+1):
                for a in x:
                    hits[(a+L-1)%M] += 1
                require(sum(h>0 for h in hits) == sum(min(d,L) for d in distances[0]))
                balanced &= max(hits)-min(hits) <= 1
                for k, row in enumerate(distances, 1):
                    cuts += 1
                    require((min(hits) >= k) == (L >= max(row)))
                    require(sum(max(0,k-n) for n in hits) == sum(max(0,d-L) for d in row))
            require(optimal == balanced)
    return cases,cuts


def cosets():
    cases = 0
    for q in range(1,13):
        for h in range(q):
            g = gcd(h,q)
            M = q//g
            for prefix in combinations_with_replacement(range(q),3):
                starts = [[i for i in range(M) for p in prefix if (s+h*i)%q == p]
                          for s in range(g)]
                counts = [0]*q
                for L in range(1,M+2):
                    for a in prefix:
                        counts[(a+h*(L-1))%q] += 1
                    support = 0
                    for x in starts:
                        if x:
                            support += sum(min(L,b-a) for a,b in zip(x,x[1:]+[x[0]+M]))
                    require(support == q-counts.count(0))
                    cases += 1
    return cases


def units():
    cases = 0
    for dim,limit in [(2,16),(3,9)]:
        for q in range(2,limit+1):
            # The first unit is 1 after a change of coordinate.
            others = [u for u in range(q) if gcd(u,q)==1]
            for tail in product(others,repeat=dim-1):
                for lengths in product(range(2,q+1),repeat=dim):
                    total = 1+sum(L-1 for L in lengths)
                    phases = set(range(lengths[0]))
                    for d,L in zip(tail,lengths[1:]):
                        phases = {(a+i*d)%q for a in phases for i in range(L)}
                    require(len(phases) >= min(q,total))
                    if total < q:
                        require((len(phases)==total) == all(u in (1,q-1) for u in tail))
                    cases += 1
    return cases


if __name__ == '__main__':
    profiles, comparisons = catalogue()
    print('CH16 gaps OK |',profiles,'cyclic multisets,',comparisons,
          'deficit comparisons,',cosets(),'coset cuts,',units(),'unit boxes')
