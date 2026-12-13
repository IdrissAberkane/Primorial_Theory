"""Reproduce the two Chapter 13 signed charge plates."""
import sys
from ch13_plate import head, finish, verify, ROOT
import ch04_geometry as g
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            right, dot)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_charge import detail, table, signed_rows, windows, costs


def trace(points, c, w):
    path = ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)
    g.s.append(f'<polyline points="{path}" fill="none" stroke="{c}" '
               f'stroke-width="{w}" stroke-linejoin="round"/>')


def shells():
    head(13, 'Which root trit changes the count?',
         'Pattern AA with v vertical steps. The first wait can use 0, 3 or 6 steps when the root is 2 modulo 3 and v = 7.',
         'The three rows of completions sum to five for each of the three possible second trits. '
         'For a root of 2 modulo 9, the first detail grows while the second repeats after nine steps.')
    text(40,166,'COMPLETIONS AT v = 7',15,teal,700,sp=0.6)
    text(452,166,'DETAILS AT ROOT RESIDUE 2 MODULO 9',15,teal,700,sp=0.6)
    line(428,151,428,480)
    center(282,199,'Root modulo 9',16,navy,600)
    center(99,228,'First wait',15,grey,600)
    rows=signed_rows('AA',7,2)
    require([z[0] for z in rows]==[7,4,1])
    sums=[0]*3
    for j in range(3):
        center(198+j*84,228,2+3*j,16,grey,600)
    for i,(r,b,charges) in enumerate(rows):
        y=239+i*50
        center(99,y+29,7-r,18,navy,600)
        for j,c in enumerate(charges):
            x=198+84*j
            rect(x-39,y,78,44,sand if c else pale,3)
            center(x,y+30,b+c,22,gold if c else blue,700)
            sums[j]+=b+c
    line(46,393,405,393)
    center(99,421,'Total',17,navy,700)
    for j,a in enumerate(sums):
        center(198+j*84,421,a,21,teal,700)
    require(sums==[5]*3)
    text(50,464,'Orange marks a one-placement debit.',16,gold,600)
    x=lambda v: 494+24.8*v
    y=lambda d: 369-76*float(d)
    for i,lbl in [(0,'0'),(1,'1'),(2,'2'),(-2/3,'−⅔')]:
        line(x(0),y(i),x(18),y(i),grey if not i else rule)
        right(485,y(i)+5,lbl,14,grey,600)
    for i in range(0,19,3):
        line(x(i),201,x(i),431,rule,1,'4 4')
        center(x(i),449,i,15,grey,500)
    for j,colour,label,x0 in [(1,blue,'First trit',509),(2,gold,'Second trit',705)]:
        line(x0,188,x0+28,188,colour,3)
        text(x0+36,193,label,16,navy,600)
        ps=[(x(v),y(detail(row,j)[2%(3**j)]/9)) for v,row in enumerate(table('AA',18))]
        trace(ps,colour,2)
        for a,b in ps:dot(a,b,3.8,colour)
    center(716,477,'Vertical budget v',16,navy,600)
    finish('At v = 7 the second trit changes no count. The first trit still selects between 3, 4 and 5 placements.')


def defect():
    head(14, 'Signed errors in numerical windows',
         'Left, the first-depth missing population. Right, the uniform margin in the physical test at s = 9/8.',
         'The signed boundary term changes sign at finite depth. In the limit each missing odd '
         'contributes a positive weight with margin above one percent in every triple from j = 20.')
    line(499,151,499,480)
    text(40,166,'THREE TIMES THE WINDOW ERROR',15,teal,700,sp=0.6)
    text(526,166,'LOWER MARGIN BY PARENT TRIPLE',15,teal,700,sp=0.6)
    xs=list(windows(1,21))
    require(xs[7]==2 and xs[17]==-1)
    x=lambda n: 74+18.6*(n-1)
    y=lambda t: 348-63*t
    for i in (2,1,0,-1):
        right(54,y(i)+5,str(i).replace('-','−'),15,grey,500)
        line(62,y(i),465,y(i),grey if i==0 else rule)
    for n,z in enumerate(xs,1):
        if z:
            rect(x(n)-6,min(y(0),y(z)),12,abs(y(z)-y(0)),teal if z>0 else gold,1)
        else:
            dot(x(n),y(0),3,grey)
    for i in (1,5,8,12,16,18,21):
        center(x(i),441,i,15,grey,600)
    center(x(8),207,'+2',16,teal,700)
    center(266,477,'Window size N',16,navy,600)
    s=9/8
    margin=lambda j: 100*(1-4**(-s)-(((18*j+16)/(12*j+10))**s+((18*j+16)/(24*j+4))**s)/3)
    require(max(costs(121))==(42,97))
    require(margin(20)>1.12)
    x=lambda j: 585+4.4*(j-20)
    y=lambda t: 414-96*t
    rect(585,y(1),352,y(0)-y(1),mint)
    for i in (0,1,2):
        right(577,y(i)+5,str(i)+'%',15,grey,500)
        line(x(20),y(i),x(100),y(i),teal if i==1 else rule)
    for j in (20,40,60,80,100):
        center(x(j),441,j,15,grey,600)
    trace(((x(j),y(margin(j))) for j in range(20,101)),blue,2.4)
    dot(x(20),y(margin(20)),4,blue)
    text(614,307,'1.13%',15,blue,700)
    center(761,360,'Every odd below 121 is reached',16,teal,600)
    center(761,383,'within 42 horizontal letters.',16,teal,600)
    center(761,477,'Index j of the parent triple',16,navy,600)
    finish('The signs at a finite depth can differ. The limiting weighted error is at least 1% of all unreached mass.')


if __name__=='__main__':
    shells()
    defect()
    verify()
    print('PASS | 19 AA budgets, 21 signed windows and the physical margin at 81 parent triples')
