"""Finite consistency checks for the harmonic cuts. Python standard library."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, prod, log, log1p, isclose
from decimal import Decimal as D, localcontext


def primes(y):
    sieve = [True]*(y+1)
    for i in range(2, y+1):
        if sieve[i]:
            yield i
            for j in range(i*i, y+1, i):
                sieve[j] = False


def valuation(n,q):
    e = 0
    while n%q == 0:
        n //= q
        e += 1
    return e


def ratios(N):
    sums = [0]*(N+1)
    for d in range(1,N+1):
        for m in range(d,N+1,d):
            sums[m] += d
    return [Q(v,i or 1) for i,v in enumerate(sums)]


def check_costs(R):
    def winner(N,omit):
        return max((n for n in range(1,N+1) if all(n%d for d in omit)),
                   key=R.__getitem__)

    assert [winner(210,d) for d in [(),(4,),(5,),(4,5)]]==[180,210,168,126]
    assert [R[180]/R[i] for i in [210,168,126]]==[Q(637,576),Q(637,600),Q(49,40)]
    assert winner(10080,())==10080 and winner(10080,(2,))==3465
    assert R[10080]/R[3465]==Q(231,128)
    assert 1<log(log(3465))/2<log(log(10080))/2<Q(3,2)
    count=0
    for N in [100,210,500,1000,5040,10080]:
        best = R[winner(N,())]
        for y in range(2,18):
            powers = [q**i for q in primes(y) for i in range(1,6) if q**i<=y]
            best_gap = max(R[n] for n in range(1,N+1) if any(n%d for d in range(2,y+1)))
            assert best_gap == max(R[winner(N,(d,))] for d in powers)
            assert best/best_gap <= Q(max(powers),max(powers)-1)
            count+=1
    return count


def check_common(R):
    count=0
    for p in (5,7,11,13):
        qs=list(primes(p))
        mult=prod(Q(q,q-1) for q in qs)
        waiting=prod(Q(q-1,q) for q in qs[1:])
        assert mult*waiting==2
        for n in (3,6,12,30,120,180,210,5040,10080):
            if any(n%q==0 for q in primes(n) if q>p):
                continue
            B=prod(1-Q(1,q**(valuation(n,q)+1)) for q in qs)
            assert B==R[n]/mult and 2*B/waiting==R[n]
            if n==10080 and p==7:
                assert 1-B==Q(19,175)
            count+=1
    return count


def check_layers():
    """Compute each cut below 500 by enumeration and by shifted geometric sums."""
    count=0
    for n,p in [(12,3),(180,5),(10080,7),(25200,7),(720720,13)]:
        qs=list(primes(p))
        M=prod(Q(q,q-1) for q in qs)
        support=prod(qs)
        N=500
        a=[Q(0)]
        for d in range(1,N+1):
            m=d
            while gcd(m,support)>1:
                m//=gcd(m,support)
            a.append(Q(1,d)/M if m==1 else Q(0))
        cdf=[Q(0)]
        for v in a[1:]:
            cdf.append(cdf[-1]+v)
        for j in range(2,6):
            powers=[q**(valuation(n,q)+1) for q in qs if valuation(n,q)>=j-1]
            success=prod((1-Q(1,v) for v in powers),start=Q(1))
            delta=1-success
            conditional=Q(0)
            for d in range(1,N+1):
                hit=any(d%v==0 for v in powers)
                for fraction in (Q(1,2),Q(1)):
                    A=cdf[d-1]+fraction*a[d]
                    C=conditional+(fraction*a[d]/success if not hit else 0)
                    assert 0<=C-A<=delta
                    if d<min(powers,default=N+1):
                        assert C-A==delta*C
                if not hit:
                    conditional+=a[d]/success
                failure=cdf[d]-conditional*success
                # Multiples of an omitted power have exactly scaled harmonic weights.
                ie=sum((-1)**(r+1)*cdf[d//prod(b)]/prod(b)
                       for r in range(1,len(powers)+1) for b in combinations(powers,r))
                assert failure==ie
                count+=1
    return count


def check_rate_bound(R):
    """Check fractional loss inequalities against all integers on small budgets."""
    total=0
    for N in [100,210,5040,10080]:
        S=log(N)
        # No prime beyond N can enter the whole prefix, and log(N+1) costs more
        # than S. First omitted large prime covered by enumerating through 2N.
        rates=[]
        for q in primes(2*N):
            d=q
            while d <= N*q:
                gain=log1p((q-1)/(q*(d-1)))
                rates.append((gain/log(q),q,d,gain))
                d*=q
        rates.sort(reverse=True)
        room=S
        U=0
        for rate,q,d,gain in rates:
            if room<log(q)-1e-12:
                U+=max(0,room)*rate
                break
            U+=gain
            room-=log(q)
        pos=[(v,g-log(r)*rate) for _,r,v,g in rates if g>log(r)*rate]
        for n in range(1,N+1):
            loss=sum(cost for v,cost in pos if n%v)
            assert U-log(R[n])+1e-11>=loss+(S-log(n))*rate
            total+=1
    return total


def check_asymptotic_formulas():
    # High precision isolates the cubic difference in the critical-cell calculation.
    with localcontext() as ctx:
        ctx.prec=50
        gamma=D('0.5772156649015328606065120900824024310421593359399')
        H=D(0)
        for i in range(1,10001):
            if i in (100,1000,10000):
                d=D(i)
                cubic=d**3*(-(1-1/d).ln()-(gamma-H).exp())
                assert abs(cubic-D(1)/8)<1/d
            H+=D(1)/i
    for j in (2,3,4,7):
        sigma=(j-1)/j
        prev=0
        partial=0
        for m in range(1,20001):
            partial+=m**(sigma-1)
            rem=m**sigma/sigma-partial
            assert rem>prev
            prev=rem
        # The same expression reduced to finite sums at Z=m.
        harmonic=sum(1/i for i in range(1,m+1))
        J0=sum((1-(i/m)**sigma)/i for i in range(1,m+1))
        assert isclose(J0,harmonic-1/sigma+rem/m**sigma,abs_tol=1e-10)
    return 7


def check_power_gaps():
    # Forbid one column from e upwards. Split its released value at
    # height 2e. The infinite remainder telescopes, without truncation.
    trials=0
    for q in primes(113):
        for e in range(1,8):
            d=q**e
            for t in (0.51,0.72,0.9):
                S=(1.78107241799*d)**(1/t)
                charge=log(q)/(S*log(S))
                i=e
                lost=0
                while True:
                    g=log1p((q-1)/(q**(i+1)-q))
                    if g<=charge:
                        break
                    lost+=g-charge
                    i+=1
                saved=-log1p(-1/d)-lost
                ceiling=e*charge-log1p(-1/(d*d))
                assert -1e-14/d<=saved<=ceiling+1e-14/d
                trials+=1
    # A prime gap shorter than sqrt(p) has at most one intervening
    # perfect power of any fixed exponent. Test a finite sample directly.
    ps=list(primes(100000))
    powers=[]
    for i in range(2,17):
        powers.append([j**i for j in range(2,317) if j**i<=100000])
    from bisect import bisect_right
    for p,r in zip(ps,ps[1:]):
        if (r-p)**2<p:
            pts=[p,r]
            for a in powers:
                j=bisect_right(a,p)
                assert bisect_right(a,r)-j<=1
                if j<len(a) and a[j]<r:
                    pts.append(a[j])
            pts=sorted(set(pts))
            assert (len(pts)-1)*max(y-x for x,y in zip(pts,pts[1:]))>=r-p
            trials+=1
    return trials


if __name__=='__main__':
    R=ratios(10080)
    for f in [check_costs,check_common,check_rate_bound,check_layers,check_asymptotic_formulas,check_power_gaps]:
        print(f.__name__,f(R) if f in (check_costs,check_common,check_rate_bound) else f())
