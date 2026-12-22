"""Independent finite tests for discrepancy in a sieve of dimension one."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, factorial, gcd, lcm, prod


def phase_laws():
    # Test the original integers, without reducing the start first.
    end = []
    for mode, period, expected, locked in [
        (0, 30030, [768,7848,14868,6168,378], [112,924,1254,524,189]),
        (1, 30030, [754,8807,14283,5558,628], [256,1278,945,484,40]),
        (2, 2210, [4,246,1176,784,0], [0,24,120,77,0])
    ]:
        counts = []
        for u in range(period):
            def value(n):
                return (n + u, n + u*u, (n + u)**2+1)[mode]
            counts.append(sum(gcd(value(n), period)==1 for n in range(10,20)))
        assert [counts.count(i) for i in range(5)] == expected
        assert [counts[::10].count(i) for i in range(5)] == locked
        assert sum(counts) == [57600,56559,4950][mode]
        assert counts[0] == [2,2,3][mode]
        assert sum(expected) == period
        if mode == 2:
            assert [u for u,x in enumerate(counts) if x==0] == [835,836,1345,1346]
        end.append(period)
    return sum(end)


def selberg():
    # Full-period mean by direct summation versus the diagonalized square.
    cases = 0
    for sizes in product(range(2), range(3), range(3), range(3)):
        nu = {q:n for q,n in zip([2,3,5,7],sizes) if n}
        mod = prod(nu)
        primes = tuple(nu)
        taboo = {q:{(3*j+1)%q for j in range(nu[q])} for q in primes}
        if 3 in nu:
            taboo[3]=set(range(nu[3]))
        div = {prod(s):s for k in range(len(nu)+1) for s in combinations(primes,k)}
        votes = {d:prod(nu[q] for q in div[d]) for d in div}
        g = {d:F(votes[d], prod(q-nu[q] for q in div[d])) for d in div}
        sign = {d:(-1)**len(div[d]) for d in div}
        for y in [1,2,3,5,6,7,10,14,30,35]:
            D = [d for d in div if d<=y]
            G = sum(g[d] for d in D)
            a = {d:F(votes[d],d) for d in div}
            lam = {d:sum(sign[k//d]*sign[k]*g[k] for k in D if not k%d)/G/a[d]
                   for d in D}
            assert lam[1]==1
            assert sum(lam[d]*lam[e]*a[lcm(d,e)] for d,e in product(D,repeat=2))==1/G
            v = []
            for n in range(mod):
                h = prod(q for q in primes if n%q in taboo[q])
                score = sum(lam[d] for d in D if not h%d)**2
                assert score>=int(h==1)
                v.append(score)
            assert sum(v)==mod/G
            norm = sum(abs(lam[d])*votes[d] for d in D)
            assert norm*G<=sum(d*g[d]*g[m] for d,m in product(D,repeat=2) if d*m<=y)
            for x in [F(19,3), F(100), F(22,5), F(577,2)]:
                start=F(-11,7)
                actual=sum(v[i%mod] for i in range(ceil(start),ceil(start+x)))
                assert abs(actual-x/G)<=norm**2
                cases+=1
    return cases


def subdivision():
    # Verify the prime endpoints, arbitrary nonintegral cuts and affine pullbacks.
    tested=0
    for off in range(4):
        menu={q:{(i+off*off)%q for i in range(1+((q+off)%2))} for q in [2,3,5,7,11,13]}
        menu[2]={off%2}
        def count(a,x,z):
            return sum(all(i%q not in m for q,m in menu.items() if q<z)
                       for i in range(ceil(a),ceil(a+x)))
        for y,z in combinations([2,3,5,6,7,12,13,14],2):
            for a,x in product([F(-18,5),F(2),F(7,3)], [F(21),F(17,2),F(103,3)]):
                child=0
                for q,m in menu.items():
                    if not y<=q<z:continue
                    for b in m:
                        pulled={p:{(r-b)*pow(q,-1,p)%p for r in v}
                                for p,v in menu.items() if p<q}
                        child+=sum(all(i%p not in v for p,v in pulled.items())
                                   for i in range(ceil((a-b)/q),ceil((a+x-b)/q)))
                assert count(a,x,z)==count(a,x,y)-child
                tested+=1
    return tested


def constants():
    # Upper bounds on exp via Taylor and a geometric majorant.
    def ub(x):
        return sum(x**j/factorial(j) for j in range(8))+x**8/factorial(8)/(1-x/9)
    assert ub(F(1))<F(11,4)
    assert ub(F(3,5))<F(11,6)
    assert (F(15,13)-F(13,15))/2<F(25,169)
    assert F(11,6)*F(90,169)<F(49,50)
    # Independent interval enclosure of the contraction on 2 <= a <= 3.
    high=F(0)
    for i in range(1000):
        a=F(2000+i,1000)
        # log(3/a) = 2 atanh(t), 0 <= t <= 1/5.
        t=(3-a)/(3+a)
        bound=2*(t+t**3/3+t**5/(5*(1-t*t)))
        high=max(high,ub(a+F(1,1000)-2)*(bound+1/a))
    assert high<F(97,100)
    return "1000 intervals"


def prime_band():
    total=0
    for p,y,h in [(13,7,9),(11,5,8),(7,3,7)]:
        primes=[q for q in [2,3,5,7,11,13] if y<q<=p]
        for mask in range(1,1<<h):
            E=[i for i in range(h) if mask>>i&1]
            m=len(E)
            high=low=energy=0
            for q in primes:
                v=Counter(n%q for n in E)
                high+=F(sum(q*v[r]>2*m for r in range(q)),q)
                low+=F(sum(2*q*v[r]<m for r in range(q)),q)
                energy+=q*sum(z*z for z in v.values())-m*m
            assert (4*high+low)*m*m<=4*energy<=4*(p*p+7*h)*m
            total+=1
    return total


if __name__=="__main__":
    for check in (phase_laws,selberg,subdivision,constants,prime_band):
        print("SIEVE", check.__name__, check())
