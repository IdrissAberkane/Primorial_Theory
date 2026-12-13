"""Finite tests for ordered spin prices, without probability or random draws."""
from itertools import product, accumulate, groupby
from math import isqrt, sqrt


def check(ok):
    if not ok:
        raise ArithmeticError("ordered prices check failed")


def spin(n, q):
    r = n % q
    return (0 if not r else (1 if 2*r < q else -1))


def gains(word, budget):
    # Recurrence on the last sign and number of blocks with unused budget allowed.
    pos, neg = [0]*budget, [0]*budget
    for v in word:
        pos, neg = ([v+(max(pos[k],neg[k-1]) if k else pos[k]) for k in range(budget)],
                    [-v+(max(neg[k],pos[k-1]) if k else neg[k]) for k in range(budget)])
    return list(map(max,pos,neg))


def by_cuts(word):
    prefix = [0]+list(accumulate(word))
    n = len(word)
    ans = [0]*n
    for cuts in product([0,1],repeat=n-1):
        ends = [0]+[i for i in range(1,n) if cuts[i-1]]+[n]
        val = sum(abs(prefix[j]-prefix[i]) for i,j in zip(ends,ends[1:]))
        ans[sum(cuts)] = max(ans[sum(cuts)],val)
    return list(accumulate(ans,max))


count = 0
for k in range(1,8):
    for w in product([-1,0,1],repeat=k):
        g = gains(w,k)
        runs = len(list(groupby(filter(bool,w))))
        check(g == by_cuts(w))
        check(g.index(sum(map(abs,w)))+1 == max(1,runs))
        count += 1
primes = [q for q in range(3,44,2) if all(q%d for d in range(2,isqrt(q)+1))]
row = [spin(1000,q) for q in primes if q*q <= 1000]
check(gains(row,3) == by_cuts(row)[:3] == [1,7,9])
cases = 0
for q in primes:
    h = (q-1)//2
    for a in range(q):
        for length in range(3*q+1):
            w = [spin(n,q) for n in range(a,a+length)]
            m = sum(map(abs,w))
            for b,g in enumerate(gains(w,8),1):
                check(min(m,b*h)-2*h <= g <= min(m,b*h))
                cases += 1

# Rectangle and moving masks, both square conventions.
masks = 0
for p in range(3,44):
    for s in [None,0,1]:
        g = [0]*6
        zeros = endcost = 0
        bounds = [0]*6
        for q in primes:
            if q>p:
                break
            a = p+1 if s is None else max(p+1,q*q+s)
            w = [spin(n,q) for n in range(a,p*p+1)]
            zeros += w.count(0)
            endcost += q-1
            g = [x+y for x,y in zip(g,gains(w,6))]
            for i in range(6):
                bounds[i] += min(len(w),(i+1)*(q-1)//2)
        check(all(0 <= t-x <= zeros+endcost for t,x in zip(bounds,g)))
        masks += 1

# Independent midpoint sums for both limit integrals at c=2.
x = (sqrt(5)-1)/2
for s,target in [(0,0.5),(1,1.5*(x*x/2+2/3-x+x**3/3))]:
    N = 10000
    u = [(j+0.5)/N for j in range(N)]
    val = sum(min(z,1-s*z*z) for z in u)/(N*(1-s/3))
    check(abs(val-target)<1e-8)
print(f'Ordered prices: {count} words, row 1000, {cases} clock cases, {masks} masks, 2 integrals.')
