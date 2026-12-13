"""Reproduce the two Chapter 23 synthesis plates with rational probabilities."""
from fractions import Fraction as F
from itertools import product
import ch04_geometry as geometry
from ch23_plate import head, finish, verify
from ch04_geometry import (rect, line, text, center, dot, navy, grey, teal, mint,
                           gold, sand, blue, pale, violet, lilac, require, rule)


def budget():
    def error(t):
        even = (1-t)+6*t
        votes = 2*(1-t)+6*t
        excess = even/votes-F(1,2)
        require(excess == 3*t/(2+4*t))
        return excess

    maximum = error(F(1,2))
    require(maximum == F(3,8) and error(F(0)) == 0)
    rows = []
    for n in range(1, 101):
        best, count = max((error(F(b,n)),b) for b in range(n+1) if 2*b <= n)
        require(count == n//2)
        gap = maximum-best
        require(gap == (F(3,16*n-8) if n%2 else F(0)))
        if n in (1,2,3,4,5,7,9):
            rows.append((n,count,best,gap))
    head(15, 'How much can a mean budget change the even share?',
         'A costs 0 and gives one even and one odd vote. B costs 2 and gives six even votes. The budget is 1.',
         'The excess over one half rises from zero under a per-packet cap to three eighths '
         'when half the packets may be B. The table shows the attainable excess and gap for whole packets.')
    text(40,166,'Excess even share',19,navy,700)
    text(507,166,'3t / (2 + 4t)',19,teal,700,'end')
    line(540,151,540,475,rule)
    text(570,166,'N whole packets at mean cost at most 1',19,navy,700)
    def coord(t):
        return 84+round(810*t,3), 421-round(552*error(t),3)
    for k in range(4):
        y = 421-69*k
        line(84,y,489,y,rule,1)
        text(72,y+5,str(F(k,8)),16,grey,500,'end')
    for k in range(5):
        x,y = coord(F(k,8))
        line(float(x),214,float(x),421,rule)
        center(float(x),446,str(F(k,8)),16,grey,500)
    pts = ' '.join(f'{float(x)},{float(y)}' for x,y in (coord(F(k,160)) for k in range(81)))
    geometry.s.append(f'<polyline points="{pts}" fill="none" stroke="{teal}" stroke-width="4"/>')
    dot(84,421,6,gold)
    dot(489,214,6,teal)
    text(135,409,'Cap on each packet',17,gold,650)
    text(489,202,'Mean cap',17,teal,650,'end')
    center(286,478,'Fraction t of packets chosen as B',17,navy,600)
    xs = [602,687,797,907]
    for x,label in zip(xs,['N','B count','Excess','Gap']):
        center(x,201,label,16,grey,600)
    for idx, row in enumerate(rows):
        n = row[0]
        y = 211+38*idx
        rect(570,y,390,34,mint if n%2==0 else pale,4)
        for i,(x,value) in enumerate(zip(xs,row)):
            color = navy if i<2 else (teal if n%2==0 else blue)
            center(x,y+24,str(value),19,color,650 if i>=2 else 500)
    finish('The best mix uses ⌊N/2⌋ B packets. The gap below 3/8 is zero for even N and 3/(16N − 8) for odd N.')


def kernels():
    space = range(6)
    ident = [[F(x==y) for y in space] for x in space]
    def average(q):
        return [[F(q,6) if (x-y)%q == 0 else F(0) for y in space] for x in space]
    def tv(p,q):
        return sum(abs(a-b) for a,b in zip(p,q))/2
    def coefficient(mat):
        return max(tv(x,y) for x,y in product(mat,repeat=2))
    a,b = average(2), average(3)
    ab = [[sum(a[x][i]*b[i][y] for i in space) for y in space] for x in space]
    uniform = [F(1,6)]*6
    require(all(row == uniform for row in ab))
    rows = [('Point at zero',ident,grey,'#E7ECEF'), ('Parity only',a,blue,pale),
            ('Modulo 3 only',b,violet,lilac), ('Parity, then mod 3',ab,teal,mint)]
    require([coefficient(m) for _,m,_,_ in rows] == [1,1,1,0])
    require([tv(m[0],uniform) for _,m,_,_ in rows] == [F(5,6), F(1,2), F(2,3), 0])
    head(16, 'Two averages that erase all memory together',
         'Start at zero modulo six. Each step draws uniformly from the class of its input for that step.',
         'A parity average sends zero to 0, 2 and 4. A separate average modulo three sends zero to 0 and 3. '
         'The composition gives every cell one sixth for every starting point. Each step alone can keep two inputs disjoint.')
    text(40,172,'Operation',17,grey,600)
    for j in space:
        center(267+73*j,172,j,17,grey,600)
    for x,label,desc in [(768,'TV from','uniform'),(904,'Worst pair','TV')]:
        center(x,157,label,16,grey,600)
        center(x,177,desc,16,grey,600)
    for k,(label,m,c,bg) in enumerate(rows):
        y = 191+k*62
        if k==3:
            y += 14
            line(40,y-12,960,y-12,rule)
        text(40,y+33,label,19,c,700)
        for j,w in enumerate(m[0]):
            x = 267+73*j
            if w:
                rect(x-33,y,66,50,bg,5)
                center(x,y+33,str(w),22,c,700)
            else:
                center(x,y+32,'0',18,grey,450)
        center(768,y+33,str(tv(m[0],uniform)),22,c,700)
        center(904,y+33,str(coefficient(m)),22,c,700)
    text(40,478,'Worst pair TV compares the output laws from the two most distinguishable starting cells.',17,grey,500)
    finish('Starting cells 0 and 1 stay disjoint under either step alone. After both steps every input gives the same law.')


if __name__ == '__main__':
    budget()
    kernels()
    verify()
