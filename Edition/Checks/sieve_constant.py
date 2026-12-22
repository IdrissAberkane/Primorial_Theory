"""Directed bounds and finite tests of the singleton square.

The analytic o-terms lie outside the scope of this numerical check.
"""
from fractions import Fraction as Q
from math import gcd, isqrt, prod
from itertools import accumulate


def log_bounds(x, terms=15):
    """For x>=1 use dyadic reduction then log(r)=2*atanh((r-1)/(r+1))."""
    x = Q(x)
    assert x >= 1
    k = 0
    while x >= 2:
        x /= 2
        k += 1

    def series(r):
        z = (r - 1) / (r + 1)
        assert 0 <= z <= Q(1, 3)
        lower = 2 * sum(z**j/j for j in range(1, 2*terms, 2))
        tail = 2 * z**(2*terms+1) / ((2*terms+1)*(1-z*z))
        return lower, lower + tail

    return tuple(k*a + b for a,b in zip(series(Q(2)), series(x)))


def certify():
    n = 2000
    primes = [q for q in range(2,n+1)
              if all(q % j for j in range(2,isqrt(q)+1))]
    assert len(primes) == 303
    # H_n - log(n+1) increases to gamma. Round log(q) down individually
    # to avoid combining hundreds of unrelated large denominators.
    gamma_lo = sum(Q(1,j) for j in range(1,n+1)) - log_bounds(n+1)[1]
    scale = 10**10
    c_lo = gamma_lo + sum(Q((log_bounds(q)[0]*scale)//1,scale*q*(q-1))
                          for q in primes)
    # Product over q>n of 1+q^(-2) is at most exp(1/n) <= 1/(1-1/n).
    A_hi = prod(1+Q(1,q*q) for q in primes)*Q(n,n-1)
    assert c_lo > Q(13318,10000)
    assert A_hi < Q(15205,10000)
    assert log_bounds(2)[1] < Q(69315,100000)
    assert log_bounds(2)[0] > Q(69314,100000)
    print("c > 1.3318, A < 1.5205, 0.69314 < log(2) < 0.69315")


def cdf(m):
    """Directed bounds on the mass of uv>=1/m for density 4(1-u)(1-v)."""
    if m<=1:
        return (Q(0), Q(0))
    a=Q(1,m)
    lo,hi=log_bounds(m)
    P=lambda L: 1+4*a-5*a*a-(4*a+2*a*a)*L
    return P(hi),P(lo)


def wheel(W,stop):
    """At m<=t<m+1 bracket all real intervals by integer runs of m and m+1."""
    u=[int(gcd(i,W)==1) for i in range(W)]
    s=[0,*accumulate(u+u[:stop])]
    phi=s[W]
    offsets=[W*s[i]-phi*i for i in range(W)]
    low,high=min(offsets),max(offsets)
    bound=(2*(high-low)+phi)//W
    widths=[]
    lower=0
    for m in range(stop):
        counts=[s[i+m+1]-s[i] for i in range(W)]
        widths.append(max(counts)-lower)
        lower=min(counts)
    assert min(widths)>0 and max(widths)<=bound
    return (phi,low,high,bound),widths


def sharpen():
    certify()
    small=(2,3,5,7,11,13)
    W=prod(small)
    head,widths=wheel(W,512)
    assert head==(5760,-106530,100770,13)
    assert sum(widths)==4528 and sum((i+1)*v for i,v in enumerate(widths))==1222432
    # P bounds are rounded outward on a common denominator before summing.
    scale=10**12
    prev=0
    saved=0
    for m,D in enumerate(widths):
        lo,hi=cdf(m+1)
        inc=(scale*lo)//1-prev
        assert inc>=0
        saved+=(13-D)*inc
        prev=-((-scale*hi)//1)
    assert saved>75712*scale//10000
    print("Wheel",W,head,"512 widths, correction above",saved,"/10^12")
    # Prime tail for the coprime probability includes all integers above 2000.
    ps=[p for p in range(17,2001) if all(p%d for d in range(2,isqrt(p)+1))]
    Z=prod(1-Q(1,p*p) for p in ps)*Q(2000,2001)
    assert Z>Q(983,1000)
    A=Q(15205,10000)/prod(1+Q(1,p*p) for p in small)
    assert A<Q(10172,10000)
    M=sum(log_bounds(p)[0]/p for p in small)
    assert M>Q(17279,10000)
    bill=13*Q(10172,10000)**2-Q(983,1000)*Q(75712,10000)
    saving=4*(Q(13318+17279,10000)-Q(1,2)-bill/8)
    b=Q(18,5)
    assert saving>Q(723,100)>2*b
    assert 4*b-8*log_bounds(6)[1]>Q(1,16)
    print("Rounding bill below",bill,"upper saving above",saving)
    print("PASS shifted log +18/5, residual above 1/16 at six square roots")


def square(y):
    """Finite weighted identities and midpoint inequality after the six first primes."""
    W=30030
    x=y*y
    phi=5760
    ps=[p for p in range(17,y) if all(p%d for d in range(2,isqrt(p)+1))]
    fac={1:()}
    for p in ps:
        fac.update({p*d:ds+(p,) for d,ds in fac.items() if p*d<y})
    mu={d:(-1)**len(ds) for d,ds in fac.items()}
    sigma={d:prod(p+1 for p in ds) for d,ds in fac.items()}
    g={d:Q(1,prod(p-1 for p in ds)) for d,ds in fac.items()}
    h={d:Q(y-d,y) for d in g}
    G=sum(g[d]*h[d] for d in g)
    B=sum(g[d]*h[d]**2 for d in g)
    A={d:d*sum(mu[n//d]*mu[n]*g[n]*h[n] for n in g if n%d==0) for d in g}
    assert A[1]==G
    for d in g:
        assert A[d]==mu[d]*d*g[d]*sum(g[b]*h[b*d] for b in g if gcd(b,d)==1 and b*d<y)
        assert sum(A[t]/t for t in g if t%d==0)==mu[d]*g[d]*h[d]
    assert sum(map(abs,A.values()))==sum(g[d]*sigma[d]*h[d] for d in g)
    assert sum(A[d]*A[e]*Q(gcd(d,e),d*e) for d in g for e in g)==B
    # Compute only the window sizes actually required in these examples.
    prefix=[0,*accumulate(int(gcd(i,W)==1) for i in range(2*W))]
    bounds={}
    R=Q(0)
    for d in g:
        for e in g:
            t=Q(x*gcd(d,e),d*e)
            a,r=divmod(t//1,W)
            if r not in bounds:
                bounds[r]=(min(prefix[i+r]-prefix[i] for i in range(W)),
                           max(prefix[i+r+1]-prefix[i] for i in range(W)))
            lo,hi=bounds[r]
            mid=Q(lo+hi,2)+a*phi-Q(phi,W)*t
            R+=A[d]*A[e]*mid+abs(A[d]*A[e])*Q(hi-lo,2)
    for u in (0,1,7,22,209,211):
        # Every singleton placement is a translate on the full product.
        legal=[n for n in range(u,u+x) if gcd(n,W)==1]
        hits=[sum(A[d] for d in A if n%d==0) for n in legal]
        survivors=sum(all(n%p for p in ps) for n in legal)
        assert survivors*G*G<=sum(v*v for v in hits)<=Q(x*phi,W)*B+R
    return len(g),len(g)**2


if __name__ == '__main__':
    sharpen()
    tests=[square(y) for y in (16,20,24,30,44,60,90,120)]
    print("PASS",sum(a for a,b in tests),"weights,",sum(b for a,b in tests),
          "ordered pairs, 48 finite intervals on the wheel through thirteen")
