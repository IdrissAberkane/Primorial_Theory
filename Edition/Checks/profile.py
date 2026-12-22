"""Compare the two readings of the Goldbach core and check the plotted profile."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path
from xml.etree import ElementTree


def z(b):
    return isqrt(2*b-1)+1


def period(b):
    return prod(p for p in (2,3,5,7,11,13) if p<=z(b))


def direct(X,k):
    total = 0
    for b in range(X//2+1,X+1):
        m = period(b)
        total += sum(gcd(b*b-(k+d)**2,m)==1 for d in range(b-z(b)))
    return total


def check_box(X,k):
    # Reconstruct integer b,d by the inverse map, retaining signs.
    t = 0
    for x in range(-k,-k+X+1):
        if not x%2:
            continue
        for y in range(k,k+2*X+1):
            if not y%2 or not X<x+y<=2*X:
                continue
            b,d = (x+y)//2, (y-x)//2-k
            if 0<=d<b-z(b):
                assert x==b-d-k and y==b+d+k
                if gcd(x*y,period(b))==1:
                    t += 1
    assert t==direct(X,k)


def check_lifts():
    counts = [direct(12,k) for k in range(30)]
    mean = F(sum(counts),30)
    assert mean==F(139,30)
    lifts = counts[2::6]
    assert lifts==[4,6,3,5,6]
    bit = lambda n: int(100*n<99*mean)
    joint = Counter((bit(lifts[0]),bit(n)) for n in lifts)
    assert joint=={(1,1):2,(1,0):3}
    assert sum(abs(joint[i,j]-joint[j,i]) for i in range(2) for j in range(2))==6
    return lifts


def check_figure(lifts):
    path = Path(__file__).resolve().parents[1]/'Figures'/'profile.svg'
    tree = ElementTree.parse(path)
    pts = tree.find('.//*[@id="profile-curve"]').get('points').split()
    assert len(pts)==101
    labels = [el.text for el in tree.iter() if el.tag.endswith('}text')]
    assert list(map(int,labels[-11:-1]))==[j for i,v in enumerate(lifts) for j in (2+6*i,v)]
    with localcontext() as ctx:
        ctx.prec = 40
        # Integral comparison gives H_n-log(n+1) < gamma < H_n-log(n).
        n = 10000
        harmonic = sum(D(1)/j for j in range(1,n+1))
        lo = harmonic-D(n+1).ln()
        hi = harmonic-D(n).ln()
        def ratio(a,g):
            return ((1+(2*a-1).ln())*g.exp()/(2*a))**2
        assert ratio(D('1.2'),hi)<D('.99')
        assert ratio(D('1.25'),lo)>1
        assert ratio(D('1.241'),hi)<1<ratio(D('1.243'),lo)
        # Tighten the drawing check with the trapezoid error on 1/x.
        g = hi-D(1)/(2*n)
        for j,point in enumerate(pts):
            x,y = map(D,point.split(','))
            a = 1+D(j)/400
            assert x==96+2656*(a-1)
            assert abs(y-(358-900*(ratio(a,g)-D('.78'))))<D('.001')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    n = 0
    for X in (12,16,19,24,40,59,80):
        for k in range(-4*X,4*X+1):
            check_box(X,k)
            n += 1
    check_figure(check_lifts())
    print('PASS',n,'translated polygons, five shared-prefix lifts and 101 curve points')
