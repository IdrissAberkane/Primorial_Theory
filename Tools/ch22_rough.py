"""Reproduce the factor count table and two views of the Buchstab bias."""
from bisect import bisect_right
from fractions import Fraction as F
from math import log
import sys
from ch04_geometry import ROOT, center, text, line, dot, rect, require
from ch04_geometry import mint, teal, blue, pale, violet, lilac, sand, gold, navy, grey, rule, paper
from ch22_plate import head, finish, verify

sys.path.insert(0,str(ROOT/'Certificates'))
from ch22_rough import layers, exp_bounds, signs


def composition():
    data=layers()
    groups=[tuple(bisect_right(data[k],13**j) for k in range(1,5)) for j in range(2,6)]
    require(groups==[(33,0,0,0),(321,97,0,0),(3101,2260,118,0),(31610,33688,5822,96)])
    head(9,'Which products fit above thirteen?',
         'The window begins at 14. Every prime factor must exceed 13. A repeated factor counts each time it occurs.',
         'Four rows end at successive powers of thirteen. Primes supply all 33 survivors in the first row. '
         'In the last row there are 31,610 primes and 33,688 products of two primes among 71,216 survivors.')
    text(40,170,'END',14,teal,700,sp=1)
    text(135,170,'SHARE OF SURVIVORS',14,teal,700,sp=1)
    center(661,153,'NUMBER OF PRIME FACTORS',13,teal,700)
    colors=[(teal,mint),(blue,pale),(gold,sand),(violet,lilac)]
    text(955,171,'TOTAL',14,teal,700,'end',1)
    for k,(fg,bg) in enumerate(colors):
        x=530+88*k
        rect(x-32,164,64,26,bg,4)
        rect(x-30,168,12,18,fg,3)
        center(x+6,183,k+1,16,fg,650)
    for i,c in enumerate(groups):
        total=sum(c)
        y=218+70*i
        line(40,y-19,960,y-19)
        text(40,y+21,['13²','13³','13⁴','13⁵'][i],21,navy,650)
        pos=135
        for k,n in enumerate(c):
            fg,_=colors[k]
            w=324*n/total
            if n:
                rect(round(pos,4),y-6,round(w,4),41,fg)
            center(530+88*k,y+21,f'{n:,}' if n else '–',18,fg if n else grey,600)
            pos+=w
        text(955,y+21,f'{total:,}',21,navy,650,'end')
    finish('At 13⁵ the 96 four-factor products make up 0.13% of all survivors. Their bar is less than one pixel wide.')


def oscillation():
    require(signs()==6)
    a,b=exp_bounds()
    const=float((a+b)/2)
    def bias(x):
        val=1+(log(x-1) if x>2 else 0)
        if x>3:
            h=(x-3)/512
            val+=h*sum(log(1+(j+.5)*h)/(2+(j+.5)*h) for j in range(512))
        return 100*(const*val/x-1)
    require(-10.947 < bias(2) < -10.946 and -.107 < bias(3.4) < -.106)
    head(10,'The alternating error in zero-taboo survival',
         'Percentage above or below the independent prediction at fixed exponent u. The right panel enlarges the scale.',
         'The limiting percentage error is about minus 10.946 percent at two. It rises above zero by three '
         'and falls below zero at 3.4. The curves are numerical evaluations of the integral formula.')
    def panel(x0,x1,xtick,ytick,marked):
        lo,hi=xtick[0],xtick[-1]
        bot,top=ytick[0],ytick[-1]
        X=lambda v:round(x0+(v-lo)/(hi-lo)*(x1-x0),3)
        Y=lambda v:round(417-218*(v-bot)/(top-bot),3)
        text(x0,167,f'{lo} ≤ u ≤ {hi}',17,teal,700)
        for t in ytick:
            y=Y(t)
            text(x0-10,y+5,f'{t:g}%'.replace('-','−'),14,grey,550,'end')
            line(x0,y,x1,y,rule if t else navy,1.1 if t else 1.6)
        for t in xtick:
            x=X(t)
            line(x,418,x,424,grey)
            center(x,444,f'{t:g}',14,grey,550)
        steps=280
        for j in range(steps):
            x=lo+(hi-lo)*j/steps
            y=lo+(hi-lo)*(j+1)/steps
            z,w=bias(x),bias(y)
            require(bot<z<top and bot<w<top)
            line(X(x),Y(z),X(y),Y(w),gold if z+w<0 else teal,3.8)
        for x,label,dx,dy in marked:
            z=bias(x)
            color=teal if z>0 else gold
            dot(X(x),Y(z),6,paper)
            dot(X(x),Y(z),4.3,color)
            text(X(x)+dx,Y(z)+dy,label,16,color,700)
    panel(89,475,[1.75,2,2.25,2.5,2.75,3],[-12,-8,-4,0,4],[(2,'−10.95%',14,1),(2.8,'+1.00%',-60,-15)])
    line(503,154,503,451)
    panel(587,950,[3,3.2,3.4,3.6,3.8,4],[-.2,0,.2,.4,.6],[(3,'+0.52%',15,6),(3.4,'−0.11%',14,20)])
    center(276,479,'First two changes of sign',16,navy,600)
    center(764,479,'Twentyfold vertical magnification',16,navy,600)
    finish('Both curves show the limiting ratio after subtraction of one. A point on the zero line means exact agreement.')


if __name__=='__main__':
    composition()
    oscillation()
    verify()
