"""Chapter 18 Part D. Rational arc sweeps, row prices, finite gap and deletion test."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from bisect import insort

def require(test):
    if not test:
        raise ArithmeticError('sector certificate failed')

def primes(b):
    return [q for q in range(3,isqrt(b)+1,2)
            if all(q%d for d in range(3,isqrt(q)+1,2))]

def sweep(ticks):
    m=sum(ticks.values())
    top=bottom=prefix=0
    for x in sorted(ticks):
        bottom=min(bottom,prefix-m*x)
        prefix+=ticks[x]
        top=max(top,prefix-m*x)
    return top-bottom

def h(n,s):
    ps=primes(n-s)
    best=0
    for i in range(len(ps)):
        ordered=[]
        for q in ps[i:]:
            insort(ordered,F(n%q,q))
            l=len(ordered)
            heights=[u-l*x for u,x in enumerate(ordered)]
            best=max(best,max(heights)+1-min(heights))
    return best

def volume(n,l,s,brute=False):
    b=n+l
    c=Counter()
    z=m=0
    for q in primes(b-1-s):
        a=max(n,q*q+s)
        z+=(b-1)//q-(a-1)//q
        m+=b-a
        for r in range(q):
            c[F(r,q)]+=(b-1-r)//q-(a-1-r)//q
    require(c[0]==z and sum(c.values())==m)
    if brute:
        direct=Counter(F(i%q,q) for i in range(n,b) for q in primes(i-s))
        require(all(c[x]==direct[x] for x in c.keys() | direct.keys()))
    return c

def finite(n,l,s):
    ps=primes(n+l-1-s)
    old=primes(n-s)
    q=ps[-1]
    require(q>15 and n>=26)
    T=sum(ps)-sum(old)
    require(T*2<=l)
    # Merge all reset events. At a reset of one old prime the loss falls by 1/p.
    events=sorted((F(r,p),p) for p in old for r in range(1,p) if r*q>=p)
    loss=F(len(old),q)
    x=F(1,q)
    alpha=loss-x*(1-x)/4
    for y,p in events:
        loss+=(y-x)*len(old)-F(1,p)
        x=y
        alpha=min(alpha,loss-x*(1-x)/4)
    hn,hb=h(n,s),h(n+l,s)
    eta=min(F(l,5)-1-len(ps), l*alpha-3*len(ps)-F(q,4)*(hn+hb))
    require(eta>0)
    c=volume(n,l,s)
    require(sweep(c)==c[0])
    d=(eta.numerator-1)//(2*eta.denominator)
    # Adversarially remove d observations at the common atom.
    require(0<d<c[0])
    c[0]-=d
    require(sweep(c)==c[0])
    print(f'finite | N={n} L={l} strict={s} alpha={alpha} H={hn},{hb} eta={eta} d={d} Z={c[0]+d} M={sum(c.values())+d}')

if __name__=='__main__':
    cases=dominated=0
    for n in range(26,330,7):
        for l in [1,2,7,17,n//2,n]:
            for s in (0,1):
                c=volume(n,l,s,True)
                a=sweep(c)
                require(a>=c[0])
                dominated+=int(a==c[0])
                cases+=1
    short=volume(100,2,0)
    require(sweep(short)==F(92,35) and short[0]==1)
    c=volume(100,100,0)
    require(sweep(c)==c[0]==78 and sum(c.values())==410)
    require(sum((1-2*x)*k for x,k in c.items())-78==F(12566,3003))
    c[0]-=1
    require(sweep(c)==77)
    for s in (0,1):
        finite(100000,100000,s)
    print(f'PASS | {cases} two-way counts and exact sweeps, {dominated} zero maxima, two finite deletion bounds')
