"""Independent exact checks for Chapter 25, Parts IV through VI.

Run with Python 3. Uses finite counts and rational identities only.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def divisors(n):
    return sorted({v for d in range(1, isqrt(n)+1) if n % d == 0
                   for v in (d, n//d)})


def shell(x):
    return [(a,b,2**a*3**b) for a,b in product(range(1, (x*x).bit_length()), repeat=2)
            if x < 2**a*3**b < x*x]


def periods():
    qs = 3, 5, 7, 13, 17, 241
    c = 271129
    assert prime(c) and prime(c+4*prod(qs))
    cover = [[q for q in qs if (c*2**n+1)%q == 0] for n in range(1,25)]
    assert Counter(map(len,cover)) == {1:16,2:8}
    assert [next(n for n in range(1,25) if 2**n%q == 1) for q in qs] == [2,4,3,12,8,24]
    assert sum(prime(c*2**n+1) for n in range(1,13) for c in range(1,2**n,2)) == 596
    assert sum(not any(gcd(16*(2*(j+u)+1)+1,15015)==1 for j in range(8))
               for u in range(15015)) == 14
    sites = shell(10)
    additive = Counter(sum(gcd(v+1+u,35)==1 for a,b,v in sites) for u in range(35))
    lattice = Counter(sum(gcd(v*2**h*3**j+1,35)==1 for a,b,v in sites)
                      for h,j in product(range(12),repeat=2))
    assert [additive[i] for i in range(3,9)] == [1,3,16,9,5,1]
    assert [lattice[i] for i in range(3,9)] == [6,18,90,30,0,0]
    assert Q(sum(i*i*n for i,n in additive.items()),35) == Q(218,7)
    assert Counter(gcd(u[2]-v[2],35) for u,v in combinations(sites,2)) == {1:21,5:4,7:3}
    # Complete exponent periods versus a finite shell. Check (114) directly.
    group = {2**h*3**j%35 for h,j in product(range(12),repeat=2)}
    w = [Q(35*sum(gcd(v+1+u,35)==1 for v in group),24*len(group)) for u in range(35)]
    y = [Q(35*sum(gcd(v+1+u,35)==1 for _,_,v in sites),24*len(sites)) for u in range(35)]
    assert sum(w)==sum(y)==35 and sum(a*(b-a) for a,b in zip(w,y))==0
    assert (len(shell(30)),sum(prime(v+1) for _,_,v in shell(30)))==(19,10)
    # Condition each prime on at most one hit. Sum independent subset weights.
    for n in range(1,5):
        ones = (1<<n)-1
        exact = Counter({0:1})
        cond = Counter({0:Q(1)})
        for q in (5,7,11):
            odds = Q(1,q-n+1)
            raw = {s:odds**bin(s).count('1')*(1-odds)**(n-bin(s).count('1'))
                   for s in range(1<<n) if s & (s-1)==0}
            total = sum(raw.values())
            assert all(p/total == Q(1 if s else q-n,q) for s,p in raw.items())
            nxt, nxt_cond = Counter(), Counter()
            for s,p in raw.items():
                for seen, mass in cond.items():
                    nxt_cond[seen|s] += mass*p/total
            for u in range(q):
                s = sum(1<<i for i in range(n) if (u+i)%q==0)
                for seen, count in exact.items():
                    nxt[seen|s] += count
            exact,cond=nxt,nxt_cond
            if n==2 and q==7:
                assert cond[ones]==Q(2,35)
        assert all(Q(count,385)==cond[s] for s,count in exact.items())
    # Cyclic convolution for a triple, retaining every translated start.
    period = 30030
    sites = [all(gcd(n+d,period)==1 for d in (0,2,6)) for n in range(period)]
    assert sum(sites)==640 and sum(sites[14:164])==4
    xs = sites+sites[:150]
    assert sum(not any(xs[n:n+150]) for n in range(period))==270
    print("IV: 24 exponent classes, 4095 Proth sites, two Pierpont laws, four conditional products, 30030 translates")


def mirrors():
    def row(a,n,x):
        f=Q(a,n)-Q(1,x)
        A,B=f.numerator,f.denominator
        ds=divisors(B)
        expected=Counter()
        for u,v in product(ds,repeat=2):
            if (u+v)%A==0:
                t=(u+v)//A
                expected[t*(B//v),t*(B//u)]+=1
        # A first denominator y <= z has y <= 2B/A. Recover both orders.
        actual=set()
        for y in range(B//A+1,2*B//A+1):
            z,rem=divmod(B*y,A*y-B)
            if not rem:
                actual.update([(y,z),(z,y)])
        assert actual==set(expected)
        assert len(actual)==sum((d+B)%A==0 for d in divisors(B*B))
        for (y,z),count in expected.items():
            ratio=Q(y,z)
            assert len(divisors(B//(ratio.numerator*ratio.denominator)))==count
        return sum(expected.values()),len(actual)
    assert row(4,73,20)==(24,8) and row(5,61,14)==(10,6)
    count=0
    for a in (4,5):
        for n in range(2,81):
            rows={x:row(a,n,x) for x in range(n//a+1,3*n//a+1)}
            count+=len(rows)
            assert any(k for j,k in rows.values())
            if a==4 and n==73:
                assert [x for x,(j,k) in rows.items() if k]==[20,21,22]
    for a,prob in [(4,Q(1053,2048)),(5,Q(425,1536))]:
        assert prob==prod(1-Q(sum(b%a==a-1 for b in divisors(q+1)),q-1)
                          for q in range(2,30) if prime(q) and a%q)
    assert {(u%4,u%6,u%9) for u in range(36) if all(u%m in (1,m-1) for m in (4,6,9))}=={
        (x%4,y%6,y%9) for x,y in product((-1,1), repeat=2)}
    print("V:",count,"unit-fraction rows, two input prices and four compatible sign vectors")


def cubes():
    for q in (5,7,11,13,17,19,23,29,31,37):
        triples=list(product(range(q),repeat=3))
        scores=[sum(x**3 for x in row)%q for row in triples]
        sizes=Counter(scores)
        roots=Counter(x**3%q for x in range(q))
        if q%3==2:
            assert set(sizes.values())=={q*q}
        else:
            t=Q(q*(sizes[0]-q*q),q-1)
            assert t*t<=4*q**3
            assert all(sizes[n]==q*q+3*q*(roots[n]-1)+((q if n==0 else 0)-1)*t/q
                       for n in range(q))
        surface=[p for p,v in zip(triples,scores) if v==3]
        if q==13:
            diffs=Counter(tuple((x-y)%q for x,y in zip(p,r)) for p,r in product(surface,repeat=2) if p!=r)
            assert max(diffs.values())==27
            for z in (2,5):
                assert (5,0,z) in surface and (4,12,z+6) in surface
        if q==37:
            shifts=Counter(tuple((x-y)%q for x,y in zip(p,r)) for p in surface
                           for r in product((-2,1),repeat=3) if r!=(1,1,1))
            frequencies=Counter(shifts.values())
            frequencies[0]=q**3-len(shifts)
            assert frequencies=={0:42631,1:7167,2:852,4:3}
    print("V: all targets at ten primes, 2196 nonzero displacements at 13, 50653 shifts at 37")


def indices():
    f=[0,1]
    for i in range(2,212):
        f.append(f[-1]+f[-2])
    for p in (11,13):
        N=2**p-1
        rows=[]
        for a in range(2*p+1,isqrt(N)+1,2*p):
            if gcd(a,21)==1:
                b=next(b for b in range(a,a+2*p*21,2*p) if (a*b-N)%21==0)
                rows.append((a,b,N//a))
        assert rows=={11:[(23,89,89)],13:[(53,443,154),(79,235,103)]}[p]
    assert isqrt(f[211])%422==0
    for p in (19,31,37):
        N=f[p]
        ds={q for q in divisors(N) if q*q<=N and prime(q)}
        advance={q for q in range(2,isqrt(N)+1) if prime(q) and q%(2*p) in (1,2*p-1)}
        filtered={q for q in advance if q%4==1 and ((q%5 in (1,4))==(q%p==1))}
        assert ds<=filtered
        if p==37:
            assert (len(advance),len(filtered),ds)==(34,12,{73,149,2221})
    phases={(p,q):(-f[p]*pow(2*p,-1,q))%q for p in (29,43) for q in (59,173,257)}
    assert list(phases.values())==[44,127,160,8,66,168]
    for limits,result in [(False,487),(True,485)]:
        total=0
        for a,b in product(range(59),range(257)):
            if limits and (a==8 or b==160):
                continue
            total+=173 if a==44 and b==168 else int(a==44 or b==168)
        assert total==result
    # Compute D_j by removing all strict divisors. No prime search is involved.
    D={}
    for n in range(1,121):
        d=divisors(n)
        D[n],rem=divmod(2**n-1,prod(D[j] for j in d if j<n))
        assert rem==0 and D[n]>0
        assert prod(D[j] for j in d)==2**n-1
    assert [D[j] for j in (2,3,6)]==[3,7,3]
    print("VI: two cofactor faces, Fibonacci signs, both matching counts, 120 multiplicative targets")


if __name__=="__main__":
    periods()
    mirrors()
    cubes()
    indices()
