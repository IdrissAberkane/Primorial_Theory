"""Finite cross-checks for the planning addendum in Session 026.1."""
from collections import Counter
from itertools import product
from math import gcd, isqrt, lcm, prod


def prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))


def divisors(n):
    low = [d for d in range(1, isqrt(n)+1) if n%d==0]
    return low + [n//d for d in reversed(low) if d*d<n]


def prime_coefficient():
    k = 271129
    cover = [(3,2,1), (5,4,0), (7,3,2), (13,12,6), (17,8,6), (241,24,10)]
    assert prime(k)
    for q,m,r in cover:
        assert prime(q) and q<k and pow(2,m,q)==1 and (k*pow(2,r,q)+1)%q==0
    period = lcm(*(m for q,m,r in cover))
    assert period == 24
    assert all(any(n%m==r for q,m,r in cover) for n in range(period))
    print("Sierpinski | prime coefficient, divisors, period",k,len(cover),period)


def reduced(a,n,x):
    r = a*x-n
    g = gcd(r,n*x)
    return r//g,n*x//g


def mirror(a,n,x):
    A,B = reduced(a,n,x)
    histogram = Counter()
    reps = {}
    for d in divisors(B):
        histogram[d%A] += 1
        reps[d%A] = d
    common = set(histogram) & {-r%A for r in histogram}
    if not common:
        assert A>2
        return histogram,None
    r = min(common)
    u,v = reps[r],reps[-r%A]
    t = (u+v)//A
    y,z = B//v*t,B//u*t
    assert y>0 and z>0 and n*(x*y+x*z+y*z)==a*x*y*z
    return histogram,(x,y,z)


def direct(A,B):
    # The smaller of the two remaining denominators lies in (B/A,2B/A].
    for y in range(B//A+1, 2*B//A+1):
        if B*y%(A*y-B)==0:
            return True
    return False


def rows():
    tested = hits = trivial = 0
    for a,n in product((4,5),range(2,201)):
        any_hit = False
        for x in range(n//a+1,3*n//a+1):
            A,B = reduced(a,n,x)
            hist,triple = mirror(a,n,x)
            found = triple is not None
            assert found == direct(A,B)
            assert found == (sum(min(c,hist[-r%A]) for r,c in hist.items())>0)
            assert found or A>2
            assert found or 2*len(hist)<=sum(gcd(i,A)==1 for i in range(A))
            tested += 1
            trivial += A<=2
            hits += found
            any_hit |= found
        assert any_hit
    print("Direct two-denominator test | rows, hits, trivial moduli",tested,hits,trivial)
    for a,n,x0,x,u,v in [(4,73,19,20,2,5),(5,61,13,14,2,7)]:
        assert mirror(a,n,x0)[1] is None
        A,B = reduced(a,n,x)
        assert B%u==B%v==(u+v)%A==0
        y,z = B//v*((u+v)//A),B//u*((u+v)//A)
        assert n*(x*y+x*z+y*z)==a*x*y*z
        print("Mirror | a,n,x,y,z and unit counts",a,n,x,y,z,
              [mirror(a,n,x)[0][r] for r in range(A) if gcd(r,A)==1])


def input_tests():
    P = [p for p in range(2,801) if prime(p)]
    count = others = contained = 0
    for a in [4,5]:
        for p in P:
            if p<=a:
                continue
            if p%a!=1:
                assert mirror(a,p,p//a+1)[1]
                others += 1
                continue
            b = a-1
            x = (p+b)//a
            factors = [q for q in P if (p*x)%q==0]
            assert (mirror(a,p,x)[1] is None)==all(q%b==1 for q in factors)
            for q in P:
                if q>=p or a%q==0:
                    continue
                menu = [m for m in divisors(q+1) if m%a==a-1]
                assert len({m%q for m in menu})==len(menu)
                assert all(m%q for m in menu)
                count += len(menu)
                for m in menu:
                    if (p+m)%q:
                        continue
                    u = (p+m)//a
                    assert reduced(a,p,u)==(m,p*u)
                    assert u%q==0 and mirror(a,p,u)[1]
                    contained += 1
    print("Input | other prime classes, menu entries, resulting witnesses",others,count,contained)


def separated_rows():
    # Test the lcm construction on prime inputs. Failure is not assumed.
    count = 0
    for m in range(5,14):
        L = lcm(*range(1,m+1))
        for a in (4,5):
            n = m*L+1
            while not prime(n):
                n += a
            assert n%a==1 and n>m*L
            seen = 1
            for i in range(1,m+1):
                A = i*L-1
                x = (n+A)//a
                assert n<a*x<=3*n and reduced(a,n,x)==(A,n*x)
                assert gcd(A,seen)==1
                seen *= A
                count += 1
    print("Coprime rows | valid trial moduli",count)


def flip_test():
    # Use three disjoint failed rows and act by single CRT multipliers.
    # This is a sample of failed rows, not a counterexample.
    for a,p in ((4,73),(5,61)):
        sample = []
        for x in range(p//a+1,3*p//a+1):
            A,B = reduced(a,p,x)
            hist,witness = mirror(a,p,x)
            if witness is None and all(gcd(A,m)==1 for m,_ in sample):
                sample.append((A,tuple(hist)))
            if len(sample)==3:
                break
        assert len(sample)==3
        M = prod(m for m,_ in sample)
        def crt(values):
            return sum(r*(M//m)*pow(M//m,-1,m)
                       for r,(m,_) in zip(values,sample))%M
        S = {crt(t) for t in product(*(s for m,s in sample))}
        seen = set()
        for signs in product([-1,1],repeat=3):
            c = crt(signs)
            assert c*c%M==1
            image = {c*d%M for d in S}
            assert len(image)==len(S) and seen.isdisjoint(image)
            seen.update(image)
        assert len(seen)==8*len(S)
        print("CRT | a,p,moduli,base size,union",a,p,[m for m,_ in sample],len(S),len(seen))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled.")
    prime_coefficient()
    rows()
    input_tests()
    flip_test()
    separated_rows()
