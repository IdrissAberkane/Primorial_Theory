"""Finite exact checks for Chapter 14, numerical and depth windows."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache


def check(ok):
    if not ok:
        raise ArithmeticError('ACV window mismatch')


def parent(u):
    # Work in original odds to check the half-coordinate formulas separately.
    x = 2*u-1
    if x%4 == 3:
        p = (3*x+1)//2
    elif x%8 == 1:
        p = (3*x+1)//4
    else:
        p = (x-1)//4
    check(p%2 == 1)
    return (p+1)//2


def cost(u):
    return int(u%4 != 3)


@lru_cache(None)
def depth(u):
    if u == 1:
        return 0
    return depth(parent(u)) + cost(u)


def children(u):
    yield 4*u-1
    if u%3 == 0:
        yield 2*u//3
    if u%3 == 1 and u > 1:
        yield (4*u-1)//3


def entrance(L):
    signs = [int(parent(u)<=L)-int(parent(u)>2*L) for u in range(L+1,2*L+1)]
    check(signs.count(1) == signs.count(-1) == (L+2)//3)
    prefix = []
    z = 0
    for s in signs:
        z += s
        prefix.append(z)
    check(min(prefix) == 0 and z == 0 and prefix[0] == 1)
    if L == 8:
        check(prefix == [1,1,2,1,1,0,1,0])
    if L <= 128:
        w = [F(1,6*u-2) for u in range(L+1,2*L+1)]
        check(sum(x*y for x,y in zip(signs,w)) ==
              sum(v*(a-b) for v,a,b in zip(prefix,w,w[1:])) > 0)


def current(a,b,K,weighted):
    def w(u,k):
        return F((k+1)**2,6*u-2) if weighted else 1
    W = range(a,b+1)
    bounds = Counter()
    for v in range(2,4*b+1):
        p = parent(v)
        for k in range(K+2):
            if k >= depth(v):
                continue
            t = k-cost(v)
            entered = v in W and k <= K
            left = p in W and 0 <= t <= K
            if entered and not left:
                bounds['floor' if t<0 else 'below' if p<a else 'above'] += w(v,k)
            if left and not entered:
                bounds['roof' if k>K else 'low' if v<a else 'high'] += w(v,k)
    divergence = sum(w(u,k)-sum(w(v,k+cost(v)) for v in children(u))
                     for u in W for k in range(K+1) if depth(u)>k)
    flux = sum(bounds[t] for t in ('floor','below','above')) - sum(bounds[t] for t in ('roof','low','high'))
    check(divergence == flux)
    if not weighted:
        check(-flux == sum(min(depth(u),K+1) for u in W if u%3 != 2))
        if (a,b,K)==(9,16,2):
            check([bounds[t] for t in ('floor','below','above','roof','low','high')] == [6,4,6,5,4,24])
    return flux


def excursions(j):
    L = 2**j
    m = j//2
    records = {}
    counts = Counter()
    for u in range(L+1,2*L+1):
        v = u
        peak = 0
        # Every slope is recorded in quarters.
        num = 1
        word = ()
        for i in range(1,m+1):
            a = (6,3,6,1)[v%4]
            word += (a,)
            num *= a
            v = parent(v)
            peak = max(peak,v)
            check(L*num < v*4**i and 3*v*4**i <= 7*L*num)
        counts[word] += 1
        records[u] = peak
    check(len(counts)==3**m)
    for word,n in counts.items():
        check(n * 2**(2*m-word.count(6)) == L)
    for h in (2,3,4,5,8,12,16,32):
        crossed = {u for u,v in records.items() if v>L*h}
        check(3*h*len(crossed)<=7*L)
        tilted = 0
        stopped = 0
        for word,n in counts.items():
            num = 1
            first = False
            for i,a in enumerate(word,1):
                num *= a
                if not first and num >= h*4**i:
                    first = True
                    check(2*num < 3*h*4**i)
                    stopped += n
            if num >= h*4**m:
                tilted += n*num
        check(2*tilted <= 3*h*4**m*stopped and stopped <= len(crossed))
        if (j,h)==(6,3):
            check(len(crossed)==15 and records[128]==432 and tilted==27*4**m)
            phase = {u for u in records if u%2==0 and (2*u-1)%3==0}
            check(len(phase)==11 and all(depth(u)>0 for u in phase))
            check(sorted(2*u-1 for u in crossed & phase)==[159,183,207,231,255])


def mesh(j,m):
    """Check all rescaled ancestors and the finite error in (62a)."""
    L = 2**j
    groups = {}
    for u in range(L+1, 2*L+1):
        v = u
        word = []
        N = D = 1
        Y = F(0)
        peak = 0
        for step in range(m):
            code = (6,3,6,1)[v % 4]
            word.append(code)
            v = parent(v)
            peak = max(peak,v)
            N *= 1 if code==1 else 3
            D *= 2 if code==6 else 4
            # Same right-closed cell for u and D*v/N at every prefix.
            check((u-1)//D == (v-1)//N)
            Y = max(Y,F(N,D))
        key = tuple(word)
        if key not in groups:
            groups[key] = (D,Y,[],[])
        d,y,slots,peaks = groups[key]
        check((d,y)==(D,Y))
        slots.append((u-1)//D)
        peaks.append(peak)
    check(len(groups)==3**m)
    for d,y,slots,peaks in groups.values():
        check(slots == list(range(L//d,2*L//d)))
    for h in map(F,('3/2','2','9/4','5/2','3','4','6','100')):
        actual = active = 0
        approx = F(0)
        for d,y,slots,peaks in groups.values():
            number = sum(v > L*h for v in peaks)
            expected = len(peaks)*max(0,min(1,2-h/y))
            check(abs(number-expected) <= int(2*y>h))
            active += int(2*y>h)
            actual += number
            approx += expected
        check(h*actual <= 2*L and h*active <= 2*3**m)
        check(abs(actual-approx)<=active)
        if h>=2:
            check(h*approx<=3*L//2 and h*actual<=3*L//2+2*3**m)
        if (j,m,h)==(6,3,3):
            check((actual,approx,active)==(15,F(136,9),5))


for j in range(2,15):
    for m in range(1,j//2+1):
        mesh(j,m)
print('CH14 mesh OK | 49 bands with truncations, 392 threshold comparisons')
for j in range(1,17):
    entrance(2**j)
for j in range(2,15):
    excursions(j)
regions = [(1,N) for n in (1,2,3,5,8,13,16,23) for N in (n,4*n-1)]
regions += [(3,9),(9,16),(13,29),(17,32)]
for a,b in regions:
    for K in (0,1,2,5,10,30):
        current(a,b,K,True)
        current(a,b,K,False)
for n in (1,2,3,5,8,13,16,23):
    for K in (0,1,2,5,10,30):
        def J(N):
            return current(1,N,K-1,False)-current(1,N,K,False)
        check(J(n)<=sum(depth(i)>K for i in range(1,n+1))<=2*J(4*n-1))
check(3**7>2**11 and 25*100>21*112)
print('CH14 window OK | 16 bands | 240 depth cuts | 48 increments | 13 dyadic excursion laws')
