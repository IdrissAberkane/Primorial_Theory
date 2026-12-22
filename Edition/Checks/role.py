"""Exchange one retained draw with an independent physical draw."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt


def exchange(weights, keep, q):
    # Draw labelled sites, before aggregating into residues.
    pair = Counter()
    retained, omitted = Counter(), Counter()
    h, w = sum(weights), 0
    for i, wi in enumerate(weights):
        a = (2*i+1) % q
        if keep[i]:
            w += wi
            retained[a] += wi
            for j,wj in enumerate(weights):
                pair[a,(2*j+1) % q] += wi*wj
        else:
            omitted[a] += wi
    assert w
    x = sum(max(0,v-pair[b,a]) for (a,b),v in pair.items())
    y = sum(max(0,(h-w)*retained[a]-w*omitted[a]) for a in range(q))
    z = sum(min(retained[a]*omitted[b],retained[b]*omitted[a])
            for a,b in product(range(q),repeat=2))
    assert 0 <= y <= x <= w*(h-w) and bool(x)==bool(y)
    assert w*(h-w)-x == z
    return F(y,w*h), F(x,w*h), F(h-w,h)


def integer_enclosure(n, p, d, scale):
    # Floor of scale times n^(-p/d) for a power of two denominator d.
    z = scale**d // n**p
    while d > 1:
        z = isqrt(z)
        d //= 2
    return z,z+1


def first_atoms(p,d,q):
    # Sandwich the lost mass for x = 1 mod 4, using only two atoms in
    # each cell below and allowing the entire integral tail above.
    scale = 10**32
    down,up = zip(*(integer_enclosure(6*j-2,p,d,scale) for j in range(1,2*q+1)))
    tail = F(p,p-d)*integer_enclosure(6*q,p,d,scale)[1]
    lo = hi = 0
    for i,j in product(range(1,q+1),repeat=2):
        a,b = sorted((i,j))
        # Two exact sites at opposite membership levels in each cell.
        ar,au = (a,a+q) if a%2 else (a+q,a)
        br,bu = (b,b+q) if b%2 else (b+q,b)
        assert (ar%2,au%2,br%2,bu%2)==(1,0,1,0)
        lower = min(down[ar-1]*down[bu-1],down[au-1]*down[br-1])
        if i%2 and j%2:
            lo += lower
        # Apply the two one-sided bounds before the minimum.
        ra,ua = (up[a-1],0) if a%2 else (0,up[a-1])
        rb,ub = (up[b-1],0) if b%2 else (0,up[b-1])
        upper = min((ra+tail)*(ub+tail),(ua+tail)*(rb+tail))
        assert lower <= upper <= tail*(up[b-1]+tail)
        hi += upper
    assert lo >= scale*sum(j*integer_enclosure(72*q*j,p,d,scale)[1]
                           for j in range(1,q+1,2))
    assert hi <= tail*sum((2*j-1)*up[j-1] for j in range(1,q+1)) + (q*tail)**2


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    assert exchange([1]*4,[1,1,0,0],3)==(F(1,4),F(3,8),F(1,2))
    assert exchange([3,1,0,2],[1,1,0,0],3)==(F(1,12),F(1,12),F(1,3))
    count = 0
    for weights in product((1,2),repeat=6):
        for keep in product((0,1),repeat=6):
            if not any(keep):
                continue
            rows = {q:exchange(weights,keep,q) for q in (1,3,5,7,9,15)}
            for q,row in rows.items():
                assert all(row[1]<=other[1] for m,other in rows.items() if m%q==0)
                if q>=6:
                    assert row[0]==row[1]==row[2]
            count += len(rows)
    print('PASS',count,'independent draw tables and all divisibility comparisons')
    for p,d in [(9,8),(3,2),(2,1),(3,1)]:
        for q in range(1,32,2):
            first_atoms(p,d,q)
    assert 3*17**4>20**4 and 20*777611894>17*912882630
    print('PASS 64 weighted comparisons, the critical exponent and the late factor')
