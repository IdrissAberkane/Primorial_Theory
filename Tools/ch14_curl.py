"""Exact directed boundaries and mean energies on odd prime periods for CH14."""
from fractions import Fraction as F
from math import prod
import sys
import ch04_geometry as g
from ch04_geometry import (dot, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            violet)
from ch14_plate import ROOT, head, finish, verify
sys.path.insert(0, str(ROOT/'Certificates'))
from ch14_curl import spin, poisson, var


def directed_loop(x, y, w, h, color, clockwise):
    # SVG ordinate increases downwards. Set the direction on the top edge first.
    corners = [(x,y), (x+w,y), (x+w,y+h), (x,y+h)]
    if not clockwise:
        corners.reverse()
    for (x1,y1),(x2,y2) in zip(corners,corners[1:]+corners[:1]):
        line(x1,y1,x2,y2,color,4)
        dot(x1,y1,2,color)
        u,v=(x1+x2)//2,(y1+y2)//2
        a,b=(x2-x1)//w,(y2-y1)//h
        points=[(u+11*a,v+11*b),(u-7*a+8*b,v-7*b-8*a),(u-7*a-8*b,v-7*b+8*a)]
        polygon=' '.join(f'{xx},{yy}' for xx,yy in points)
        g.s.append(f'<polygon points="{polygon}" fill="{color}"/>')


def signed(d):
    return str(d) if not d else f'{d:+d}'.replace('-','−')


def rectangle():
    head(1,'Circulation around a missing cell',
         'Each tile shows a spin. The two paths keep the fourteen retained cells on the left.',
         'The outside boundary goes counterclockwise and contributes plus two. A clockwise path '
         'around the removed positive spin at integer 51 and prime 5 contributes minus one. '
         'Both the surviving row and column sums give a total of one.')
    ns = range(49,54)
    qs = (7,5,3)
    hole = (51,5)
    X,Y,S = 115,194,72
    kept = {(n,q):spin(n,q) for n in ns for q in qs if (n,q)!=hole}
    rows = [sum(kept.get((n,q),0) for n in ns) for q in qs]
    columns = [sum(kept.get((n,q),0) for q in qs) for n in ns]
    require(rows==[2,-1,0] and columns==[0,0,1,3,-3])
    require(sum(columns)==sum(rows)==1 and spin(*hole)==1)
    center(65,174,'Prime',16,grey,600)
    center(539,174,'At fixed q',16,grey,600)
    for i,n in enumerate(ns):
        x=X+S*i
        center(x+36,174,n,18,navy,600)
        center(x+36,454,signed(columns[i]),20,navy,700)
        for j,q in enumerate(qs):
            y=Y+S*j
            if (n,q)==hole:
                center(x+36,y+33,'+1',20,violet,700)
                center(x+36,y+49,'out',14,violet,600)
                continue
            v=kept[n,q]
            bg,fg={0:(pale,blue),1:(mint,teal),-1:(sand,gold)}[v]
            rect(x+2,y+2,S-4,S-4,bg)
            center(x+36,y+44,signed(v),24,fg,700)
    for j,q in enumerate(qs):
        center(65,Y+S*j+43,q,20,navy,600)
        center(539,Y+S*j+43,signed(rows[j]),20,navy,700)
    directed_loop(X,Y,5*S,3*S,navy,False)
    directed_loop(X+2*S,Y+S,S,S,violet,True)
    center(65,446,'At fixed n',16,grey,600)
    center(65,464,'total',16,grey,600)
    center(539,454,'+1',21,teal,700)
    line(607,156,607,476)
    for y,c,title,total,desc in [(183,navy,'Outer loop','+2','Counterclockwise'),
                               (292,violet,'Inner loop','−1','Clockwise at n = 51, q = 5')]:
        text(643,y,title,21,c,700)
        text(947,y,total,24,c,700,'end')
        text(643,y+32,desc,17,grey)
    line(643,368,947,368)
    text(643,409,'Net circulation',21,teal,700)
    text(947,409,'+1',24,teal,700,'end')
    text(643,451,'2 − 1 = 0 + 0 + 1 + 3 − 3',18,navy,600)
    finish('Integers increase to the right and primes increase upward. The missing spin splits the run at 5.')


def energies(primes):
    r=len(primes)
    B=sum(map(var,primes))/(r*r)
    R0=F(r*r-1,12*r*r)*sum(F(q-1,q) for q in primes)
    minimum=sum(poisson(q,r) for q in primes)
    require(B<=minimum<=B+R0<=r*B)
    return B,minimum,B+R0,r*B


def tori():
    head(2,'The energy saved by a second direction',
         'Each group uses the first r odd primes over one common period Q. Bar labels round to three decimals.',
         'Groups show the lower bound B, minimum energy, trial energy and best one-direction energy. '
         'At four primes they are 0.275, 0.443, 0.528 and 1.101. Each height is a mean square.')
    colors=(blue,teal,violet,gold)
    for x,c,label in zip((86,285,502,723),colors,
                         ('Floor  B','Minimum  E*','Trial  B + R₀','One direction  rB')):
        rect(x,154,15,15,c,2)
        text(x+24,168,label,17,c,700)
    bottom = 426
    for i in range(5):
        val=F(3*i,10)
        y=bottom-round(190*val)
        line(81,y,960,y,navy if i==0 else rule)
        text(67,y+5,f'{float(val):.1f}',15,grey,500,'end')
    for r in range(1,5):
        primes=(3,5,7,11)[:r]
        data=energies(primes)
        if r==2:
            require(data==(F(44,225),F(16528,64575),F(517,1800),F(88,225)))
        xc=190+220*(r-1)
        for j,(value,c) in enumerate(zip(data,colors)):
            x=xc+48*j-72
            height=round(float(190*value),4)
            rect(x-16,round(bottom-height,4),32,height,c,2)
            center(x,round(bottom-height-8,3),f'{float(value):.3f}',14,c,700)
        center(xc,454,f'r = {r}',17,navy,700)
        center(xc,477,f'Q = {prod(primes)}',15,grey)
    finish('At four primes, allowing both edge components lowers the minimum mean energy from 1.101 to 0.443.')


rectangle()
tori()
verify()
