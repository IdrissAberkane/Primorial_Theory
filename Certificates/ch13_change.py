"""Prime-power hierarchy, majority extension and frequency orbits in Chapter 13."""
from fractions import Fraction
from itertools import product, permutations
from math import gcd

def levels(n):
    return [p**j for p in range(2,n+1) if all(p%d for d in range(2,p))
            for j in range(1,n.bit_length()+1) if n%(p**j)==0]

def pairs(n,ds):
    return [[sum(1<<j for j,d in enumerate(ds) if (x-y)%d==0)
             for y in range(n)] for x in range(n)]

def disagreements(sig,d):
    n=len(sig)
    return sum((sig[x]-sig[y])%d!=0 for x in range(n) for y in range(x%d,n,d))

def hierarchy(sig):
    n=len(sig)
    return all(gcd(x-y,n)==gcd(sig[x]-sig[y],n) for x in range(n) for y in range(x))

def arithmetic():
    totals=0
    for n,d in ((4,2),(6,2),(6,3),(8,4)):
        for t in range(n):
            for a in product(range(2),repeat=n):
                b=[a[(x-t)%n]-a[x] for x in range(n)]
                c=[sum(b[i::d]) for i in range(d)]
                assert n*n*sum(x*x for x in b)==n*d*sum(x*x for x in c)+sum(
                    (n*v-d*c[i%d])**2 for i,v in enumerate(b))
                assert sum(abs(x) for x in c)<=sum(abs(x) for x in b)
                totals+=1
    return totals

def lift(sig,ds):
    # Discard minority points before extending each tree, digit by digit.
    n=len(sig)
    keep=set(range(n))
    failed=[]
    for d in ds:
        failed.append(disagreements(sig,d))
        for a in range(d):
            counts=[0]*d
            for x in range(a,n,d):
                counts[sig[x]%d]+=1
            keep.difference_update(x for x in range(a,n,d) if 2*counts[sig[x]%d]<=n//d)
    reps={}
    for d in ds:
        p=next(k for k in range(2,d+1) if d%k==0)
        prev=d//p
        table={}
        for i in range(prev):
            j=reps[prev][i] if prev>1 else 0
            pairs={(x%d,sig[x]%d) for x in keep if x%prev==i}
            a,b=map(set,zip(*pairs)) if pairs else (set(),set())
            assert len(pairs)==len(a)==len(b) and all(t%prev==j for t in b)
            table.update(pairs)
            table.update(zip(sorted(set(range(i,d,prev))-a),sorted(set(range(j,d,prev))-b)))
        reps[d]=table
    pi=tuple(next(y for y in range(n) if all(y%d==reps[d][x%d] for d in ds)) for x in range(n))
    assert hierarchy(pi) and all(sig[x]==pi[x] for x in keep)
    assert (n-len(keep))*n<=2*sum(e*d for e,d in zip(failed,ds))
    return failed,pi

def census():
    total=0;good=0;repairs=0
    for n in (4,6,8):
        ds=levels(n)
        code=pairs(n,ds)
        valid=[]
        for sig in permutations(range(n)):
            ok=all(code[i][j]==code[sig[i]][sig[j]] for i in range(n) for j in range(i))
            assert ok==hierarchy(sig)
            total+=1
            if ok:valid.append(sig)
        assert len(valid)=={4:8,6:12,8:128}[n]
        good+=len(valid)
        for idx,sig in enumerate(permutations(range(n))):
            if n==8 and idx%41:continue
            bad,pi=lift(sig,ds)
            dmin=min(sum(x!=y for x,y in zip(sig,c)) for c in valid)
            assert max(a*b for a,b in zip(bad,ds))<=2*n*dmin
            assert dmin<=sum(x!=y for x,y in zip(sig,pi))
            repairs+=1
    for n in (12,18,24,30,36,60,72):
        for i in range(1,n):
            sig=list(range(n));sig[0],sig[i]=i,0
            bad,pi=lift(sig,levels(n))
            if n==30 and i==1:
                assert bad==[56,36,20] and pi==tuple(range(n))
            repairs+=1
    return total,good,repairs

def orbits(n,slopes):
    sets=[]
    for i in range(1,n):
        if any(i in a for a in sets):continue
        s={i}
        while True:
            z=s|{a*j%n for j in s for a in slopes}
            if s==z:break
            s=z
        sets.append(s)
    return sets

def affine():
    count=0
    for n in range(5,400):
        if gcd(n,6)>1:continue
        a=2*pow(3,-1,n)%n
        c=2*a%n
        assert orbits(n,[2,-1,3])==orbits(n,[a,c,4,-1])
        assert all(gcd(x,n)==gcd(x*a%n,n) for x in range(n))
        for t in range(n):
            v=4+9*t
            x,y=v,v
            for ch in 'CVC':
                x=(4*x-1)//3 if ch=='C' else 4*x-1
            for ch in 'VAVA':
                y=2*y//3 if ch=='A' else 4*y-1
            assert x==25+64*t and y==x+1
            count+=1
    r,s=orbits(17,[2,-1])
    assert r=={1,2,4,8,9,13,15,16} and {12*i%17 for i in r}==s
    assert len(orbits(17,[2,3,-1]))==1
    assert 2*Fraction(1,4)**2==Fraction(1,8)
    return count

if __name__=='__main__':
    print('PASS | exact refinement balances',arithmetic())
    print('PASS | permutations, compatible permutations and repairs',*census())
    print('PASS | affine translations and modular orbit comparisons',affine())
