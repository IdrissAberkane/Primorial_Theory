"""Reproduce the three analytic proof diagrams of Chapter 5.

Compute exact Fourier weights, product windows, buckets and determinants.
Sample the Fejér curve only for drawing. Its mass bound is analytic.
"""
from fractions import Fraction as F
from math import cos, pi, sin, tau
import sys

import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, ROOT, require)
from ch05_rows import head, finish, files


def fejer():
    H = 32
    radius = F(4,H)
    weights = [F(H-abs(j),H) for j in range(1-H,H)]
    require(sum(weights) == H and weights[H-1] == 1)
    # Twice the integral of 1/(4Ht²) from 4/H to infinity is 1/8.
    require(1/(2*H*radius) == F(1,8) and 2*radius == F(1,4))
    head(7, 'Moving the Fejér peak to one side',
         'At H = 32 the central interval extends 4/H in each direction. It contains at least seven eighths of the mass.',
         'The Fejér kernel peaks at 32 and has integral one. Its central interval runs from minus one eighth '
         'to one eighth. Shifting the centre by one eighth to the right of a high point samples the following '
         'quarter turn. Shifting it to the left of a low point samples the preceding quarter turn. '
         'The one-sided variation allowance is 8N/H on either interval.')
    label(41, 167, 'FEJÉR KERNEL')
    right(490, 167, 'Unit integral', 15, grey)
    def x(t):
        return round(284+420*float(t),3)
    def y(z):
        return round(399-6.12*float(z),3)
    rect(x(-radius), y(H), x(radius)-x(-radius), y(0)-y(H), mint)
    for t in [-radius,radius]:
        line(x(t),y(H),x(t),y(0),teal,1.3,'4 4')
    for v in range(0,H+1,8):
        line(x(-.5), y(v), x(.5), y(v), rule)
        right(62,y(v)+5,str(v),14,grey)
    for t in [F(-1,2),-radius,0,radius,F(1,2)]:
        center(x(t),422,str(t).replace('-', '−'),14,grey)
    points = []
    for i in range(-1024,1025):
        t = i/2048
        z = (sin(pi*H*t)/sin(pi*t))**2/H if i else H
        if i % 16 == 0:
            check = sum(float(w)*cos(tau*(j+1-H)*t) for j,w in enumerate(weights))
            require(abs(z-check) < 1e-10)
        points.append(f'{x(t)},{y(z)}')
    g.s.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{blue}" '
               'stroke-width="2.1" stroke-linejoin="round"/>')
    dot(x(0),y(H),4,blue)
    center(153,289,'Left tail',15,grey,500)
    center(415,289,'Right tail',15,grey,500)
    center(284,465,'Both tails together have mass at most 1/8.',16,teal,600)
    line(520,151,520,478,rule,1.3)
    label(548,167,'CENTRAL INTERVAL AFTER SHIFT')
    for i,(name,labels,sign,c,bg) in enumerate((
            ('Near a high point', ('x','x + 4/H','x + 8/H'),1,teal,mint),
            ('Near a low point', ('y − 8/H','y − 4/H','y'),-1,violet,lilac))):
        y0 = 243+146*i
        text(548,y0-37,name,17,c,600)
        rect(577,y0-10,340,20,bg,8)
        line(577,y0,917,y0,c,2)
        for j,t in enumerate(labels):
            x0 = 577+170*j
            if j == 1: dot(x0,y0,6,c)
            else: ring(x0,y0,4,c,2)
            center(x0,y0+31,t,15,ink,500)
        if sign > 0:
            g.arrow(587,y0-15,737,c)
        else:
            line(907,y0-15,757,y0-15,c,2)
            line(765,y0-20,757,y0-15,c,2)
            line(765,y0-10,757,y0-15,c,2)
        text(548,y0+63,('The count error falls by at most 8N/H.' if sign > 0 else
                         'Earlier count errors exceed this one by at most 8N/H.'),15,c,500)
    finish('The solid dot marks each shifted centre. From left to right, the cumulative count can only increase.')


