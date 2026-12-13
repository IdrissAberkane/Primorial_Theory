"""Finite layer checks, and rational enclosures for the first Buchstab oscillations."""
from bisect import bisect_right
from fractions import Fraction as F
from math import factorial, isqrt


def require(b):
    if not b:
        raise ValueError('rough number mismatch')


def sieve(n):
    least=list(range(n+1))
    for q in range(2,isqrt(n)+1):
        if least[q]==q:
            for j in range(q*q,n+1,q):
                if least[j]==j:
                    least[j]=q
    big=[0]*(n+1)
    for j in range(2,n+1):
        big[j]=big[j//least[j]]+1
    return least,big


def layers(n=13**5,p=13):
    least,omega=sieve(n)
    out={}
    for j in range(2,n+1):
        if least[j]>p:
            out.setdefault(omega[j],[]).append(j)
    return out


def layer_checks():
    n=8192
    least,omega=sieve(n)
    primes=[q for q in range(2,n+1) if least[q]==q]
    tests=0
    for p in (2,3,5,7,10,13,31,37,97):
        rows={0:[1]}
        for j in range(2,n+1):
            if least[j]>p:
                rows.setdefault(omega[j],[]).append(j)
        for x in range(p,n+1,163):
            for r in range(1,len(rows)+1):
                # For each eligible prime the log identity is an integer
                # valuation identity. Here two counts include all exponents.
                hits=0
                for q in primes[bisect_right(primes,p):bisect_right(primes,x)]:
                    k=1
                    h=q
                    while h<=x and k<=r:
                        hits+=bisect_right(rows.get(r-k,[]),x//h)
                        k+=1
                        h*=q
                require(hits==r*bisect_right(rows.get(r,[]),x))
                tests+=1
    return tests


def log_bounds(z):
    """For 1 <= z <= 3 expand 2 atanh(t), |t| <= 1/2, outward rounding."""
    require(1<=z<=3)
    t=(z-1)/(z+1)
    a,b=t.numerator,t.denominator
    den=10**14
    m=24
    lo=sum(2*den*a**(2*i+1)//((2*i+1)*b**(2*i+1)) for i in range(m))
    return F(lo,den), F(lo+m,den)+F(8,3*(2*m+1)*2**(2*m+1))


def exp_bounds():
    """Euler constant via H_n-log n. Integral comparison bounds the tail
    between 1/(2(n+1)) and 1/(2n). Use positivity of the exponential series.
    """
    n=4096
    scale=10**14
    h=F(sum(scale//k for k in range(1,n+1)),scale)
    a,b=log_bounds(F(2))
    l=h-12*b-F(1,2*n)
    u=h+F(n,scale)-12*a-F(1,2*n+2)
    require(F(57721564,10**8)<l<u<F(57721569,10**8))
    def partial(x):
        return sum(x**k/factorial(k) for k in range(16))
    lo,hi=partial(l),partial(u)+F(2,factorial(16))
    require(F(17810723,10**7)<lo<hi<F(17810725,10**7))
    return lo,hi


def buchstab(x):
    """Enclose omega on [1,4]. For t in [2,3] the second derivative of
    log(t-1)/t is bounded by 2, giving midpoint error <= width^3/(12*N^2).
    """
    require(1<=x<=4)
    if x<=2:
        return 1/x,1/x
    lo,hi=log_bounds(x-1)
    if x>3:
        n=1024
        w=(x-3)/n
        scale=10**14
        a=b=0
        for j in range(n):
            t=2+w*F(2*j+1,2)
            v,z=log_bounds(t-1)
            a+=int(scale*v/t)
            b+=int(scale*z/t)+1
        err=(x-3)**3/(12*n**2)
        lo+=w*F(a,scale)-err
        hi+=w*F(b,scale)+err
    return (1+lo)/x,(1+hi)/x


def signs():
    a,b=exp_bounds()
    tests=[(2,-109464,-109463),(F(12,5),-8186,-8185),(F(14,5),9986,9987),
           (3,5205,5206),(F(17,5),-1066,-1065),(4,-3,-2)]
    for x,left,right in tests:
        c,d=buchstab(F(x))
        require(F(left,10**6)<a*c-1<=b*d-1<F(right,10**6))
    return len(tests)


def main():
    v=layers()
    groups=[tuple(bisect_right(v[k],13**j) for k in range(1,j)) for j in range(2,6)]
    require(groups==[(33,),(321,97),(3101,2260,118),(31610,33688,5822,96)])
    require(13**5==371293 and sum(len(r) for r in v.values())==71216)
    checks=layer_checks()
    count=signs()
    print(f'CH22.E 371293 inputs, 71216 survivors above one, {checks} prime-power identities, {count} signed ratio enclosures.')


if __name__=='__main__':
    main()
