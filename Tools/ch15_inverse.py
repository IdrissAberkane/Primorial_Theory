"""Independent X-observation counts and stationary densities for Chapter 15."""
from math import comb
from fractions import Fraction
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Certificates'))
from ch15_inverse import clocks
from ch15_plate import head, finish, verify
from ch04_geometry import (rect,line,text,center,dot,require,ink,navy,
                           grey,rule,teal,mint,blue,pale,gold,sand)

def clock():
    head(3,'What survives three inverse X moves?',
         'On a wheel of 27 phases, each completed X removes one trit of the starting distribution.',
         'Six fair code bits give binomial counts one, six, fifteen, twenty, fifteen, six, one. '
         'Through three X moves the ranks are twenty-seven, nine, three and one.')
    line(509,158,509,476)
    text(40,173,'Six code bits',21,navy,700)
    text(40,200,'Number of records at each X count',16,grey)
    text(540,173,'Three trits of starting information',21,navy,700)
    text(540,200,'Rank of the transition on 27 phases',16,grey)
    for k in (5,10,15,20):
        line(72,422-9*k,485,422-9*k,rule)
        text(60,427-9*k,k,14,grey,400,'end')
    counts=[comb(6,j) for j in range(7)]
    require(Fraction(sum(counts[:3]),64)==Fraction(11,32))
    for j,c in enumerate(counts):
        x=101+59*j
        col=gold if j<3 else teal
        rect(x-19,422-c*9,38,9*c,col,3)
        center(x,413-c*9,c,16,col,600)
        center(x,445,j,16,ink,500)
    line(72,422,485,422,navy)
    center(280,476,'Completed X moves',16,navy,600)
    for i in range(4):
        y=248+57*i
        c=3**(3-i)
        col=gold if i<3 else teal
        center(582,y+5,'Start' if not i else f'{i} X',16,grey,600)
        for t in range(27):
            rect(626+t*11,y-11,9,22,col if t<c else rule,2)
        text(960,y+6,c,18,col,700,'end')
    center(756,473,'After three X moves every start agrees.',16,teal,600)
    finish('In 22 of 64 records at least one trit survives. The other 42 records erase all three.')

def comparison():
    head(4,'Erasing the start leaves a biased equilibrium',
         'Each bar shows the mean squared ternary density relative to Haar. Uniform mass has value one.',
         'Exact stationary distributions for the first seven trits show increasing mean squares. '
         'At seven trits the X observations give 4.466 and ordinary steps give 2.959.')
    values=clocks()
    require(len(values)==8)
    for x,label,col in [(64,'X observations',teal),(292,'Every inverse letter',blue)]:
        rect(x,159,15,15,col,2)
        text(x+26,172,label,17,navy,600)
    line(715,166,745,166,gold,2.4,'6 4')
    text(756,172,'Haar reference',17,gold,600)
    for k in range(6):
        y=428-45*k
        line(62,y,955,y,rule if k else grey)
        text(48,y+5,k,14,grey,400,'end')
    for i,(a,b) in enumerate(values):
        x=113+112*i
        for sign,val,col in [(-1,a,teal),(1,b,blue)]:
            v=float(val)
            mid=x+24*sign
            height=round(45*v,3)
            rect(mid-19,428-height,38,height,col,3)
            center(mid,420-height,f'{v:.2f}',14,col,700)
        center(x,453,i,16,ink,600)
    line(62,383,955,383,gold,2,'5 4')
    center(507,481,'Ternary digits observed',16,navy,600)
    finish('Both mean squares diverge with precision. Neither equilibrium puts positive mass on any single point.')

if __name__=='__main__':
    clock()
    comparison()
    verify()
