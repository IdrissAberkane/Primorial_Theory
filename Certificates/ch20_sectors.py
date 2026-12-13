"""Exact checks for the Legendre angular and label distances, Chapter 20."""
from collections import Counter
from fractions import Fraction as F
from math import gcd,prod
from ch20_circulation import columns,primes,require


def sector(hist):
    """The range of the prefix difference, checking both sides of each atom."""
    total=sum(hist.values())
    high=low=t=F(0)
    for x,c in sorted(hist.items()):
        low=min(low,t-x*total)
        t+=c
        high=max(high,t-x*total)
    return high-low


def counts(a,b,q,k):
    return (b-1-k)//q-(a-1-k)//q


def census(p,s=False):
    atoms=[Counter() for _ in range(3)]
    masses=[Counter() for _ in range(3)]
    for q,runs in columns(p,s):
        for j,(a,b) in enumerate(runs):
            masses[j][q]=b-a
            for k in range(q):
                n=counts(a,b,q,k)
                if n:
                    atoms[j][F(k,q)]+=n
    return atoms,masses


def compare(p,s=False):
    hist,weights=census(p,s)
    f,r,w=map(lambda d:sum(d.values()),hist)
    require(f==r+w and r*w>0)
    matched=0
    for d in hist:
        matched+=int(sector(d)==d[0])
    diff=Counter({x:f*hist[1][x]-r*hist[0][x] for x in hist[0]})
    angular=F(sum(map(abs,diff.values())),2*f*r)
    label=F(sum(abs(f*weights[1][q]-r*weights[0][q]) for q in weights[0]),2*f*r)
    arcs=sector(diff)/(f*r)
    require(sum(diff.values())==0 and arcs<=angular<=F(w,f))
    # Lift denominator labels before merging identical zero angles.
    zpos=zneg=raw=exception=0
    for q,((a,b),(c,d),_) in columns(p,s):
        row=[r*counts(a,b,q,i)-f*counts(c,d,q,i) for i in range(q)]
        charge=sum(row)
        zpos+=max(row[0],0)
        zneg+=max(-row[0],0)
        raw+=sum(map(abs,row))
        if abs(charge)>2*q*f:
            require(abs(charge)==sum(map(abs,row)))
        else:
            exception+=q
    require(angular==F(raw-2*min(zpos,zneg),2*f*r))
    require(0<=F(raw,2*f*r)-label<=F(exception,r))
    return matched,(F(w,f),label,angular,arcs)


def mu(n):
    v=1
    for p in range(2,n+1):
        if n%p==0:
            n//=p
            v=-v
            if n%p==0:
                return 0
    return v


def phi(k):
    return sum(gcd(i,k)==1 for i in range(k))


def sieve(z,b):
    D=[d for d in range(1,z+1) if mu(d) and gcd(d,b)==1]
    G=sum(F(1,phi(d)) for d in D)
    require(G>=F(phi(b),b)*sum(F(1,d) for d in range(1,z+1)))
    y={d:F(mu(d),phi(d))/G for d in D}
    w={d:d*sum(mu(m//d)*y[m] for m in D if m%d==0) for d in D}
    require(w[1]==1 and all(abs(w[d])<=F(d,phi(d)) for d in D))
    require(sum(w[i]*w[j]*F(gcd(i,j),i*j) for i in D for j in D)==1/G)
    return len(D)


def slack(p):
    # The loss is increasing between successive ticks. Include the cut 1/p.
    qs=[q for q in primes(p) if q*q>p]
    weights={q:F(q*q-p-1,q) for q in qs}
    t=F(1,p)
    value=sum(w*q*t for q,w in weights.items() if q!=p)
    best=(value,t)
    slope=sum(w*q for q,w in weights.items())
    drops=Counter()
    for q,w in weights.items():
        for k in range(1,q):
            if k*p>q:
                drops[F(k,q)]+=w
    for x,w in sorted(drops.items()):
        value+=slope*(x-t)-w
        t=x
        best=min(best,(value,x))
    v,x=best
    require(v==sum(w*((x*q)%1) for q,w in weights.items()))
    return v,x,len(drops)+1


def local_profile():
    checks=0
    for p in (13,41,97,503):
        qs=[q for q in primes(p) if q*q>p]
        for j in range(31):
            c=F(j,20)
            t=F(1,2)-c/p
            # One possible reset along the wedge, odd denominators only.
            w=[F(q*q-p-1,q) for q in qs]
            observed=sum(m*((t*q)%1) for q,m in zip(qs,w))
            linear=sum(m*(F(1,2)-c*q/p) for q,m in zip(qs,w))
            wrap=sum(m for q,m in zip(qs,w) if 2*c*q>p)
            require(observed==linear+wrap)
            checks+=1
    return checks


if __name__=='__main__':
    print(f'PASS | {local_profile()} wedge profiles around the half-turn')
    tests=sum(sieve(z,b) for z in range(2,27) for b in (1,2,6,15,35,42))
    cuts=ok=runs=0
    for p in range(5,86):
        for strict in (False,True):
            if p==5 and strict:
                continue
            n,row=compare(p,strict)
            ok+=n
            runs+=3
            if not strict and p in (13,41,83):
                print(p,n,[str(x) for x in row])
        cuts+=slack(p)[2]
    for b in range(3,121):
        units=[u for u in range(b) if gcd(u,b)==1]
        require(min(sum((u-v)%b for u in units)*6 for v in units)>=len(units)*b)
    print(f'PASS | {tests} coefficients, {cuts} wedge cuts, {runs} sector maxima ({ok} at zero), 118 reduced grids')
