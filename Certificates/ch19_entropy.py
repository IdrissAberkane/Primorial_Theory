"""Chapter 19 G. Exact offset and packet arithmetic, numerical tests in nats."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import fsum, log


def require(test):
    if not test:
        raise ArithmeticError("conditional trit check failed")


def encode(g):
    e = b = 0
    for v in g:
        b = 3*b + (1 << e)
        e += v
    return e,b


def decode(n,e,b):
    if n == 1:
        require(b == 1 and e >= 1)
        return (e,)
    w = b - 3**(n-1)
    first = (w & -w).bit_length()-1
    require(first > 0)
    return (first,) + decode(n-1,e-first,w >> first)


def words(e):
    # All compositions of total e. The set bits mark the partial sums.
    for mask in range(1 << (e-1)):
        times = [0]+[i for i in range(1,e) if mask >> (i-1) & 1]+[e]
        yield tuple(b-a for a,b in zip(times,times[1:]))


def separate():
    trials = 0
    for e in range(1,17):
        seen = set()
        for g in words(e):
            k = len(g)
            cost,b = encode(g)
            require(e == cost and g == decode(k,e,b))
            require((k,b) not in seen)
            seen.add((k,b))
            j = k//2
            t,c = encode(g[:j])
            u,d = encode(g[j:])
            require(t+u == e and c*3**(k-j)+(d << t) == b)
            # Directly invert each accelerated step at the least odd start.
            p = 3**k
            a = b * pow(2**e,-1,p) % p
            x = a if a%2 else a+p
            y = x
            for cost in reversed(g):
                y,r = divmod((y << cost)-1,3)
                require(not r and y > 0 and y%2)
            require(y*p + b == (x << e))
            require((y+b//p)%27 == (((x << e)-b%p)//p)%27)
            trials += 1
        require(len(seen) == 1 << (e-1))
    return trials


def entropy(counts):
    total = sum(counts.values())
    return fsum(v/total*log(total/v) for v in counts.values() if v)


def inspect(n,m):
    # Independent exponents conditioned separately to lie in {1,2,3}.
    # The information and block inequalities hold for this finite model too.
    records = [(e,b,2**(3*n-e)) for g in product((1,2,3),repeat=n)
               for e,b in [encode(g)]]
    require(sum(w for e,b,w in records) == 7**n)
    aux = Counter()
    for e,b,w in records:
        aux[e,b%m] += w
    h = []
    for d in range(11):
        table = Counter()
        for e,b,w in records:
            table[e,b%m,b%3**d] += w
        h.append(entropy(table)-entropy(aux))
    for r in (1,2,3):
        q = 3**r
        joint = Counter()
        obs = Counter()
        for e,b,w in records:
            for y in range(q):
                z = ((b+y*3**n)%(q*3**n),b%m,e)
                joint[y,z] += w
                obs[z] += w
        delta = log(q)-h[n+r]+h[n]
        require(abs(log(q)+entropy(obs)-entropy(joint)-delta)<1e-11)
    return h


def compare():
    tests = 0
    for m in (1,5,7,25):
        a = {n:inspect(n,m) for n in range(1,8)}
        def delta(k,r):
            return r*log(3)-a[k][k+r]+a[k][k]
        for k in range(2,8):
            for r in (1,2,3):
                require(-1e-11 <= delta(k,r) <= delta(k-1,r)+1e-11)
                for n in range(1,k-r+1):
                    h = a[n]
                    for j in range(k-n-r+1):
                        require(delta(k,r) <= delta(n+j,r)+1e-11)
                        require(delta(n+j,r) <= r*log(3)-h[n+j+r]+h[n+j]+1e-11)
                        tests += 1
                    require(((k-n)//r)*delta(k,r) <= (k-n)*log(3)-h[k]+h[n]+1e-11)
    return tests


def relative(t,u):
    return t*log(t/u) if t else 0


def packets():
    trials = 0
    for q,cap in [(3,20),(9,3)]:
        for counts in product(range(cap),repeat=q):
            w = sum(counts)
            if not w:
                continue
            delta = log(q)-entropy(Counter(dict(enumerate(counts))))
            d = (w-q*min(counts))/w
            tv = sum(abs(q*c-w) for c in counts)/(2*w*q)
            v = min(counts)/w
            grouped = relative(v,1/q)+relative(1-v,1-1/q)
            require(2*tv*tv <= delta+1e-12)
            require(d*d/(2*(q-1)) <= grouped+1e-12 <= delta+2e-12)
            if sorted(counts)[1] == max(counts):
                require(abs(delta-grouped)<1e-12)
            trials += 1
    fibre = [encode((i,20-i))[1] for i in range(1,20) if (3+2**i)%9 == 5]
    require(fibre == [5,131,8195,524291])
    require([b%7 for b in fibre]==[5]*4 and [b%5 for b in fibre]==[0,1,0,1])
    require([b//9%3 for b in fibre]==[0,2,1,0])
    require([((17*2**20-b)//9)%3 for b in fibre]==[1,2,0,1])
    return trials


def log_upper(x):
    # log x via atanh((x-1)/(x+1)), with a geometric remainder.
    require(1 <= x)
    if x > 2:
        return log_upper(x/2)+log_upper(F(2))
    t = (x-1)/(x+1)
    return 2*(sum(t**i/i for i in range(1,31,2)) + t**31/(31*(1-t*t)))


def bound():
    l,a = F(1828427,10**6),F(1732051,10**6)
    require((l+1)**2 < 8 and a*a>3 and l>a)
    require(3**13 * 1000**24 < 1828**24)
    tail = 2*F(3**13,1)**500/F(1828,1000)**12000
    require(tail < F(1,10**30))
    top = 1+log_upper(F(24000))+log_upper(F(2))+4*log_upper(1+1/(l-a))+F(1,10**30)
    require(top < F(2151,100))
    require(top/2000 < F(104,1000)**2 and 4*top/1000 < F(294,1000)**2)


if __name__ == '__main__':
    bound()
    print(f'PASS | CH19 entropy · {separate():,} decodings, {compare()} block comparisons, '
          f'{packets():,} histograms, rational bounds at k = 13,000')