def product_window():
    ms = list(range(8,21))
    ls = list(range(4,13))
    window = {l: [m for m in ms if 60 < m*l <= 105] for l in ls}
    for l,row in window.items():
        require(row == list(range(max(8,60//l+1), min(20,105//l)+1)))
    common = sorted(set(window[6]) & set(window[8]))
    require(window[6] == list(range(11,18)) and window[8] == list(range(8,14)))
    require(common == [11,12,13] and 12 not in window[5] and 15 in window[7])
    head(8, 'The overlap after a shift of two',
         'Keep 60 < mℓ ≤ 105 inside the box 8 ≤ m ≤ 20 and 4 ≤ ℓ ≤ 12. Blue and green cells mark allowed pairs.',
         'The two horizontal rows at ℓ equal to six and eight permit m from eleven to seventeen and from '
         'eight to thirteen respectively. Their common columns are eleven, twelve and thirteen. '
         'The product sixty is excluded while one hundred and five is included.')
    def x(m): return 92+39*(m-8)
    def y(l): return 200+30*(12-l)
    label(41, 165, 'ℓ')
    center(327,165,'m',16,teal,700)
    for l in ls:
        right(58,y(l)+5,l,15,teal if l in (6,8) else grey,700 if l in (6,8) else 500)
        for m in ms:
            col = '#EDF0EE'
            if m in window[l]:
                col = (teal if m in common else mint) if l in (6,8) else pale
            rect(x(m)-17.5, y(l)-13, 35,26,col,3)
            if m in window[l]:
                if l in (6,8):
                    center(x(m),y(l)+5,m,14,paper if m in common else teal,600)
                else:
                    dot(x(m),y(l),3.2,blue)
    for m in ms:
        center(x(m),477,m,14,teal if m in common else grey,600)
    line(602,154,602,478,rule,1.3)
    label(630,165,'INTEGER BOUNDS ON m')
    for l,yy in ((6,212),(8,261)):
        text(630,yy,f'ℓ = {l}',18,ink,600)
        right(948,yy,f'{window[l][0]} ≤ m ≤ {window[l][-1]}',21,teal,600)
    rect(625,287,333,92,mint,6)
    text(643,317,'Common columns',16,teal,600)
    text(643,358,'11, 12, 13',27,teal,700)
    for v, yy, note in [(60,421,'excluded'),(105,459,'included')]:
        text(631,yy,f'{12 if v==60 else 15} × {5 if v==60 else 7} = {v}',17,ink,500)
        right(949,yy,note,16,grey if v==60 else blue,600)
    finish('Only the three dark columns in the two green rows enter their shifted product sum.')


def fractions():
    hs = list(range(4,8))
    ls = list(range(10,20))
    K, P = 10, 5
    width = F(P,K*K)
    bucket = {(h,l): F(h,l)//width for h in hs for l in ls}
    members = [pair for pair,i in bucket.items() if i==6]
    require(members == [(4,12),(4,13),(5,15),(5,16),(6,18),(6,19)])
    def det(a,b):
        h,l = a
        u,v = b
        return h*v-u*l
    for a,i in bucket.items():
        require(width*i <= F(*a) < width*(i+1))
        for b,j in bucket.items():
            if i==j:
                require(abs(det(a,b)) < 4*P)
    examples = [(4,12),(5,15),(5,16)]
    require([det(examples[0],p) for p in examples[1:]] == [0,4])
    head(9, 'Close fractions in the same interval',
         'At K = 10 and P = 5, each interval has width P/K² = 1/20. The grid shows the interval index of each h/ℓ.',
         'The six pairs in interval six are (4,12), (4,13), (5,15), (5,16), (6,18) and (6,19). '
         'Among them, 4/12 and 5/15 coincide while 5/16 is distinct. Their determinants relative '
         'to 4/12 are zero and four. All absolute determinants in a common interval are below twenty.')
    label(42,165,'h')
    center(348,165,'ℓ',16,teal,700)
    for l in ls:
        center(96+55*(l-10),195,l,15,grey)
    for h in hs:
        yy = 226+44*(h-4)
        right(55,yy+6,h,16,grey,600)
        for l in ls:
            xx = 96+55*(l-10)
            i = bucket[h,l]
            c,bg = grey,'#EDF0EE'
            if i == 6:
                c,bg = teal,mint
                if (h,l) in examples:
                    c,bg = paper,(blue if (h,l)==examples[-1] else teal)
            rect(xx-25,yy-19,50,38,bg,4)
            center(xx,yy+6,str(i),17,c,600)
    label(643,165,'INTERVAL 6')
    right(954,165,'[0.30, 0.35)',17,teal,600)
    text(643,210,'Reference',16,ink)
    right(953,210,'4/12 = 1/3',19,teal,600)
    line(643,228,955,228,rule)
    for y0,frac,formula,j,c in [(262,'5/15','4 × 15 − 5 × 12',0,teal),
                               (335,'5/16','4 × 16 − 5 × 12',4,blue)]:
        text(643,y0,frac,19,c,700)
        right(954,y0,f'j = {j}',20,c,700)
        text(643,y0+25,f'{formula} = {j}',16,ink)
    def x(v): return round(76+845*float((v-6*width)/width),3)
    yy = 440
    line(x(6*width),yy,x(7*width),yy,teal,2.1)
    dot(x(6*width),yy,5,teal)
    ring(x(7*width),yy,5,teal,2)
    for frac in sorted(set(F(*a) for a in members)):
        col = blue if frac==F(5,16) else teal
        dot(x(frac),yy,5.5,col)
        caption = '4/12 = 5/15 = 6/18' if frac == F(1,3) else str(frac)
        center(x(frac),yy-16,caption,15,col,600)
    for i, t in [(6,'0.30'),(7,'0.35')]:
        center(x(i*width),yy+31,t,15,grey,600)
    finish('A shared interval allows equal and unequal fractions. In either case the determinant satisfies |j| < 4P = 20.')


if __name__ == '__main__':
    for plate in (fejer, product_window, fractions):
        plate()
    require(len(files) == 3)
    for name,val in files.items():
        path = ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:
            path.write_text(val, encoding='utf-8')
        require(path.read_text(encoding='utf-8') == val)
    print('PASS | 3 Chapter 5 proof diagrams for Fejér shifts, product windows and determinant bounds')
