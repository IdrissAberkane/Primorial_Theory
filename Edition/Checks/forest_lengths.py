"""Local arithmetic and interpolation checks for MF.LEM010 to MF.THM024.

These exercises use ordinary donor rows and abstract distributions.
None assumes the existence of an odd multiperfect number.
"""
from functools import lru_cache
from itertools import product
from math import exp, gcd, isqrt, log, log1p, prod


@lru_cache(None)
def divisors(n):
    small = {j for j in range(1, isqrt(n)+1) if n % j == 0}
    return tuple(sorted(small | {n//j for j in small}))


def prime(n):
    return n >= 2 and len(divisors(n)) == 2


def val(n, q):
    e = 0
    assert n > 0
    while n % q == 0:
        n //= q
        e += 1
    return e


def cyclotomic():
    triples = nonprimitive = initial = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        factors = {}
        for n in range(1, 101):
            proper = prod(factors[d] for d in divisors(n) if d < n)
            factors[n], rem = divmod(p**n - 1, proper)
            assert rem == 0 and factors[n] > 0
            phi = sum(gcd(n,j)==1 for j in range(1,n+1))
            assert factors[n] >= (p-1)**phi
            assert n <= phi*(1+sum(prime(d) for d in divisors(n)))
            for q in range(3, 240, 2):
                if q==p or not prime(q):
                    continue
                actual = val(factors[n],q)
                order = next(d for d in divisors(q-1) if pow(p,d,q)==1)
                if order==n:
                    assert actual==val(p**n-1,q)
                    initial += 1
                else:
                    expected = n % order==0 and n//order == q**val(n//order,q)
                    assert actual==int(expected)
                    nonprimitive += int(expected)
                triples += 1
    assert nonprimitive>0 and initial>0
    print(triples,'cyclotomic valuations,',initial,'at the order,',nonprimitive,'nonprimitive')


def strip():
    """Abstract the divisor-strip argument by replacing s^8 with R."""
    tested=huge=collar=0
    for value in (2**10*3**5*5**2, 2**6*3**3*37*71, 3**5*11*101*251, 2**4*5**5*13*19):
        ds=divisors(value)
        primes=[q for q in ds if prime(q)]
        for R, m in product((2,3,5,8,11,16), (2,3,7,23,71,216,420,507)):
            below={d for d in ds if d*m*R<=value}
            relevant={d for d in ds if d*m<=value*R}
            if not below:
                assert all(d<=R**2 for d in relevant)
                continue
            for d in relevant:
                removed=1
                if d not in below:
                    big=next((q for q in primes if q>R**2 and d%q==0),None)
                    if big:
                        removed=big
                        huge+=1
                    else:
                        while d//removed not in below:
                            removed*=next(q for q in primes if d//removed%q==0)
                        assert removed<=R**4
                        collar+=1
                assert d//removed in below and d%removed==0
                tested+=1
    assert huge and collar
    print(tested,'divisor decompositions,',huge,'large prime removals and',collar,'short products')


def interpolation():
    hoelder = donor = clipped = 0
    for lengths in [(3,9,15,15,27), (15,25,45,75,165), (6,12,24,48,96),
                    (7,9,11,13,35,43,91), (3,3,3,5,7,13,19,21,27,105)]:
        b=min(lengths)-1
        H=sum(len(divisors(m)) for m in set(lengths))
        mean=sum(lengths)/len(lengths)
        for q in range(5,850,2):
            if not prime(q) or any(m%q==0 for m in lengths):
                continue
            cells=[]
            for m in lengths:
                g=gcd(m,q-1)
                cells.append(((q-1)//g,m//g,m/(b+1)))
            for lam,v in ((.5,1),(.4,-.23),(.3,-.08),(.2,4),(.05,-.43)):
                u=lam/(1-lam)
                cost=min(lam*max(0,(1+v)*log(d)-log(r)) for h,d,r in cells)
                A=sum(1/h for h,d,r in cells)
                first=sum(1/(h*d**u) for h,d,r in cells)
                second=max(1/(h*d**v) for h,d,r in cells)
                bound=first**(1-lam)*(len(cells)*mean/(b+1)*second)**lam
                assert A*exp(-cost) <= bound*(1+2e-13)
                for power in (.6,.8,.99):
                    Y=min(cost,log(H)/power)
                    assert (A*exp(-Y))**power <= bound**power + A**power/H+1e-12
                    clipped+=1
                hoelder+=1
                if v<0 and cost>0:
                    for m,(h,d,r) in zip(lengths,cells):
                        assert (m-1)/d <= (b+1)*d**v*(1+1e-13)
                        donor+=1
    print(hoelder,'two-factor bounds,',clipped,'clipping checks and',donor,'large-donor bounds')


def entropy():
    tests=0
    for C in (0.25,0.5,1,1.5,2,3,5,7,11,20):
        for j in range(1001):
            t=min(.5,j/1000)
            a=100 if not t else log((1-t)/t)
            H=0 if not t else -t*log(t)-(1-t)*log1p(-t)
            optimum=a*j*C/1000+C*log1p(exp(-a))
            assert abs(optimum-C*H)<1e-12
            for b in (0,.01,.5,1,2,6,9,100):
                assert optimum <= b*j*C/1000+C*log1p(exp(-b))+1e-12
            tests+=1
    # In the unrestricted case, the cost of the large multipliers
    # remains absorbable for all sufficiently small fixed eta.
    assert log(2)/(.75*(1-2/32))<1
    print(tests,'entropy minimizers including the endpoint limits')


if __name__=='__main__':
    cyclotomic()
    strip()
    interpolation()
    entropy()
