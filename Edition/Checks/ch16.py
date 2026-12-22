"""Independent small finite checks for Chapter 16. Python 3.9+, no dependencies."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, prod
from collections import defaultdict, Counter


def parts(n, m):
    if m == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for rest in parts(n-i,m-1):
                yield (i,)+rest


def sq(n,m):
    a,r = divmod(n,m)
    return (m-r)*a*a+r*(a+1)**2


def slice_cost():
    cases = 0
    for m in range(2,6):
        for k in range(1,4):
            for n in range(k*m,k*m+6):
                floor = sq(n,m)
                best = [10**9]*m
                for row in parts(n,m):
                    h = sum(t<k for t in row)
                    best[h] = min(best[h],sum(t*t for t in row)-floor)
                z = n-m*(k-1)
                costs = [sq(z,m-i)-sq(z,m-i+1) for i in range(1,m)]
                assert costs == sorted(costs)
                assert best == [sum(costs[:i]) for i in range(m)]
                cases += 1
    # Compare joint integer tables against sorted marginal costs.
    for m,k in [(3,2),(4,2),(3,3)]:
        n1,n2 = k*m,k*m+2
        scores = []
        prices = []
        for n in (n1,n2):
            z = n-m*(k-1)
            prices.extend(sq(z,m-i)-sq(z,m-i+1) for i in range(1,m))
            scores.append({(sum(x<k for x in t),sum(x*x for x in t)-sq(n,m)) for t in parts(n,m)})
        for h in range(2*m-1):
            best = min(a+b for (u,a),(v,b) in product(*scores) if u+v>=h)
            assert best == sum(sorted(prices)[:h])
            cases += 1
    return cases


def row_repair():
    cases = 0
    for m in (2,3,4):
        for c in product(range(3),repeat=m):
            if not any(c):
                continue
            for n in range(1,6):
                admissible = [v for v in parts(n,m) if all(ci or not vi for ci,vi in zip(c,v))]
                for target in parts(n,m):
                    costs = [(sum(max(0,x-y) for x,y in zip(p,c)),
                              sum(max(0,x-y) for x,y in zip(target,p))) for p in admissible]
                    loss = sum(x for x,y in zip(target,c) if not y)
                    baseline = sum(max(0,x-y) for x,y in zip(target,c))
                    for error in range(n+1):
                        val = min((a for a,b in costs if b<=error),default=None)
                        pred = None if error<loss else max(0,n-sum(c),baseline-error)
                        assert pred == val
                        cases += 1
    return cases


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,p))]


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def covers():
    cases = 0
    for R in range(1,101):
        units = {u for u in range(R) if gcd(u,R)==1}
        H = {1%R}
        ext = []
        for p in primes(R):
            if gcd(p,R)>1 or p%R in H:
                continue
            a = p%R
            step = 1
            while a not in H:
                a = a*p%R
                step += 1
            H = {h*pow(p,i,R)%R for h in H for i in range(step)}
            ext.append((p,step))
        assert H==units
        div = divisors(R)
        threshold = sum((F(1,len(div))-F(sum(gcd(x,R)==d for x in range(R)),R))
                        for d in div if R>len(div)*sum(gcd(x,R)==d for x in range(R)))
        for k in [1,2,3]:
            # Generate every divisor by its actual exponent vector.
            a = div[:]
            for p,l in ext+[(101,k)]:
                a = [x*p**i for x in a for i in range(l)]
            counts = Counter(x%R for x in a)
            assert len(a)==len(set(a))==k*len(div)*len(units)
            assert min(counts[x] for x in range(R))==k
            assert sum(abs(F(counts[x],len(a))-F(1,R)) for x in range(R))/2==threshold
            cases += 1
    assert Counter(d%5 for d in divisors(80))==Counter({0:5,1:2,2:1,3:1,4:1})
    return cases


def reciprocal():
    cases = 0
    for D in range(2,251):
        ds = divisors(D)
        for R in [m for m in ds if m>1]:
            phi = sum(gcd(j,R)==1 for j in range(R))
            mu = [F(0)]*R
            for t in ds:
                mu[t%R] += F(1,t)
            total = sum(mu)
            mu = [x/total for x in mu]
            unit = sum(x for j,x in enumerate(mu) if gcd(j,R)==1)
            prediction = F(phi,R)
            for p in primes(R):
                if R%p:
                    continue
                a = p
                while D%a==0:
                    a *= p
                prediction /= 1-F(1,a)
            assert unit==prediction and unit>F(phi,R)
            tv = sum(abs(x-F(1,R)) for x in mu)/2
            assert tv>=unit-F(phi,R)
            if R==2:
                assert tv==unit-F(1,2)
            cases += 1
    return cases


def budget(q):
    # The 27 templates use exact powers reduced only after clearing the denominator.
    results = []
    for j in range(9):
        x = (2*((16*4**(3*j)-1)//3)-1)//3
        for w in range(27):
            if x%9==7:
                I = [-1]*q
                for i in range(q):
                    v = (pow(4,27*i,81*q)-1)//81
                    I[-64*4**w*v%q] = i
                assert sorted(I)==list(range(q))
                a = max(min(I[y],I[y-1]) for y in range(q))
                b = min(max(I[(y+2*i)%q] for i in range((q+1)//2)) for y in range(q))
                results.append(tuple(3*j+w+27*t for t in (a,b,q-1)))
            x = 4*x+1
    assert len({a%27 for a,b,c in results})==len(results)==27
    return tuple(map(min,zip(*results)))


def scan(q):
    # Enumerate physical waits and all horizontal locations directly.
    # Work modulo 27q before A and 9q afterwards, so no inverse division is used.
    v = [5]
    answers = [None]*3
    for T in range(27*q+1):
        while len(v)<=T:
            v.append((4*v[-1]+1)%(27*q))
        if T==0:
            parents = []
        parents = [(4*x+1)%(9*q) for x in parents]
        if T%3==0:
            parents.append(((2*v[T]-1)//3)%(9*q))
        starts = set()
        for x in parents:
            if x%9!=7:
                continue
            odd = x if x%2 else x+9*q
            starts.add((25+64*((odd-7)//18))%q)
        if all(y in starts or (y-1)%q in starts for y in range(q)):
            if answers[0] is None:
                answers[0]=T
            if answers[1] is None and any(all((y+2*i)%q in starts for i in range((q+1)//2)) for y in starts):
                answers[1]=T
        if len(starts)==q:
            answers[2]=T
            break
    return tuple(answers)


def cuts():
    # Keep every achievable (population, hits) pair by combining actual child trees.
    cases = 0
    for bs in [(2,2),(2,3),(3,2),(3,3),(2,2,2)]:
        d=len(bs)
        for m in range(2,6):
            q=[prod(bs[i:])//m for i in range(d+1)]
            for target in range(m):
                n0=sum(x%m==target for x in range(prod(bs)))
                for caps in product(*(range(b+1) for b in bs)):
                    for gs in [(100,)*d,(1,)*d,tuple(range(1,d+1))]:
                        live={(0,)}
                        for b,cap,G in zip(bs,caps,gs):
                            children=set()
                            for parents in live:
                                options=[[h for r in range(b-cap,b+1)
                                          for h in combinations(range(b*z,b*z+b),r)] for z in parents]
                                for selected in product(*options):
                                    flat=sum(selected,())
                                    if b*len(parents)-len(flat)<=G and flat:
                                        children.add(flat)
                            live=children
                        obs=defaultdict(set)
                        for row in live:
                            obs[len(row)].add(sum(x%m==target for x in row))
                        sets=[{1}]
                        for b,c,G in zip(bs,caps,gs):
                            sets.append({p*b-r for p in sets[-1] for r in range(min(c*p,G)+1) if p*b>r})
                        assert sets[-1]==set(obs)
                        for n in obs:
                            path=[n]
                            for i in reversed(range(d)):
                                y=path[-1]
                                path.append(max(x for x in sets[i] if 0<=bs[i]*x-y<=min(caps[i]*x,gs[i])))
                            lo,hi=limits(bs,list(reversed(path)),q,n0)
                            assert obs[n]==set(range(lo,hi+1))
                        P=[1]
                        for b,c,G in zip(bs,caps,gs):
                            x=P[-1]
                            P.append(max(1,b*x-min(c*x,G)))
                        lo,hi=limits(bs,P,q,n0)
                        ratios=[F(v,n) for n,vals in obs.items() for v in vals]
                        assert min(ratios)==F(lo,P[-1]) and max(ratios)==F(hi,P[-1])
                        cases+=1
    return cases


def limits(bs,P,q,n0):
    lo=hi=n0
    for b,x,y,u in zip(bs,P,P[1:],q[1:]):
        r=b*x-y
        lo=max(u*y,lo-(u+1)*r)
        hi=min((u+1)*y,hi-u*r)
    return lo,hi


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    for test in (slice_cost,row_repair,covers,reciprocal,cuts):
        print(test.__name__,test())
    for q in (3,9,27,81,243):
        values=budget(q)
        print("waits",q,values)
        assert values==scan(q)
