"""Finite checks for the prime band identities and the noisy three-term inverse."""
from fractions import Fraction as F
from math import cos, fsum, isclose, log, sqrt
from itertools import product


def counts(n):
    limit = n*n
    prime = bytearray([1])*(limit+1)
    prime[:2] = b"\x00\x00"
    for r in range(2, n+1):
        if prime[r]:
            prime[r*r::r] = bytes((limit-r*r)//r+1)
    return [sum(prime[k*k+1:(k+1)**2+1]) for k in range(n)]


def a(x):
    return 1/(x*log(x))


def K(x):
    return sqrt(x)*log(x)


def hat(s, n, t, z):
    if not s*s <= z <= t*t:
        return 0
    peak = a(n*n)-a(t*t)
    if z <= n*n:
        return peak*(a(s*s)-a(z))/(a(s*s)-a(n*n))
    return a(z)-a(t*t)


def band(s, n, t, values):
    return fsum(K(n*n)*hat(s,n,t,(k+.5)**2) *
                (2*k+1-values[k]*log((k+.5)**2)) for k in range(s,t))


def refine(m, q, values):
    # Compare every coefficient, as well as the actual prime counts.
    nodes = [m+i*m//q for i in range(3*q+1)]
    raw = band(m,2*m,4*m,values)
    ans = []
    weights = []
    coeff = [0.]*(4*m)
    for s,n,t in zip(nodes,nodes[1:],nodes[2:]):
        w = K(4*m*m)*hat(m,2*m,4*m,n*n)/(K(n*n)*hat(s,n,t,n*n))
        assert w > 0
        weights.append(w)
        ans.append(band(s,n,t,values))
        for k in range(s,t):
            coeff[k] += w*K(n*n)*hat(s,n,t,(k+.5)**2)
    for k in range(m,4*m):
        ref = K(4*m*m)*hat(m,2*m,4*m,(k+.5)**2)
        assert isclose(coeff[k], ref, rel_tol=1e-10, abs_tol=1e-12)
    assert abs(raw-fsum(w*x for w,x in zip(weights,ans))) < 1e-10
    return raw, weights, ans


def cost(s,n,t):
    weights = [K(n*n)*hat(s,n,t,(k+.5)**2)*log((k+.5)**2) for k in range(s,t)]
    return max(weights),fsum(weights)


def recover(x):
    return [(5*x[j]-2*x[j-1]-2*x[j+1])/4 for j in range(1,len(x)-1)]


def certify_inverse(N):
    R = F(2**(N+1))
    c = 2/(R+1/R)
    weights = [F(4,3)*(R/F(2**abs(j))-F(2**abs(j))/R)/(R+1/R)
               for j in range(-N,N+1)]
    assert sum(weights) == 4*(1-c)
    for i in range(2*N+3):
        x = [F(j==i) for j in range(2*N+3)]
        assert sum(w*y for w,y in zip(weights,recover(x))) == x[N+1]-c*(x[0]+x[-1])/2
    # Same phases on both boundaries. Compare the exact inverse weights
    # with a finite mixture at a nonresonant set of test frequencies.
    modes = [(0.57,.14),(.28,3.8),(.15,11.1)]
    limit = fsum(b*abs(cos(t*(N+1)*log(4))) for b,t in modes)
    for u in (0,.4,1.3,25.1):
        x = [fsum(b*cos(t*(u+j*log(4))) for b,t in modes) for j in range(-N-1,N+2)]
        estimate = fsum(float(w)*(y+(-1)**i/10) for i,(w,y) in enumerate(zip(weights,recover(x))))
        assert abs(estimate-x[N+1])<=float(c)*limit+0.4*float(1-c)+1e-12
    for noise in (F(0),F(1,8),F(1,4),F(1)):
        f = min(F(1),4*noise)
        x = [f+(1-f)*(F(2)**j+F(2)**(-j))/(R+1/R) for j in range(-N-1,N+2)]
        assert max(x)==1 and min(x)>=0
        assert max(map(abs,recover(x)))<=noise
        assert x[N+1] == min(F(1),c+4*noise*(1-c))


def missing_readings():
    # Normalized beta=1. Evaluate all masks on five interior sites,
    # solving each complete connected run between missing sites.
    for flags in product([0,1],repeat=5):
        known = [0]+[j for j in range(1,6) if not flags[j-1]]+[6]
        x = [F(1)]*7
        for lo,hi in zip(known,known[1:]):
            for j in range(lo+1,hi):
                x[j] = F(2**(j-lo)+2**(hi-j),1+2**(hi-lo))
        Ax = recover(x)
        assert all((v==0 if flags[j] else v>=F(1,4)) for j,v in enumerate(Ax))
        if flags==(1,1,1,1,1):
            assert x[3]==F(16,65)


def upper(y, errors):
    # A missing datum has an infinite error budget.
    u = [1.]*(len(y)+2)
    for _ in range(200):
        new = [1.] + [min(1.,.8*(z+e)+.4*(u[j]+u[j+2]))
                       for j,(z,e) in enumerate(zip(y,errors))] + [1.]
        if max(abs(x-y) for x,y in zip(u,new))<1e-14:
            return new
        u=new
    raise AssertionError("iteration failed to contract")


def unequal():
    tested=0
    for errors in product([0.,.04,.26,float('inf')],repeat=3):
        v=upper([0.]*3,errors)
        assert all(-1e-12<=a<=e+1e-12 for a,e in zip(recover(v),errors))
        for x in product([-1.,.25,1.],repeat=5):
            readings=recover(x)
            obs=[a+e if e<1 else 0. for a,e in zip(readings,errors)]
            hi=upper(obs,errors)
            opp=upper([-a for a in obs],errors)
            assert all(-b-1e-12<=a<=u+1e-12 for a,b,u in zip(x,opp,hi))
            estimate=(hi[2]-opp[2])/2
            assert abs(estimate-x[2])<=v[2]+1e-12
            tested+=1
    return tested


def check_integral():
    # I(x) plus an arbitrary constant across x. The constant
    # cancels from each unscaled definite integral and each local band.
    M=256
    flags=bytearray([1])*(M*M+1)
    for p in range(2,M+1):
        if flags[p]:
            flags[p*p::p]=bytes((M*M-p*p)//p+1)
    primes=[q for q in range(2,M*M+1) if flags[q]]
    def J(u,z):
        return log(log(u))+a(u)*(z-u)-log(log(z))
    def integral(u):
        # Minus the value at M squared.
        l=M*M
        theta=fsum(log(q) for q in primes if q<=u)
        end=fsum(log(q) for q in primes)
        return (a(u)*(u-theta)-a(l)*(l-end)+log(log(l))-log(log(u))
                -fsum(1/q for q in primes if u<q<=l))
    for p in (13,19,53,97,197):
        r=next(q for q in primes if q>p)
        theta=fsum(log(q) for q in primes if q<=p)
        base=integral(p)+J(p,theta)
        for t in (p-.25,p,(p+r)/2,r,r+.25):
            gap=integral(t)+J(t,theta)-base
            if p<=t<=r:
                assert abs(gap)<1e-12
            else:
                assert gap>0
    for m in (4,7,9,16,25,36,49,64):
        y=m*m
        def B(u):
            return K(u)*(integral(u)-integral(4*u))
        c=lambda u:K(u)*(a(u)-a(4*u))
        lhs=B(4*y)-c(4*y)*B(y)/c(y)
        # Integrate the triangular weight in each piece explicitly.
        l1=log(log(4*y))-log(log(y))
        l2=log(log(16*y))-log(log(4*y))
        area=(a(4*y)-a(16*y))*(a(y)*3*y-l1)/(a(y)-a(4*y))+l2-a(16*y)*12*y
        jumps=fsum(hat(m,2*m,4*m,q)*log(q) for q in primes if y<q<=16*y)
        assert abs(lhs-K(4*y)*(area-jumps))<1e-11


def main():
    check_integral()
    print("Moving cuts, triangular integrals and heterogeneous noise",unequal())
    vals=counts(256)
    assert (sum(vals[7:14]),sum(vals[14:28]))==(29,93)
    assert abs(band(7,14,28,vals)-.746736)<1e-6
    tests=0
    for m in range(3,53):
        for q in range(1,m+1):
            refine(m,q,vals)
            tests+=1
    for N in range(24):
        certify_inverse(N)
    missing_readings()
    print("Band tests",tests,"noisy inverses 0..23, missing masks 32")
    for m in (4,9,16,25,36,49,64):
        raw,w,ys = refine(m,2,vals)
        print(m,"L=%.9f"%raw,"sum weights=%.9f"%fsum(w),
              "pieces",*(round(x,8) for x in ys))
    for n,h in ((18,4),(64,8),(80,16)):
        top,total=cost(n-h,n,n+h)
        raw=band(n-h,n,n+h,vals)
        hi=band(n-h,n,n+h,[x+1 for x in vals])
        assert abs(hi-raw+total)<1e-12
        print("unit errors",n,h,"%.9f %.9f %.9f %.9f"%(top,total,raw,hi))
    for q in (10,100,1000):
        m=q*q
        w=fsum(K(4*m*m)*hat(m,2*m,4*m,n*n)/(K(n*n)*hat(n-q,n,n+q,n*n))
               for n in range(m+q,4*m,q))
        print("normalized refinement weight",q,round(w/q**2,7))


if __name__=="__main__":
    main()
