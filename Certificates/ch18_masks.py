"""Chapter 18 Part A. Exact finite tests for arc costs, folding and interval budgets."""
from fractions import Fraction as F
from itertools import accumulate, product
from random import Random


def require(condition):
    if not condition:
        raise ArithmeticError('mask price check failed')


def width(xs):
    p = list(accumulate(xs, initial=0))
    return max(p) - min(p)


def variation(xs):
    return sum(max(0, x-y) for x,y in zip(xs, xs[1:]+xs[:1]))


def dual():
    # A signed mass is a cyclic difference of prefix heights. Compare all
    # height patterns, including the claimed extremizer, on a small grid.
    count = 0
    for m in range(1,6):
        charges = []
        for p in product(range(3), repeat=m):
            mu = tuple(p[i]-p[i-1] for i in range(m))
            require(sum(mu) == 0 and width(mu) == max(p)-min(p))
            charges.append(mu)
        for f in product((-1,0,1), repeat=m):
            bits = [int(f[i] > f[(i+1)%m]) for i in range(m)]
            signed = [bits[i]-bits[i-1] for i in range(m)]
            cost = variation(f)
            require(width(signed) <= 1 and sum(a*b for a,b in zip(signed,f)) == cost)
            require(max(abs(sum(a*b for a,b in zip(mu,f))) for mu in charges) == 2*cost)
            count += 1
    return count


def all_bands(row):
    # Oscillation of unnormalized angular prefix errors, including both
    # one-sided limits at tied ticks. Every contiguous band enters the maximum.
    h = F(0)
    for i in range(len(row)):
        for j in range(i+1, len(row)+1):
            t = [k - (j-i)*x for k,x in enumerate(sorted(row[i:j]))]
            h = max(h, 1 + max(t) - min(t))
    return h


def spin(x):
    return 0 if x == 0 or x == F(1,2) else (1 if x<F(1,2) else -1)


def folds():
    rng = Random(1801)
    qs = [3,5,7,11,13,17,19]
    tests = [(spin,0,2), (lambda x:x,F(1,2),1), (lambda x:x**3,F(1,4),1),
             (lambda x:int(F(1,7) <= x < F(3,5)),F(16,35),1)]
    count = 0
    for strict in (0,1):
        for start in range(9,390,19):
            population = {}
            A = F(0)
            for n in range(start,start+17):
                active = [q for q in qs if q*q+strict <= n]
                row = [F(n%q,q) for q in active]
                w = [rng.randrange(-3,4) for q in active]
                A += all_bands(row)*variation([0]+w)
                population.update({(n,q):a for q,a in zip(active,w)})
            cols = {q:[0]*q for q in qs}
            for (n,q),a in population.items():
                cols[q][n%q] += a
            B = sum(width([p-F(sum(ps),q) for p in ps]) for q,ps in cols.items())
            W = sum(F(abs(sum(ps)),q) for q,ps in cols.items())
            for f,mean,v in tests:
                S = sum(w*(f(F(n%q,q))-mean) for (n,q),w in population.items())
                D = sum(sum(ps)*(sum(F(f(F(t,q))) for t in range(q))/q-mean)
                        for q,ps in cols.items())
                require(abs(S) <= v*A and abs(S-D) <= v*B and abs(D) <= v*W)
                count += 1
    sample = [30,31,32,38,39]
    require(sorted(t%5 for t in sample)==list(range(5)))
    require(sum(F(t%5,5)-F(1,2) for t in sample)==-F(1,2))
    require(sum(spin(F(t%5,5)) for t in sample)==0)
    return count


def edit_price(mask,a,d):
    # Multiply all costs by d. The unstarted state costs more than deleting
    # every cell or inserting a single band.
    l,r = 0,d*len(mask)+a+1
    for bit in mask:
        l,r = d*bit+min(l,r), d*(1-bit)+min(l+a,r)
    return min(l,r)


def walk(mask,a,d):
    # Prefix heights in [0,a] with steps of size at most d, both ends free.
    # This constructs a primal witness for a/d using increments divided by d.
    best = [0]*(a+1)
    for bit in mask:
        best = [max(best[h]+bit*(k-h) for h in range(max(0,k-d),min(a,k+d)+1))
                for k in range(a+1)]
    return max(best)


def masks():
    count = bounds = 0
    for m in range(1,9):
        choices = [(s,variation((0,)+s)) for s in product((0,1), repeat=m)]
        for r,_ in choices:
            alternatives = [(sum(x!=y for x,y in zip(r,s)),runs) for s,runs in choices]
            for a,d in ((0,1),(1,3),(1,1),(3,2),(2,1),(7,3),(4,1),(9,1)):
                value = walk(r,a,d)
                require(value == edit_price(r,a,d))
                require(value == min(d*loss+a*runs for loss,runs in alternatives))
                for loss,runs in alternatives:
                    if runs:
                        require(max(0,value-d*loss) <= a*runs)
                        bounds += 1
                count += 1
    y = [1,1,0,-1,1,0,0]
    require(width(y)==2 and sum(y)-y[3]==edit_price((1,1,1,0,1,1,1),2,1)==3)
    return count,bounds


if __name__ == '__main__':
    profiles = dual()
    tests = folds()
    trials,witnesses = masks()
    print(f'PASS | CH18 masks · {profiles} cyclic profiles, {tests} signed tests, '
          f'{trials} price optima, {witnesses} comparison bounds')
