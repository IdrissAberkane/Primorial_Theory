"""Finite tests of the trajectory identities (33)–(40). Integer or exact rational calculations only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod


def check(ok):
    if not ok:
        raise ArithmeticError('Temporal spin discrepancy')


def walk(word, x):
    xs = [x]
    for ch in word:
        if ch == 'V':
            x = 4*x+1
        else:
            num = (2 if ch=='A' else 4)*x - 1
            if num%3:
                return None
            x = num//3
        xs.append(x)
    return tuple(xs)


def progressions(word):
    width = 2*3**sum(ch!='V' for ch in word)
    roots = [x for x in range(1, width, 2) if walk(word, x) is not None]
    check(len(roots)==1)
    a = walk(word, roots[0])
    b = [width]
    for ch in word:
        b.append(b[-1]*(2 if ch=='A' else 4)//(1 if ch=='V' else 3))
    return a, tuple(b)


def spins(xs,q):
    return tuple(0 if x%q==0 else (1 if 2*(x%q)<q else -1) for x in xs)


def bins(xs, q, sizes):
    return tuple((x%q)*d//q if x%q else -1 for x,d in zip(xs,sizes))


def cell(word, q, sizes):
    a,b = progressions(word)
    counts = Counter(bins(walk(word, a[0]+j*b[0]), q, sizes) for j in range(q))
    return [counts[z] for z in product(*(range(d) for d in sizes))]


def fair_tv(counts, denominator):
    return 1-sum(min(F(1,len(counts)), F(c,denominator)) for c in counts)


def half_bit(b, j, den, shift=0, period=1):
    return (2*(b*(2*j+1)*period + 2*den*shift)//(2*den*period))%2


def verify_temporal():
    observations = 0
    for b in product((1,2,3,4,6,8,12), repeat=3):
        slots = [x & -x for x in b]
        shifts = list(product(range(3),repeat=3))
        den = 3*lcm(*(2*x for x in b))
        good = []
        for phase in shifts:
            c = Counter(tuple(half_bit(x,j,den,h,3) for x,h in zip(b,phase))
                        for j in range(den))
            good.append(len(c)==8 and all(count*8==den for count in c.values()))
            observations += 1
        check(all(good)==(len(set(slots))==3))
        check(good[0]==(len(set(slots))==3))
    for f,g in product(range(1,20), repeat=2):
        den = 2*lcm(f,g)
        corr = sum(1 if half_bit(f,j,den)==half_bit(g,j,den) else -1 for j in range(den))
        check(F(corr,den)==(F(gcd(f,g)**2,f*g) if (f&-f)==(g&-g) else 0))
    return observations


def verify():
    rows = prime_laws = cylinders = cutchecks = 0
    for n in range(5):
        for letters in product('ACV',repeat=n):
            word = ''.join(letters)
            a,b = progressions(word)
            check(all(0<x<d for x,d in zip(a,b)))
            check(sum(b)<=8*4**n-6*3**n)
            check(len(set(F(x,d) for x,d in zip(a,b)))==n+1)
            rows += 1
            sizes = tuple(2 if ch=='A' else 4 for ch in word)+(2,)
            for q in (5,7,11,13,17,19,37,97,503):
                c = cell(word,q,sizes)
                tv = fair_tv(c,q)
                h = len(set((-x*pow(d,-1,q))%q for x,d in zip(a,b)))
                check(sum(c)==q-h)
                check(max(F(h,q),1-F(q-h,prod(sizes)))<=tv<=F(sum(x*y for x,y in zip(b,sizes)),q))
                prime_laws += 1
            for qs in ((5,7),(7,11),(5,7,11)):
                P = prod(qs)
                marginals = [Counter(spins(walk(word,a[0]+b[0]*t),q) for t in range(q))
                             for q in qs]
                joint = Counter()
                for t in range(P):
                    xs = walk(word, a[0]+t*b[0])
                    check(xs==tuple(x+t*d for x,d in zip(a,b)))
                    joint[tuple(spins(xs,q) for q in qs)] += 1
                    cylinders += 1
                check(len(joint)==prod(map(len,marginals)))
                for key,val in joint.items():
                    check(val==prod(m[h] for m,h in zip(marginals,key)))
                for L in (1,9,P//2,P-1,P,2*P+3):
                    r = L%P
                    row = Counter(tuple(spins(walk(word,a[0]+b[0]*t),q) for q in qs)
                                  for t in range(13,13+L))
                    check(sum(abs(n*L-P*row[k]) for k,n in joint.items())<=2*r*(P-r))
                    cutchecks += 1
    print('PASS | ACV cylinders, sampled paths, prime laws and window comparisons',
          rows, cylinders, prime_laws, cutchecks)
    print('PASS | triples with shifts and exact pair correlations', verify_temporal(), 19**2)
    for qs in ((5,7),(17,19),(101,103),(503,509)):
        cc = [cell('AV',q,(2,4,2)) for q in qs]
        combined = [prod(t) for t in product(*cc)]
        count = prod(qs)
        total = fair_tv(combined,count)
        defect = 1-F(sum(combined),count)
        conditional = fair_tv(combined,sum(combined))
        check(defect<=total<=defect+(1-defect)*conditional)
        chi = prod(F(len(z)*sum(k*k for k in z),sum(z)**2) for z in cc)-1
        check(4*conditional**2<=chi)
        print('PASS | prime pair, neutral mass, TV, conditional TV',qs,defect,total,conditional)


if __name__ == '__main__':
    verify()
