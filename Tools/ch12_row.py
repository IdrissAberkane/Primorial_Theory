"""Recompute the four-band Pascal class and its numerical-window bounds."""
from itertools import accumulate
from math import comb, log10
import sys
from ch12_plate import head, finish, verify, ROOT
import ch04_geometry as g
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            right, dot)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch12_row import example, band_stats, equal_bands, variation, class_count


def trace(points, c, w):
    path = ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)
    g.s.append(f'<polyline points="{path}" fill="none" stroke="{c}" '
               f'stroke-width="{w}" stroke-linejoin="round"/>')


def coarse(xs, W):
    head(11, 'Four readings of a prime spin path',
         'At n = 100,000,001 the 1,228 odd primes below 10,000 give one neutral step, at 17.',
         'The four displacements are −6, −19, −13 and −13. The full path finishes at −51. '
         'The four readings and neutral location leave more than 2 to the power 1207 paths.')
    path = list(accumulate(xs, initial=0))
    stats = band_stats(equal_bands(xs, 4))
    require(class_count(stats) == W)
    def x(i):
        return 80 + (865/1228)*i
    def y(d):
        return 200 - 3.2*d
    text(40, 161, 'CUMULATIVE SPIN', 14, teal, 700, sp=0.8)
    line(557, 156, 585, 156, blue, 2)
    text(593, 161, 'Actual path', 15, navy, 600)
    line(724, 156, 752, 156, gold, 3)
    text(761, 161, 'Band displacements', 15, navy, 600)
    for i in range(4):
        rect(x(i*307), 172, x(307)-x(0), 223, (pale, mint)[i % 2])
    for d in (0,-20,-40,-60):
        line(80,y(d),945,y(d),grey if d == 0 else rule)
        right(70,y(d)+5,str(d).replace('-','−'),15,grey,500)
    for i in range(5):
        xp = x(307*i)
        line(xp,172,xp,395,grey,1,'4 5')
        center(xp,416,307*i,14,grey,500)
    trace(((x(i),y(a)) for i, a in enumerate(path)), blue, 1.4)
    trace(((x(i),y(path[i])) for i in range(0, 1229, 307)), gold, 2.5)
    for i in range(0, 1229, 307):
        xp = x(i)
        yp = y(path[i])
        dot(xp,yp,5,gold)
        if i:
            center(xp+18 if i<1228 else xp-15,yp-16,str(path[i]).replace('-','−'),16,gold,700)
    for j,(m,d) in enumerate(stats):
        xp = x(307*(j+0.5))
        center(xp,447,f'{(m+d)//2} plus   ·   {(m-d)//2} minus',16,navy,600)
        center(xp,472,f'Displacement   −{-d}',15,teal,600)
    finish('Keep the zero at 17. Reordering the signs within the four bands leaves over 2¹²⁰⁷ paths.')


def resolution(xs, W):
    head(12, 'How much detail survives the cuts?',
         'The same 1,228 spins, read at different resolutions and compared with the whole numerical window.',
         'Optimizing the band boundaries increases the recorded variation. Among signs with the four '
         'fixed readings, fewer than one in ten thousand can come within 459 mismatches of any '
         'integer in the interval from 100 million to 200 million.')
    text(40, 164, 'TOTAL ABSOLUTE DISPLACEMENT', 14, teal, 700, sp=0.8)
    text(532, 164, 'BOUND ON EXCEPTIONAL PROBABILITY', 14, teal, 700, sp=0.8)
    line(502,151,502,482)
    rect(49, 184, 12, 12, blue, 2)
    text(69, 195, 'Equal bands', 15, navy, 500)
    rect(205, 184, 12, 12, teal, 2)
    text(225, 195, 'Best cuts', 15, navy, 500)
    for i in (0,250,500):
        line(78,425-i*0.39,470,425-i*0.39)
        right(72,431-i*0.39,i,14,grey,500)
    v = variation(xs,64)
    require([v[2**i-1] for i in range(7)] == [51,67,113,181,263,359,499])
    for j in range(7):
        b = 2**j
        a = sum(abs(d) for _,d in band_stats(equal_bands(xs,b)))
        z = v[b-1]
        xx = 102+56*j
        rect(xx-17,425-0.39*a,16,0.39*a,blue,2)
        rect(xx+1,425-0.39*z,16,0.39*z,teal,2)
        center(xx+9,417-0.39*z, z,15,teal,700)
        center(xx,448,b,15,grey,500)
    center(275,476,'Number of bands',16,navy,600)
    text(532,194,'Conditional on the four bands in Figure 12.11',15,navy,500)
    def x(i):
        return 599+(i-420)*5.8
    def y(lg):
        return 225-lg*14
    for level,lab in ((0,'1'),(-4,'10⁻⁴'),(-8,'10⁻⁸'),(-12,'10⁻¹²')):
        line(x(420),y(level),x(480),y(level),grey if level==-4 else rule)
        right(588,y(level)+5,lab,15,grey,500)
    for i in (420,440,460,480):
        line(x(i),225,x(i),425,rule)
        center(x(i),448,i,15,grey,500)
    def bound(r):
        return min(0, log10(2*10**8*sum(comb(1227,j) for j in range(r+1)))-log10(W))
    require(bound(459)<-4<bound(460))
    trace(((x(r),y(bound(r))) for r in range(420,481)),blue,2.7)
    line(x(459),y(bound(459)),x(459),425,gold,1,'4 4')
    dot(x(459),y(bound(459)),5,gold)
    right(x(459)-13,y(bound(459))-13,'459 mismatches',16,gold,700)
    center(775,476,'Hamming radius',16,navy,600)
    finish('With probability above 99.99%, at least 460 spins differ from every row in [100,000,000, 200,000,000).')


if __name__ == '__main__':
    xs, W = example()
    coarse(xs, W)
    resolution(xs, W)
    verify()
    print('PASS | 1228 spins, seven adaptive resolutions and radius crossing at 459')
