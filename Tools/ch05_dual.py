"""Reproduce the dual frequency, derivative order and joint-digit plates in CH05."""
from fractions import Fraction as F
from collections import Counter
from math import sqrt
import sys
import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, ROOT, require)
from ch05_rows import head, finish, files, primes


def dual():
    c=512
    a,b=F(23,2),F(41,2)
    lo,hi=c/(b*b),c/(a*a)
    nus=[j for j in range(0,6) if lo<=j<=hi]
    require(nus == [2,3] and lo>1 and hi<4)
    head(10,'Nine terms and two stationary points',
         'The slope of 512/x is −512/x². Each integer crossing of the slope magnitude gives a dual frequency.',
         'The reciprocal square falls from 3.87 to 1.22 between the half-integers 11.5 and 20.5. '
         'It meets level 3 at the square root of 512 over 3 and level 2 at 16.')
    def x(v): return round(92+float(v-a)*62,3)
    def y(v): return round(439-(v-1)*88,3)
    label(42,163,'SLOPE MAGNITUDE')
    for nu in range(1,5):
        row=y(nu)
        line(x(a),row,x(b),row,rule if nu not in nus else (teal if nu==2 else blue),1,'4 4')
        right(76,row+6,str(nu),17,grey,600)
    for m in range(12,21):
        center(x(m),466,str(m),15,grey)
        line(x(m),439,x(m),y(c/m**2),rule,1)
    curve=[]
    for j in range(401):
        v=float(a+F(j,400)*(b-a))
        curve.append(f'{x(v)},{y(c/v**2):.4f}')
    g.s.append(f'<polyline points="{" ".join(curve)}" fill="none" stroke="{navy}" stroke-width="2.6"/>')
    for m in range(12,21):
        dot(x(m),y(c/m**2),4,navy)
    for i,nu in enumerate([3,2]):
        col,bg=(blue,pale) if i==0 else (teal,mint)
        x0=sqrt(c/nu)
        line(x(x0),439,x(x0),y(nu),col,1.8,'3 4')
        dot(x(x0),y(nu),10,paper)
        dot(x(x0),y(nu),6.5,col)
        yy=190+143*i
        rect(689,yy,268,119,bg,9)
        label(706,yy+27,f'FREQUENCY   {nu}',col)
        text(706,yy+61,'x ≈ 13.064' if i==0 else 'x = 16',21,navy,700)
        text(706,yy+94,'Phase ≈ 78.384 turns' if i==0 else 'Phase = 64 turns',16,ink)
        require(abs(2*sqrt(c*nu)-[78.384,64][i]) < .0005)
    finish('Count integer levels on the interval from 11.5 to 20.5. The plotted dots mark the nine integers 12 to 20.')


def orders():
    ds=list(range(2,9))
    values=[F(2**(d-1)-2,6*2**d-4*d-8) for d in ds]
    require(values[3]==F(7,82) and max(values[:3]+values[4:])<values[3])
    head(11,'Why the fifth derivative?',
         'The first term of the dual estimate places a ceiling on δ. Each dot is the exact ceiling for that order.',
         'Order 5 gives the largest allowable power of X in the stated comparison. Its value is 7 over 82. '
         'The horizontal threshold 1 over 12 gives a clean exponent of 1 over 24 for n after absorbing logarithms.')
    label(42,166,'DERIVATIVE ORDER')
    label(803,166,'CEILING ON δ',grey)
    def x(t): return round(169+float(t)*6940,3)
    for i,(d,v) in enumerate(zip(ds,values)):
        yy=202+39*i
        col=(teal if d==5 else blue)
        center(88,yy+6,str(d),18,col,700)
        line(x(0),yy,x(.09),yy,rule,2)
        line(x(0),yy,x(v),yy,col,4)
        dot(x(v),yy,7 if d==5 else 5,col)
        text(812,yy+6,f'{float(v):.5f}',16,col,600)
        if d==5: text(894,yy+6,'7/82',16,teal,700)
    line(x(1/12),182,x(1/12),452,gold,1.5,'5 4')
    center(x(1/12),478,'1/12',15,gold,700)
    for t in (0,.02,.04,.06):
        center(x(t),478,str(t),15,grey)
    finish('The comparison uses X = √n. The power 7/82 in X becomes 7/164 in n before the logarithmic factor.')


def tensor():
    qs=primes(10000)
    require(len(qs)==1229)
    n=10**16
    def cell(q,angle):
        result=[]
        for i,d in enumerate((2,3,4),1):
            if angle:
                result.append(d*(n%q**i)//q**i)
            else:
                result.append(d*((n//q**(i-1))%q)//q)
        return tuple(result)
    counts=Counter(cell(q,False) for q in qs)
    angles=Counter(cell(q,True) for q in qs)
    require(len(counts)==24 and counts[0,1,3]==53 and angles[0,1,3]==54)
    head(12,'Three digits on the same prime',
         'Take n = 10¹⁶ and the 1,229 primes through 10,000. Each normalized base-q digit selects one bin.',
         'Each of four panels corresponds to a quarter of the third digit. Two rows give halves of the first digit, '
         'three columns give thirds of the second. The selected box contains 53 primes versus a uniform target of 51.21.')
    label(40,166,'FIRST DIGIT')
    label(208,166,'SECOND DIGIT IN THIRDS    /    EACH PANEL FIXES A QUARTER OF THE THIRD DIGIT',grey)
    for r,tx in enumerate(['Lower half','Upper half']):
        text(40,281+65*r,tx,16,ink,600)
    for c in range(4):
        x=169+202*c
        center(x+89,205,['First quarter','Second quarter','Third quarter','Fourth quarter'][c],17,navy,700)
        for b in range(3):
            center(x+29+60*b,235,['Low','Mid','High'][b],14,grey)
            for a in range(2):
                v=counts[a,b,c]
                col,bg=(teal,mint) if v*24>len(qs) else (blue,pale)
                if (a,b,c)==(0,1,3):col,bg=paper,violet
                rect(x+60*b,248+65*a,56,56,bg,5)
                center(x+28+60*b,283+65*a,str(v),20,col,700)
    for i,(col,t) in enumerate(((teal,'Above target'),(blue,'Below target'),(violet,'Selected box'))):
        x=170+i*194
        dot(x,405,5,col)
        text(x+12,410,t,15,col,600)
    text(41,466,'The selected box contains 53 primes. Using the three full angles instead of the digits gives 54.',18,ink,500)
    finish('Every box has volume 1/24. Its uniform target is 1,229/24 ≈ 51.21 observations.')


if __name__ == '__main__':
    for plate in (dual,orders,tensor):
        plate()
    require(len(files)==3)
    for name,val in files.items():
        path=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:
            path.write_text(val,encoding='utf-8')
        require(path.read_text(encoding='utf-8')==val)
    print('PASS | 3 Chapter 5 plates on dual frequencies, derivative exponents and joint digit counts')
