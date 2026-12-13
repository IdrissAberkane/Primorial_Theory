"""CH15.13 and CH15.14, with labels from the integer renewal certificate."""
import sys
from ch15_plate import head, finish, verify, text, line, require, navy, grey, teal, rect
from ch04_geometry import ROOT, center, dot, pale, mint, blue, gold, sand, violet, paper

sys.path.insert(0,str(ROOT/'Certificates'))
from ch15_renewal import kernels, tables, S


def interval_label(x, digits):
    a,b=x
    l=(a*10**digits+S//2)//S
    h=(b*10**digits+S//2)//S
    require(h==l)
    return f'{l//10**digits}.{l%10**digits:0{digits}d}'


def panel():
    lo=next(kernels(1,0))
    hi=next(kernels(1,1))
    head(13, 'How the terminal wait changes a trit',
         'One X renewal at s = 9/8. Bars show the phase factors before the small affine correction.',
         'The raw B, C and A factors range from zero to almost two. Geometric waiting on a V ray raises the minimum and lowers the maximum. At a three percent conditional cap the worst split shifts three points from B to A.')
    text(42,172,'RENEWAL FACTOR',14,teal,700,sp=1)
    for x,col,lab in [(244,blue,'Individual point'),(423,teal,'Whole V ray')]:
        rect(x,160,14,14,col,3)
        text(x+21,173,lab,16,navy,600)
    for i,typ in enumerate(('B','C','A')):
        y=225+i*87
        center(60,y+16,typ,23,navy,700)
        for t,col in enumerate((blue,teal)):
            l,h=lo[t][i],hi[t][i]
            lab=interval_label((l,h),3)
            w=194*l/S
            if w:rect(97,y-11+29*t,w,19,col,3)
            text(104+w,y+5+29*t,lab,16,col,600)
    line(97,203,97,445,grey)
    for i in range(5):
        x=97+i*97
        line(x,442,x,449,grey)
        center(x,471,f'{i/2:g}',15,grey)
    line(97,442,485,442,grey)
    line(590,156,590,473)
    text(627,172,'WORST ALLOWED SPLIT',14,teal,700,sp=1)
    text(627,204,'Move 3% of the mass',20,navy,600)
    text(627,229,'from B to A.',20,navy,600)
    for i,(typ,amt) in enumerate(zip(('B','C','A'),(91,100,109))):
        x=679+103*i
        color=(gold,grey,teal)[i]
        rect(x-32,426-amt*1.38,64,amt*1.38,color,4)
        center(x,414-amt*1.38,f'{amt}/300',16,color,700)
        center(x,455,typ,19,navy,700)
    finish('The same split is applied to the three continuation values at each node, after sorting them.')


def trend():
    data=tables()
    head(14,'Ten renewals bring the bound below one',
         'Missing inputs start at 2,049 or above. Each conditional trit may differ from uniform by 3% in TV.',
         'The upper bound using individual phase counts stays above one. The bound using V ray births falls from 1.007402 at nine renewals to 0.999196 at ten. The values optimize two different conditional tests.')
    for x,c,lbl in [(95,blue,'Point phases'),(286,teal,'Ray birth phases')]:
        dot(x,167,6,c)
        text(x+14,173,lbl,17,navy,600)
    def x(i): return 100+69*i
    def y(z): return 419-(z-1)*2940
    for v in (1,1.02,1.04,1.06):
        line(87,y(v),735,y(v),navy if v==1 else '#CCD9DB',1.5 if v==1 else 1)
        text(73,y(v)+5,f'{v:.2f}',15,grey,500,'end')
    rect(87,y(1)+1,645,17,mint)
    for i in range(10):
        center(x(i),457,i+1,15,grey,600)
    for j,c in enumerate((blue,teal)):
        pts=[(x(i),y(row[j][1]/S)) for i,row in enumerate(data)]
        for p,q in zip(pts,pts[1:]):
            line(*p,*q,c,3)
        for xx,yy in pts:
            dot(xx,yy,5,c)
    center(405,482,'Number of X renewals',16,navy,600)
    rect(766,187,190,268,mint,9)
    text(786,221,'RAY BIRTHS',14,teal,700,sp=1)
    for i,k in enumerate([8,9]):
        yy=266+100*i
        text(786,yy,f'{k+1} renewals',17,navy,600)
        text(786,yy+36,interval_label(data[k][1],6),28,teal,700)
    line(786,327,934,327,'#8BBCB2')
    finish('A value below one certifies contraction under the stated test. A larger value gives no such guarantee.')


if __name__=='__main__':
    panel()
    trend()
    verify()
