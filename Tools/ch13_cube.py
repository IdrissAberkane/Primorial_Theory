"""Reproduce the two- and four-sheet CRT models in Chapter 13."""
import sys
from fractions import Fraction
from ch13_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            right, dot, label, arrow)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_cube import check,model


def data(n):
    v=model(n)
    tables=[[[next(v[x] for x in range(n) if x%(n//15)==a and x%3==b and x%5==c)
              for c in range(5)] for b in range(3)] for a in range(n//15)]
    return tables,check(v,(2,3,5),(n//30,1,1))[3]


def hidden():
    a,e=data(30)
    require(e=={1:1,30:Fraction(8,15)})
    head(3,'A dependence that hides from every pair',
         'Each cell gives the density relative to Haar on the thirty residues. The two sheets fix parity.',
         'The even and odd sheets each have three rows and five columns. Every line in each '
         'coordinate has mean one, while the interaction of all three coordinates has energy 8/15.')
    for j in range(2):
        x0=103+338*j
        center(x0+107,172,('EVEN   ·   a = 0','ODD   ·   a = 1')[j],16,navy,700)
        center(x0+107,207,'c   mod 5',15,grey,600)
        for k in range(5):
            center(x0+43*k+21,232,k,16,grey)
        right(x0-10,230,'b mod 3',14,grey)
        for i,row in enumerate(a[j]):
            y=242+i*48
            right(x0-10,y+29,i,16,grey)
            for k,v in enumerate(row):
                x=x0+k*43
                rect(x+1,y+1,41,46,(gold,pale,teal)[v],3)
                center(x+22,y+30,v,20,navy if v==1 else paper,700)
            right(x0+238,y+29,sum(row),16,grey)
        for k in range(5):
            center(x0+43*k+21,408,sum(row[k] for row in a[j]),16,grey)
        center(x0+107,455,'Row sum 5     ·     Column sum 3',15,navy,600)
    line(696,153,696,473)
    label(717,173,'SQUARED ENERGY')
    for j,(name,d) in enumerate((('2',2),('3',3),('5',5),('2, 3',6),('2, 5',10),
                                ('3, 5',15),('2, 3, 5',30))):
        y=207+38*j
        right(784,y+6,name,16,navy,600)
        line(799,y,906,y,rule,2)
        u=e.get(d,0)
        if u:
            rect(799,y-8,100,16,teal,2)
        else:
            dot(799,y,4,grey)
        right(957,y+6,str(u),16,teal if u else grey,700)
    finish('Opposite cells add to 2. Averaging over any one coordinate makes the entire table flat.')


def fine():
    charts,e=data(60)
    r=Fraction(2,15)
    require(e=={1:1,30:r,60:r})
    sub=[(Fraction(charts[j][1][1]+charts[(j+2)%4][1][1],2)-1) for j in range(4)]
    raw=[charts[j][1][1]-1 for j in range(4)]
    require(raw==[1,0,0,-1])
    head(4,'One more binary digit separates two energies',
         'Modulo 60, fix the ternary and quinary residues at 1. Read the four signed deviations from Haar.',
         'At residues 0 to 3 modulo four the density minus one is 1, 0, 0, minus 1. '
         'Averaging by parity gives half, minus half, half, minus half. The residual '
         'has the same energy as this average. Each level contributes 2/15 over all cells.')
    label(42,172,'DEVIATIONS AT b = c = 1')
    cols=(83,182,349,516)
    for x,name in zip(cols,('a mod 4','Full','Parity mean','Residual')):
        center(x,217,name,16,navy,600)
    for j,(u,v) in enumerate(zip(raw,sub)):
        y=253+47*j
        center(cols[0],y+6,j,17,grey,600)
        for k,t in enumerate([u,v,u-v]):
            x=cols[k+1]
            rect(x-48,y-19,96,38,mint if t>0 else sand if t<0 else pale,3)
            center(x,y+6,('+' if t>0 else '')+str(t).replace('-','−'),19,
                   teal if t>0 else gold if t<0 else grey,700)
        center(264,y+5,'=',20,grey)
        center(431,y+5,'+',20,grey)
    center(332,455,'The parity mean pairs 0 with 2 and 1 with 3.',16,navy,600)
    line(610,152,610,478)
    label(638,172,'ENERGY OVER ALL 60 RESIDUES')
    for j,(name,lo,hi) in enumerate([('All nonconstant modes',r,r),
                                     ('Exact order 30',r,0),('Exact order 60',0,r)]):
        y=221+83*j
        text(638,y,name,16,navy,600)
        right(947,y,str(lo+hi),17,navy,700)
        rect(638,y+13,310,23,pale)
        if lo:
            rect(638,y+13,155,23,blue)
        if hi:
            rect(638+155*int(bool(lo)),y+13,155,23,teal)
    text(638,462,'4/15 = 2/15 + 2/15',20,navy,700)
    finish('For every other pair (b, c), multiply the displayed deviations by the product of its two prime spins.')


if __name__=='__main__':
    hidden()
    fine()
    verify()
    print('PASS | 90 densities and the two exact conductor decompositions')
