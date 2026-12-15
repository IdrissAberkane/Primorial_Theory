"""CH14.THM001. Independent cell and edge calculations on a perforated rectangle."""
from itertools import product
from collections import Counter
from fractions import Fraction as F

primes = (3,5,7)


def spin(x, q):
    r = x % q
    return 0 if not r else (1 if 2*r < q else -1)


def primitive(x, q):
    return sum(spin(u,q) for u in range(x % q))


def potential(v):
    x,j = v
    return sum(primitive(x,q) for q in primes[:j-1])


def field(v, w, theta):
    x,j = v
    y,k = w
    assert abs(x-y) + abs(j-k) == 1
    if y != x:
        return -(y-x)*theta*sum(spin(min(x,y),q) for q in primes[:j-1])
    return (k-j)*(1-theta)*primitive(x,primes[min(j,k)-1])


def loop(vertices, labels, charge):
    ends = vertices[1:] + vertices[:1]
    direct = sum(field(v,w,t) for v,w,t in zip(vertices,ends,labels))
    turn = sum((labels[i]-labels[i-1])*potential(v) for i,v in enumerate(vertices))
    assert direct == charge + turn
    return direct


def hole():
    v = [(51,2),(51,3),(52,3),(52,2)]
    assert list(map(potential,v)) == [0,0,1,0]
    readings = [loop(v,[0,t,r,0],-1) for t,r in [(0,0),(1,0),(0,1),(1,1)]]
    assert readings == [-1,-2,0,-1]
    return readings


def boundary(cells):
    edges = Counter()
    for x,j in cells:
        pts = [(x,j),(x+1,j),(x+1,j+1),(x,j+1)]
        for v,w in zip(pts,pts[1:]+pts[:1]):
            if edges[w,v]:
                edges[w,v] -= 1
            else:
                edges[v,w] += 1
    return [edge for edge,n in edges.items() if n]


def check():
    whole = set(product(range(49,54),(1,2,3)))
    cells = whole - {(51,2)}
    def total(C):
        return sum(spin(x,primes[j-1]) for x,j in C)
    assert total(whole) == 2 and total(cells) == 1
    b = boundary(cells)
    costs = [potential(v)-potential(w) for v,w in b]
    assert sum(costs) == 0
    assert sum(abs(c) for c in costs) == 2*sum(max(0,c) for c in costs)
    assert all(field(v,w,1) - field(v,w,0) == c for (v,w),c in zip(b,costs))
    baseline = sum(field(v,w,0) for v,w in b)
    assert baseline == total(cells)
    ext = [sum(field(v,w,int(sign*c>0)) for (v,w),c in zip(b,costs)) for sign in (-1,1)]
    radius = sum(abs(c) for c in costs)//2
    assert ext == [baseline-radius,baseline+radius]
    assert len(b)==20
    # Every binary choice on the outer loop, including the reversed orientation.
    outside = ([(x,1) for x in range(49,54)] + [(54,j) for j in (1,2,3)]
               + [(x,4) for x in range(54,49,-1)] + [(49,j) for j in (4,3,2)])
    assert set(zip(outside,outside[1:]+outside[:1])) == set(boundary(whole))
    values = Counter(loop(outside,bits,2) for bits in product(range(2),repeat=16))
    assert all(values[x]==values[4-x] for x in values)
    for t in (F(-1,2),F(0),F(2,3),F(1)):
        assert loop(outside[::-1],[t]*16,-2)==-2
    for labels in product(range(-1,3),repeat=4):
        loop([(51,2),(51,3),(52,3),(52,2)],labels,-1)
    assert max(values)-2+1==radius
    print('PASS | 65,536 outer assignments, 256 inner assignments, constant reversals. Full range',ext)


if __name__=='__main__':
    hole()
    check()
