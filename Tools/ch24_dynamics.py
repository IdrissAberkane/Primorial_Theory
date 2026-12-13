"""Stationary columns and exact one-tree and inverse laws for radix sixteen."""
from fractions import Fraction
from math import comb
from ch24_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, gold, sand, blue,
                           pale, rect, text, line, dot, center, require)


def choices():
    head(9,'One choice changes the parent of two',
         'The contracting letters must cover all nine classes. Choose one offset per column.',
         'The clock excludes offset 9 in the first column. At class 5, selecting 14 instead of 5 gives a'
         ' second fixed point. Each of the two cases occurs in thirty-two stationary tables.')
    for y,label in ((174,'Class mod 9'),(238,'First offset'),(301,'Second offset')):
        text(44,y,label,20,navy,630)
    n=1
    for i in range(9):
        x=254+82*i
        center(x,174,i,19,navy,640)
        for k in range(2):
            d=i+9*k
            y=205+63*k
            c,bg=blue,pale
            if i==5:
                c,bg=(teal,mint) if k==0 else (gold,sand)
            if i in (0,7,8):
                c,bg=(paper,navy) if k==0 else (grey,paper)
            if d<16:
                rect(x-33,y,66,47,bg,6)
                if d==9:
                    line(x-18,y+25,x+18,y+25,grey,2)
                center(x,y+32,d,22,c,650)
                if k==1 and d!=9:
                    n*=2
            else:
                center(x,y+32,'—',19,grey,600)
    require(n==64)
    line(40,188,960,188)
    for i,(d,c,bg) in enumerate(((5,teal,mint),(14,gold,sand))):
        x=45+469*i
        j=(7*d)%16
        parent=(2*(9 if j==2 else 1)+15)//16
        require(parent==i+1 and (7*j)%16==d)
        rect(x,345,441,124,bg,9)
        center(x+221,382,f'Choose offset {d} on label {j}',20,c,620)
        center(x+221,420,f'Parent of 2 is {parent}',26,c,700)
        center(x+221,449,f'{n//2} tables',17,c,580)
    finish('The clock rules out 9. Dark cells are compulsory. The five blue columns give two choices each.')


def distance(t,r):
    return sum(Fraction(comb(t,k)*9**k*7**(t-k),16**t)
               * (1-Fraction(1,3**max(0,r-2*k))) for k in range(t+1))


def experiments():
    head(10,'Two trees or one, the same curves',
         'For either table, compare the forward layer at one root with the inverse from a point start.',
         'Left, the occupied fraction of binary cells halves at each depth. Right, exact distance to uniform'
         ' for the inverse with unit letters exposed and contracting letters hidden, at three precisions.')
    for x,label,den in ((94,'Occupied binary fraction',2),(581,'Worst inverse TV',1)):
        center(x+180,171,label,22,navy,660)
        for i in range(5):
            y=394-47*i
            line(x,y,x+357,y,rule,1.4)
            text(x-12,y+5,f'{i/(4*den):g}',15,grey,550,'end')
        for t in range(1,9):
            center(x+(t-1)*51,419,t,15,grey,620)
        for r,c in ([(0,blue)] if den==2 else [(5,navy),(3,gold),(1,teal)]):
            for t in range(1,9):
                f=Fraction(7*8**(t-1),16**t) if den==2 else distance(t,r)
                require(0<f<Fraction(1,den))
                px=x+(t-1)*51
                py=round(394-188*den*float(f),3)
                if t!=1:
                    line(px-51,prev,px,py,c,2.4)
                dot(px,py,4.2,c)
                prev=py
    require(distance(2,3)==Fraction(1771,3456))
    center(273,456,'Depth in reduced letters',17,blue,630)
    center(760,448,'Inverse steps',16,navy,630)
    for x,r,c in ((604,1,teal),(720,3,gold),(836,5,navy)):
        dot(x,472,5,c)
        text(x+11,478,'1 trit' if r==1 else f'{r} trits',16,c,630)
    finish('Read one digit block per step. On the right the record names every unit letter and marks the other steps.')


if __name__ == '__main__':
    choices()
    experiments()
    verify()
    print('PASS CH24 dynamics figures | 24.9 and 24.10')
