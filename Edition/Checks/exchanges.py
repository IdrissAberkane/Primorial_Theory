"""Independent finite tests for divisor sampling, packet graphs and missing labels."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, lcm, log, pi, prod
from cmath import exp


def clipped():
    count = 0
    for R in range(2,61):
        ps = [q for q in range(2,R+1) if R%q==0 and all(q%p for p in range(2,isqrt(q)+1))]
        def val(x,p):
            j=0
            while x%p==0:
                x//=p
                j+=1
            return j
        e = {q:val(R,q) for q in ps}
        w = Counter(gcd(r,R) for r in range(R))
        for D in [R,2*R,6*R*R,lcm(*range(1,R+1)) if R<13 else 11*R]:
            divs = set()
            for d in range(1,isqrt(D)+1):
                if not D%d:
                    divs.update((d,D//d))
            x = [0]*R
            for d in divs:
                x[d%R] += D//d
            T = sum(x)
            h = Counter()
            for i,a in enumerate(x):
                h[gcd(i,R)]+=a
            z = prod(1-F(1,q**(val(D,q)+1)) for q in ps)
            for d in w:
                r = prod(1-F(1,q**(val(D,q)-e[q]+1)) for q in ps if val(d,q)==e[q])/z
                assert F(h[d],T)==r*F(w[d],R)
            H = F(sum(abs(h[d]*R-w[d]*T) for d in w),2*T*R)
            assert H <= 1-z and H <= F(sum(abs(a*R-T) for a in x),2*T*R)
            if len(ps)==1:
                assert H == F(R-1,R)*(1-z)/z
            count += 1
    print('DIV clipped measures',count)


def packets():
    # The analytic argument uses the norm bound. This finite numerical check
    # uses complex approximations only when evaluating a cosine.
    count = 0
    primes = [p for p in range(2,32) if all(p%q for q in range(2,isqrt(p)+1))]
    for p,q in combinations(primes,2):
        N=p*q
        def step(p,q):
            return q*pow(q,-1,p)
        u,v=step(p,q),step(q,p)
        chi=[exp(2j*pi*(x/p-x/q)) for x in range(N)]
        lam=(1-chi[u])*(1-chi[v])
        for a in (1,1j,-1,-1j):
            f=[round(128*(z*a/lam).real) for z in chi]
            g=[f[x]-f[(x+u)%N]-f[(x+v)%N]+f[(x+u+v)%N] for x in range(N)]
            assert all(sum(g[j::d])==0 for d in (p,q) for j in range(d))
            assert max(abs(w/128-(a*z).real) for z,w in zip(chi,g)) <= 1/64 + 1e-12
            count += 1
    for m,a in [(2001,3),(40001,5)]:
        assert a*log(24)<F(m-1,2*4**a)
    assert 10*(15/(64/2**.5+1))**2>1 and 225*5>1024
    for i,j in product(range(1,13),repeat=2):
        d=(2**i)*(3**j)
        pairs=[(u,v) for u,v in product(range(1,13),repeat=2) if d%((2**u)*(3**v))==0]
        assert len(pairs)==i*j
        assert sum(16**(u+v) for u,v in pairs)*225<=256*16**(i+j)
    print('PACK quarter phases',count,'two-prime rectangles',144)


def bound(b,k,d,t):
    # Directly count hypergeometric intersections and use the exact
    # recurrence, including the empty-product contribution.
    m=b-t
    u=min(m,d+t)
    U=[1,u]
    for j in range(1,m):
        U.append((u+j)*U[-1]+j*(m-u)*U[-2])
    cost=F()
    total=0
    for r in range(max(0,2*t-k),t+1):
        ways=comb(t,r)*comb(k-t,t-r)
        j=2*(t-r)
        assert j<=m
        cost+=ways*min(1,F(U[j]*factorial(m-j),factorial(m)))
        total+=ways
    assert total==comb(k,t)
    return cost/total


def samples(f):
    # Mask dynamic programming sums ordered distinct samples with integer
    # real factors, independently of cycle decompositions and swap averages.
    b,k=len(f[0]),len(f)
    current={0:1}
    for values in f:
        out=Counter()
        for mask,a in current.items():
            for j,v in enumerate(values):
                if not mask>>j&1:
                    out[mask|1<<j]+=a*v
        current=out
    return F(sum(current.values())*factorial(b-k),factorial(b))


def tuples():
    cases=0
    for b in range(2,13):
        for k in range(1,b):
            patterns=[[[1 if (x+y*s)%b<b//2 else -1 for x in range(b)] for y in range(k)]
                      for s in (0,1,2)]
            patterns.append([[((x*x+3*y)%7)%3-1 for x in range(b)] for y in range(k)])
            for j,fs in enumerate(patterns):
                d=max(abs(sum(row)) for row in fs)
                z=samples(fs)
                if j==0 and b%2==0 and k%2==0:
                    t=b-k
                    assert abs(z)==F(comb(b//2,t//2),comb(b,t))
                for t in range(1,min(k,b-k)+1):
                    assert z*z<=bound(b,k,d,t)<=1
                    cases+=1
    assert F(19999,9999**2) < F(15,1000)**2
    assert (F(1,100)+((F(1,10)+F(3,200)+F(1,10))/(1-F(3,200)))**2) < F(1,10)
    print('TUPLE multiple-exchange bounds',cases)


if __name__=='__main__':
    clipped()
    packets()
    tuples()
