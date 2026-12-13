"""Generate Chapter 21's two projection figures from the same lengths and prime lists."""
from fractions import Fraction as F
from itertools import combinations
from math import sqrt
import ch04_geometry as geo
from ch04_geometry import center, dot, ink, blue, pale, gold, sand, mint, rule, right
from ch21_plate import head, finish, verify, text, line, teal, grey, navy, rect, require


def error(L,R):
    j=L%R
    return F(j*(R-j),L*R)


def g(t):
    z=t-int(t)
    return z*(1-z)/t


def top(t):
    m=int(t)
    h=m if t*t <= m*(m+1) else m+1
    return max(g(t),(sqrt(h+1)-sqrt(h))**2)


def envelope():
    head(1,'When the largest product misses the peak',
         'Left, the length varies. Right, it equals 23 × 29 × 31 and only the first prime changes.',
         'The upper envelope stays flat as the largest product completes a cycle. Replacing 23 by 17 brings the error close to the peak.')
    text(42,164,'LENGTH DIVIDED BY LARGEST PRODUCT',14,teal,700,sp=1)
    text(634,164,'WITNESSES AT ONE TURN',14,teal,700,sp=1)
    line(607,151,607,472)
    X=lambda v:round(85+483*(v-.7)/2.3,2)
    Y=lambda v:round(426-700*v,2)
    for i in range(4):
        h=i/10
        line(X(.7),Y(h),X(3),Y(h),rule)
        right(71,Y(h)+5,'0' if not i else f'{h:.1f}',15,grey)
    for v in (1,1.5,2,2.5,3):
        line(X(v),Y(.3),X(v),Y(0),rule,1,'4 4')
        center(X(v),453,f'{v:g}',16,navy)
    for x,c,lbl in [(48,blue,'At the largest product'),(320,teal,'Upper envelope')]:
        line(x,191,x+29,191,c,3)
        text(x+38,197,lbl,16,c,650)
    for fun,c,width in ((top,teal,4.2),(g,blue,2.2)):
        pts=' '.join(f'{X(i/200)},{Y(fun(i/200))}' for i in range(140,601))
        geo.s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linejoin="round"/>')
    line(X(1),Y(0),X(1),Y(top(1)),gold,2,'4 4')
    dot(X(1),Y(0),5,blue)
    dot(X(1),Y(top(1)),5,teal)
    text(X(1)+13,Y(top(1))-13,'0.17157…',16,teal,700)
    center(647,203,'Prime',15,grey)
    center(771,203,'Total variation',15,grey)
    right(951,203,'Value',15,grey)
    for i,r in enumerate((23,19,17,13,11)):
        y=234+44*i
        v=error(23,r)
        c=gold if r==17 else blue
        center(648,y+6,r,19,c,700)
        rect(687,y-9,173,18,pale,3)
        width=round(173*float(v)/top(1),3)
        if width:
            rect(687,y-9,width,18,c,3)
        right(951,y+6,f'{float(v):.5f}',17,c,650)
    line(860,217,860,430,teal,2,'4 3')
    text(632,460,'At 17, the exact error is 66 / 391.',17,gold,650)
    require(error(23,17)==F(66,391))
    finish('One exchange takes the discrepancy from zero to within 0.003 of the largest possible value.')


def pairs():
    head(2,'One extra prime breaks the agreement',
         'Fix the length at 11,021. For each pair, the product of its primes determines the number of turns.',
         'The first three pairs make nearly one or two turns. The new prime 73 produces a pair making about 1.41 turns with larger error.')
    text(43,165,'PRIME PAIR',14,teal,700,sp=1)
    text(220,165,'MEAN TURNS  ·  LENGTH / PRODUCT',14,teal,700,sp=1)
    text(705,165,'TOTAL VARIATION',14,teal,700,sp=1)
    X=lambda t:round(222+187*(t-1),2)
    for t in (1,1.5,2,2.5,3):
        line(X(t),202,X(t),459,grey if int(t)==t else rule,1,'4 4')
        center(X(t),191,f'{t:g}',15,grey)
    line(687,178,687,462)
    for i in range(4):
        x=710+50*i
        line(x,202,x,459,rule,1,'3 3')
        center(x,191,f'{.05*i:g}',14,grey)
    original=(53,103,107)
    row=sorted(combinations(original,2),key=lambda t:-t[0]*t[1])+[(73,q) for q in reversed(original)]
    for i,(r,q) in enumerate(row):
        y=222+i*41+(15 if i>=3 else 0)
        t=11021/(r*q)
        v=error(11021,r*q)
        c=gold if i==3 else (blue if i>=3 else teal)
        bg=sand if i==3 else (pale if i>=3 else mint)
        rect(43,y-15,126,30,bg,6)
        center(106,y+6,f'{min(r,q)} × {max(r,q)}',17,c,650)
        line(X(round(t)),y,X(t),y,c,3)
        dot(X(t),y,6,c)
        text(max(X(t),X(round(t)))+13,y+6,f'{t:.3f}',16,c,650)
        if v:
            rect(710,y-8,round(float(v)*1000,3),16,c,3)
        right(958,y+6,f'{float(v):.5f}',17,c,650)
    line(41,333,957,333,rule)
    text(43,480,'Above, three active primes.',16,teal,600)
    text(380,480,'Below, the additional pairs after activating 73.',16,blue,600)
    require(error(11021,73*107)==F(1290,7519))
    finish('The pair 73 × 107 nearly attains the upper envelope of 0.17157… at this length.')


if __name__=='__main__':
    envelope()
    pairs()
    verify()
