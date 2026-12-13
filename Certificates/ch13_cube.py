"""Exact tests of orthogonal projections, mixed translations and conductor inversion."""
from itertools import product
from math import gcd, prod
from fractions import Fraction


def require(ok):
    if not ok:
        raise ArithmeticError('Noether cube certificate failed')


def divisors(n):
    return [d for d in range(1,n+1) if n%d == 0]


def mobius(n):
    if n==1:
        return 1
    return -sum(mobius(d) for d in divisors(n)[:-1])


def spin(x,p):
    return 0 if x%p==0 else (1 if x%p <= p//2 else -1)


def model(n):
    require(n in (30,60))
    a=(1,-1) if n==30 else (1,0,0,-1)
    return [1+a[x%len(a)]*spin(x,3)*spin(x,5) for x in range(n)]


def sub(a,b):
    return [x-y for x,y in zip(a,b)]


def norm(v):
    return sum(x*x for x in v)


def l1(v):
    return sum(abs(x) for x in v)


def average(v,d):
    # Return the density of the marginal modulo d, scaled by the total mass.
    return [d*sum(v[x%d::d]) for x in range(len(v))]


def mixed(v,steps):
    # Enumerate each mixed difference. First pair all sites with sites shifted
    # by the first chosen multiple. Summing over the other axes is recursive.
    n=len(v)
    if not steps:
        return norm(v),1
    d=steps[0]
    total=count=0
    for i in range(0,n,d):
        tmp=sub(v,v[-i:]+v[:-i])
        z,c=mixed(tmp,steps[1:])
        total+=z
        count+=c
    return total,count


def ramanujan(v,d):
    # Sum of squared unnormalised positive-sign Fourier coefficients of exact
    # order d. Evaluate the primitive root sum in Z by divisor inclusion.
    c=[sum(e*mobius(d//e) for e in divisors(gcd(d,t))) for t in range(d)]
    return sum(a*b*c[(x-y)%d] for x,a in enumerate(v) for y,b in enumerate(v))


def check(v,primes,powers):
    n=len(v)
    w=sum(v)
    axes=list(range(len(primes)))
    dims=[p**k for p,k in zip(primes,powers)]
    require(n==prod(dims) and w>0)
    # e[d] is energy multiplied by w^2.
    e={d:ramanujan(v,d) for d in divisors(n)}
    require(e[1]==w*w and min(e.values())>=0)
    require(sum(e.values())==n*norm(v))
    records=list(product(*(range(k+1) for k in powers)))
    tests={}
    total=0
    for r in records:
        steps=[n//primes[i]**(powers[i]+1-t) for i,t in enumerate(r) if t]
        m,c=mixed(v,steps)
        denom=c*2**len(steps)
        require(n*m%denom==0)
        tests[r]=n*m//denom
        d=prod(p**t for p,t in zip(primes,r))
        require(tests[r]==sum(energy for k,energy in e.items() if k%d==0))
        total+=c
    for r in records:
        d=prod(p**t for p,t in zip(primes,r))
        near=product(*(range(t,min(t+1,k)+1) for k,t in zip(powers,r)))
        require(sum((-1)**(sum(s)-sum(r))*tests[s] for s in near)==e[d])
    # On a subset of full prime-power coordinates, compute the pure residual
    # table by removing all strict subcomponents from its own marginal.
    masks=range(2**len(axes))
    tables={}
    for mask in masks:
        d=prod(dims[i] for i in axes if mask >> i & 1)
        table=average(v,d)
        for t in masks:
            if t!=mask and mask&t==t:
                table=sub(table,tables[t])
        for a in tables.values():
            require(sum(x*y for x,y in zip(a,table))==0)
        tables[mask]=table
        require(norm(table)==n*sum(z for k,z in e.items() if all(
            bool(mask >> i & 1)==(k%primes[i]==0) for i in axes)))
        for i in axes:
            require(average(table,n//dims[i])==
                    ([0]*n if mask >> i & 1 else [n*a for a in table]))
    require([sum(t) for t in zip(*tables.values())]==[n*x for x in v])
    base=[n*x-w for x in v]
    directions=[sub([n*x for x in v],average(v,n//d)) for d in dims]
    require(l1(base)<=sum(l1(a) for a in directions))
    require(sum(norm(a) for a in directions)==sum(
        mask.bit_count()*norm(tab) for mask,tab in tables.items()))
    return total,len(records),len(tables),{d:Fraction(z,w*w) for d,z in e.items() if z}


if __name__=='__main__':
    laws=tests=levels=tables=0
    for p,s in (((2,3,5),(1,1,1)),((2,3,5),(2,1,1)),((2,3),(2,2)),
                ((3,),(3,)),((2,5),(1,2)),((2,3,7),(1,1,1)),((),())):
        n=prod(a**b for a,b in zip(p,s))
        rows=[[int(x<k) for x in range(n)] for k in range(1,n+1)]
        rows.extend([[(x*x+a*x+1)%11 for x in range(n)] for a in range(9)])
        for v in rows:
            c,k,z,_=check(v,p,s)
            laws+=1
            tests+=c
            levels+=k
            tables+=z
    print('PASS | laws, shift tuples, conductor tests and sectors',laws,tests,levels,tables)
    for n in (30,60):
        v=model(n)
        _,_,_,e=check(v,(2,3,5),(n//30,1,1))
        require(sum(v)==n and e==({1:1,30:Fraction(8,15)} if n==30 else
                                 {1:1,30:Fraction(2,15),60:Fraction(2,15)}))
        require(Fraction(l1([x-1 for x in v]),2*n)==Fraction(120//n,15))
        print('PASS | order energies for',n,e)
