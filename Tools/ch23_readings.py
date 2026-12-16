"""Exact history masses and moving-window counts for Chapter 23 I and M."""
from fractions import Fraction
from itertools import product
from math import comb, prod

import ch23_plate as plate
from ch04_geometry import (rect, line, text, center, dot, require, grey, teal, mint, navy,
                           gold, sand, pale, blue, rule)


def histories():
    plate.head('17a','The first difference appears on the third draw',
               'A hidden row stays fixed. Each draw samples one of its four columns with replacement.',
               'Each pair has the same total for the two tables. Each three-letter history changes by two units out of 32.')
    groups=((4,1,1),(0,3,3))
    def units(row,word):
        mass=sum(prod(Fraction(t if bit else 4-t,4) for bit in word) for t in row)/3
        assert (mass*32).denominator==1
        return int(mass*32)
    for i,(label,color,bg) in enumerate([('Table A     4, 1, 1',teal,mint),('Table B     0, 3, 3',gold,sand)]):
        rect(40+235*i,151,216,40,bg,6)
        center(148+235*i,177,label,18,color,650)
    text(525,177,'Yes columns in each of three equally likely rows',18,grey)
    text(40,232,'First two',17,grey,600)
    text(40,267,'Both totals',17,navy,600)
    text(40,321,'Full word',17,grey,600)
    for j,c in enumerate([teal,gold]):
        text(40,370+j*57,('A   /   32','B   /   32')[j],19,c,700)
    for i,pair in enumerate(product([0,1],repeat=2)):
        x=151+204*i
        v=units(groups[0],pair)
        require(v==units(groups[1],pair))
        center(x+98,232,''.join(map(str,pair)),19,grey)
        rect(x+3,241,190,36,pale,6)
        center(x+98,267,v,21,blue,700)
        for k in (0,1):
            cx=x+49+98*k
            word=pair+(k,)
            line(cx,278,cx,296,rule,2)
            center(cx,321,''.join(map(str,word)),18,navy)
            for j,(row,c,bg) in enumerate(zip(groups,[teal,gold],[mint,sand])):
                val=units(row,word)
                y=341+57*j
                rect(cx-46,y,92,44,bg,5)
                rect(cx-46,y+40,round(92*val/12),4,c,2)
                center(cx,y+29,val,22,c,650)
    text(40,478,'For the pair 11, the chance of a third yes is 11 in 12 for A and 9 in 12 for B.',19,navy,500)
    plate.finish('Add the four odd-parity words. Table A gives 20 out of 32 and table B gives 12 out of 32.')


def windows():
    plate.head('35a','How many tables fit inside a moving window?',
               'Choose six distinct rows among thirty. Count a table once however many windows contain it.',
               'The union bound reaches one at width 19. At width 20 the exact count is still only 339390 of 593775.')
    n=comb(30,6)
    def value(h):
        s=sum((-1)**(j+1)*comb(6,j)*comb(29-j*(30-h),5)
              for j in range(1,7) if j*(30-h)<=24)
        return 5*s
    def xy(h,v):
        return 117+(h-6)*34,round(416-209*v/n,2)
    for j,(label,c) in enumerate([('Distinct families',teal),('Union bound',gold)]):
        x=117+j*250
        line(x,162,x+36,162,c,4)
        text(x+48,168,label,18,c,650)
    for frac in [0,.25,.5,.75,1]:
        y=xy(6,frac*n)[1]
        text(94,y+6,str(int(100*frac))+'%',16,grey,500,'end')
        line(117,y,933,y)
    assert n==593775 and value(20)==339390
    cutoff=next(h for h in range(6,31) if 30*comb(h,6)>=n)
    require(cutoff==19)
    for h in (6,10,14,18,20,22,26,30):
        x,y=xy(h,0)
        center(x,442,h,17,navy,600)
    for f,c in [(lambda h:min(n,30*comb(h,6)),gold),(value,teal)]:
        path=[xy(h,f(h)) for h in range(6,31)]
        for a,b in zip(path,path[1:]):
            line(*a,*b,c,3)
        for a in path:
            dot(*a,3.8,c)
    x,y=xy(20,value(20))
    line(x,y,x,416,teal,1.5,'5 4')
    dot(x,y,6,teal)
    text(x+18,y+12,'57.2%',20,teal,700)
    center(525,478,'Window length in rows',17,navy,600)
    plate.finish('At width 20 the table fits exactly when ten consecutive rows are empty. This holds for 339,390 tables.')


if __name__=='__main__':
    histories()
    windows()
    plate.verify()
    print('CH23. History and coverage plates reproduced.')
