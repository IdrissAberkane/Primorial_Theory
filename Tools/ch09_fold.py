"""Reproduce the two daughter arcs and shared V budget in Figure 9.23."""
import sys
from math import cos, sin, tau
from ch04_geometry import ROOT, center, text, rect, dot, line, arrow, navy, grey, rule, paper, teal, require, polygon
from ch09_plate import head, finish, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch09_fold import hor, clock

q=27
y=(4**10-1)//3
x=4*y+1
c,a=hor(y),hor(x)
tick=clock(q)
tc,ta=tick[c%q],tick[a%q]
require((tc,ta)==(12,26) and (x+4*y)%(3*q)==0)
green,blue='#067461','#2359B1'
head(23,'Two daughter rays complete one lap',
     'The C branch starts one V earlier. Under the same ceiling it contributes one more position.',
     'The 27 phases are V ticks from 1. C covers ticks 12 through 25. A starts at 26, wraps past 0 and ends at 11. Both paths use at most 22 Vs.')
def xy(t,r):
    angle=tau*(t/q-.25)
    return 222+r*cos(angle),315+r*sin(angle)

for n in range(q):
    i=(n+tc)%q
    color=green if n<14 else blue
    line(*xy(n,144),*xy(n+1,144),color,4)
for n in range(q):
    i=(n+tc)%q
    color=green if n<14 else blue
    mark=n in (0,14)
    px,py=xy(n,144)
    dot(px,py,18 if mark else 15.5,paper)
    dot(px,py,16.5 if mark else 14.5,color)
    center(px,py+5,i,14,paper,700)
    if mark:
        line(*xy(n,122),*xy(n,111),color,2)
        center(*[xy(n,99)[0],xy(n,99)[1]+5],'C' if n==0 else 'A',16,color,700)
center(222,296,'27',38,navy,700)
center(222,320,'V phases',17,grey,600)
center(222,350,'14 + 13',22,navy,700)
line(416,155,416,476,rule)
text(454,168,'FROM ROOT 1',14,grey,700,sp=1.2)
text(458,205,'9 Vs',21,green,700)
arrow(524,199,573,green)
text(590,205,f'C({y:,})',21,navy,600)
text(752,205,f'=  {c:,}',21,green,700)
text(447,243,'10 Vs',21,blue,700)
arrow(524,237,573,blue)
text(590,243,f'A({x:,})',21,navy,600)
text(752,243,f'=  {a:,}',21,blue,700)
line(450,263,954,263,rule)
for i,(color,tint,prefix,rng,expr) in enumerate(((green,'#DFF2EA','C','12 through 25','9 + 13 = 22'),(blue,'#E2ECFA','A','26, then 0 through 11','10 + 12 = 22'))):
    y0=307+76*i
    rect(450,y0-26,504,59,tint,7)
    dot(482,y0+3,17,color)
    center(482,y0+9,prefix,17,paper,700)
    text(515,y0+10,rng,18,color,600)
    text(936,y0+10,expr,19,color,700,'end')
text(450,457,'Both end at a ceiling of 22 Vs.',22,navy,700)
finish('Ticks are numbered clockwise from 0 at the phase of 1. Each tick appears exactly once.')
head(26,'One full turn in 13 Vs',
     'Two pairs of launches from 1 give 14 consecutive C phases followed by 13 consecutive A phases.',
     'The green half covers 2 through 15. The blue half covers 16 through 26, then 0 and 1. At a ceiling of 12, phase 25 is missing.')
parts=[(3,'C',1,10,'2 – 11',green,'#DFF2EA'),(9,'C',0,3,'12 – 15','#078273','#DFF2EA'),
       (4,'A',0,9,'16 – 25',blue,'#E2ECFA'),(10,'A',0,2,'26, 0, 1','#4169BC','#E2ECFA')]
ordered=[]
for wait,letter,low,high,ticks,col,tint in parts:
    u=(4**(1+wait)-1)//3
    require(u%3==(1 if letter=='C' else 2) and wait+high<=13)
    start=tick[hor(u)%q]
    ordered.extend(((start+j)%q,col,j==low) for j in range(low,high+1))
require([x for x,c,l in ordered]==[(2+i)%q for i in range(q)])
for n,(i,color,mark) in enumerate(ordered):
    line(*xy(n,144),*xy(n+1,144),color,4)
    if mark:
        line(*xy(n-.5,119),*xy(n-.5,168),paper,8)
        line(*xy(n-.5,122),*xy(n-.5,165),color,2)
for n,(i,color,mark) in enumerate(ordered):
    px,py=xy(n,144)
    dot(px,py,15.5,paper)
    dot(px,py,14.4,color)
    center(px,py+5,i,14,paper,700)
center(222,283,'27 phases',25,navy,700)
center(222,317,'14 from C',22,green,700)
center(222,347,'13 from A',22,blue,700)
line(416,155,416,476,rule)
for cx,label in [(489,'X'),(576,'Vs before'),(699,'Vs after'),(822,'Ticks'),(926,'Count')]:
    center(cx,179,label,16,grey,600)
for i,(wait,letter,low,high,ticks,col,tint) in enumerate(parts):
    y0=220+58*i+10*(i>=2)
    rect(452,y0-25,508,51,tint,6)
    dot(489,y0,16,col)
    center(489,y0+6,letter,17,paper,700)
    for cx,label in [(576,wait),(699,f'{low} – {high}'),(822,ticks),(926,high-low+1)]:
        center(cx,y0+7,label,20,col,700)
center(706,464,'Each path uses at most 13 Vs in total.',20,navy,700)
finish('The ceiling is sharp. At 12 Vs, no legal placement of a single X from 1 reaches tick 25.')
verify()
print('PASS | Figures 9.23 and 9.26 · joined arcs on the 27-phase clock')
