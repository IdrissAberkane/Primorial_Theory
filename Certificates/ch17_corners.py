"""CH17.LEM003 and CH17.LEM004. Exact checks without real or complex rounding."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod


def corners(g, points):
    c = dict(g)
    for i in range(len(points[0])):
        c = {p:c[p]-c.get(p[:i]+(p[i]+1,)+p[i+1:],0) for p in points}
    return {p:x for p,x in c.items() if x}


def norm2(n):
    a,b,c = n
    return (a-c)**2 + (b-c)**2 - (a-c)*(b-c)


def plate():
    points = list(product(range(3),repeat=2))
    for accept in (lambda i,j:j<2, lambda i,j:i+j<4, lambda i,j:(i+j)%3!=2):
        law = {p:int(accept(*p)) for p in points}
        n = tuple(sum(law[p] for p in points if sum(p)%3==k) for k in range(3))
        yield law,n,norm2(n)


def signed_tests():
    checks = 0
    base = 11
    for d in (1,2):
        indices = list(product(range(3),repeat=d))
        masks = []
        for flags in product((0,1), repeat=len(indices)):
            g = dict(zip(indices,flags))
            c = corners(g,indices)
            for p in indices:
                assert sum(v for r,v in c.items() if all(x<=y for x,y in zip(p,r)))==g[p]
            masks.append((g,c))
        for a in indices:
            height = {p:base+sum(x*y for x,y in zip(a,p)) for p in indices}
            den = lcm(*height.values())
            for s in (1,2):
                masses = {p:(den//h)**s for p,h in height.items()}
                # Scale the bound by base^(s+d). Keep coefficients of sqrt(3)
                # separate. Select every complete cancelling coordinate.
                cost = {}
                for r in indices:
                    axes = [i for i in range(d) if r[i]==2]
                    k = len(axes)
                    cost[r] = (k%2, prod(range(s,s+k))*prod(a[i] for i in axes)*
                               3**(k//2)*base**(d-k)*den**s)
                for signs in product((-1,1),repeat=d):
                    cell = {p:sum(x*y for x,y in zip(p,signs))%3 for p in indices}
                    for g,c in masks:
                        n = [0]*3
                        for p in indices:
                            n[cell[p]] += masses[p]*g[p]
                        bound = [0,0]
                        for r,v in c.items():
                            ix,b = cost[r]
                            bound[ix] += abs(v)*b
                        u,v = bound
                        excess = norm2(n)*base**(2*(s+d))-u*u-3*v*v
                        assert excess<=0 or excess*excess<=12*u*u*v*v
                        checks += 1
    return checks


def ratio_tests():
    checks = 0
    for m in range(1,9):
        n = 2**m
        k = (n+1+(m%2==0))//3
        for plus in range(m+1):
            values = [0]
            for i in range(m):
                values += [(x+(1 if i<plus else -1))%3 for x in values]
            assert max(values.count(r) for r in range(3))==k
        for size in range(1,n+1):
            for D in (F(1),F(105,104),F(147,143),F(2)):
                best = max(D*j/(D*j+size-j)
                           for j in range(max(0,size-(n-k)),min(size,k)+1))
                t = min(k,size)
                assert best==D*t/(D*t+size-t)
                assert (best<=F(7,20))==(13*D*t<=7*(size-t))
                checks += 1
    return checks


def event_tests():
    tests = 0
    for w in range(1,26):
        for v in range(w//3+1):
            for a in range(w):
                high = min(w-a,w-2*v)
                low = max(0,v-a)
                assert (20*high<=7*(w-a))==(40*3*v>=39*w+21*a)
                for mass in range(v,w-2*v+1):
                    for lost in range(max(0,a-(w-mass)),min(a,mass)+1):
                        assert low<=mass-lost<=high
                        tests += 1
    return tests


if __name__ == '__main__':
    assert [(n,k) for _,n,k in plate()]==[((2,2,2),0),((3,2,3),1),((3,3,0),9)]
    assert norm2((21,21,18))==norm2((22,19,19))==9
    print('PASS | CH17 physical boundaries.',signed_tests(),'corner tests,',
          ratio_tests(),'binary thresholds,',event_tests(),'deletions.')
