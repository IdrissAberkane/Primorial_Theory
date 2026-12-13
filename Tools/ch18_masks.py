"""Recompute the signed traces and the minimum row price in Chapter 18, part A."""
from itertools import accumulate, product
from fractions import Fraction as F
from ch18_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, blue, mint, rule, dot, pale, ring, paper


def fold():
    head(1, 'Two incomplete runs fill one clock',
         'Each integer contributes one visit. The signed traces subtract each run’s own average per tick.',
         'The first run hits residues zero through two, the second hits three and four. Their centred prefixes have equal and opposite values at every cut. One visit per tick remains.')
    runs = [list(range(30,33)),list(range(38,40))]
    runs.append(runs[0]+runs[1])
    q = 5
    totals, curves = [], []
    text(40,170,'VISITS MODULO FIVE',14,teal,700,sp=1)
    text(549,170,'CENTRED PREFIX SUM',14,teal,700,sp=1)
    line(520,151,520,478)
    colors = [(teal,mint),(blue,pale),(navy,'#E5ECEF')]
    for j in range(q):
        center(170+57*j,211,j,17,grey,600)
    text(40,211,'Tick',16,grey,550)
    for k,run in enumerate(runs):
        ink, fill = colors[k]
        y=248+69*k
        desc=['30–32','38–39','Total'][k]
        text(40,y+6,desc,19,ink,650)
        counts=[sum(n%q==j for n in run) for j in range(q)]
        totals.append(counts)
        for j,h in enumerate(counts):
            x=170+57*j
            rect(x-25,y-24,50,48,fill if h else '#F0F2EF',6)
            center(x,y+7,h,21,ink if h else grey,680 if h else 450)
        curve=[0]+list(accumulate(h*q-len(run) for h in counts))
        curves.append(curve)
        require(curve[-1]==0)
        if k==1:
            line(40,y+34,481,y+34)
    require(totals[-1]==[1]*q)
    require(all(x+y==z==0 for x,y,z in zip(*curves)))
    cost=[F(max(c)-min(c),q) for c in curves]
    require(cost==[F(6,5),F(6,5),0])
    text(40,462,f'Prefix ranges     {cost[0]}  +  {cost[1]}     →     {cost[2]}',19,navy,610)
    x0,step,y0,scale=604,65,317,17
    for v in [-6,-3,0,3,6]:
        y=y0-v*scale
        line(x0,y,x0+5*step,y,rule,1,'4 4')
        text(x0-13,y+6,str(F(v,5)).replace('-','−'),16,grey,500,'end')
    for k,curve in enumerate(curves):
        ink=colors[k][0]
        for j in range(q):
            x=x0+j*step
            line(x,y0-scale*curve[j],x+step,y0-scale*curve[j+1],ink,3,'7 5' if k==1 else '')
        for j in range(1,q):
            x,y=x0+j*step,y0-scale*curve[j]
            if k==0:
                dot(x,y,5,ink)
            elif k==1:
                ring(x,y,5,ink,2.5)
            else:
                rect(x-4,y-4,8,8,ink)
    for j in range(q+1):
        center(x0+j*step,448,j,16,grey,550)
    for j in (0,q):
        dot(x0+j*step,y0,5,navy)
    center(x0+2.5*step,478,'Number of ticks included',16,grey,530)
    center(x0+3*step,199,'30–32',16,teal,650)
    center(x0+3*step,390,'38–39',16,blue,650)
    text(x0+2*step+13,y0-9,'Total',15,navy,650)
    finish('The two separate ranges sum to 12/5. Adding the signed traces first gives zero at every cut.')


def hole():
    head(2, 'One missing cell costs less than a new run',
         'Each prime band costs two. Changing one cell costs one. The signed array below attains the best price.',
         'The mask 1110111 has two runs. Filling its hole costs three including the correction. A signed array sums to three on the mask, while its prefixes stay between zero and two.')
    r = (1,1,1,0,1,1,1)
    u = (1,)*7
    a = (1,1,0,-1,1,0,0)
    def price(v):
        return 2*sum(x and (j==0 or not v[j-1]) for j,x in enumerate(v))+sum(x!=y for x,y in zip(r,v))
    p = [0]+list(accumulate(a))
    require(price(r)==4 and price(u)==min(price(v) for v in product((0,1),repeat=7))==3)
    require(max(p)-min(p)==2 and sum(x*y for x,y in zip(r,a))==3)
    x0,step=211,77
    text(40,166,'ROW',14,teal,700,sp=1)
    text(788,166,'COST OR SUM',14,teal,700,sp=1)
    for i in range(7):
        center(x0+(i+.5)*step,166,i+1,15,grey,550)
    for k,(label,v,expr) in enumerate([('Selected',r,'2 + 2 = 4'),('Filled',u,'2 + 1 = 3'),('Signed array',a,'Selected sum  3')]):
        y=201+55*k
        text(40,y+6,label,18,navy,650)
        text(788,y+6,expr,18,navy,615)
        for j,h in enumerate(v):
            x=x0+(j+.5)*step
            fg,bg=(gold,sand) if not r[j] else ((blue,pale) if k==2 else (teal,mint))
            rect(x-35,y-22,70,44,bg,6)
            center(x,y+7,str(h).replace('-','−'),20,fg,650)
    line(40,351,960,351)
    text(40,410,'Prefix sum',18,navy,630)
    for v in (0,1,2):
        y=459-v*38
        line(x0,y,x0+7*step,y,rule,1,'4 3')
        text(x0-18,y+6,v,16,grey,500,'end')
    for j in range(7):
        x=x0+j*step
        line(x,459-p[j]*38,x+step,459-p[j+1]*38,blue if r[j] else gold,3)
    for j,h in enumerate(p):
        x=x0+j*step
        dot(x,459-h*38,4.5,navy)
        center(x,483,j,14,grey,550)
    text(788,403,'Range  2',19,blue,660)
    text(788,445,'All bands pass',16,grey,550)
    finish('The missing cell carries −1. Subtracting it from the full sum of two leaves three on the selected cells.')


if __name__ == '__main__':
    fold()
    hole()
    verify()
    print('PASS CH18 masks figures | 18.1 and 18.2')
