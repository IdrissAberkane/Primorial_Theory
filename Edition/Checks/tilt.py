"""Exact tail, overshoot and moment tests for the two tilted cylinder inequalities."""
from fractions import Fraction as F
from math import comb


def step(p):
    # Push through one complete exponent period. Geometric continuation
    # supplies a common denominator 2^(2*len(p))-1.
    m = len(p)
    new = [0]*(3*m)
    for x,w in enumerate(p):
        if not w:
            continue
        y = 3*x+1
        for g in range(1,2*m+1):
            y=(y + (y%2)*3*m)//2
            new[y] += w << (2*m-g)
        assert y == 3*x+1
    assert sum(new) == sum(p)*((1 << (2*m))-1)
    return new


def check(p, r, previous):
    assert len(p) == 3**r
    mass = sum(p)
    f = [F(len(p)*w,mass) for w in p]
    Z = [max(h,previous[i%len(previous)]) for i,h in enumerate(f)]
    A = sum(h*w for h,w in zip(Z,p))/mass
    E = sum(h*w for h,w in zip(f,p))/mass
    assert sum(h*h for h in Z) <= len(p)*(2*A-1)
    assert E >= A*A/(2*A-1)
    assert A >= 1+F(142,1000)*r
    # The RHS is decreasing between consecutive support points of H_r.
    qmass = F()
    tested = 0
    k = r
    while 2**k <= len(p):
        height = F(len(p),2**k)
        qmass += F(comb(k-1,r-1)*3**r,4**k)
        for t,arr,coeff in [(height,Z,F(2,3)),(3*height/4,f,F(1,4))]:
            if t >= 1:
                prob = F(sum(w for x,w in zip(arr,p) if x >= t),mass)
                assert prob*t >= coeff*qmass
                tested += 1
        k += 1
    return Z,tested


def main():
    assert 3**861 > 2**1361
    p,Z,total = [1],[1],0
    for r in range(1,8):
        p = step(p)
        Z, tested = check(p,r,Z)
        total += tested
    print('TILT exact stationary cylinders through depth 7,',total,'tilted thresholds')


if __name__ == '__main__':
    main()
