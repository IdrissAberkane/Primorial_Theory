"""Compare all admissible reduction orders with direct counts and independent design optima."""
from itertools import product
from math import gcd,prod
from functools import lru_cache


def hist(m,H,L):
    n=[0]*m
    for t in product(*(range(l) for l in L)):
        n[sum(h*x for h,x in zip(H,t))%m]+=1
    return n


def descents(m,H,L,R):
    next_steps=False
    for i,(h,l) in enumerate(zip(H,L)):
        q=gcd(m,h)
        r=m//q
        if r>1 and l%r==0:
            next_steps=True
            yield from descents(q,H,L,R[:i]+(r,)+R[i+1:])
    if not next_steps: yield m,R


def test(m,H,L):
    n=hist(m,H,L)
    p=next(i for i in range(1,m+1) if n==n[i:]+n[:i])
    branches=0
    for q,R in descents(m,H,L,(1,)*len(H)):
        assert q==p and q*prod(R)==m
        residual=hist(q,H,tuple(l if r==1 else 1 for l,r in zip(L,R)))
        A=prod(l//r for l,r in zip(L,R) if r>1)
        assert n==[A*x for x in residual]*(m//q)
        if q==1: assert hist(m,H,R)==[1]*m
        branches+=1
    return branches


def cheapest(m,H,U):
    @lru_cache(None)
    def cost(q):
        if q==1: return 0
        return min((q//d-1+cost(d) for h,k in zip(H,U) for d in [gcd(q,h)]
                    if d<q and q//d<=k),default=float('inf'))
    return cost(m)


boxes=branches=designs=0
for m in range(1,13):
    for H in product(range(m),repeat=2):
        for L in product(range(1,6),repeat=2):
            branches+=test(m,H,L)
            boxes+=1
        for U in [(2,3),(3,4),(m,m)]:
            candidates=(L for L in product(*(range(1,k+1) for k in U)) if prod(L)%m==0)
            opt=min((sum(L)-2 for L in candidates if len(set(hist(m,H,L)))==1),default=float('inf'))
            assert opt==cheapest(m,H,U)
            if U==(m,m): assert (opt<float('inf'))==(gcd(m,*H)==1)
            designs+=1
for m in (6,8,12,30):
    for H in product((1,2,3,4,5,6),repeat=3):
        for L in [(2,2,2),(3,2,5),(2,3,4),(3,3,3),(4,6,2)]:
            branches+=test(m,H,L)
            boxes+=1
assert hist(7,(1,3),(3,3))==[2,2,1,1,1,1,1]
print('CH16 C PASS |',boxes,'boxes,',branches,'terminal orders,',designs,'design minima')
