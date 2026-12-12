"""The first two reduced rows and the reversal in the seventh weighted row."""
import sys
from fractions import Fraction as F
from ch11_plate import head, finish, verify, ROOT
from ch04_geometry import navy, teal, gold, blue, grey, mint, pale, sand, rule, text, center, rect, line, dot, require
sys.path.insert(0, str(ROOT/'Certificates'))
from ch11_muhammad import row, atoms, MAXIMA, interval_mean, determinant, evalp


def branches():
    head(11, 'One more V opens a new horizontal segment',
         'Each circle gives the odd endpoint. Downward steps are V, rightward steps are X.',
         'The first row has 5 followed by 3. The next row has 21 from 5, and 13, 17, 11, 7 and 9 from 3. The lower table gives maximum depths through row thirteen.')
    def X(k):
        return 192+104*k
    a,b=list(atoms(1)),list(atoms(2))
    require(a==[(5,0),(3,1)] and b==[(21,0),(13,1),(17,2),(11,3),(7,4),(9,5)])
    text(45,170,'X-depth',16,grey,600)
    for k in range(6):
        center(X(k),170,k,17,grey,600)
        line(X(k),181,X(k),327,rule,1,'4 4')
    for k in (0,1):
        x=X(k)
        line(x,239,x,273,teal,2)
        for dx in (-5,5):
            line(x,273,x+dx,267,teal,2)
    for v,y,items,start in ((1,216,a,0),(2,299,b,1)):
        text(45,y+6,f'v = {v}',19,navy,600)
        for n,k in items:
            x=X(k)
            if k>start:
                line(x-81,y,x-26,y,blue,2)
                for dy in (-5,5):
                    line(x-26,y,x-32,y+dy,blue,2)
            c,bg=((gold,sand),(teal,mint),(blue,pale))[n%3]
            dot(x,y,22,bg)
            center(x,y+7,n,20,c,700)
    line(770,162,770,323)
    text(795,177,'NEXT ACTION',13,grey,700,sp=1)
    for j,(c,bg,msg) in enumerate(((blue,pale,'A  ·  2 mod 3'),(teal,mint,'C  ·  1 mod 3'),(gold,sand,'Blocked  ·  0'))):
        y=215+j*40
        dot(804,y,7,c)
        text(824,y+6,msg,16,c,600)
    line(40,350,960,350)
    text(45,388,'Exact Vs',17,grey,600)
    text(45,435,'Max depth',17,navy,600)
    for j,k in enumerate(MAXIMA[1:]):
        x=185+j*62
        if j==6:
            rect(x-24,364,48,85,sand,8)
        center(x,388,j+1,17,gold if j==6 else grey,600)
        center(x,435,k,21,gold if j==6 else navy,700)
    text(45,477,'All nine tail comparisons requiring a positive multiplier occur at seven Vs.',17,gold,600)
    finish('At s = 0, each of the 443 depth thresholds becomes more likely after one more V for every t > 0.')


def crossing():
    head(12, 'Seven Vs can lower the mean X-depth',
         'Weight each endpoint by horizontal fugacity to its X-depth and by Z to the power −9/8.',
         'The difference between mean X-depth in rows seven and six is negative between fugacities near 1.3125 and 1.4815. At 1.4 the difference is about minus 0.325.')
    a,b=row(6),row(7)
    lower,upper=determinant(a,b)
    for n,sign in ((1312,1),(1313,-1),(1481,-1),(1482,1)):
        require(sign*evalp((lower if sign>0 else upper),F(n,1000))>0)
    def x(n):
        return round(88+(n-1200)*1.44,2)
    def y(z):
        return round(374-95*float(z),3)
    text(48,164,'Difference in mean depth   ·   row 7 minus row 6',16,navy,600)
    rect(x(1312.5),184,x(1481.5)-x(1312.5),237.5,sand)
    for v in (-.5,0,.5,1,1.5,2):
        line(88,y(v),664,y(v),navy if not v else rule,1.5 if not v else 1)
        text(75,y(v)+5,f'{v:g}'.replace('-','−'),15,grey,500,'end')
    for n in range(1200,1601,100):
        center(x(n),448,f'{n/1000:.1f}',15,grey)
    center(376,477,'Horizontal fugacity t',16,navy,600)
    for n in (1312.5,1481.5):
        line(x(n),184,x(n),421.5,gold,1,'4 4')
        dot(x(n),y(0),4,gold)
    center(x(1397),223,'Mean falls',18,gold,700)
    center(x(1397),248,'between the roots',16,gold,500)
    def midpoint(r,t):
        lo,hi=interval_mean(r,t)
        require(hi-lo < F(1,10**18))
        return (lo+hi)/2
    prev=None
    for n in range(1200,1601,2):
        t=F(n,1000)
        z=midpoint(b,t)-midpoint(a,t)
        require(-.5<z<2)
        cur=x(n),y(z)
        if prev:
            line(*prev,*cur,gold if z<0 else teal,3.2)
        if n==1400:
            mark=cur
        prev=cur
    dot(*mark,5,navy)
    line(700,160,700,469)
    text(729,178,'AT  t = 1.4',14,grey,700,sp=1)
    for i,r in enumerate((a,b)):
        text(729,221+42*i,f'{i+6} Vs',17,grey,500)
        text(947,221+42*i,f'{float(midpoint(r,F(7,5))):.4f}',22,navy,700,'end')
    line(729,285,949,285)
    text(729,321,'Change',17,gold,600)
    z=midpoint(b,F(7,5))-midpoint(a,F(7,5))
    text(947,321,f'−{float(-z):.4f}',22,gold,700,'end')
    text(729,378,'ROOT INTERVALS',14,grey,700,sp=1)
    text(729,413,'(1.312, 1.313)',18,navy,600)
    text(729,447,'(1.481, 1.482)',18,navy,600)
    finish('The other 90 row pairs through thirteen Vs have strictly increasing means at every positive fugacity.')


if __name__ == '__main__':
    branches()
    crossing()
    verify()
    print('PASS | Muhammad ensemble plates 11.11 and 11.12')
