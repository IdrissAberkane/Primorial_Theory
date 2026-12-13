"""Exact conductor norms using cyclic convolution and integer Ramanujan sums."""
from itertools import product
from math import gcd, prod
from fractions import Fraction
from functools import lru_cache


@lru_cache(None)
def units(c):
    return tuple(i for i in range(c) if gcd(i,c)==1)


def P(d):
    p=next(x for x in range(2,d+1) if d%x==0)
    while d%p==0: d//=p
    return p if d==1 else 1


@lru_cache(None)
def ram(c,k):
    return (c if k%c==0 else 0)-sum(ram(d,k) for d in range(1,c) if c%d==0)


def norm(c,n):
    # Compute the product over all primitive characters, then take its
    # average over all primitive conjugates. No roots are approximated.
    a=[1]+[0]*(c-1)
    for t in units(c):
        b=[0]*c
        for j,v in enumerate(n):
            for i,w in enumerate(a):
                b[(i+t*j)%c]+=v*w
        a=b
    value=sum(w*ram(c,j) for j,w in enumerate(a))
    assert value%len(units(c))==0
    return abs(value//len(units(c)))


def predicted(c,H,L):
    z=Fraction(1)
    f=len(units(c))
    for h,l in zip(H,L):
        d=c//gcd(c,h)
        e=d//gcd(d,l)
        if d==1: z*=l**f
        elif e==1: return 0
        else: z*=Fraction(P(e)**(f//len(units(e))),P(d)**(f//len(units(d))))
    return z


def balanced(z,v):
    a,r=divmod(z,v)
    return v*a*a+r*(2*a+1)


orders=cycles=thresholds=0
for c in range(2,15):
    for h in range(c):
        for L in product(range(1,6),repeat=2):
            H=(1,h)
            n=[0]*c
            for i,j in product(range(L[0]),range(L[1])): n[(i+h*j)%c]+=1
            A=predicted(c,H,L)
            assert A==norm(c,n)
            E=sum(v*w*ram(c,i-j) for i,v in enumerate(n) for j,w in enumerate(n))
            f=len(units(c))
            assert (E==0)==(A==0) and E**f>=f**f*A**2
            orders+=1
            if h in units(c):
                for U in (H,H[::-1]):
                    for signs in product((1,-1),repeat=2):
                        if all((x*l-y*s)%c==0 for x,l,y,s in zip(H,L,U,signs)):
                            r=-sum(y for y,s in zip(U,signs) if s<0)%c
                            assert n==[(prod(L)-prod(signs))//c+prod(signs)*(i==r) for i in range(c)]
                            cycles+=1
def vectors(M,m):
    if m==1:
        yield (M,)
    else:
        for i in range(M+1):
            for t in vectors(M-i,m-1): yield (i,)+t

for m in range(2,7):
    for M in range(m,16):
        costs=[(sorted(n),sum(x*x for x in n)) for n in vectors(M,m)]
        for k,h in product(range(1,M//m+1),range(1,m)):
            assert min(z for n,z in costs if n[h-1]<k)==h*(k-1)**2+balanced(M-h*(k-1),m-h)
            thresholds+=1
print('CH16 B PASS |',orders,'norms,',cycles,'signed permutations,',thresholds,'minimum costs')
