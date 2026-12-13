"""Reproduce the prefix chord and the three clipping examples, Chapter 23."""
from fractions import Fraction as F
from ch04_geometry import (rect, line, text, center, right, dot, navy, grey, teal,
                           mint, blue, pale, gold, require, paper, rule)
from ch23_plate import head, finish, verify


def layers():
    profile = [sum(i%6<3 for i in range(n))-n/2 for n in range(10)]
    mass = [sum(1 for n in (3,9) for i in range(n) if i%6==j) for j in range(6)]
    require(mass==[3]*3+[1]*3 and max(profile)==1.5 and profile[6]==0)
    head(3,'A complete turn can hide two unfinished turns',
         'Test the first three cells modulo six. Prefixes of lengths three and nine have mean length six.',
         'The excess over half the length is zero at six and one and a half at both three and nine. '
         'Combined, the two runs send nine votes of twelve to the first three cells.')
    text(43,165,'EXCESS OVER HALF THE LENGTH',14,teal,700,sp=1)
    text(540,165,'TWO PREFIXES WITH THE SAME START',14,teal,700,sp=1)
    x = lambda i: 85+i*42
    y = lambda v: 400-v*120
    for v,label in [(0,'0'),(.5,'½'),(1,'1'),(1.5,'1½')]:
        line(x(0), y(v), x(9), y(v))
        right(x(0)-15, y(v)+6,label,17,grey)
    for i in range(10):
        center(x(i),425,i,17,navy,700 if i in (3,6,9) else 450)
        if i:
            line(x(i-1),y(profile[i-1]),x(i),y(profile[i]),teal,3)
        dot(x(i),y(profile[i]),4,teal)
    line(x(3),y(1.5),x(9),y(1.5),blue,3)
    line(x(6),y(0),x(6),y(1.5),blue,2,'5 5')
    dot(x(6),y(0),6,gold)
    dot(x(6),y(1.5),6,blue)
    center(x(6),205,'Weighted   1½',17,blue,700)
    text(x(6)+14,391,'Flat   0',16,gold,700)
    center(x(4.5),466,'Length in consecutive positions',17,navy,600)
    line(500,156,500,473)
    for n,c,bg,yy in ((3,blue,pale,219),(9,teal,mint,265)):
        text(539,yy+7,n,20,c,700)
        for i in range(9):
            cx=589+42*i
            rect(cx-18,yy-18,36,36,bg if i<n else '#F1F4F4',4)
            if i<n:
                center(cx,yy+7,i%6,18,c,700)
    text(539,328,'VOTES PER RESIDUE',14,teal,700,sp=1)
    for i,a in enumerate(mass):
        cx=579+66*i
        center(cx,358,i,16,grey,600)
        rect(cx-29,369,58,43,pale if i<3 else mint,5)
        center(cx,399,a,23,blue if i<3 else teal,700)
    center(645,450,'9 of 12 votes',18,blue,700)
    center(843,450,'3 of 12 votes',18,teal,700)
    finish('The excess of the first three cells is 9/12 − 1/2 = 1/4. This attains the largest possible total variation.')


def clips():
    rows = [('Split votes',[F(5,3)]*3+[1]*3,teal,F(1,8)),
            ('Whole votes',[2,2,1,1,1,1],blue,F(1,6)),
            ('Largest error',[3,3,2,0,0,0],gold,F(1,2))]
    head(4,'Which eight votes should survive the cut?',
         'The six capacities are 3, 3, 3, 1, 1, 1. The dashed line marks the uniform target of 4/3 per cell.',
         'Three panels show a fractional optimum, an integral optimum and the largest error. '
         'The corresponding total variation distances are one eighth, one sixth and one half.')
    for j,(title,vs,color,error) in enumerate(rows):
        require(sum(vs)==8 and sum(abs(v-F(4,3)) for v in vs)/16==error)
        cx=188+311*j
        center(cx,170,title,21,navy,700)
        if j: line(cx-155,153,cx-155,470)
        for i,(cap,v) in enumerate(zip([3,3,3,1,1,1],vs)):
            x=cx+(i-2.5)*44
            rect(x-18,399-cap*61,36,cap*61,rule,3)
            h=round(61*float(v),3)
            if h:
                rect(x-18,399-h,36,h,color,3)
                center(x,382,str(v),16,paper,700)
            else:
                center(x,382,'0',16,navy,700)
            center(x,424,i,16,grey)
        line(cx-135,round(399-61*4/3,3),cx+135,round(399-61*4/3,3),navy,2,'6 4')
        center(cx,466,'TV   '+str(error),22,color,700)
    finish('Grey shows the four votes removed in each case. Allowing fractions lowers the best error by 1/24.')


if __name__ == '__main__':
    layers()
    clips()
    verify()
