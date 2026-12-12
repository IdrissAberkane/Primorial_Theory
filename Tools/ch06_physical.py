"""CH06. Mixed timing table, five-switch threshold, and the joint physical error."""
from math import log10
from fractions import Fraction as F
import sys
import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, ROOT, require)
from ch06_boundary import head, finish, files
sys.path.insert(0,str(ROOT/'Certificates'))
from ch06_residual import padded, compare_lines

def clocks():
    ys,_,_,v,cost=padded(16,1,[(2,1,3),(4,3,5)],[3,5],[75,15])
    require(v==[1,0] and cost==[152,64] and sorted(y%15 for y in ys.values())==list(range(15)))
    head(5,'One timing for each prime',
         'Two horizontal steps share 216 vertical moves. The same 15 legal schedules fill both residue clocks.',
         'The first timing visits residues 1, 2, 0 modulo 3 and the second visits 0, 2, 4, 1, 3 modulo 5. '
         'Each cell prints the combined residue modulo 15.')
    label(44,168,'FIRST MOVE',violet)
    label(224,168,'SECOND MOVE     /     RESIDUE MODULO 5',teal)
    for j in range(5):
        cx=257+j*100
        val=ys[0,j]%5
        require(all(ys[i,j]%5==val for i in range(3)))
        center(cx,208,f'{val}',24,teal,700)
        line(cx,222,cx,467,rule)
    for i in range(3):
        y=271+i*77
        val=ys[i,0]%3
        require(all(ys[i,j]%3==val for j in range(5)))
        line(180,y,693,y,rule)
        text(47,y+5,'mod 3',16,grey,500)
        center(152,y+8,val,25,violet,700)
        for j in range(5):
            n=ys[i,j]%15
            cx=257+j*100
            rect(cx-40,y-30,80,60,navy if n==14 else [pale,lilac,mint][i],8)
            center(cx,y+10,n,27,paper if n==14 else navy,700)
    line(729,158,729,466,rule)
    label(758,169,'ONE ADDRESS')
    text(756,219,'14 mod 15',27,navy,700)
    text(757,258,'2 on the 3-clock',18,violet,600)
    text(757,288,'4 on the 5-clock',18,teal,600)
    line(758,314,950,314,rule)
    text(757,347,'First shift',16,grey)
    text(757,376,'1 × 75 ticks',20,violet,700)
    text(757,413,'Second shift',16,grey)
    text(757,442,'2 × 15 ticks',20,teal,700)
    finish('Read one row and the 3-clock stays fixed. Read one column and the 5-clock stays fixed.')

def threshold():
    head(9,'The five-switch threshold',
         'Largest colour share on one complete ACV exchange cube. Each bar encloses every physical exponent 0 < s ≤ 2.',
         'Horizontal intervals show bounds on the largest share. Four binary switches force more than 36.45 percent. '
         'Five force less than 34.90 percent. The vertical line marks 35 percent.')
    label(40,166,'ACTIVE BITS')
    label(176,166,'LARGEST SHARE',grey)
    label(775,166,'PHYSICAL RANGE',navy)
    x=lambda r:round(165+(float(r)*100-33)*56,3)
    for k in (33,35,37,39,41,43):
        line(x(F(k,100)),211,x(F(k,100)),467,gold if k==35 else rule,2 if k==35 else 1,'5 4' if k==35 else '')
        center(x(F(k,100)),198,f'{k}%',15,gold if k==35 else grey,700 if k==35 else 400)
    for m in range(3,8):
        N=2**m
        c=F(1,3)+F(1 if m%2 else 2,3*N)
        a,b=c-F(1,6*N),c+F(1,6*N)
        require((a>F(7,20)) if m<5 else (b<F(7,20)))
        col=gold if m<5 else teal
        y=235+48*(m-3)
        rect(41,y-17,80,34,sand if m<5 else mint,6)
        center(81,y+7,m,19,col,700)
        line(x(a),y,x(b),y,col,7)
        for r in a,b:line(x(r),y-10,x(r),y+10,col,2)
        dot(x(c),y,5,navy)
        lo=10000*a.numerator//a.denominator
        hi=-((-10000*b.numerator)//b.denominator)
        right(951,y+6,f'{lo/100:.2f} – {hi/100:.2f}%',17,col,600)
    dot(43,477,5,navy)
    text(56,482,'Equal counts',15,grey,600)
    text(768,482,'Rounded outwards',14,grey,500)
    finish('Each bit must change the final trit. The first moving launch must be at least 5. The bound is for one cube.')

def joint():
    head(10,'Two independent timings in the same AA square',
         'Start at 5 with 28 vertical moves. Compare the two lines through the earliest endpoint with all nine choices.',
         'Relative colour errors on a logarithmic scale with physical exponent nine eighths. '
         'The joint error is about 22 times smaller than the smaller line error.')
    label(41,166,'TIMINGS USED')
    label(294,166,'LARGEST RELATIVE COLOUR ERROR',grey)
    label(791,166,'AT s = 9/8',navy)
    x=lambda v:round(296+(log10(v)+16)*28,3)
    for e,lab in [(-16,'10⁻¹⁶'),(-12,'10⁻¹²'),(-8,'10⁻⁸'),(-4,'10⁻⁴'),(0,'1')]:
        line(x(10**e),204,x(10**e),449,rule)
        center(x(10**e),195,lab,15,grey)
    data=compare_lines()
    for axis,(name,col,bg) in enumerate([('First only',blue,pale),('Second only',violet,lilac),('Both',teal,mint)]):
        a,b=data[axis]
        v=float((a+b)/2)
        y=244+81*axis
        text(41,y-6,name,18,navy,600)
        for j in range(3):
            for i in range(3):
                rect(190+j*18,y-25+i*18,16,16,col if axis==2 or (i,j)[1-axis]==0 else '#DAE2E4',3)
        line(x(1e-16),y,x(1),y,rule)
        line(x(1e-16),y,x(v),y,col,4)
        dot(x(v),y,7,col)
        rect(778,y-23,181,46,bg,8)
        center(868,y+7,['0.04897','6.77 × 10⁻¹⁴','3.03 × 10⁻¹⁵'][axis],20,col,700)
        text(41,y+18,'9 endpoints' if axis==2 else '3 endpoints',15,grey)
    require(22<data[1][0]/data[2][1] and data[1][1]/data[2][0]<23)
    text(41,480,'The error is the largest of the three absolute differences between 3 times a colour share and 1.',16,grey)
    finish('The full square reduces the smaller line error by a factor of about 22 at the same vertical cost.')

if __name__=='__main__':
    clocks()
    threshold()
    joint()
    for name,val in files.items():
        path=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:path.write_text(val,encoding='utf-8')
        require(path.read_text(encoding='utf-8')==val)
    print('PASS | 3 Chapter 6 plates for mixed shifts, thresholds and physical residuals')
