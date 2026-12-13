"""Reproduce the two Chapter 24 plates on signed renewal and the equilibrium test."""
from fractions import Fraction as F
import sys
from ch24_plate import head, finish, verify
from ch04_geometry import (rect, line, text, center, navy, grey, teal, mint,
                           gold, sand, blue, pale, require, rule, ROOT)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch24_hurwitz import LOW_A, HIGH_C, MASS, dual, S, H, M, lam


def tolerance():
    head(13, 'Which population carries the error?',
         'The left test reads the reached histogram. The right test uses ten trits of the missing seed law.',
         'The permitted discrepancy of the reached colour histogram falls as missing mass falls. '
         'The ten-step exception budget increases at depth 377 from 0.0007 to 0.0026.')
    line(512,153,512,477,rule)
    text(40,166,'Sufficient colour tolerance',20,navy,700)
    text(40,199,'For depth at least 377 and fraction u still missing',16,grey,500)
    text(544,166,'Exception sum on missing seeds',20,navy,700)
    text(544,199,'Permitted excess in the ten-step test',16,grey,500)
    for i,(units,label) in enumerate([(30,'3%'),(10,'1%'),(1,'0.1%')]):
        y=234+66*i
        u=F(units,1000)
        tol=F(34,1000)*u/(1-u)
        w=round(256000*tol)
        text(40,y+21,label,18,navy,600)
        rect(108,y,w,26,teal,3)
        text(479,y+21,f'{float(tol):.6f}',18,teal,700,'end')
    for i,(dep,value) in enumerate([(65,7),(377,26)]):
        y=238+i*86
        text(544,y+19,'k ≥ '+str(dep),17,navy,650)
        rect(634,y,value*9,26,blue if i else grey,3)
        text(960,y+19,f'{value/10000:.4f}',18,blue if i else grey,700,'end')
    rect(40,421,440,48,mint,5)
    rect(544,421,416,48,pale,5)
    center(260,451,'Δ at most 0.034 u / (1 − u)',19,teal,700)
    center(752,451,'The new floor is 2³¹.',19,blue,700)
    finish('Each successful test contracts the missing mass. Whether the tests succeed infinitely often is open.')


def witnesses():
    head(14, 'The missing seeds must reproduce their own mass',
         'Each panel tests 243 residues in order from zero, 27 per row. The price on each child uses 81 residues.',
         'No cell has a positive upper score for the A test. For the mass test 140 cells need charging. '
         'For the C test 132 cells need charging. The latter two costs give global upper bounds.')
    for j,(name,arr,caption) in enumerate([
        ('A share among missing points',LOW_A,'Maximum below −0.0006'),
        ('Total missing mass',MASS,'Cost below 0.0347 λH'),
        ('Surplus of C among the reached',HIGH_C,'Cost below 0.00389 λH')]):
        v=dual(arr)
        n=sum(x>0 for x in v)
        require(n==[0,140,132][j])
        require(max(v)<-F(6,10000) if j==0 else
                S*sum(max(0,x) for x in v)/(M*lam*H)<[0,F(347,10000),F(389,100000)][j])
        x=185+315*j
        center(x,173,name,17,navy,650)
        for k,r in enumerate(v):
            top=199+15*(k//27)
            left=x-133+10*(k%27)
            rect(left,top,8.5,12,teal if r<=0 else gold,1)
        center(x,368,f'{n} positive bounds',19,gold if n else teal,700)
        center(x,400,caption,17,navy,550)
    line(40,426,960,426,rule)
    rect(130,449,17,17,teal,3)
    text(158,464,'No positive cost',17,teal,600)
    rect(475,449,17,17,gold,3)
    text(503,464,'Charged against the parity bound',17,gold,600)
    finish('If any odds are missing, their A share exceeds the full reference by at least 0.005.')


if __name__ == '__main__':
    tolerance()
    witnesses()
    verify()
