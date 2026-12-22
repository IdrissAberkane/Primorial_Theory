"""Independent exact tests for the two Legendre masks on a shared shift."""
from collections import Counter
from fractions import Fraction as F
from math import prod, gcd
from itertools import combinations


def primes(p):
    return [q for q in range(2, p+1) if all(q % k for k in range(2,q))]


def statistic(d,h):
    j=h%d
    return F(j*(d-j),d)


def compare(p):
    qs=primes(p)
    P=prod(qs)
    shifts=range(P)
    leak=[0]*P
    increment=[0]*P
    old, rho, law=1,F(1),{1:F(1)}
    scale, exp, energy=1,F(0),F(0)
    for q in qs:
        h=max(0,q*q-p-1)
        if h:
            # Slide the prefix using two different periods.
            tests=[gcd(i,old)==1 for i in range(old)]
            def in_old(n):return tests[n%old]
            def struck(n):return n%q==0 and in_old(n)
            start=p+1
            X=sum(in_old(n) for n in range(start,start+h))
            D=sum(struck(n) for n in range(start,start+h))
            U=[]
            losses=[]
            for t in range(old*q):
                U.append(q*D-X)
                losses.append(D)
                i=start+t
                X+=in_old(i+h)-in_old(i)
                D+=struck(i+h)-struck(i)
            for t in shifts:leak[t]+=losses[t%(old*q)]
            # Earlier leaks already have period dividing old.
            assert all(sum(U[t::old])==0 for t in range(old))
            v=rho/q*sum(w*(statistic(d*q,h)-statistic(d,h)/q) for d,w in law.items())
            assert v==F(sum(x*x for x in U),q*q*len(U))
            assert sum(increment[t]*U[t%len(U)] for t in shifts)==0
            increment=[x*q+scale*U[t%len(U)] for t,x in enumerate(increment)]
            scale*=q
            exp+=rho*h/q
            energy+=v
        law={d*k:w*prob for d,w in law.items() for k,prob in [(1,F(q-2,q-1)),(q,F(1,q-1))] if prob}
        rho*=F(q-1,q)
        old*=q
    assert F(sum(x*x for x in increment),P*scale**2)==energy
    assert F(sum(leak),P)==exp
    m=[prod(q for q in qs if q*q<=n) for n in range(p+1,p*p+1)]
    fixed=[int(gcd(i,P)==1) for i in range(P)]
    joint=Counter()
    for t in shifts:
        R=F0=0
        for n,M in enumerate(m,p+1):
            R+=gcd(t+n,M)==1
            F0+=fixed[(t+n)%P]
        assert R-F0==leak[t] and R>=F0
        joint[F0,R]+=1
    assert leak[0]==0
    if p in qs:
        for t in range(1,p*p-p):
            assert leak[t%P]>=sum(q*q>p+t for q in qs)
            assert leak[-t%P]>=sum(p-t<q and q+t<q*q for q in qs)
    if p==13:
        assert len(leak)==30030 and leak.count(0)==1
        assert joint[33,33]==1
        assert [leak.count(i) for i in range(12)]==[1,5,32,176,861,3140,7801,9834,6117,1740,304,19]
        assert F(sum(x*x for x in leak),P)-exp**2==F(69744088,45090045)
        assert exp==F(20323,3003) and energy==F(41831633,25050025)
        assert [next(t for t,x in enumerate(leak) if x==d) for d in (1,7,11)]==[6928,61,101]
    return len(leak)


def large_sieve():
    # Exhaust all nonempty subsets of short prefixes with disjoint prime hits.
    total=0
    for p,y,h in [(5,2,7),(7,3,9),(11,4,10),(13,4,8)]:
        qs=[q for q in primes(p) if q>y]
        assert h+p<=y*y or h<min(qs)**2
        for bits in range(1,1<<h):
            A=[i for i in range(h) if bits>>i&1]
            m=len(A)
            b=[Counter(i%q for i in A) for q in qs]
            energy=sum(q*sum(v*v for v in c.values())-m*m for q,c in zip(qs,b))
            bad=sum(F(sum(2*q*c[i]<m for i in range(q)),q) for q,c in zip(qs,b))
            assert bad*m*m<=4*energy
            assert energy<=(p*p+7*h)*m
            for i,j in combinations(range(len(qs)),2):
                assert len({(n%qs[i],n%qs[j]) for n in A})==m
            # A prime hit at a regular class costs m/(2p) before overlaps.
            ordinary=[q for q in qs if 2*q*sum(n%q==0 for n in A)>=m]
            union=sum(any(n%q==0 for q in ordinary) for n in A)
            k=len(ordinary)
            assert 2*p*union>=k*m-p*k*(k-1)
            total+=1
    return total


if __name__=="__main__":
    print("HORIZON shared shifts",sum(compare(p) for p in range(2,14)))
    print("HORIZON exceptional classes",large_sieve())
