"""Exact finite checks for Scans.md. No sampling or asymptotic inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm


def scans():
    P = 210
    marks = {x for x in range(P) if gcd(x*x-1, P) == 1}
    assert sorted(marks) == [0,12,18,30,42,60,72,102,108,138,150,168,180,192,198]
    V = {x for x in range(P) if all((t+x) % P not in marks for t in range(73,91))}
    assert V == set(range(12)) | set(range(36,48))
    overlap = [sum((u+h) % P in V for u in V) for h in range(P)]
    assert sum(overlap) == len(V)**2
    assert (overlap[6],overlap[12],overlap[36]) == (12,0,12)
    lengths = Counter()
    best = []
    for h in range(P):
        x = (h+105) % P - 105
        j = overlap[h]
        assert j == sum(max(12-abs(x-y),0) for y in (0,0,-36,36))
        # Count all eight ordered configurations before exchanging two probes.
        law = Counter(tuple(int((u+k*h) % P in V) for k in range(3)) for u in range(P))
        changes = sum(abs(law[a,b,c]-law[b,a,c]) for a,b,c in product(range(2),repeat=3))
        assert changes == 4*abs(j-overlap[2*h % P])
        if h and j:
            assert j > overlap[2*h % P]
        p,b = F(len(V),P),F(j,P)
        if b < p*p:
            for n in range(2,31):
                mu = n*p
                t = int(mu)
                lo = (t+1-mu)*t*(t-1)+(mu-t)*t*(t+1)
                if n*(n-1)*b < lo:
                    assert n-1 == {0:8,1:11,2:28}[j]
                    break
            else:
                raise AssertionError(h)
        else:
            assert (p*p/b)*(b/p) == p and (p*p/b)*(b/p)**2 == b
        if not h:
            continue
        r = 1
        while not overlap[r*h % P]:
            r += 1
        if r == 8:
            best.append(h)
        assert r <= 8
        if h <= 105:
            lengths[r] += 1
    assert best == [74,136]
    assert [sum(v for r,v in lengths.items() if r >= n) for n in range(2,9)] == [71,43,25,12,5,3,1]


def weights():
    seen = 0
    for p in range(1,7):
        laws = []
        for w in product(range(3),repeat=p):
            mass = sum(w)
            if not mass:
                continue
            rise = sum(max(t-w[i-1],0) for i,t in enumerate(w))
            defects = [sum(abs(t-w[(b-i) % p]) for i,t in enumerate(w)) for b in range(p)]
            assert 2*rise <= min(t+defects[i-1] for i,t in enumerate(defects))
            laws.append((w,mass,rise))
        for mask in range(1,1 << p):
            sites = [i for i in range(p) if (mask >> i) & 1]
            g = max(b-a for a,b in zip(sites,sites[1:]+[sites[0]+p]))
            for w,mass,rise in laws:
                passed = sum(w[i] for i in sites)
                assert g*passed >= mass-(g-1)*rise
                seen += 1
    # Exhaust distinct classes on moduli 2 through 8, including non-coprime lists.
    classes = [(n,r) for n in range(2,9) for r in range(n)]
    extremal = []
    for R in range(1,4):
        count = 0
        for tests in combinations(classes,R):
            P = lcm(*(n for n,_ in tests))
            passed = [x for x in range(P) if all(x % n != r for n,r in tests)]
            if not passed:
                continue
            D = 1
            for u in Counter(n for n,_ in tests).values():
                D *= 1+u
            g = max(b-a for a,b in zip(passed,passed[1:]+[passed[0]+P]))
            assert g <= D <= 2**R
            if len(passed)*2**R == P:
                s = passed[0]
                assert set(tests) == {(2**(i+1),(s+2**i) % 2**(i+1)) for i in range(R)}
                count += 1
        extremal.append(count)
    assert extremal == [2,4,8]
    return seen


def price(C,requests):
    """Three independent procedures for the same price, on integral data."""
    n = len(C)
    edges = [(j,j+1,0) for j in range(n)]+[(j+1,j,-c) for j,c in enumerate(C)]+list(requests)
    d = [0]+[-sum(C)-1]*n
    for _ in range(n):
        old = d.copy()
        for u,v,w in edges:
            d[v] = max(d[v],old[u]+w)
    assert all(d[v] >= d[u]+w for u,v,w in edges)
    dual = 0
    for k in range(1,len(requests)+1):
        for A in combinations(requests,k):
            copies = [sum(l <= j < r for l,r,_ in A) for j in range(n)]
            loss = sum(c*max(q-1,0) for c,q in zip(C,copies))
            dual = max(dual,sum(b for _,_,b in A)-loss)
    direct = min(sum(t) for t in product(*(range(c+1) for c in C))
                 if all(sum(t[l:r]) >= b for l,r,b in requests))
    assert d[n] == dual == direct


def capacities():
    count = 0
    for n in range(1,5):
        for C in product((1,2),repeat=n):
            options = [(l,r,b) for l,r in combinations(range(n+1),2)
                       for b in range(1,sum(C[l:r])+1)]
            for requests in combinations(options,3):
                price(C,requests)
                count += 1
    return count


def completions():
    count = 0
    for a,b,c in ((2,3,5),(3,2,4),(2,5,2),(4,2,2)):
        for t in range(b*c+1):
            best = [0]*(a*b+1)
            for mask in range(1 << (a*b)):
                sizes = [sum((mask >> (i*b+j)) & 1 for j in range(b)) for i in range(a)]
                s = sum(sizes)
                best[s] = max(best[s],sum(min(t,c*k) for k in sizes))
            for s,exact in enumerate(best):
                u,v = divmod(s,a)
                assert exact == (a-v)*min(u*c,t)+v*min((u+1)*c,t)
                allowed = min(c*s,a*t,s*t)
                assert exact <= allowed
                if (a,b,c,s,t) == (2,3,5,3,7):
                    assert (exact,allowed) == (12,14)
                if (a,b,c,s,t) == (2,3,5,1,2):
                    assert (exact,allowed) == (2,2)
                count += 1
    return count


def extra_band():
    d,a,e = F(2343,10000),F(100,427),F(179,1000)
    assert 0 < e < a < d
    assert 1-d-e/a == F(137,100000)
    loss = 2*F(1680,1000)*(a/e)**2*(d/a-1)
    assert loss == F(2212800,834571927) < F(27,10000)
    assert F(3,1000)-loss > F(3,10000)
    for a,h,lo,hi,limit in [
        (F(15,64),F(1,2**21),180,60,F(196875,16798711808)),
        (F(400,1707),F(1,2**25),10010,10002,F(109375,149351047168))]:
        assert 0 < e < a < a+h < 1-F(427,100)*e
        assert F(336,100)*a*h/e**2 == limit < F(lo-hi,10**7)


def endpoints():
    primes = [p for p in range(2,1001) if all(p % q for q in range(2,isqrt(p)+1))]
    for p in primes:
        Y = 1 << (p-1).bit_length()
        for sign in (-1,1):
            terms = [k*Y+sign for k in range(1,p+1,2) if p < k*Y+sign < p*p]
            assert len(terms) >= p//4
            if p == 17:
                assert len(terms) == (4 if sign == 1 else 5)
            if p <= 101:
                for q in primes[1:]:
                    if q > p:
                        break
                    assert len({x % q for x in terms}-{0}) >= min(q-1,p//4-1)
        shape = {2**a*3**b+1 for a in range((p*p).bit_length())
                 for b in range((p*p).bit_length()) if p < 2**a*3**b+1 < p*p}
        if p == 2:
            assert shape == {3}
        else:
            assert all(t % 2 == 1 or t % 3 == 1 for t in shape)
            assert all(len({t % q for t in shape}) > 1 for q in primes if q <= p)
    return len(primes)


if __name__ == '__main__':
    scans()
    extra_band()
    print('PASS | 210 shifts,',weights(),'weighted masks,',capacities(),'capacity systems,',
          completions(),'integer caps,',endpoints(),'prime endpoints and exact band constants.')
