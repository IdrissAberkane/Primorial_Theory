"""Chapter 20, figures 7 and 8. Extremal band and observed discrepancies."""
from math import sqrt
import sys
from ch20_plate import ROOT, head, finish, verify, text, line, rect, navy, teal, grey
from ch04_geometry import center, dot, mint, blue, pale, gold, sand, rule, require
sys.path.insert(0,str(ROOT/'Certificates'))
from ch20_rows import features

def plot_edge():
    head(7,'How far down the prime list to go',
         'At the lower edge, start with the largest primes. The best sector fills just over two fifths of a turn.',
         'At c equal to one, consecutive scaled primes from 1 over the square root of two to one fill the arc from zero to the square root of two minus one. Its limiting excess is 3 minus twice the square root of two.')
    r=sqrt(2)-1
    gain=1-2*r
    center(251,170,'PRIME BAND AND ARC',15,teal,700)
    line(495,157,495,463)
    text(43,211,'Prime position  q / p',18,navy,600)
    def bar(y,left,right,fill,fg,label1,label2):
        x1=45+410*left
        x2=45+410*right
        rect(45,y,410,40,'#E6ECEE',5)
        rect(x1,y,x2-x1,40,fill,5)
        line(x1,y-4,x1,y+43,fg,2)
        line(x2,y-4,x2,y+43,fg,2)
        center(x1+6,y+65,label1,16,fg,600)
        center(x2-3,y+65,label2,16,fg,600)
    bar(229,1/sqrt(2),1,mint,teal,'1 / √2','1')
    text(43,344,'Angle  { n / q }',18,navy,600)
    bar(362,0,r,pale,blue,'0','√2 − 1')
    center(741,170,'EXCESS PER COMPLETE ROW',15,teal,700)
    x0=568
    w=367
    y0=417
    h=200
    def X(t):return x0+t*w
    def Y(v):return y0-v*h/.20
    for v in [0,.05,.10,.15,.20]:
        line(x0,Y(v),x0+w,Y(v),rule)
        text(x0-10,Y(v)+5,f'{v*100:.0f}%',14,grey,500,'end')
    for j in range(161):
        t=j/160
        if j:line(X(last),Y(val),X(t),Y(t*(1-t)/(1+t)),teal,3)
        val=t*(1-t)/(1+t)
        last=t
    for j in range(5):
        center(X(j/4),440,['0','¼','½','¾','1'][j],16,navy,600)
    center(X(.5),472,'Length of the chosen arc',16,grey,550)
    line(X(r),Y(gain),X(r),y0,gold,2,'4 4')
    dot(X(r),Y(gain),5,gold)
    text(X(r)+14,Y(gain)-11,'17.16%',17,gold,700)
    finish('The optimal length is √2 − 1. The band contributes an excess of 3 − 2√2 relative to all odd primes.')

def observed():
    head(8,'Two cutoffs on the same integers',
         'At p = 100,003 each bar gives the largest angular error over arcs on one complete list of odd primes.',
         'Each pair compares discrepancy at a fixed cutoff with discrepancy through the square root. At the final square the two values are equal. The first integer is p plus one.')
    rect(190,154,16,15,teal,2)
    text(218,167,'Fixed through p',17,teal,650)
    rect(505,154,16,15,blue,2)
    text(533,167,'Moving through √n',17,blue,650)
    rows=list(features())
    require(len(rows)==13 and rows[-1][1]==rows[-1][2])
    x0=97
    y0=418
    scale=1360
    for j in range(5):
        y=y0-.04*j*scale
        line(x0-14,y,956,y,rule)
        text(x0-24,y+5,f'{j*4}%',15,grey,550,'end')
    for i,(c,f,r) in enumerate(rows):
        x=x0+23+i*67.3
        for a,v,col in [(-18,f,teal),(1,r,blue)]:
            h=float(v)*scale
            require(h>1 and h<222)
            rect(x+a,y0-h,17,h,col,2)
        center(x,444,'1+' if c==1 else ('p' if i==12 else f'{c:,}'),14,navy,650)
    center(518,476,'Ratio  n / p   at selected rows',16,grey,600)
    finish('The first pair uses n = p + 1. At n = p² both cutoffs give the same list and the same error of 1.253%.')

if __name__=="__main__":
    plot_edge()
    observed()
    verify()
    print("PASS | CH20 row plates 20.7–8, exact edge formula and 13 pairs of prime lists")
