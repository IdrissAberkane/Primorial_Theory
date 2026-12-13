"""Exact independent finite checks of CH14.002. Run with python3 -B."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("CH14 double boundary mismatch")


def spin(a, q):
    return int(0 < 2*a < q)-int(q < 2*a)


def tick_stats(profiles):
    """Sweep both sides of each positive jump in the pooled empirical CDF."""
    pts = Counter()
    W = B = mass = charge = tot = 0
    tight = True
    for q, col in profiles.items():
        n = sum(col)
        mass += n
        W += F(n, q)
        residues = [0]
        for a,w in enumerate(col):
            if w:
                pts[F(a, q)] += w
            tot += F(w*a,q)
            charge += w*spin(a,q)
            residues.append(residues[-1] + w*q-n)
        require(residues[-1] == 0)
        b = max(residues)-min(residues)
        tight &= b == col[0]*q-n
        B += F(b,q)
    count = hi = lo = 0
    for x,w in sorted(pts.items()):
        lo = min(lo, count-mass*x)
        count += w
        hi = max(hi, count-mass*x)
    d = hi-lo
    require(count == mass and abs(charge) <= 2*B and d <= W+B)
    require(abs(tot-F(mass,2)) <= d)
    if sum(sum(c)>0 for c in profiles.values()) >= 2:
        require((d == W+B) == tight)
    return mass, charge, d, tot/mass, W, B


def runs(q, start, L):
    counts = Counter(n%q for n in range(start,start+L))
    return [counts[a] for a in range(q)]


def check_runs():
    checks = 0
    for q in (3,5,7,9,11,13,15,17,19):
        for L in range(1,3*q+1):
            m,r = divmod(L,q)
            bounds = [set() for _ in range(q+1)]
            for a in range(q):
                c = runs(q,a,L)
                t = tick_stats({q:c})
                require(t[2] == F(L+r*(q-r),q) and abs(t[1]) <= min(r,q-r))
                for h,occ in enumerate(bounds):
                    occ.add(sum(c[:h])-m*h)
                    # Compare all possible grid endpoints of shortest circular arcs.
                    if h:
                        require(max(sum((c+c)[i:i+h]) for i in range(q))-F(L*(h-1),q) <= t[2])
                checks += 1
            for h,occ in enumerate(bounds):
                require(min(occ) == max(0,r+h-q) and max(occ) == min(h,r))
    return checks


def layers():
    checks = 0
    for row in product(range(5),repeat=6):
        w = (0,)+row+(0,)
        variation = sum(abs(x-y) for x,y in zip(w,w[1:]))
        bands = sum(x<=k<y for k in range(4) for x,y in zip(w,w[1:]))
        require(variation == 2*bands)
        checks += 1
    return checks


def windows(N,L,strict):
    top = N+L
    cols = {}
    for q in range(3,isqrt(top-1)+1,2):
        if any(q%d == 0 for d in range(3,isqrt(q)+1,2)):
            continue
        a = max(N,q*q+strict)
        if a >= top:
            continue
        # Exact progression counts by endpoint floors, including residue zero.
        cols[q] = [(top-1-t)//q - (a-1-t)//q for t in range(q)]
    M,g,d,c,W,B = tick_stats(cols)
    Q = sum(cols)
    require(W-len(cols) <= d <= W+F(Q,4))
    require(abs(M*(1-2*c)-W) <= Q and 2*abs(g) <= Q)
    return M,g,d,c,W,B


def check():
    require(tick_stats({7:runs(7,57,10)})[2] == F(22,7))
    R = windows(45,10,0)
    require(R == (26,1,F(7),F(32,91),F(130,21),F(32,21)))
    require(windows(45,10,1)[:3] == (25,1,6))
    for k in (0,1):
        m,g,d,c,W,B = tick_stats({3:runs(3,30,4),5:runs(5,30+k,6)})
        require(W+B == 4 and d == 4-k and m == 10 and g == k)
    n = 0
    for p in product(range(3),repeat=8):
        if any(p[:3]) and any(p[3:]):
            tick_stats({3:p[:3],5:p[3:]})
            n += 1
    print(f'{check_runs()} integer runs, {layers()} rows and {n} weighted clock pairs')
    for N in (100,1000,10000,100000):
        for strict in (0,1):
            for L in (1,isqrt(N),N):
                M,g,d,c,W,B = windows(N,L,strict)
                if L == N:
                    print(N,strict,M,g,d,format(float(W),'.6f'),format(float(M*(1-2*c)),'.6f'))


if __name__ == '__main__':
    check()
