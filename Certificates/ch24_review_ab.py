"""Chapter 24 A–B. Exact finite tests for (2a) through (16a)."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod


def signed_slices():
    def cost(n):
        return 1 if n == 1 else 1 + (n-1)*cost(n//2)
    points = tuple(product(range(2),repeat=3))
    total = 0
    for t in (0,1,2):
        cylinders = [[i for i,x in enumerate(points)
                      if tuple(x[j] for j in c) == v]
                     for k in range(t+1) for c in combinations(range(3),k)
                     for v in product(range(2),repeat=k)]
        for b in product((-1,0,2),repeat=8):
            n = sum(x!=0 for x in b)
            if not 0 < n < 2**(t+1):
                continue
            e = max(abs(sum(b[i] for i in cell)) for cell in cylinders)
            assert max(map(abs,b)) <= cost(n)*e
            if sum(b)==0:
                assert sum(map(abs,b)) <= 2*(cost(n)-1)*e
            total += 1
    assert cost(3)-1 == 2
    return total


def smallest_supports():
    # Group halves by the actual histogram. Equality of two signatures
    # directly gives an invisible difference of the two uniform laws.
    qs = (2,3,5)
    Q = prod(qs)
    reports = []
    for t in range(3):
        classes = defaultdict(list)
        moduli = [prod(v) for v in combinations(qs,t)]
        for side in combinations(range(Q),2**t):
            signature = tuple(tuple(sorted(i%m for i in side)) for m in moduli)
            classes[signature].append(side)
        supports = {tuple(sorted(a+b)) for group in classes.values()
                    for a,b in combinations(group,2)}
        assert all(len(set(S))==2**(t+1) for S in supports)
        def partitions(v,k):
            if k==0 or v==0:
                return int(k==v==0)
            return k*partitions(v-1,k)+partitions(v-1,k-1)
        rhs = sum(partitions(v,t+1)*prod(q-1 for q in V)
                  for v in range(4) for V in combinations(qs,v))
        assert len(supports)*2**(t+1)==Q*rhs
        span = min(S[-1]-S[0] for S in supports)
        gaps = [max(y-x for x,y in zip(S,S[1:]+(S[0]+Q,))) for S in supports]
        assert Q-max(gaps)==span
        reports.append((len(supports),span))
    assert reports[-1]==(30,23)
    return reports


def nullities():
    # Rational elimination of the original incidence matrix, one site at a time.
    trials = 0
    for qs in [(2,3,5),(3,4,5),(4,7)]:
        for t in range(len(qs)):
            families = [v for k in range(t+1) for v in combinations(qs,k)]
            rank = sum(prod(q-1 for q in v) for v in families)
            basis = {}
            rows = [(m,r) for v in families for m in [prod(v)] for r in range(m)]
            for x in range(prod(qs)+3):
                vec = [Fraction(int(x%m==r)) for m,r in rows]
                while any(vec):
                    j = next(j for j,z in enumerate(vec) if z)
                    if j not in basis:
                        basis[j] = [z/vec[j] for z in vec]
                        break
                    vec = [z-vec[j]*y for z,y in zip(vec,basis[j])]
                assert (x+1)-len(basis) == max(0,x+1-rank)
                trials += 1
    return trials


def bands():
    tests = 0
    for X in (67,79,100,121):
        B = [q for q in range(2,X+1) if 4*q>X and all(q%i for i in range(2,isqrt(q)+1))]
        n = X*X
        for H in (X,3*X,n//3):
            hits = {x:[q for q in B if x%q==0] for x in range(n-H+1,n+1)}
            hits = {x:qs for x,qs in hits.items() if qs}
            pairs = sum(n//(p*q)-(n-H)//(p*q) for p,q in combinations(B,2))
            assert sum(map(len,hits.values()))-len(hits)==pairs
            if (n,H)==(10000,100):
                assert (len(hits),pairs)==(25,3)
            for h in (1,H//2,H):
                for v in (X//2,X):
                    for d in range(1,7):
                        counts = Counter((x//q)%d for x,qs in hits.items() if x>n-h
                                         for q in qs if q<=v)
                        for a in range(d):
                            assert counts[a]==sum((n-a*q)//(d*q)-(n-h-a*q)//(d*q)
                                                  for q in B if q<=v)
                        for choose in (min,max):
                            chosen = Counter((x//choose(qs))%d for x,qs in hits.items()
                                             if x>n-h and choose(qs)<=v)
                            assert all(chosen[a]<=counts[a] for a in range(d))
                            assert sum(counts.values())-sum(chosen.values())<=pairs
                            tests += 1
    return tests


def exact_overlap():
    tests = 0
    B = (3,5,7,11,13)
    for x,y in combinations(range(101,128),2):
        a,b = (Counter(Fraction(n%q,q) for q in B) for n in (x,y))
        c = sum((x-y)%q==0 and x%q!=0 for q in B)
        common = set(a)&set(b)
        for k in (1,2,3):
            num = sum(min(prod(a[z] for z in w),prod(b[z] for z in w))
                      for w in product(common,repeat=k))
            assert num==(c+min(a[0],b[0]))**k
            tests += 1
    return tests


if __name__=='__main__':
    print('CH24 A–B signed tables, supports and spans, nullities, cofactor tests, exact products',
          signed_slices(), smallest_supports(), nullities(), bands(), exact_overlap())
