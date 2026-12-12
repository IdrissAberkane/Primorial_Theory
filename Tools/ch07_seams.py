"""CH07. Integer graphs of two consecutive letters with shared primes."""
from fractions import Fraction as F
from math import gcd, lcm, tau

import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, ROOT, require)

from ch07_plate import head, finish, files, verify


def hidden():
    inputs = list(range(3, 21, 2))
    ys = [F(2*u, 3) for u in inputs]
    zs = [(3*y-2)/4 for y in ys]
    actual = [(u, int(y), int(z)) for u,y,z in zip(inputs,ys,zs)
              if y.denominator == z.denominator == 1]
    require(all(z == F(u-1,2) and z.denominator == 1 for u,z in zip(inputs,zs)))
    require(actual == [(3+6*j, 2+4*j, 1+3*j) for j in range(3)])
    require(ys[1] == F(10,3) and zs[1] == 2)
    head(1, 'The endpoint equation hides a division by three',
         'Apply A in the u coordinate, then divide 3y − 2 by 4. The simplified equation accepts every odd u.',
         'The formal endpoint (u minus 1) divided by 2 is integral on all nine odd inputs. '
         'Only 3, 9 and 15 have an integral intermediate value. '
         'The input 5 would give 2 but fails at 10 thirds.')
    label(39,167,'TWO TESTS')
    for x,col,name in [(361,teal,'BOTH STEPS LEGAL'),(640,gold,'FAILED FIRST STEP')]:
        dot(x,162,5,col)
        text(x+13,167,name,14,col,700,sp=0.8)
    for i,(u,y,z) in enumerate(zip(inputs,ys,zs)):
        x=286+79*i
        ok=y.denominator == 1
        color=teal if ok else gold
        if ok:
            rect(x-34,184,68,185,mint,7)
        if i==1:
            rect(x-34,184,68,185,sand,7)
        center(x,214,u,23,navy,700)
        center(x,263,z,21,blue,650)
        center(x,312,y,18,color,650)
        center(x,357,z if ok else '×',23,color,700)
    line(40,228,957,228)
    line(40,277,957,277)
    for y,name,col in [(214,'Input   u',navy),(263,'Candidate   (u − 1) / 2',blue),
                       (312,'First step   y = 2u / 3',ink),(357,'Legal output   z',teal)]:
        text(40,y,name,18,col,600)
    rect(40,390,444,88,sand,8)
    label(59,418,'FALSE POSITIVE',gold)
    text(59,455,'u = 5',21,navy,650)
    g.arrow(126,448,163,gold)
    text(179,455,'10/3',21,gold,700)
    text(253,454,'No legal path to 2 here.',16,ink,500)
    rect(499,390,461,88,mint,8)
    label(519,418,'SURVIVING PROGRESSION')
    for x,n in zip([576,730,883],['3 + 6j','2 + 4j','1 + 3j']):
        center(x,455,n,21,teal,700)
    for x in [628,782]:
        g.arrow(x,448,x+48,teal)
    finish('One in three candidates survives. The endpoint requires odd u and the first step requires a multiple of three.')


def dial(cx,cy,m,r,color):
    rad=57
    ring(cx,cy,rad,rule,2)
    for a in range(m):
        x,y=g.point(cx,cy,rad,tau*a/m)
        dot(x,y,15,color if a==r else '#E7EDF0')
        center(x,y+5,a,15,paper if a==r else grey,700)
    center(cx,cy+6,f'mod {m}',16,color,700)


def handoff():
    M,E,D,N = 2,6,3,5
    k = gcd(M,E)
    step = lcm(M,E)
    require(k == 2 and step == 6 and F(D,M)*F(E,N) == F(9,5))
    residues = [r for r in range(E) if r%M == 0 and (N*r-4)%E == 0]
    require(residues == [2])
    rows = []
    for u in range(1,37):
        y,r = divmod(M*u,D)
        z,t = divmod(N*y-4,E)
        if r==0 and t==0:
            rows.append((u,y,z))
    require(rows == [(3+9*j,2+6*j,1+5*j) for j in range(4)])
    head(2, 'Two arithmetic systems share a middle residue',
         'The first letter gives y = 2u / 3. The second requires z = (5y − 4) / 6 to be an integer.',
         'The output of A must be even. The second letter requires two modulo six. '
         'These agree modulo two, and y runs through two plus six j. '
         'The input stride is nine and the output stride is five.')
    line(456,156,456,474)
    label(40,166,'OUTPUT OF A',blue)
    label(258,166,'NEXT INPUT',violet)
    dial(125,261,M,0,blue)
    dial(344,261,E,residues[0],violet)
    center(125,363,'Even y',18,blue,650)
    center(344,363,'y ≡ 2  (mod 6)',18,violet,650)
    rect(40,386,384,88,mint,8)
    center(232,418,'The clocks agree modulo 2.',18,ink,550)
    center(232,452,'gcd(2, 6) = 2      lcm(2, 6) = 6',18,teal,700)
    label(490,166,'FOUR CONSECUTIVE PATHS')
    X=[507,614,754,895]
    for x,t,c in zip(X,['j','u','y','z'],[grey,blue,violet,teal]):
        center(x,201,t,19,c,700)
    for i,row in enumerate(rows):
        yy=230+39*i
        center(X[0],yy+6,i,17,grey,600)
        for x,t,c,bg in zip(X[1:],row,[blue,violet,teal],[pale,lilac,mint]):
            rect(x-49,yy-17,98,33,bg,5)
            center(x,yy+7,t,20,c,700)
        for x in X[1:-1]:
            g.arrow(x+57,yy,x+83,grey)
    for x,t,c in zip(X[1:],['3 + 9j','2 + 6j','1 + 5j'],[blue,violet,teal]):
        center(x,402,t,19,c,700)
    line(490,421,960,421)
    label(490,457,'JACOBIAN')
    right(944,458,'(3 / 2) × (6 / 5) = 9 / 5',23,navy,700)
    finish('The shared factor 2 reduces both strides. The two Haar volume ratios still multiply.')


if __name__ == '__main__':
    hidden()
    handoff()
    require(len(files)==2)
    verify()
    print('PASS | 2 Chapter 7 plates, hidden prefix division and compatible shared-prime transfer')
