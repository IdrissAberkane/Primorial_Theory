"""Exact counts for moving mirrors, conductor signs and aligned ACV columns."""
from collections import Counter
from itertools import product
from math import gcd


def require(test):
    if not test:
        raise ArithmeticError('Mirror or aligned-column check failed')


def twist(x, c, u, n):
    # u is a CRT involution, translating only the reflected coordinates.
    return (u*x+c) % n


def mirrors(n):
    for m in range(1, n+1):
        if n%m == 0 and gcd(n//m, m) == 1:
            for c in range(0, n, n//m):
                u = next(j for j in range(n) if (j+1)%m == (j-1)%(n//m) == 0)
                yield tuple(twist(x, c, u, n) for x in range(n))


def profile(xs):
    n = len(xs)
    return tuple(sum((x-xs[(c-i)%n])**2 for i, x in enumerate(xs))
                 for c in range(n))


def blocks(xs):
    # Each projection multiplied by the number of cells.
    n = len(xs)
    parts = {}
    for d in range(1, n+1):
        if n%d == 0:
            parts[d] = tuple(d * sum(xs[i%d::d])
                             -sum(p[i] for j,p in parts.items() if d%j == 0)
                             for i in range(n))
    require(tuple(map(sum, zip(*parts.values()))) == tuple(n*x for x in xs))
    return tuple(min(p, tuple(-x for x in p)) for p in parts.values())


def mirror_check():
    counts = orbits = partial = 0
    for n in range(2, 10):
        by_blocks, by_profile, fixed = {}, {}, {}
        permutations = list(mirrors(n))
        for xs in product(range(3), repeat=n):
            counts += 1
            g = profile(xs)
            ss = sum(xs)
            require(sum(g) == 2*(n*sum(x*x for x in xs)-ss*ss))
            require(all(g[c] == 2*sum(x*x-x*xs[(c-i)%n] for i,x in enumerate(xs))
                        for c in range(n)))
            v = blocks(xs)
            key = ss, g
            require(by_blocks.setdefault(v, key) == key)
            if key in by_profile:
                w, ys = by_profile[key]
                require(w == v)
                for p in permutations:
                    require(sum((x-xs[j])**2 for x,j in zip(xs,p))
                            == sum((y-ys[j])**2 for y,j in zip(ys,p)))
                    partial += 1
            else:
                by_profile[key] = v, xs
            signed = tuple(xs[(a-i)%n]-x for a in range(2) for i,x in enumerate(xs))
            require(fixed.setdefault((ss, signed), xs) == xs)
            zeros = [j for j in range(n) if not g[j]]
            if zeros:
                r = zeros[0]
                require(set(zeros) == {(r+i)%n for i in range(n) if xs[i:]+xs[:i] == xs})
        orbits += len(by_profile)
    return counts, orbits, partial


def sample15():
    vals = [tuple(10+s*((3 if i%3==0 else 0)-1)*((5 if i%5==0 else 0)-1)
                  for i in range(15)) for s in (1,-1)]
    f,g = vals
    ds = tuple(v//30 for v in profile(f))
    require(profile(f) == profile(g) == tuple(30*d for d in ds))
    require(ds == (0,7,7,10,7,12,10,7,7,10,12,7,10,7,7))
    require(sum(f)==sum(g)==150 and f[1]-f[0]==-7 and g[1]-g[0]==7)
    for p in mirrors(15):
        require(sum((x-f[j])**2 for x,j in zip(f,p)) ==
                sum((y-g[j])**2 for y,j in zip(g,p)))
    return f,g,ds


def cols(d,r):
    # Directly follow the initial V ray and test each X move.
    m = 3**d
    q = 3**r
    x = 1
    data = {}
    for t in range(m*q):
        w = ''
        y = x
        for _ in range(d):
            if y%3 == 0:
                break
            c = 'A' if y%3 == 2 else 'C'
            y = ((2 if c=='A' else 4)*y-1)//3
            w += c
        else:
            if w not in data:
                require(t < m)
                data[w] = t,[]
            launch, rows = data[w]
            require(t == launch + m*len(rows))
            rows.append(y%q)
        x = (4*x+1)%(m*q)
    require(len(data)==2**d)
    return {w:(pow(2,d+w.count('C')+2*t+2,q),rows) for w,(t,rows) in data.items()}


def shifted_b(d,b,h,q):
    return b * pow(4,3**d*h,q) % q


def rank_data(d,r):
    q = 3**r
    data = cols(d,r)
    L = 3**max(0,r-d-1)
    tracks = {w:[shifted_b(d,b,h,q) for h in range(L)] for w,(b,_) in data.items()}
    distinct = len({v for row in tracks.values() for v in row})
    require(distinct == L*len({b%min(q,3**(d+1)) for b,_ in data.values()}))
    return tracks


def check_cols():
    nwords = tests = lags = ranks = 0
    for d in range(1,6):
        for r in range(1,5):
            q = 3**r
            data = cols(d,r)
            m = 3**(d+1)
            H = [(pow(4,(m//3)*j,m*q)-1)//m for j in range(q)]
            require(sorted(H)==list(range(q)))
            slopes = set()
            waves = set()
            totals = Counter()
            for w,(b,rows) in data.items():
                nwords += 1
                require(rows==[(rows[0]+b*t)%q for t in H])
                require(sorted(rows)==list(range(q)))
                for h in range(q):
                    lag = [ (rows[(j+h)%q]-rows[j])%q for j in range(q)]
                    values = Counter(lag)
                    require((len(values)==1) == ((m*h)%q == 0))
                    require((len(values)==1 and lag[0]==0) == (h==0))
                    if h%(q//3)==0 and h:
                        totals[h,lag[0]] += 1
                    slopes.add(shifted_b(d,b,h,q))
                    waves.add(tuple((rows[(j+h)%q]-rows[h])%q for j in range(q)))
                    lags += 1
            require(all(totals[h,a]==2**(d-1) for h in (q//3,2*q//3)
                        for a in (q//3,2*q//3)))
            require(len(waves) == len(slopes) ==
                    max(1,q//m)*len({b%m for b,_ in data.values()}))
            ranks += 1
            for iw,(w,(b,rows)) in enumerate(data.items()):
                for iz,(z,(c,other)) in enumerate(data.items()):
                    for h in sorted({0,1,(iw+2*iz)%q}):
                        a = (rows[h]-other[0])%q
                        B = (shifted_b(d,b,h,q)-c)%q
                        diff = [(rows[(i+h)%q]-other[i])%q for i in range(q)]
                        require(diff==[(a+B*t)%q for t in H])
                        if (w.count('A')-z.count('A'))%2:
                            require(len(set(diff))==q)
                        for s in range(min(r,2)+1):
                            start = (iw+iz)%(3**s)
                            step = gcd(q,3**s*B)
                            expected = {(diff[start]+j)%q:step//3**s for j in range(0,q,step)}
                            require(Counter(diff[start::3**s])==expected)
                            tests += 1
    at9 = cols(2,2)
    require([(x-y)%9 for x,y in zip(at9['CC'][1],at9['CA'][1])] == [7,6,5,4,3,2,1,0,8])
    require([(x-y)%9 for x,y in zip(at9['CC'][1],at9['AA'][1])] == [3]*9)
    require(rank_data(2,4)=={'CC':[64,10,37], 'CA':[23,77,50],
                              'AA':[46,73,19], 'AC':[56,29,2]})
    return nwords, tests, lags, ranks


if __name__ == '__main__':
    sample15()
    print('PASS | mirror arrays, profile classes and partial checks', *mirror_check())
    print('PASS | aligned columns, conditional differences, lags and ranks', *check_cols())
