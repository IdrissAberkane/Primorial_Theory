"""Finite tests of weighted progression envelopes in Chapter 23, Part B."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement


def boundary(w):
    return sum(max(0, y-x) for x,y in zip((0,)+w, w))


def chords(scores, x):
    """Allow all pairs of arbitrary index intervals, including both empty."""
    rows = [(0, 0)] + [(j-i, sum(scores[i:j])) for i in range(len(scores))
                      for j in range(i+1, len(scores)+1)]
    best = None
    for m,s in rows:
        if m > x:
            continue
        for n,t in rows:
            if x > n or m == n:
                continue
            v = ((n-x)*s + (x-m)*t)/(n-m)
            best = v if best is None else max(best, v)
    return best


def layers():
    checks = 0
    for L in range(1,6):
        for w in product(range(4), repeat=L):
            if not any(w):
                continue
            layersum = [0]*L
            rises = 0
            for cut in range(1,max(w)+1):
                inside = False
                for i,v in enumerate(w):
                    if v>=cut and not inside:
                        rises += 1
                    inside = v>=cut
                    layersum[i] += inside
            assert rises == boundary(w) and tuple(layersum)==w
            checks += 1
    # Four sites. All length differences 1,...,4 divide 12, so at integer
    # mean length every optimizing two-layer profile fits this integer grid.
    scores_checked = 0
    for x in range(1,5):
        allowed = [w for w in product(range(13),repeat=4)
                   if sum(w) == 12*x and boundary(w)<=12]
        for f in product((-1,0,2),repeat=4):
            high = max(sum(t*z for t,z in zip(w,f)) for w in allowed)
            assert high == 12*chords(f,F(x))
            scores_checked += 1
    assert chords([1,1,0,0,1,1], F(4)) == 3
    return checks, scores_checked


def tv(v):
    W, N = sum(v), len(v)
    return F(sum(abs(a*N-W) for a in v), 2*N*W)


def upper(h, x, L, R):
    if h in (0,R):
        return F(0)
    peak = F(h*(R-h), R)
    if x<=h:
        return x*(R-h)/R
    tail = h + R*((L-h)//R)
    if x<=tail:
        return peak
    j=L%R
    end = min(j,h)-F(h*j,R)
    return ((L-x)*peak+(x-tail)*end)/(L-tail)


def progression():
    checks = room = 0
    for R in range(1,10):
        for L in range(1,15):
            for ix in range(1,2*L+1):
                x = F(ix,2)
                pairs = []
                for i in range(L+1):
                    for j in range(i+1,L+1):
                        if i <= x <= j:
                            # Scale away all denominators.
                            cells = [0]*R
                            for a in range(L):
                                cells[a%R] += (2*j-ix)*(a<i)+(ix-2*i)*(a<j)
                            pairs.append(cells)
                for N in (R,2*R,3*R):
                    actual = max(tv(v+[0]*(N-R)) for v in pairs)
                    pred = max(upper(h,x,L,R)/x+F(h,R)-F(h,N) for h in range(R+1))
                    assert actual == pred
                    checks+=1
                    if N == R and L>=x+R:
                        sharp = max(F(min(x,h),x)*(1-F(h,R)) for h in range(R+1))
                        assert actual==sharp
                        if x>=R//2:
                            assert actual==F(R*R//4,R*x)
                        room+=1
    assert tv([3]*3+[1]*3)==F(1,4)
    assert tv([3]*3+[1]*3+[0]*6)==F(1,2)
    v = [0]*35
    for i in range(87):
        v[i%35] += 18 + 17*(i<52)
    assert sum(v)==2450 and tv(v)==F(306,2450)
    return checks, room


def clips():
    # Integral deletion and the grid of masses 1/N, which contains both
    # fractional optima for every integral capacity vector and mass.
    checks = 0
    for N in range(1,5):
        for c in combinations_with_replacement(range(4),N):
            for scale in [1,N]:
                extremes = {}
                for v in product(*(range(scale*t+1) for t in c)):
                    n = sum(v)
                    if n==0 or n%scale:
                        continue
                    M = n//scale
                    val = sum(abs(a*N-n) for a in v)
                    lo,hi = extremes.get(M,(val,val))
                    extremes[M] = min(val,lo),max(val,hi)
                for M,(lo,hi) in extremes.items():
                    m,j = divmod(M,N)
                    A = sum(min(a,m) for a in c)
                    s = sum(a>m for a in c)
                    overlap = N*A+j*min(s,M-A) if scale==1 else sum(min(N*a,M) for a in c)
                    high = max(min(M,sum(c[h:]))*N-(N-h)*M for h in range(N+1))
                    assert lo == 2*scale*(M*N-overlap)
                    assert hi == 2*scale*high
                    checks+=1
    assert tv([F(5,3)]*3+[1]*3)==F(1,8)
    assert tv([2,2,1,1,1,1])==F(1,6)
    assert tv([3,3,2,0,0,0])==F(1,2)
    return checks


if __name__ == '__main__':
    a,b = layers()
    c,d = progression()
    print(f'PASS CH23 B | {a} layers, {b} signed optima, {c} orbit envelopes, '
          f'{d} sharp length tests, {clips()} clipping extrema')
