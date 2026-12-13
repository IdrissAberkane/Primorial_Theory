"""Finite tests of the labelled expenditure bound and equal-cost trajectory packets."""
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd


def require(b):
    if not b:
        raise ValueError('window directions mismatch')


def path(y, k):
    g = []
    for _ in range(k):
        n = 3*y+1
        e = (n & -n).bit_length()-1
        g.append(e)
        y = n >> e
    return tuple(g), y


def offset(g):
    b, e = 0, 0
    for v in g:
        b = 3*b + (1 << e)
        e += v
    return b


def labelled(a,d,L,K,m):
    r = m//gcd(d,m)
    law = Counter()
    for t in range(L):
        y = a+2*d*t
        g,z = path(y,K)
        require(z*(1 << sum(g)) == 3**K*y+offset(g))
        law[y%m,g] += 1
    overlap = sum(min(F(c,L),F(1,r << sum(g))) for (_,g),c in law.items())
    h = max(0,(L//r).bit_length()-1)
    tail = F(sum(comb(h,j) for j in range(K)), 1 << h)
    upper = tail+F(r*comb(h,K),L)
    lower = tail-F(2*sum(comb(h,j) << j for j in range(K)), 1 << (h+K))
    require(lower <= 1-overlap <= upper)
    return 1-overlap


def selected():
    out = []
    for t in range(4096):
        g,z = path(1+10*t,8)
        if all(x+y == 3 for x,y in zip(g[::2],g[1::2])):
            out.append((t,z%5))
    return out


def table():
    """Enumerate actual itineraries. The input is fixed modulo five."""
    out = Counter()
    for t in range(1 << 18):
        x = 1+10*t
        g,y = path(x,6)
        if any(a+b != 3 for a,b in zip(g[::2],g[1::2])):
            continue
        h,z = path(y,6)
        if any(a+b != 3 for a,b in zip(h[::2],h[1::2])):
            continue
        bx,by = (512*y-729*x)%5,(512*z-729*y)%5
        require(bx == offset(g)%5 and by == offset(h)%5)
        out[bx,by] += 1
    return out


def process():
    tests = 0
    for a in (1,3,7,111):
        for d in (1,5,7,35):
            for m in (5,35):
                for L in (1,7,16,31,64,127,245,512):
                    for k in (1,2,4,6,9,13):
                        labelled(a,d,L,k,m)
                        tests += 1
    require([labelled(a,5,16,2,5) for a in (1,3,7)] == [F(27,128),F(261,1024),F(3,16)])
    tab=table()
    cc=(2,1,2,1,2)
    require(all(tab[i,j] == x*y for i,x in enumerate(cc) for j,y in enumerate(cc)))
    require(sum(max(0,F(n,64)-F(1,25)) for n in tab.values()) == F(81,400))
    sel=selected()
    require(len(sel)==16 and [t for t,z in sel if t>=4000]==[4084])
    require(Counter(z for t,z in sel)=={0:3,1:4,2:3,3:3,4:3})
    weighted=0
    for x in range(1,30):
        for y in range(2,27):
            w=[((t//(100*x))+x)%y for t in range(8000)]
            folded=w[:4096]
            for t in range(4096,len(w)):
                folded[t-4096] += w[t]
            spread=max(folded)-min(folded)
            require(2*spread <= sum(abs(a-b) for a,b in zip([0]+w,w+[0])))
            counts=[folded[t] for t,z in sel]
            n=sum(counts)
            if n:
                require(4*sum(max(0,16*c-n) for c in counts)<=16*16*spread)
                weighted+=1
    return tests,weighted


def cycles():
    tests=0
    for m in range(5,130):
        if gcd(m,6)!=1:
            continue
        r = 8*pow(9,-1,m)%m
        for ell in range(2,24):
            if pow(r,ell,m) not in (1,m-1):
                continue
            if not any(pow(r,v,m) in (2,m-2) for v in range(ell)):
                continue
            for b in (1,2,3):
                n=b*ell
                c=Counter({0:1})
                for t in range(n):
                    d=Counter()
                    for x,weight in c.items():
                        for z in (5,7):
                            d[(9*x+pow(8,t,m)*z)%m] += weight
                    c=d
                cells=[c[i] for i in range(m)]
                require(sum(cells)==2**n and max(cells)-min(cells)==1)
                require(sum(max(m*v-2**n,0) for v in cells)==m-1)
                tests+=1
    return tests


if __name__=='__main__':
    tests,weighted=process()
    print(f'CH21.F {tests} labelled laws, {2**18} two-block paths, {weighted} weighted masks, {cycles()} optimal switch histograms.')
