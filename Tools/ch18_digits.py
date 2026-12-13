"""Recompute the digit grids and the diameter of each prefix polygon."""
from cmath import exp
from math import pi, sqrt
from ch18_plate import head, finish, verify, text, line, require, navy, teal, grey, rect
from ch04_geometry import center, gold, sand, blue, pale, violet, lilac, mint, rule, dot, ring

head(13,'The clocks share their zero faces',
     'Two normalized digits for each integer from 125 to 349. Entries count visits, with the first digit across.',
     'The five highlighted squares at prime three contribute 125 visits. Nine highlighted squares at five contribute 81. Removing the faces leaves 244 visits out of 450.')
line(500,153,500,473)
for q,x in [(3,255),(5,745)]:
    w=210/q
    center(x,173,f'Prime {q}    ·    {225//(q*q)} full periods',20,navy,700)
    lost=0
    for i in range(q):
        cx=x-105+(i+.5)*w
        center(cx,428,str(i),15,grey,550)
        for j in range(q):
            cy=199+(q-.5-j)*w
            if i==0:
                center(x-125,cy+6,str(j),15,grey,550)
            count=sum(n%q==i and n//q%q==j for n in range(125,350))
            if i*j==0:
                lost+=count
            fg,bg=(gold,sand) if i*j==0 else (teal,mint)
            rect(cx-w/2+2,cy-w/2+2,w-4,w-4,bg,4)
            center(cx,cy+7,count,21,fg,650)
    require(lost=={3:125,5:81}[q])
    center(x,469,f'{lost} on the faces     ·     {225-lost} inside',19,navy,600)
finish('Exclude tick 0 on both axes with a box approaching full area. Its deficit tends to 206 / 450.')

head(14,'A higher digit can double the longest chord',
     'One period of 25 integers at prime 5. Each path joins successive complex sums, with a separate scale per panel.',
     'For frequencies (1, 0), (1, 1) and (0, 1), the diameters are the golden ratio, twice the golden ratio and five times the golden ratio. The middle panel joins prefixes 2 and 13.')
for i,(a,b,m,pair) in enumerate([(1,0,1,(0,2)),(1,1,2,(2,13)),(0,1,5,(0,10))]):
    x=188+312*i
    if i:
        line(x-156,157,x-156,474)
    center(x,176,f'h = ({a}, {b})',21,navy,700)
    pref=[0j]
    for n in range(25):
        pref.append(pref[-1]+exp(2j*pi*(a*(n%5)+b*(n//5))/5))
    u,v=pair
    diam=max(abs(z-w) for z in pref for w in pref)
    require(abs(diam-m*(1+sqrt(5))/2)<1e-10 and abs(diam-abs(pref[u]-pref[v]))<1e-10)
    cx=(max(z.real for z in pref)+min(z.real for z in pref))/2
    cy=(max(z.imag for z in pref)+min(z.imag for z in pref))/2
    points=[(round(x+(z.real-cx)*201/diam,3),round(300-(z.imag-cy)*201/diam,3)) for z in pref]
    for l,r in zip(points,points[1:]):
        line(*l,*r,teal,2.4)
    for pt in points:
        dot(*pt,3.8,teal)
    line(*points[u],*points[v],gold,3.3,'8 5')
    for idx in pair:
        ring(*points[idx],6,gold,3)
    center(x,438,f'Prefixes {u} and {v}',17,grey,550)
    center(x,470,'Diameter   '+('φ' if m==1 else f'{m}φ'),21,gold,700)
finish('Here φ = (1 + √5) / 2. In the middle, each five-step path closes and the next starts at a new angle.')
verify()
