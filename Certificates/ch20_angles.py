"""Legendre angle tests. Exact frequencies, pair choices and common spin counts."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt

def require(test):
    if not test:
        raise ArithmeticError('Legendre angular certificate failed')

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def samples(p,primes,moving):
    return range(max(p+1,moving*max(primes)**2),p*p+1)

def angles(p):
    clocks=[q for q in range(2,p+1) if prime(q)]
    tests=0
    for moving in (False,True):
        errors=[]
        for q,r in combinations(clocks,2):
            ns=samples(p,(q,r),moving)
            observed=0
            for n in ns:
                observed+=int(2*(n%q)<q and 2*(n%r)<r)
                require(((n%q)*r-(n%r)*q)%(q*r)==n*(r-q)%(q*r))
                tests+=1
            errors.append((len(ns),abs(F(observed,len(ns))-F(1,4))))
        if p==13:
            equal=sum(d for _,d in errors)/len(errors)
            weighted=sum(t*d for t,d in errors)/sum(t for t,_ in errors)
            require(equal==(F(37797043,154746900) if moving else F(89,1170)))
            require(weighted==(F(189,2020) if moving else F(89,1170)))
    return tests

def spacing():
    count=0
    p=113
    for h in range(1,p//2+1):
        primes=[q for q in range(2*h,p+1) if prime(q)]
        for q,r in combinations(primes,2):
            require(h*r-h*q>=h and F(h,q)-F(h,r)>=F(h,p*p))
            count+=1
    return count

def diagonal():
    q,r,p=101,103,106
    fixed=samples(p,(q,r),False)
    moving=samples(p,(q,r),True)
    residues=[0]*(q*r)
    for n in fixed:
        residues[n%(q*r)]+=1
    z=sum(abs(c*len(residues)-len(fixed)) for c in residues)
    require(F(z,2*len(fixed)*q*r)==F(3517226,57892695))
    phase=[((n%q)*r-(n%r)*q)%(q*r) for n in moving]
    require((min(phase),max(phase),len(phase))==(412,1666,628))
    require(not any(4*(n%q)<q and 2*r<=4*(n%r)<3*r for n in moving))

def quartet():
    q,r,s,t=primes=(1019,1033,1021,1031)
    p=1450
    require(all(prime(v) for v in primes))
    require(q+r==s+t and p<=2*q and 4*r<=3*p)
    step=F(1,q)+F(1,r)-F(1,s)-F(1,t)
    require(step==F(49248,1108048864177) and 10*step*p*p<1)
    # A direct product at each integer, with zero retained on every prime axis.
    def table(v):
        return [0]+[1]*(v//2)+[-1]*(v//2)
    a,b,c,d=map(table,primes)
    total=0
    for moving,expected in [(False,(2101050,656908)),(True,(1035412,300739))]:
        ns=samples(p,primes,moving)
        z=sum(a[n%q]*b[n%r]*c[n%s]*d[n%t] for n in ns)
        require((len(ns),z)==expected)
        total+=len(ns)
    return total

def rank_count():
    tests=0
    for M in range(5,14):
        values=list(range(M))
        lists=[v for v in product(values,repeat=4) if v[0]+v[1]==v[2]+v[3]]
        require(len(lists)*(2*M-1)>=M**4)
        for u,v,w in product(range(-2,3),repeat=3):
            h=(u,v,w,-u-v-w)
            if u==v==-w:
                continue
            hits={i:0 for i in range(-2,3)}
            for q in lists:
                b=sum(x*y for x,y in zip(h,q))
                if b in hits:
                    hits[b]+=1
            require(max(hits.values())<=M**2)
            tests+=len(hits)
    return tests

if __name__=='__main__':
    diagonal()
    pairs=sum(angles(p) for p in (7,13,19,23,31,43))
    print(f'PASS | {pairs} prime-pair readings, {spacing()} spacings, {rank_count()} rank bounds, {quartet()} spin products')
