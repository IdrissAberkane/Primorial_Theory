"""Reproduce the two cutoff experiments, Figures 23.13 and 23.14."""
from math import exp, log, sqrt
from fractions import Fraction as F
import sys
from ch04_geometry import ROOT, center, text, line, dot, rect, require
from ch04_geometry import mint, teal, blue, pale, violet, lilac, sand, gold, navy, grey, rule, paper
from ch23_plate import head, finish, verify

sys.path.insert(0,str(ROOT/'Certificates'))
from ch23_observers import experiment, max_law, histogram


def maxima():
    qs,rows,freq = experiment(13)
    gaps = max_law(qs,freq,2)
    require(max(gaps)==F(2291,4400) and gaps.index(max(gaps))==3)
    head(13,'What the largest of two primes reveals',
         'Both draws use a single hidden row among 33 survivors at thirteen. On the right the cutoff grows.',
         'The event that both labels are at most seven gives a gap of 2291 over 4400. '
         'In the limit the optimal gaps for one, two and four labels are a quarter, one over e and a half.')
    text(40,166,'BOTH LABELS AT MOST THE STATED PRIME',14,teal,700,sp=.7)
    text(536,166,'LIMITING EXCESS AT EACH THRESHOLD',14,teal,700,sp=.7)
    for i,(label,col) in enumerate([('Moving',teal),('Fixed',blue)]):
        x=89+126*i
        rect(x,188,16,14,col,2)
        text(x+24,201,label,16,col,600)
    for i,(k,col) in enumerate([(1,teal),(2,blue),(4,gold)]):
        x=580+123*i
        line(x,196,x+21,196,col,3)
        text(x+30,201,str(k)+(' draw' if k==1 else ' draws'),16,col,600)
    for j in range(5):
        y=426-48*j
        line(87,y,481,y);line(583,y,954,y)
        text(78,y+5,f'{25*j}%',14,grey,600,'end')
        text(574,y+5,f'{15*j}%',14,grey,600,'end')
    for j,q in enumerate(qs,1):
        x=126+(j-1)*78
        fixed=(j/5)**2
        moving=fixed+float(gaps[j])
        for off,c,y in ((-24,teal,moving),(2,blue,fixed)):
            rect(x+off,426-192*y,22,192*y,c,3)
        center(x,449,str(q),16,gold if j==3 else navy,700)
    line(314,426-192*.36,314,426-192*(.36+float(max(gaps))),gold,2)
    for h in (.36,.36+float(max(gaps))):
        line(309,426-192*h,319,426-192*h,gold,2)
    rect(96,242,143,29,sand,4)
    center(167,262,'At 7     Δ = 52.07 %',15,gold,700)
    center(284,478,'Largest allowed prime',16,navy,600)
    center(768,478,'Fraction of the prime list',16,navy,600)
    for j in range(5):
        center(583+371*j/4,449,['0','¼','½','¾','1'][j],16,navy,600)
    for k,c,peak in [(1,teal,.5),(2,blue,exp(-.5)),(4,gold,1/sqrt(2))]:
        def excess(x):
            if not x:
                return 0
            I=-2*log(x) if k==2 else 2*(1-x**(2-k))/(2-k)
            return x*x+x**k*(I-1)
        require(abs(excess(peak)-peak*peak)<1e-10)
        prev=(583,426)
        for j in range(1,151):
            point=(round(583+371*j/150,2),round(426-320*excess(j/150),2))
            line(*prev,*point,c,2.7)
            prev=point
        dot(583+371*peak,426-320*peak**2,5,c)
    finish('At thirteen, the best test asks if both labels are at most seven. Its excess is 2291 / 4400.')


def resolution():
    qs,rows,freq = experiment(13)
    gaps=max_law(qs,freq,1)
    target=max(gaps)
    require(target==F(73,220))
    head(14,'One reading at seven levels of precision',
         'After multiplication by a hidden unit, one prime label gives a uniform nonzero tick on its own grid.',
         'Five nonzero prime grids partitioned into 16 bins. Three grids favour the moving cutoff and two '
         'favour the fixed cutoff. One-draw distance grows from zero at two bins to 73 over 220 at 128 bins.')
    text(40,166,'ONE VERTICAL STRIP PER ANSWER',14,teal,700,sp=.8)
    text(602,166,'DISTANCE BETWEEN THE TWO LAWS',14,teal,700,sp=.8)
    for x,label,col in [(88,'Moving excess',teal),(306,'Fixed excess',gold)]:
        dot(x,196,6,col)
        text(x+15,202,label,16,col,600)
    for j in range(16):
        rect(78+j*30,221,29,216,pale if j%2==0 else '#F0F2EF',2)
    for i,q in enumerate(qs):
        y=242+43*i
        line(78,y,557,y,'#C6DAE1',1)
        c=teal if gaps[i+1]>gaps[i] else gold
        text(62,y+6,str(q),17,c,700,'end')
        for a in range(1,q):
            dot(round(78+480*a/q,2),y,6.6,c)
    for j,label in enumerate(['0','¼','½','¾','1']):
        center(78+120*j,456,label,16,navy,600)
    center(318,482,'Angle in turns, with 16 equal bins',16,navy,600)
    line(635,196,660,196,navy,2,'4 3')
    text(667,201,'Label distance   73 / 220',16,navy,600)
    for j in range(4):
        y=430-55*j
        line(642,y,958,y)
        text(634,y+5,f'{10*j}%',14,grey,600,'end')
    line(642,430-550*float(target),958,430-550*float(target),navy,2,'4 3')
    for i in range(7):
        x=664+45*i
        B=2**(i+1)
        tv=histogram(13,B,True)
        y=430-550*float(tv)
        if tv:
            rect(x-15,y,30,430-y,teal if tv==target else blue,3)
        else:
            dot(x,430,4,blue)
        center(x,453,str(B),14,navy,600)
    center(802,482,'Number of equal bins',16,navy,600)
    finish('The two half-turns have exactly equal mass on every grid. At 128 bins all of the label difference is visible.')


if __name__ == '__main__':
    maxima()
    resolution()
    verify()
    print('PASS CH23 observer plates | 23.13 and 23.14')
