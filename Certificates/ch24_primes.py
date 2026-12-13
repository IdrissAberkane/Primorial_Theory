"""Small exact checks for (9) through (16). No numerical assertion of an asymptotic rate."""
from fractions import Fraction as F
from collections import Counter
from math import gcd,lcm,isqrt


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def square_weights(z):
    sf = [d for d in range(1,z+1) if all(d%(q*q) for q in range(2,isqrt(d)+1))]
    phi = {d:sum(gcd(i,d)==1 for i in range(1,d+1)) for d in sf}
    mob = {d:(-1)**sum(prime(i) and d%i==0 for i in range(2,d+1)) for d in sf}
    G=sum(F(1,phi[d]) for d in sf)
    assert G>=sum(F(1,j) for j in range(1,z+1))
    w={d:d*sum(F(mob[h//d]*mob[h],phi[h]) for h in sf if h%d==0)/G for d in sf}
    assert w[1]==1 and max(map(abs,w.values()))==1
    assert sum(a*b/lcm(d,e) for d,a in w.items() for e,b in w.items())==1/G
    return w


def checks():
    n,H=10000,100
    band=[q for q in range(26,101) if prime(q)]
    rows=Counter(m for m in range(9901,10001) for q in band if m%q==0)
    assert (sum(rows.values()),len(rows))==(28,25)
    assert {m:j for m,j in rows.items() if j>1}=={9976:2,9916:2,9964:2}
    assert F(30386,1000)<sum(F(H,q) for q in band)<F(30387,1000)
    assert sum(n//(2*q)-(n-H)//(2*q) for q in band)==17
    floors=cofactors=0
    for X in (12,23,37,48,100,131):
        for n in (X*X,X*X+X):
            band=[q for q in range(2,X+1) if q*4>isqrt(n) and prime(q)]
            for H in (1,3,X,2*X,n//2):
                count=Counter()
                pairs=set()
                for q in band:
                    for m in range(n-H+1,n+1):
                        if m%q==0:
                            count[m]+=1
                            pairs.add((m,q))
                    for d in range(1,18):
                        direct=sum(k==q and m%(k*d)==0 for m,k in pairs)
                        assert direct==n//(d*q)-(n-H)//(d*q)
                        assert d*q*direct==H+(n-H)%(d*q)-n%(d*q)
                        floors+=1
                repeated={(m,q) for m,q in pairs if count[m]>1}
                multiple={(m,q) for m,q in pairs for r in band
                          if q!=r and m%(q*r)==0 and m//(q*r)<=16}
                assert repeated==multiple and len(pairs)-len(count)<=len(repeated)
                cofactors+=len(repeated)
    return floors,cofactors


def sieve():
    n,H=10000,5000
    band=[q for q in range(26,101) if prime(q)]
    totals=0
    for z in range(1,25):
        w=square_weights(z)
        if z>10:
            continue
        for c in range(1,17):
            vals=[m//(q*c) for q in band for m in range(n-H+1,n+1) if m%(q*c)==0]
            kept=sum(all(t%d for d in range(2,z+1)) for t in vals)
            sq=sum(sum(v for d,v in w.items() if t%d==0)**2 for t in vals)
            expanded=sum(v*u*sum(n//(q*c*lcm(d,e))-(n-H)//(q*c*lcm(d,e)) for q in band)
                         for d,v in w.items() for e,u in w.items())
            assert kept<=sq==expanded
            totals+=1
    return totals


def probes():
    ps=[q for q in range(26,101) if prime(q)]
    hist={n:Counter(F(n%q,q) for q in ps) for n in range(9901,10001)}
    assert prime(9973) and not prime(9944)
    for n,counts in ((9973,[7,2,3,4]),(9944,[3,2,6,5])):
        assert [sum(c for a,c in hist[n].items() if int(4*a)==i) for i in range(4)]==counts
    assert hist[9973]&hist[9944]==Counter({F(26,29):1})
    ntest=0
    for n in hist:
        if not prime(n):
            continue
        for m in hist:
            if prime(m):
                continue
            assert sum((hist[n]&hist[m]).values())==sum((n-m)%q==0 for q in ps)
            ntest+=1
    recover=0
    for n,angles in hist.items():
        for a in angles:
            for b in angles:
                if not a or not b:
                    assert not prime(n)
                    continue
                q,r=a.denominator,b.denominator
                if q==r:
                    continue
                s=(a.numerator+q*((b.numerator-a.numerator)*pow(q,-1,r)%r))%(q*r)
                assert n==10000-(10000-s)%(q*r)
                recover+=1
    return ntest,recover


if __name__=='__main__':
    f,c=checks()
    r,k=probes()
    print(f'PASS CH24 B | {f} floor identities, {c} repeated incidences, 24 quadratic forms, '
          f'{sieve()} sieve expansions, {r} candidate pairs, {k} CRT recoveries')
