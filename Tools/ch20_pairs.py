"""Reproduce the two Legendre projection plates from the quotient functions."""
from itertools import combinations
from math import log, prod, sqrt
from ch20_plate import head, finish, verify, text, line, teal, grey, navy, rect, require
from ch04_geometry import dot, center, mint, blue, pale, gold, sand, ink, rule
import ch04_geometry as g

def curve(x):
    t=1/x
    b=int(t)
    z=t-b
    return (z*(1-z)/t,
            ((1-z)*b*log(b)+z*(b+1)*log(b+1))/t-log(t))

def profiles():
    head(1,'Two prime coordinates, two costs',
         'The horizontal scale is the product of the primes divided by the length of the window.',
         'Total variation and entropy deficit vanish at reciprocal integers. Their largest values occur on the final arch.')
    X=lambda x:round(85+854*x,2)
    Y=lambda y:round(429-1360*y,2)
    line(90,158,125,158,teal,4)
    text(138,164,'Total variation',16,teal,650)
    line(305,158,340,158,blue,4)
    text(352,164,'Entropy deficit in nats',16,blue,650)
    text(931,164,'Both peaks fall between ½ and 1',16,grey,550,'end')
    for i in range(5):
        h=i/25
        line(X(0),Y(h),X(1),Y(h),rule)
        text(70,Y(h)+5,'0' if not i else f'{h:.2f}',15,grey,500,'end')
    for v,s in [(0,'0'),(1/6,'⅙'),(.25,'¼'),(1/3,'⅓'),(.5,'½'),(1,'1')]:
        line(X(v),Y(0),X(v),Y(0)+6,grey)
        center(X(v),456,s,19,navy)
    for i,c in [(0,teal),(1,blue)]:
        pts=[(0,0)]
        for b in range(100,0,-1):
            n=max(3,round(250/b))
            pts.extend((1/(b+1-r/n),curve(1/(b+1-r/n))[i]) for r in range(n+1))
        data=' '.join(f'{X(x)},{Y(y)}' for x,y in pts)
        g.s.append(f'<polyline points="{data}" fill="none" stroke="{c}" stroke-width="2.8" stroke-linejoin="round"/>')
    for i,(v,c) in enumerate([(1/sqrt(2),teal),(1/(2*log(2)),blue)]):
        h=curve(v)[i]
        x,y=X(v),Y(h)
        dot(x,y,5,c)
        if i==0:
            text(x-25,y+3,f'{h:.5f}',17,c,700,'end')
        else:
            text(x+12,y-8,f'{h:.5f}',17,c,700)
    center(515,482,'Product / window length',15,grey,600)
    finish('A pair of primes can have a lasting bias even as both individual biases tend to zero.')

def order():
    head(2,'How many coordinates identify the integer?',
         'At p = 13 there are 156 equally likely integers, from 14 through 169. Each square marks one prime subset.',
         'Twenty-eight of the sixty-four subsets pass the total variation test. The digits 13, 11 and 7 determine the input.')
    primes=[2,3,5,7,11,13]
    line(522,158,522,470)
    text(43,168,'TOTAL VARIATION AT MOST 0.10',14,teal,700,sp=1)
    text(43,207,'Size',15,grey,600)
    text(96,207,'Increasing product within each row',15,grey,600)
    text(490,207,'Pass',15,grey,600,'end')
    total=0
    for i in range(7):
        row=sorted(prod(s) for s in combinations(primes,i))
        cnt=0
        y=236+31*i
        center(60,y+3,i,17,navy)
        for j,q in enumerate(row):
            h=156%q
            ok=10*h*(q-h)<=156*q
            cnt+=int(ok)
            rect(96+16*j,y-10,13,16,teal if ok else sand,2)
        text(490,y+3,f'{cnt} / {len(row)}',16,navy,600,'end')
        total+=cnt
    require(total==28)
    rect(95,452,14,14,teal,2)
    text(118,465,'Pass',15,ink)
    rect(203,452,14,14,sand,2)
    text(226,465,'Exceed the limit',15,ink)
    text(555,168,'INFORMATION IN ONE ORDER',14,teal,700,sp=1)
    text(555,207,'Prime',15,grey,600)
    text(952,207,'New nats',15,grey,600,'end')
    q=1
    prev=0
    for i,p in enumerate(reversed(primes)):
        q*=p
        b,j=divmod(156,q)
        h=log(156)-(j*(b+1)*log(b+1)+(q-j)*b*log(max(1,b)))/156
        gain=h-prev
        y=234+36*i
        center(578,y+5,p,17,navy,600)
        rect(615,y-9,248,17,pale,3)
        if gain>0:
            rect(615,y-9,round(248*gain/log(13),3),17,blue,3)
        text(952,y+5,f'{gain:.3f}',16,navy,600,'end')
        prev=h
    require(prev==log(156))
    text(555,465,'Sum',16,ink,600)
    text(952,465,f'log 156  ≈  {prev:.3f}',17,blue,700,'end')
    finish('The first two residues leave 13 double visits. The third resolves all 13 ties.')

profiles()
order()
verify()
