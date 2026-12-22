"""Independent finite tests for CH23 A–J and the DISCLOSE results. No file I/O."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, exp, factorial, fsum, isqrt, log, log1p, prod, sqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in compositions(n-i, k-1):
                yield (i,) + tail


def pair_prices():
    # Compare the closed stationary-point value with a dense scan.
    cases = 0
    for K, A, B in product((1, 2, 4, 9), range(-3, 5), range(-3, 5)):
        best = max(0, A-B)
        if K > 1 and A > 0 and A/K < B < K*A:
            best = max(best, (sqrt(K*A)-sqrt(B))**2/(K-1))
        sampled = max(A*K*j/(2000+(K-1)*j) - B*j/2000 for j in range(2001))
        assert -1e-12 <= best-sampled < 3e-5
        cases += 1
    assert (2-sqrt(3)/2)**2/3 > 1/4
    return cases


def layers():
    # On a six-cycle mix every pair of subintervals with mean length six.
    L = 9
    x = 6
    R = 6
    intervals = [(0,)*R] + [tuple(Counter(i % R for i in range(a,b))[j]
                                    for j in range(R))
                              for a in range(L) for b in range(a+1,L+1)]
    laws = set()
    for u,v in product(intervals, repeat=2):
        i,j = sum(u),sum(v)
        if i <= x <= j:
            w = F(1) if i == j else F(j-x,j-i)
            laws.add(tuple((w*a + (1-w)*b)/x for a,b in zip(u,v)))
    caps = [max(sum(sorted(row, reverse=True)[:h]) for row in laws)
            for h in range(1, R+1)]
    assert caps[:3] == [F(11,36), F(5,9), F(3,4)]
    assert max(sum(a*a for a in row) for row in laws) == F(5,24)
    assert max(caps[h-1]/(F(h,R)+F(1,2)) for h in range(1,4)) == F(3,4)
    for eta in (F(1,4), F(3,4), F(4,5), F(1)):
        best = F()
        for row in laws:
            left = eta
            excess = F()
            for a in sorted(row, reverse=True):
                keep = min(left,a)
                excess += max(keep/eta - F(1,R), 0)
                left -= keep
            best = max(best,excess)
        assert best == max(min(1,c/eta)-F(h,R) for h,c in enumerate(caps,1))
    return len(laws)


def conditional_tree():
    # Evaluate from the eight leaves without a dynamic recursion.
    best = 9
    feasible = 0
    for counts in compositions(8,8):
        if sum(counts[:4]) != 4:
            continue
        if all(2*abs(sum(counts[i:i+m])-sum(counts[i+m:i+2*m]))
               >= sum(counts[i:i+2*m])
               for m in (1,2) for i in range(0,8,2*m)):
            best = min(best, sum(max(0,x-1) for x in counts))
            feasible += 1
    assert feasible and best == 4
    return feasible


def ternary():
    # No complex arithmetic. Compute centred moments directly after convolution.
    checks = 0
    for r in range(7):
        target = factorial(r) * (2*3**(r//2) if r%2 == 0 else 3**((r+1)//2))
        # Values are scaled by a factor three.
        for b in product(range(4), repeat=5):
            if sum(b)%3 == 0:
                continue
            poly = list(b)
            for _ in range(r):
                temp = [0]*(len(poly)+2)
                for i,v in enumerate(poly):
                    for j in range(3):
                        temp[i+j] += v
                poly = temp
            for j in range(r+1):
                moments = [sum(poly[i]*i**j for i in range(a,len(poly),3))
                           for a in range(3)]
                dev = sum(abs(3*t-sum(moments)) for t in moments)//2
                if j < r:
                    assert dev == 0
            u = b[0]+b[3]-b[2]
            v = b[1]+b[4]-b[2]
            assert dev >= target
            assert (dev == target) == (u*u-u*v+v*v == 1)
            checks += 1
    return checks


def suffixes(m):
    # Decode backwards to the first complete word, then run chronologically.
    if m <= 0:
        yield ''
    else:
        for a,bits in zip('ACV',(1,2,2)):
            for rest in suffixes(m-bits):
                yield rest+a


def launch(u, word):
    for a in word:
        u = 2*u if a == 'A' else 4*u-1
        if a != 'V':
            if u%3:
                return None
            u //= 3
    return u


def waits():
    checks = 0
    for widths in [(1,), (2,), (1,2), (2,2), (1,1,1)]:
        M = sum(widths)
        stages = len(widths)
        for caps in product(range(M+1), repeat=stages):
            kappa = min(c+sum(widths[i:]) for i,c in enumerate((0,)+caps))
            hist = Counter()
            for bits in product((0,1), repeat=M):
                if all(sum(bits[:sum(widths[:i+1])]) <= c for i,c in enumerate(caps)):
                    hist[sum(bits)] += 1
            assert max(hist) == kappa
            Q = 3
            period = Q*3**kappa
            hits = defaultdict(set)
            u = 1
            for t in range(period):
                u = 4*u-1
                todo = [(u,0,())]
                for width,cap in zip(widths,caps):
                    new = []
                    for v,n,record in todo:
                        for word in suffixes(width):
                            j = n+len(word)-word.count('V')
                            y = launch(v,word)
                            if y is not None and j <= cap:
                                new.append((y,j,record+(y % (2**width),)))
                    todo = new
                for v,n,record in todo:
                    hits[record,v%Q].add(t)
            assert len(hits) == Q*sum(hist.values())
            assert sum(len(s)==1 for s in hits.values()) >= Q*hist[kappa]
            gaps = []
            for s in hits.values():
                a = sorted(s)
                gaps.extend(y-x for x,y in zip(a,a[1:]+[a[0]+period]))
            assert max(gaps) == period
            for H in {1,2,period//2,period-1,period}:
                missed = sum(max(g-H,0) for g in gaps)
                assert Q*hist[kappa]*(period-H) <= missed
                assert missed <= sum(Q*count*max(0,period-(period//(Q*3**j))*H)
                                     for j,count in hist.items())
            if widths == (2,2) and caps == (1,4):
                assert hist == {0:1,1:4,2:5,3:2} and period == 81
            checks += 1
    return checks


def sectors():
    checks = 0
    for p in (11,12,13,14,17,19):
        primes = [q for q in range(3,p+1) if prime(q)]
        K = len(primes)
        lens = [sum(q*q <= n for q in primes)
                for n in range(p+1,p*p+1) if prime(n)]
        fractions = sorted((F(a,q),i) for i,q in enumerate(primes,1) for a in range(1,q))
        for k in (1,2,3):
            gaps = [sum(F(1,j**k) for j in lens if j>=i)/len(lens)-F(1,K**k)
                    for i in range(1,K+1)]
            wi = [gaps[i-1]/(primes[i-1]-1)**k for _,i in fractions]
            signs = [1 if x>0 else -1 for x in wi if x]
            runs = sum(a!=b for a,b in zip(signs,signs[1:]+signs[:1]))
            assert runs >= 2
            # Find the minimum over all assignments of the indifferent colours.
            if wi.count(0) <= 8:
                def cost(free):
                    it = iter(free)
                    seq = [next(it) if not x else int(x>0) for x in wi]
                    return sum(x!=y for x,y in zip(seq,seq[1:]+seq[:1]))
                assert min(map(cost,product((0,1),repeat=wi.count(0)))) == runs
            pos = {i for i in range(1,K+1) if gaps[i-1]>0}
            tv = sum(max(F(),gaps[max(seq)-1]) for seq in product(range(1,K+1),repeat=k))
            assert tv == sum(F(min(j,len(pos)),j)**k for j in lens)/len(lens)-F(len(pos),K)**k
            if (p,k) == (13,2):
                assert tv == F(2291,4400) and runs == 20
                assert [i for i,x in enumerate(wi,1) if x>0] == [3,6,9,11,14,15,20,21,24,26,29,32]
            checks += 1
    return checks


def adaptive_names():
    @lru_cache(None)
    def gain(L,Q):
        a,b = divmod(L,Q)
        return sum(mult*n/L*log(n*Q/L) for mult,n in [(Q-b,a),(b,a+1)] if n)

    @lru_cache(None)
    def best(L,unused,r):
        if not r:
            return 0.
        choices = []
        for q in unused:
            rest = tuple(p for p in unused if p != q)
            a,b = divmod(L,q)
            price = gain(L,q)
            for mult,n in [(q-b,a),(b,a+1)]:
                if n and mult:
                    price += mult*n/L*best(n,rest,r-1)
            choices.append(price)
        return max(choices)

    checks = 0
    primes = (2,3,5,7,11)
    for r in range(1,6):
        B = prod(primes[-r:])
        q = primes[-r]
        for L in list(range(1,101))+[B,2*B+3,10*B+1]:
            fixed = max(gain(L,prod(Q)) for Q in combinations(primes,r))
            adaptive = best(L,primes,r)
            assert -1e-12 < adaptive-fixed <= (4/q+1/q**2)*(B/L)**2+1e-12
            if 2*L<=B:
                assert abs(adaptive-log(B/L)) < 1e-12
            checks += 1
    return checks


def energies():
    # Exact quadratic energies of all orientations compared with harmonic sums.
    from cmath import exp as cexp
    from math import tau
    checks = 0
    p = 13
    primes = [3,5,7,11,13]
    K = len(primes)
    for t in (0,1,3):
        blocks = []
        for q in primes:
            clock = [1 if (n+t*q//3)%q <= q//2 else -1 for n in range(q)]
            amplitudes = [sum(x*cexp(-1j*tau*a*n/q) for n,x in enumerate(clock))/q
                          for a in range(q)]
            assert abs(sum(abs(x)**2 for x in amplitudes)-1)<1e-12
            assert all(abs(amplitudes[a])<=1/min(a,q-a)+1e-12 for a in range(1,q))
            reconstructed = [sum(x*cexp(1j*tau*a*n/q) for a,x in enumerate(amplitudes))
                             for n in range(q)]
            assert all(abs(x-y)<1e-12 for x,y in zip(reconstructed,clock))
            blocks.append([clock[n%q] for n in range(p+1,p*p+1)])
        for eps in product((1,-1),repeat=K):
            scores = [sum(e*v for e,v in zip(eps,row)) for row in zip(*blocks)]
            if t==0 and sum(eps)==K:
                assert sum(x*x for x in scores)==868
            assert 4*sum(x*x for x in scores) <= 49*K*len(scores)
            checks += 1
    return checks


def escaped_energy():
    # Synthetic mixtures, independent of prime clocks. E Z^2=1, Z -> 0,
    # K E s^4 -> 0. Check the finite entropy split and its rare-row bound.
    for m in (2,4,6,8,10,12):
        K = k = m**4
        r = 1/m**2
        s = 1/m
        fair = [0.]*(k+1)
        fair[k//2] = 1.
        for j in range(k//2):
            fair[k//2+j+1] = fair[k//2-j-1] = fair[k//2+j]*(k//2-j)/(k//2+j+1)
        # Work with log probabilities throughout to avoid underflow in ratios.
        lf = -log(fsum(fair))
        logs = [0.]*(k+1)
        logs[k//2] = lf
        for j in range(k//2):
            logs[k//2+j+1] = logs[k//2-j-1] = logs[k//2+j]+log((k//2-j)/(k//2+j+1))
        D, tv, conditional = [], [], []
        for j,l in enumerate(logs):
            a,b = j*log1p(s)+(k-j)*log1p(-s),j*log1p(-s)+(k-j)*log1p(s)
            h = max(a,b)+log1p(exp(-abs(a-b)))-log(2)
            x,y = log1p(-r),log(r)+h
            w = max(x,y)+log1p(exp(-abs(x-y)))
            D.append(w*exp(l+w))
            tv.append(abs(exp(l+w)-exp(l))/2)
            conditional.append(h*exp(l+h))
        J = k*r*((1+s)*log1p(s)+(1-s)*log1p(-s))/2
        H = -r*log(r)-(1-r)*log1p(-r)
        assert -1e-9 < r*fsum(conditional)-fsum(D) < H+1e-9
        assert fsum(tv) <= r+1e-9 and 0 <= fsum(D) <= J
        if m==8:
            assert .39 < fsum(D) < .51 and .49 < J < .51
    return 6


if __name__ == '__main__':
    for test in (pair_prices,layers,conditional_tree,ternary,waits,sectors,
                 adaptive_names,energies,escaped_energy):
        print(test.__name__,test())
