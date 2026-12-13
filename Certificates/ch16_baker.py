"""Finite checks for Chapter 16 G. Run from the repository with python3 -B."""
from collections import Counter
from itertools import product
from math import gcd


def require(ok):
    if not ok:
        raise ArithmeticError('Baker volume check failed')


def walk(x, word):
    for a in word:
        if a == 'V':
            x = 4*x+1
        elif a == 'A' and x%3 == 2:
            x = (2*x-1)//3
        elif a == 'C' and x%3 == 1:
            x = (4*x-1)//3
        else:
            return None
    return x


def strips():
    inputs = [4+i+3*j for i in range(13) for j in range(27)]
    total = 0
    for length in range(5):
        for letters in product('ACV', repeat=length):
            word = ''.join(letters)
            M = 2**(letters.count('A') + 2*(length-letters.count('A')))
            D = 3**(length-letters.count('V'))
            a, = [i for i in range(1, D+1) if walk(2*i-1, word) is not None]
            y = (walk(2*a-1,word)+1)//2
            for q in range(1,13):
                m = q//gcd(q,M)
                expected = Counter((out+1)//2%q for u in inputs
                                   if (out := walk(2*u-1,word)) is not None)
                H = Counter(u%(D*m) for u in inputs)
                actual = Counter()
                for j in range(m):
                    actual[(y+M*j)%q] += H[(a+D*j)%(D*m)]
                require(all(actual[k] == expected[k] for k in range(q)))
                total += 1
    return total


def quotas(caps, b, n, low, high):
    q = len(caps)
    edges = []

    def bound(i,j,c):
        k, s = divmod(i,q)
        l, t = divmod(j,q)
        edges.append((s,t,c+(k-l)*n))

    for x in range(q):
        bound(x,x+1,caps[x])
        bound(x+1,x,0)
        bound(x+1-b,x+1,high[x])
        bound(x+1,x+1-b,-low[x])
    dist = [0]*q
    for _ in range(q):
        improved = False
        for i,j,c in edges:
            if dist[j] > dist[i]+c:
                dist[j] = dist[i]+c
                improved = True
        if not improved:
            dist.append(dist[0]+n)
            return tuple(dist[i+1]-dist[i] for i in range(q))
    return None


def exhaustive():
    tests = 0
    for q in range(1,6):
        for cap in product(range(3),repeat=q):
            for b in range(1,q+2):
                trials = [((1,)*q,(2*b,)*q), ((0,)*q, (1,)*q),
                          (tuple(i%2 for i in range(q)),tuple(1+(i%3) for i in range(q)))]
                for low,high in trials:
                    solutions = set()
                    for choice in product(*(range(v+1) for v in cap)):
                        if all(low[x] <= sum(choice[(x-j)%q] for j in range(b)) <= high[x]
                               for x in range(q)):
                            solutions.add(choice)
                    totals = set(map(sum, solutions))
                    for n in range(sum(cap)+1):
                        z = quotas(cap,b,n,low,high)
                        require((z in solutions if n in totals else z is None))
                        tests += 1
    require(quotas((1,1,0)*3,2,5,(1,)*9,(2,)*9) is None)
    require(quotas((1,1,0)*3,2,6,(1,)*9,(2,)*9) == (1,1,0)*3)
    return tests


def simultaneous():
    tests = 0
    for q in range(1,33):
        for b in range(1,2*q+1):
            period = q//gcd(q,b)
            order = [(j*b+j//period)%q for j in range(q)]
            require(sorted(order)==list(range(q)))
            for d in range(1,q+1):
                if q%d:
                    continue
                loads = [0]*d
                for s in order:
                    for k in range(b):
                        loads[(s+k)%d] += 1
                    require(max(loads) - min(loads) <= 1)
                    tests += 1
    return tests


def reached():
    total = 0
    for r in range(1,6):
        q = 3**r
        T = 3*(9*q-1)
        starts = {}
        for j in range(9*q):
            a0 = ((3*5+1)*4**(3*j)-1)//3
            a1 = walk(a0,'A')
            x = ((3*a1+1)*4**(T-3*j)-1)//3
            if r<=2 or j in {0, 9*q-1}:
                require(x==walk(1,'V'*(1+3*j)+'A'+'V'*(T-3*j)))
            require(9*x+3==2*(16*4**T-4**(T-3*j)))
            a, b = walk(x,'CVC'), walk(x,'VAVA')
            require((a is None)==(b is None)==(x%9 != 7))
            if a is not None:
                s = (a+1)//2%q
                require(b==a+2 and s not in starts)
                starts[s] = (j,a,b)
        require(len(starts)==q)
        if q==9:
            require(list(starts)==[6,4,2,0,7,5,3,1,8])
        values = [(x+1)//2 for i in range((q+1)//2) for x in starts[2*i][1:]]
        require(len(set(values))==q+1)
        for k in range(r+1):
            d = 3**k
            counts = Counter(x%d for x in values)
            require(all(counts[j]==q//d+(j==0) for j in range(d)))
        total += 9*q
    return total


if __name__ == '__main__':
    print('CH16 G |', strips(), 'strip histograms,', exhaustive(), 'quota tests,',
          simultaneous(), 'divisor loads,', reached(), 'fixed-budget launches')
