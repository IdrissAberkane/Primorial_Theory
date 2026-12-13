"""Finite tests for (1)–(8). The offsets are chosen before the origin."""
from collections import Counter
from itertools import product, combinations
from math import comb, factorial, gcd
from fractions import Fraction


def tv(a,b):
    return sum(abs(Fraction(a[r],sum(a.values()))-Fraction(b[r],sum(b.values())))
               for r in set(a)|set(b))/2


def project(values,q):
    return Counter(t%q if q else t for t in values)


def collisions(x,y,p,q,Q):
    def good(u,v):
        z=u*p+v*q
        return z%Q==0 if Q else z==0
    M=x*y
    candidates=[(i,j) for i in range(1-x,x) for j in range(1-y,y)
                if (i or j) and good(i,j)]
    B=[0]*(M+1)
    for k in range(1,M+1):
        for points in combinations(candidates,k-1):
            u,v=zip((0,0),*points)
            B[k]+=max(0,x-max(u)+min(u))*max(0,y-max(v)+min(v))
        assert B[k]%k==0  # all permutations after the anchor were suppressed
        B[k]//=k
    return B


def row(a,h,L,Q):
    g=gcd(h,Q)
    q=Q//g
    b,s=divmod(L,q)
    return Counter({r:b+(q>1 and (((r-a)//g)*pow(h//g,-1,q))%q<s)
                   for r in range(Q) if (r-a)%g==0})


def meet(a,h,l,b,k,m):
    lo,hi=max(a,b), min(a+h*(l-1),b+k*(m-1))
    g=gcd(h,k)
    if lo>hi or (b-a)%g: return ()
    period=h*k//g
    v=0 if k==g else (b-a)//g*pow(h//g,-1,k//g)
    x=lo+(a+h*v-lo)%period
    return range(x,hi+1,period)


boxes=rows=unions=0
for x,y in [(1,1),(2,2),(2,3),(3,2)]:
    for p,q,Q in product(range(-2,3),range(-2,3),range(7)):
        values=[p*i+q*j for i in range(x) for j in range(y)]
        n=project(values,Q)
        B=collisions(x,y,p,q,Q)
        M=x*y
        S=len(set(values))
        assert tv(n,project(set(values),Q))<=Fraction((M-S)*(S-1),M*S)
        for k in range(1,M+1):
            assert sum((-1)**(j-k)*comb(j,k)*B[j] for j in range(k,M+1))==sum(c==k for c in n.values())
        assert sum((-1)**(i+1)*v for i,v in enumerate(B) if i)==len(n)
        assert sum(c*c for c in n.values())==M+(2*B[2] if M>1 else 0)
        boxes+=1
for a,h,L,Q in product(range(-3,4),range(-6,7),range(1,13),range(1,13)):
    assert +row(a,h,L,Q)==project([a+h*i for i in range(L)],Q)
    rows+=1
for a,h,l,b,k,m in product(range(-2,3),range(1,6),range(1,5),range(-2,3),range(1,6),range(1,5)):
    u=set(range(a,a+h*l,h));v=set(range(b,b+k*m,k))
    inter=meet(a,h,l,b,k,m)
    assert set(inter)==u&v
    for Q in (2,5,8):
        assert row(a,h,l,Q)+row(b,k,m,Q)-project(inter,Q)==project(u|v,Q)
        unions+=1
vals=[i+2*j for i,j in product(range(3),repeat=2)]
assert [tv(project(vals,q),project(set(vals),q)) for q in (0,5,2)]==[Fraction(10,63)]*2+[Fraction(2,21)]
print('CH16 A PASS |',boxes,'box projections,',rows,'progressions,',unions,'union counts')
