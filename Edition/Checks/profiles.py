"""Independent finite tests for profiles, exchanges and placements. No analytic claims."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, prod


def trace(bits, h):
    n = len(bits)
    turns, rem = divmod(h, n)
    row = bits + bits
    return tuple(turns * sum(bits) + sum(row[i:i+rem]) for i in range(n))


def exchanges(bits, h, sample, modulus):
    # Compare complete three-dimensional tables, including the diagonal.
    n = len(bits)
    counts = trace(bits, h)
    t = Counter((i % modulus, counts[i % n], counts[(i+1) % n]) for i in sample)
    defect = sum(max(0, v-t[z,b,a]) for (z,a,b),v in t.items())
    shared = sum(min(v, t[z,b,a]) for (z,a,b),v in t.items() if a > b)
    assert defect + 2*shared == sum(bits[i%n] != bits[(i+h)%n] for i in sample)
    return defect


def peak(bits):
    # Multiply all prefix errors by the period.
    n, c = len(bits), sum(bits)
    lo = hi = x = 0
    for bit in bits:
        x += n*bit-c
        lo, hi = min(lo,x), max(hi,x)
    assert x == 0
    return hi-lo


def mechanical(n, c, intercept=0):
    return tuple(((i+1)*c+intercept)//n - (i*c+intercept)//n for i in range(n))


def small_cycles():
    masks = runs = pairs = 0
    for n in range(1,12):
        balanced = {mechanical(n,c,a) for c in range(n+1) for a in range(n)}
        for f in product(range(2),repeat=n):
            d = peak(f)
            assert d >= n-gcd(n,sum(f))
            assert (d < n) == (f in balanced)
            masks += 1
            if n > 9:
                continue
            for h in range(1,n+2):
                counts = trace(f,h)
                assert exchanges(f,h,range(n),1) == 0
                a = sum(f)
                sample = range(a,a+n//2+1)
                hidden = exchanges(f,h,sample,1)
                assert hidden == abs(counts[a%n]-counts[sample.stop%n])
                assert hidden <= exchanges(f,h,sample,2) <= exchanges(f,h,sample,6)
                runs += 1
        if n > 7:
            continue
        rows = list(product(range(2),repeat=n))
        for h in range(1,n+1):
            g = gcd(h,n)
            profiles = [(f,trace(f,h)) for f in rows]
            for (f,u),(v,w) in combinations(profiles,2):
                diff = [a-b for a,b in zip(f,v)]
                constant = diff == diff[g:]+diff[:g]
                assert (u==w) == (constant and sum(diff[:g])==0)
                if u==w:
                    assert any(all(f[i::g]) for i in range(g))
                err = [abs(a-b) for a,b in zip(u,w)]
                zero = {x for x in range(n) if f[x]==v[x]==0}
                if len({x%g for x in zero})==g:
                    r = max(next(i for i in range(n) if (x+i*h)%n in zero) for x in range(n))
                    assert sum(map(abs,diff)) <= r*sum(err)
                    assert max(map(abs,diff)) <= 2*((r+1)//2)*max(err)
                assert sum(map(abs,diff)) <= sum(err)+sum(abs(a-b) for a,b in zip(trace(f,h+1),trace(v,h+1)))
                pairs += 1
    print(masks,'binary masks,',runs,'exchange experiments,',pairs,'inverse comparisons')


def capacity():
    trials = 0
    for n in range(1,65):
        intervals = {(h,t):(n*t+h-1)//h for h in range(1,n+1) for t in range(h+1)}
        words = [mechanical(n,c) for c in range(n+1)]
        for (h,t),c in intervals.items():
            assert min(trace(words[c],h)) >= t
            assert c*h >= n*t > (c-1)*h
            trials += 1
    print(trials, 'least all-arc budgets')


def primitive(m):
    # One representative per orbit of the cyclic translations.
    out = []
    for bits in product(range(2),repeat=m):
        if all(bits < bits[i:]+bits[:i] for i in range(1,m)):
            out.append(bits)
    return out


def products():
    clocks = {m:primitive(m) for m in (2,3,4,5,7,8,9,11,13)}
    cases = labels = 0
    matched = []
    for size in (2,3,4):
        for axes in combinations(clocks,size):
            if sum(axes)>20 or any(gcd(i,j)>1 for i,j in combinations(axes,2)):
                continue
            n = prod(axes)
            blocks = {m:[bits*(n//m) for bits in clocks[m]] for m in axes}
            for cols in product(*(blocks[m] for m in axes)):
                f = [all(s) for s in zip(*cols)]
                if sum(f)<2:
                    continue
                d = peak(f)
                assert d>=n
                sharp = (len(axes)==2 and axes[0]==2 and
                         sum(cols[1][:axes[1]])==2 and (1,1) in zip(cols[1],cols[1][1:]))
                assert (d==n)==sharp
                if sharp:
                    matched.append(axes)
                cases += 1
                labels += n
    assert matched==[(2,q) for q in (3,5,7,9,11,13)]
    print(cases,'product translation classes,',labels,'labelled products, equality at',matched)


def rectangles():
    for k in (1,2,3,4):
        goal = sum(1 << (i*k+i) for i in range(k))
        options = {sum(1 << (i*k+j) for i in range(k) for j in range(k)
                       if (u>>i)&(v>>j)&1) for u in range(2**k) for v in range(2**k)}
        masks = {0}
        for b in range(k+1):
            assert min((u^goal).bit_count() for u in masks)==k-b
            if b<k:
                masks = {u|v for u in masks for v in options}
    assert [i for i in range(35) if i%5==0 and i%7<3]==[0,15,30]
    print('All unions through four rectangles on a four-by-four square.')


def passes(x, clocks):
    return all((x*x-1)%q for q in clocks)


def centres():
    for m in range(10):
        for word in product((0,1), repeat=m):
            initial = 1
            for b in word:
                initial = 2*initial+b
            assert initial == 2**m + sum(b << i for i,b in enumerate(word[::-1]))
    assert [x for x in range(16,32) if passes(x,[2,3])] == [18,24,30]
    assert [x for x in range(7,25) if passes(x,[2,3])] == [12,18,24]
    assert [x for x in range(7,25) if passes(x,[2,3,5])] == [12,18]
    table = []
    for k in range(2,5):
        qs = [2,3,5,7][:k]
        f = tuple(passes(x,qs) for x in range(210))
        c = trace(f,13)
        table.append([(c[x],c[x+1]) for x in (78,84,90)])
        for h in range(1,211):
            if h%6:
                assert exchanges(f,h,range(210),6)==2*sum(f)
                assert exchanges(f,h,(78,84,90),1)==sum(f[x] for x in (78,84,90))
            else:
                assert any(f[x] and f[(x+h)%210] for x in range(210))
    assert table==[[(3,2)]*3,[(2,1),(1,1),(2,1)],[(0,0),(0,0),(1,1)]]
    assert exchanges(f,13,range(73,91),1)==1 and (c[73],c[91])==(0,1)
    assert peak(f)==615 and sum(f[168:]+f[:43])==9
    assert sum(f[:168])==11 and sum(f[:43])==5
    primes = [i for i in range(2,128) if all(i%j for j in range(2,i))]
    launches = 0
    for i,p in enumerate(primes[1:],2):
        h = p*p-p-2
        q = next(q for q in primes if h%q)
        assert 3<=q<=p
        # Count on the two shifted ranges using prefix tables, without
        # reducing endpoints beyond the physical limit to primality.
        counts = [0]
        for x in range(p*p+q*h+1):
            counts.append(counts[-1]+passes(x,primes[:i]))
        for x in range(p+2,p*p):
            if x%6:
                continue
            j = next(j for j in range(1,q) if (x+j*h)%q in (1,q-1))
            end = x+j*h
            a,b = counts[end]-counts[x],counts[end+1]-counts[x+1]
            assert a-b==passes(x,primes[:i])
            if (p,x)==(11,60):
                assert (q,j)==(5,2) and passes(168,primes[:i])
            launches += 1
    print('Labelled exchanges through 210 and',launches,'physical launches through 127.')


def fixed_length():
    qs = [211,3,5]
    y = 409
    length = y*y-y-1
    counts,errors = [],[]
    for k in (1,2,3):
        m = prod(qs[:k])
        c = sum(gcd(x+17,m)==1 for x in range(y+1,y*y))
        counts.append(c)
        errors.append(c-length*prod(Q(q-1,q) for q in qs[:k]))
    assert counts==[166081,110722,88579] and errors==[Q(x,211) for x in (181,402,617)]
    assert counts[0]-counts[1]==55359 and errors[0]-errors[1]==Q(-221,211)
    for axes in (qs,[3,5,7,11],[3,5,7,13],[3,5,7,17],[3,5,7,19]):
        n = prod(axes)
        mask = [gcd(x,n)==1 for x in range(n)]
        r = length%n
        # Enumerate starts by sliding. Check the divisor formula independently.
        c,total = sum(mask[:r]),0
        for a in range(n):
            total += (n*c-r*prod(q-1 for q in axes))**2
            c += mask[(a+r)%n]-mask[a]
        v = Q(total,n**3)
        if axes==qs:
            assert v==Q(528724,667815)
        right = 0
        for bits in product((0,1),repeat=len(axes)):
            d = prod(q for q,b in zip(axes,bits) if b)
            weight = prod(Q(q-2,q) for q,b in zip(axes,bits) if not b)
            t = Q(length%d,d)
            right += weight*t*(1-t)
        assert right==v
    print('Fixed length 166871. Both signs, prefix costs and all five variance comparisons.')


if __name__=='__main__':
    small_cycles()
    capacity()
    products()
    rectangles()
    centres()
    fixed_length()
