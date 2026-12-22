"""Enumerate extremisers using integral masses with common denominator prod(q)."""
from itertools import product
from math import prod, gcd
from fractions import Fraction as Q
def check(sizes,passes):
    s=len(sizes)
    total=prod(sizes)
    u={F:prod((m-b if f else b) for m,b,f in zip(sizes,passes,F)) for F in product([0,1],repeat=s)}
    shift=min(w for F,w in u.items() if not sum(F)%2)
    a=sorted(Q(m-b,b) for m,b in zip(sizes,passes))
    rho=min(prod(a[:i]) for i in range(0,s+1,2))
    hits=prod(passes)
    assert hits*rho==shift
    assert (shift==hits)==(a[0]*a[1]>=1)
    v={F:w+(-1 if sum(F)%2==0 else 1)*shift for F,w in u.items()}
    assert min(v.values())==0 and sum(v.values())==total
    for F in u:
        for i in range(s):
            if F[i]: continue
            G=F[:i]+(1,)+F[i+1:]
            assert u[F]+u[G]==v[F]+v[G]
    energy=sum(Q((v[f]-u[f])**2,total*u[f]) for f in u)
    assert energy==Q(shift,hits)**2/prod(a)
    return hits-shift,energy

def counts(a,h):
    ii=range(a,a+h)
    base=[x for x in ii if gcd(x*(x+2),6)==1]
    five=[x for x in base if x*(x+2)%5]
    seven=[x for x in base if x*(x+2)%7]
    n=sum(not x*(x+2)%5 and not x*(x+2)%7 for x in base)
    hits=sum(gcd(x*(x+2),210)==1 for x in ii)
    assert hits==len(five)+len(seven)-len(base)+n
    # Compare the signed discrepancy, in units of 1/210, with its price.
    db,df,dg=210*len(base)-35*h,210*len(five)-21*h,210*len(seven)-25*h
    assert 210*hits==11*h-db+df+dg+210*n
    if not hits:
        assert db-df-dg>=11*h and 3*max(map(abs,(db,df,dg)))>=11*h
    return base,five,seven,n

if __name__=='__main__':
    tested=0
    for sizes in [(2,3),(3,5,7),(2,3,5,7),(3,4,5,6,7),(2,3,4,5,6,7)]:
        for passes in product(*(range(1,q) for q in sizes)):
            check(sizes,passes)
            tested+=1
    assert check((2,3,5,7),(1,1,3,5))==(11,Q(2,15))
    assert counts(72,18)==([77,83,89],[77,89],[83],0)
    for a,h in product(range(210),range(1,211)):counts(a,h)
    print('PASS',tested,'product laws and 44100 twin windows.')

def face_price():
    primes=(2,3,5,7)
    keys=('','2','3','5','7','23','25','27','35','37','57','235','237','257','357','2357')
    weighted=(0,79,124,64,52,67,7,0,37,13,0,72,43,8,25,39)
    integral=(0,2,4,2,1,2,0,0,0,0,0,3,1,1,2,0)
    def failed(n):
        return ''.join(str(q) for q in primes if not (n*(n+2))%q)
    wheel=[failed(n) for n in range(210)]
    assert set(wheel)==set(keys)
    def stats(x,scale):
        assert len(x)==16 and sum(x)==18*scale and not x[0]
        errors={}
        actual=[]
        for k in keys[1:-1]:
            count=sum(v for t,v in zip(keys,x) if set(t).isdisjoint(k))
            ref=18*sum(set(t).isdisjoint(k) for t in wheel)
            actual.append(Q(count,scale))
            errors[k]=Q(count,scale)-Q(ref,210)
        return actual,errors,max(map(abs,errors.values()))
    actual,err,E=stats(weighted,35)
    assert E==Q(11,35)
    assert all(v==(-E if len(k)==3 else E if k=='23' else Q(5,35) if k=='35' else 0)
               for k,v in err.items())
    actual,err,E=stats(integral,1)
    assert E==Q(4,5) and actual==[9,6,10,13,3,5,6,3,4,8,1,2,4,2]
    prices={}
    for start in range(210):
        rows=(wheel+wheel)[start:start+18]
        if '' in rows:continue
        obs,errors,price=stats([rows.count(t) for t in keys],1)
        if start==72:assert obs==[9,6,11,13,3,5,6,4,4,7,2,1,3,2]
        prices[start]=price
    assert len(prices)==24 and min(prices.values())==Q(8,7)
    assert [a for a,v in prices.items() if v<Q(12,7)]==[72,119]
    assert prices[72]==prices[119] and all(prices[a]==prices[(191-a)%210] for a in prices)
    print('PASS sharp 18-trial bounds 11/35, 4/5, 8/7. Optimal consecutive starts 72, 119.')

if __name__=='__main__':face_price()
