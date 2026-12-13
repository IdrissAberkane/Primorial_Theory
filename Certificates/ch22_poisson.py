"""Finite conditional laws and Poisson comparisons for singleton taboos."""
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, gcd, prod


def require(x):
    if not x:
        raise ArithmeticError('Poisson comparison failed')


Q = (2,3,5,7,11,13)
P = prod(Q)
A = prod(q-1 for q in Q)


def records():
    totals = 0
    for q in (*Q,17,19,23,29,31):
        for m in range(1,min(9,q)+1):
            delta = 0
            for bits in range(1 << m):
                k = bits.bit_count()
                actual = (q-m if not k else int(k==1))*q**(m-1)
                approx = (q-1)**(m-k)
                delta += max(0,actual-approx)
                totals += 1
            require(delta == m*(q**(m-1)-(q-1)**(m-1)))
            require(F(delta,q**m) <= F(m*(m-1),q*q))
    return totals


def conditional():
    cases = 0
    for d,shift in [(1,0),(17,623),(-31,5)]:
        for z in (2,3,5,7):
            small = prod(q for q in Q if q<=z)
            n = P//small
            s = prod(q-1 for q in Q if q>z)
            candidates = [[i for i in range(z+1) if gcd(b+d*i-shift,small)==1]
                          for b in range(small)]
            hist = [Counter() for _ in range(small)]
            for a in range(P):
                b = a%small
                bits = sum(1 << j for j,i in enumerate(candidates[b])
                           if gcd(a+d*i-shift,n)==1)
                hist[b][bits] += 1
            for b,c in enumerate(candidates):
                m = len(c)
                replacement = [s**i.bit_count()*(n-s)**(m-i.bit_count())
                               for i in range(1<<m)]
                require(sum(replacement)==n**m)
                cost = sum(max(0,F(hist[b][i],n)-F(v,n**m))
                           for i,v in enumerate(replacement))
                require(cost <= F(m*(m-1),z))
                cases += 1
    return cases


def exp_bound(x):
    """Bounds by adjacent partial sums on [0,1]."""
    require(0 <= x <= 1)
    lo = sum((-x)**k/factorial(k) for k in range(14))
    return lo,lo+x**14/factorial(14)


def stein():
    cases = 0
    for n in range(1,14):
        for s in (F(1,23), F(1,7), F(1,3), F(4,5), F(1)):
            def binomial(m,i):
                return comb(m,i)*s**i*(1-s)**(m-i)
            v = n*s
            for cut in range(1,n+1):
                def f(k):
                    return F((k+1)**2 * (-1)**k,1+cut*k)
                lhs = sum(binomial(n,k)*(v*f(k+1)-k*f(k)) for k in range(n+1))
                rhs = n*s*s*sum(binomial(n-1,k)*(f(k+2)-f(k+1))
                                for k in range(n))
                require(lhs==rhs)
                cases += 1
    return cases


def census():
    anchors = 0
    for d,shift in [(1,0),(-1,37),(17,23)]:
        # Relabel to cyclic index order, a = d*t. The menu excludes shift mod q.
        x = [int(gcd(d*t-shift,P)==1) for t in range(P)]
        require(sum(x)==A)
        prefix = [0]
        for bit in x+x:
            prefix.append(prefix[-1]+bit)
        def count(t,k):
            s = t%P
            return prefix[s+k]-prefix[s]
        starts = [i for i,val in enumerate(x) if val]
        gaps = [b-a for a,b in zip(starts,starts[1:]+[starts[0]+P])]
        require(sum(gaps)==P and len(gaps)==A)
        require(Counter(gaps)==Counter({2:1485,4:1485,6:1690,8:394,10:438,
                                        12:188,14:58,16:12,18:8,22:2}))
        V = [sum(count(t,k)==0 for t in range(P)) for k in range(25)]
        require(V[5:7]==[7170,4380])
        for k in range(len(V)-1):
            require(V[k]-V[k+1]==sum(g>k for g in gaps))
        single = Counter(count(t,5) for t in range(P))
        require(single == Counter({0:7170,1:16920,2:5940}))
        lam = F(5*A,P)
        lo,hi = exp_bound(lam)
        def excess(base):
            return sum(max(0,F(v,P)-base*lam**k/factorial(k))
                       for k,v in single.items())
        require(F(21742,100000) < excess(hi) <= excess(lo) < F(21743,100000))
        sides = [(count(t-5,5),count(t+1,5)) for t in range(P)]
        require(sides.count((0,0)) == 1600)
        palm = Counter(sides[t] for t in starts)
        require(palm==Counter({(0,0):1100,(1,0):1690,(0,1):1690,(1,1):1280}))
        for b in (1,2,3,6):
            by_anchor = Counter()
            for s in range(b):
                by_anchor.update(sides[(a+s)%P] for a in range(P) if x[(a+s)%P])
                anchors += P
            require(by_anchor==Counter({k:b*v for k,v in palm.items()}))
    return anchors


if __name__ == '__main__':
    print(f'Taboo Poisson: {records()} record masses, {conditional()} conditional laws, '
          f'{stein()} Stein identities, {census()} translated anchor positions.')
