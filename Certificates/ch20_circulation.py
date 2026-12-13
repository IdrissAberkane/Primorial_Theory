"""Finite two-boundary checks on odd prime columns of the Legendre window."""
from fractions import Fraction as F
from math import isqrt


def require(value):
    if not value:
        raise ArithmeticError('Legendre circulation mismatch')


def primes(p):
    ok=bytearray([1])*(p+1)
    for i in range(2,isqrt(p)+1):
        if ok[i]:
            ok[i*i:p+1:i]=bytes(1+(p-i*i)//i)
    return [q for q in range(3,p+1,2) if ok[q]]


def columns(p,strict=False):
    for q in primes(p):
        a,b=p+1,p*p+1
        c=max(a,q*q+int(strict))
        yield q,((a,b),(c,b),(a,c))


def tent(n,q):
    r=n%q
    return min(r,q-r)-int(0<2*r<q)


def population(p,strict=False):
    # M, Z, circulation, grid zero count, grid-centred first moment.
    data=[[0]*5 for _ in range(3)]
    for q,pieces in columns(p,strict):
        for result,(a,b) in zip(data,pieces):
            r,t=a%q,b%q
            for i,v in enumerate((b-a,(b-1)//q-(a-1)//q,tent(b,q)-tent(a,q),
                                  F(b-a,q), F(t*(t-q)-r*(r-q),2*q))):
                result[i]+=v
    require(all(x==y+z for x,y,z in zip(*data)))
    return data


def verify():
    terms=entries=0
    for p in range(3,56):
        for s in (False,True):
            direct=[[0]*5 for _ in range(3)]
            for q,cuts in columns(p,s):
                for i,(a,b) in enumerate(cuts):
                    hist=[0]*q
                    for y in range(a,b):
                        hist[y%q]+=1
                    spin=sum(hist[1:(q+1)//2])-sum(hist[(q+1)//2:])
                    exact=(sum(hist),hist[0],spin,F(sum(hist),q),
                           sum(F(2*r+1-q,2*q)*h for r,h in enumerate(hist)))
                    for j,v in enumerate(exact):
                        direct[i][j]+=v
                    terms+=1
                    entries+=sum(hist)
            require(direct==population(p,s))
    for p in (13,41,97,503,997,3000):
        (f,r,w),(g,t,u)=population(p),population(p,True)
        diff=len(primes(p))-len(primes(isqrt(p)))
        require(f==g and r[2]==t[2] and w[2]==u[2] and
                r[0]-t[0]==r[1]-t[1]==u[0]-w[0]==u[1]-w[1]==diff)
        print(p,[(a,b,c) for a,b,c,*_ in (f,r,w)])
    # G1(t) <= (3-2 sqrt(2))/2 + 3/80 < 1/8.
    require(sum(F(1,k*k) for k in range(1,21))+F(1,20)<F(33,20))
    require((F(3,2)+F(3,80)-F(1,8))**2<2)
    # Enclose log 2 by summing the odd atanh series at 1/3.
    a=sum(F(2,(2*k+1)*3**(2*k+1)) for k in range(10))
    b=a+F(2,21*3**21)*F(9,8)
    require(F(112943,10**7)<2*a-F(11,8)<2*b-F(11,8)<F(112944,10**7))
    print(f'PASS | {terms} column runs, {entries} direct visits and exact rational constant bounds')


if __name__=='__main__':
    verify()
