"""Show the exact comparison in (47) using certified rational intervals."""
import sys
from fractions import Fraction as F
from ch08_plate import head, finish, verify
from ch04_geometry import ROOT, navy, teal, grey, violet, mint, lilac, gold, sand, ink, line, text, label, center, rect, dot
sys.path.insert(0,str(ROOT/'Certificates'))
from ch08_renewal import charge, check

def factor():
    a,A,c,C,t,T,z,Z=charge()
    head(14,'Which colour cap certifies contraction?',
         'The two active colours each have mass at most p times the missing mass. Use s = 9/8 and Z = 3x + 1.',
         'The threshold of the upper bound is 1. At p equal to 34 percent both upper bounds lie below one. '
         'At 35 percent even the infinite-height limiting bound lies above one.')
    label(40,168,'COLOUR CAP',grey)
    label(243,168,'UPPER BOUND ON THE NEXT MASS RATIO',grey)
    def x(v): return round(243+620*(float(v)-.98)/.055,3)
    for i in range(-2,4):
        v=F(100+i,100)
        line(x(v),214,x(v),429,navy if i==0 else '#D6E0E2',2 if i==0 else 1)
        center(x(v),202,f'{float(v):.2f}',16,navy if i==0 else grey,700 if i==0 else 500)
    for p,y in [(34,254),(35,366)]:
        text(41,y+1,str(p)+'%',32,teal if p==34 else gold,700)
        text(41,y+31,'Below one' if p==34 else 'Above one',17,teal if p==34 else gold,600)
        for i,(l,h) in enumerate([(F(1),F(1)),(z,Z)]):
            low=F(p,100)*(a+c)*l/(1-t)
            high=F(p,100)*(A+C)*h/(1-T)
            check(round(low,4)==round(high,4))
            v=(low+high)/2
            j=y+35*i-8
            col=teal if high<1 else gold
            check(high<1 or low>1)
            line(x(1),j,x(v),j,col,5)
            if i==0: dot(x(v),j,7,col)
            else: rect(x(v)-7,j-7,14,14,col,2)
            text(x(v)+(-15 if high<1 else 15),j+6,f'{float(v):.4f}',18,col,700,'end' if high<1 else 'start')
    line(40,314,960,314)
    dot(61,464,6,ink)
    text(79,470,'Limit as minimum Z increases',17,ink,500)
    rect(397,458,12,12,ink,1)
    text(422,470,'Minimum Z = 128',17,ink,500)
    rect(660,442,298,39,lilac,6)
    center(809,468,'Limiting cap ≈ 34.316%',19,violet,700)
    finish('A cap of 35% alone is insufficient for this estimate. The actual ratio also depends on the launch heights.')

if __name__=='__main__':
    factor()
    verify()
    print('PASS | Figure 8.14, four comparisons from rational enclosures')
