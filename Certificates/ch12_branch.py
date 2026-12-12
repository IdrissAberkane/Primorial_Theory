"""Branch correlations, Markov bins and cyclic type counts. No random draws."""
from collections import Counter
from itertools import product
from math import comb, isqrt, lcm
from ch12_time import X, T, check, primes, run, spin

def branch(qs):
    ys = run(X,'VAVA')
    zs = run(X,'CVC')
    lo, hi = zs[-1], ys[-1]
    check((lo,hi) == (128*T+49,128*T+51))
    diff = [q for q in qs if spin(lo,q) != spin(hi,q)]
    check(len(diff) == 13 and max(diff) == 731761)
    check(all(any((2*lo+h)%q == 0 for h in range(5)) for q in diff))
    check(sum(spin(ys[1],q)*spin(zs[1],q) for q in qs) == 34192)
    v = run(X,'V'*8)[1:]
    c = run(X,'C'+'V'*7)[1:]
    counts = Counter(tuple(spin(y,q)*spin(z,q) for y,z in zip(v,c)) for q in qs)
    grid = [[sum(n for l,n in counts.items() if l[:2]==(i,j))
             for j in (1,-1)] for i in (1,-1)]
    check(grid == [[51578,17002],[17125,17261]])
    hist = [sum(n for l,n in counts.items() if l.count(-1)==k and 0 not in l)
            for k in range(9)]
    check(hist == [8398,17567,22910,21852,16474,9478,4506,1458,305])
    return len(diff), grid, hist

def correlations():
    pairs = 0
    for i, j, k, l in product(range(5), repeat=4):
        a,b = 2**i*3**k, 2**j*3**l
        m = 2*lcm(a,b)
        total = sum((1 if 2*(a*t%(2*m)) < 2*m else -1)*
                    (1 if 2*(b*t%(2*m)) < 2*m else -1)
                    for t in range(1,2*m,2))
        check(total*3**abs(k-l) == (m if i==j else 0))
        pairs += 1
    return pairs

def stationary_paths():
    # Number of bins giving each word in the exact torus partition.
    tests = 0
    for base, sectors, order in [(3,2,9),(4,3,8)]:
        for m in range(1,order+1):
            scale = sectors*base**(m-1)
            hist = Counter()
            for a in range(scale):
                cells = [((a*base**j)%scale)*sectors//scale for j in range(m)]
                u = tuple(cells if base==3 else (int(c==1) for c in cells))
                hist[u] += 1
            for w in product((0,1), repeat=m):
                z = 1 if base==3 else 2-w[0]
                for i,j in zip(w,w[1:]):
                    z *= ((2,1),(1,2))[i][j] if base==3 else ((3,1),(2,2))[i][j]
                check(hist[w] == z,base,m,w)
                tests += 1
    return tests

def cyclic():
    cnt = 0
    for m in range(1,17):
        arr = Counter()
        for w in product((0,1),repeat=m):
            k = sum(w)
            h = sum(w[i]>w[i-1] for i in range(m))
            arr[k,h] += 1
        for (k,h),n in arr.items():
            if h == 0:
                check(k in (0,m) and n==1)
            else:
                check(n*h == m*comb(k-1,h-1)*comb(m-k-1,h-1))
            cnt += 1
    return cnt

if __name__ == '__main__':
    print('PASS | frequency pairs, Markov words, cyclic types',
          correlations(),stationary_paths(),cyclic())
    print('PASS | branch exceptions, transition table, actual counts',branch(primes(isqrt(X))))
