"""Recompute the ACA box and shell counts for Chapter 19."""
from math import log2
from ch19_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, blue, mint, rule, pale, dot, ring


def output(g):
    y=5
    for t,b in zip(g,(2,4,2,0)):
        y=((3*y+1)*4**t-1)//3
        if b:
            y,r=divmod(b*y-1,3)
            require(r==0)
    return y


def rectangle():
    head(5,'What survives a cut through the box?',
         'ACA from 5 with 94 free Vs. Each cell gives the endpoint modulo three, in increasing order across rows.',
         'All twenty schedules tile into six complete lines and two spare cells. A cut from zero comma three to three comma one leaves two lines and eight spare cells.')
    phases=[[output((27*i,82-27*i,3*j,12-3*j)) for j in range(5)] for i in range(4)]
    values=[v for row in phases for v in row]
    require(values==sorted(set(values)))
    line(500,151,500,473)
    for k in range(2):
        x=40+479*k
        text(x,172,('FULL BOX','FROM (0, 3) THROUGH (3, 1)')[k],14,teal,700,sp=1)
        center(x+22,209,'a',16,grey,600)
        for j in range(5):
            center(x+91+72*j,209,f'b = {j}',16,grey,550)
        lines=[]
        for i in (range(4) if not k else (1,2)):
            lines.append([(i,j) for j in range(3)])
        if not k:
            for j in (3,4):
                lines.append([(i,j) for i in range(3)])
        used=set()
        for row in lines:
            require({phases[i][j]%3 for i,j in row}=={0,1,2})
            i,j=row[0]
            hor=row[1][0]==i
            rect(x+57+j*72,222+i*53,212 if hor else 68,47 if hor else 153,mint if hor else pale,7)
            used.update(row)
        left=0
        for i in range(4):
            center(x+22,252+53*i,i,18,grey,650)
            for j in range(5):
                cx,cy=x+91+72*j,245+53*i
                if k and not (3<=i*5+j<=16):
                    center(cx,cy+6,'–',19,grey,550)
                    continue
                if (i,j) not in used:
                    rect(cx-34,cy-23,68,47,sand,6)
                    left+=1
                    col=gold
                else:
                    col=teal if j<3 else blue
                center(cx,cy+8,phases[i][j]%3,23,col,700)
        require(left==(2,8)[k])
        text(x+57,466,f'{len(lines)} triples',19,teal,650)
        text(x+418,466,f'{left} unpaired',19,gold,650,'end')
    finish('Teal triples run across rows. Blue triples run down columns. Orange cells remain after both passes.')


def data(v):
    count=one=two=0
    for a in range(0,27,3):
        y=(2*((16*4**a-1)//3)-1)//3
        for b in range((1-y)%3,v-a+1,3):
            z=(4*(((3*y+1)*4**b-1)//3)-1)//3
            c=(2-z)%3
            if a+b+c<=v:
                rows,cols=1+b//27,1+(v-a-b-c)//3
                count+=rows*cols
                one+=rows*(cols%3)
                two+=(rows%3)*(cols%3)
    return count,one,two


def shell():
    rows=[(v,)+data(v) for v in (47,94,188,376,752,1504)]
    require(rows[1]==(94,5629,523,256) and rows[5]==(1504,21126280,126364,4513))
    head(6,'A second exchange reduces the leftover share',
         'All legal ACA schedules from 5 at each free V budget. Each vertical step halves the percentage.',
         'At budget 47 the two methods tie. At budget 1504 the last exchange leaves 126364 of 21126280 schedules. Using both leaves 4513.')
    for x,label,col in [(122,'Last exchange only',blue),(388,'Both exchanges',teal)]:
        line(x,162,x+36,162,col,3)
        text(x+45,168,label,16,col,600)
    def height(y):
        return round(206+24*log2(20/y),3)
    for j in range(11):
        value=20/2**j
        y=height(value)
        line(117,y,854,y,rule,1,'4 4')
        if j%2==0:
            text(101,y+5,f'{value:.5g}%',15,grey,550,'end')
    for axis,col in [(2,blue),(3,teal)]:
        pts=[(122+145*j,height(100*r[axis]/r[1])) for j,r in enumerate(rows)]
        for (x,y),(xx,yy) in zip(pts,pts[1:]):
            line(x,y,xx,yy,col,3,'7 5' if axis==2 else '')
        for j,(x,y) in enumerate(pts):
            if axis==2:
                ring(x,y,5.5,col,2.5)
            else:
                dot(x,y,4.5,col)
        text(870,pts[-1][1]+6,f'{100*rows[-1][axis]/rows[-1][1]:.3g}%',17,col,660)
    for j,r in enumerate(rows):
        center(122+145*j,474,f'{r[0]:,}',17,navy,580)
    text(40,474,'Vs',16,grey,620)
    finish('At 1,504 free Vs the second exchange reduces the remainder from 126,364 to 4,513 of 21,126,280.')


if __name__=='__main__':
    rectangle()
    shell()
    verify()
    print('PASS CH19 exchange plates | 19.5 and 19.6')
