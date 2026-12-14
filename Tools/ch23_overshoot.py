"""Reproduce the Chapter 23, Part P plates by exact finite enumeration."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

from ch04_geometry import (center, dot, line, rect, require, right, text,
                           blue, gold, grey, mint, navy, pale, paper, rule, sand, teal)
from ch23_plate import head, finish, verify


def primes(bound):
    return [q for q in range(2,bound+1) if all(q%r for r in range(2,isqrt(q)+1))]


def mersenne(x):
    return (1 << x)-1


def box(x, y, w, h, value, fg=navy, bg=pale, size=17):
    rect(x-w/2,y-h/2,w,h,bg,6)
    center(x,y+size*.33,value,size,fg,700)


def clocks():
    qs = primes(isqrt(210))
    starts = [q*q for q in qs]
    require(starts == [4,9,25,49,121,169])
    head(48,'One wheel and a moving set of primes',
         'The wheel resolves the pegs +1 and −1. The Peano walk adds each prime q when n reaches q².',
         'The residues of 1 and 29 modulo every displayed divisor of 30 are 1 and minus 1. '
         'At each integer from 4 to 210 the graph averages the fractional residues for primes up to its square root.')
    line(337,152,337,481)
    text(40,168,'FIXED WHEEL   ·   P = 30',15,navy,700,sp=.4)
    for x,label,col in ((76,'d',grey),(164,'1 mod d',teal),(262,'29 mod d',gold)):
        center(x,204,label,16,col,700)
    for j,d in enumerate((2,3,5,6,10,15,30)):
        require(29%d == d-1)
        y = 232+35*j
        center(76,y+6,d,17,navy,700)
        box(164,y,78,29,1%d,teal,mint)
        box(262,y,78,29,29%d,gold,sand)
    text(365,168,'C(n)   ·   MEAN OF (n mod q) / q',15,navy,700,sp=.4)
    right(957,168,'q prime, q² ≤ n',16,grey)
    X = lambda n: round(406+541*(n-4)/206,2)
    Y = lambda t: round(427-221*float(t),2)
    for t,label in ((0,'0'),(.5,'½'),(1,'1')):
        right(392,Y(t)+5,label,16,gold if t==.5 else grey,700)
        line(X(4),Y(t),X(210),Y(t),gold if t==.5 else rule,1.5,'5 4' if t==.5 else '')
    for n in starts:
        line(X(n),Y(0),X(n),Y(1),rule,1.4)
    for n in starts+[210]:
        center(X(n),468 if n==9 else 448,n,14,grey,600)
    text(770,479,'n   ·   unit steps',15,grey,600)
    prev = None
    for n in range(4,211):
        active = [q for q in qs if q*q<=n]
        v = sum(F(n%q,q) for q in active)/len(active)
        pos = X(n),Y(v)
        if prev is not None:
            line(*prev,*pos,teal,1.6)
        prev = pos
        if n in starts:
            dot(*pos,4.2,blue)
    dot(584,474,4.2,blue)
    text(597,479,'prime enters',15,blue,600)
    finish('The fixed residues project to every divisor. The walk changes its averaging set six times, starting at 4.')


def orbit():
    qs = primes(5)
    P,W = prod(qs),prod(map(mersenne,qs))
    a = [mersenne(x)%W for x in range(P)]
    require((P,W,len(set(a))) == (30,651,30))
    require(a[29]==325 and a[25]==max(a)==589 and W-1 not in a)
    require(a[24:] == [294,589,528,406,162,325])
    for x,v in enumerate(a):
        require(all(v%mersenne(q)==mersenne(x%q) for q in qs))
    head(49,'29 maps to the middle, 25 to the top of the image',
         'Each dot gives the least residue of 2ˣ − 1 modulo W = 3 × 7 × 31 = 651. The tint marks the last six indices.',
         'The thirty points have distinct heights. The highest is 589 at index 25. Index 29 goes to 325. '
         'No point reaches 650, the residue of minus one in the target ring.')
    X = lambda x: 87+18*x
    Y = lambda v: round(432-240*v/650,2)
    rect(X(24)-9,183,108,257,pale,6)
    for v in (0,325,650):
        right(73,Y(v)+5,v,15,grey,600)
        line(X(0),Y(v),X(29)+10,Y(v),grey if v==650 else rule,1.3,'4 4' if v else '')
    for x in (0,5,10,15,20,25,29):
        center(X(x),459,x,15,grey,600)
    text(87,169,'RESIDUE MODULO 651',14,navy,700,sp=.4)
    right(620,482,'index x',15,grey,600)
    for x,v in enumerate(a):
        dot(X(x),Y(v),7 if x in (25,29) else 4.7,gold if x==25 else teal if x==29 else blue)
    right(X(25)-16,Y(589)+5,589,16,gold,700)
    right(X(29)-16,Y(325)+5,325,16,teal,700)
    line(648,154,648,480)
    for j,(label,value,fg,bg) in enumerate((
            ('Unattained endpoint','−1 mod 651 = 650',navy,pale),
            ('Highest point attained','25  →  589',gold,sand),
            ('Last index','29  →  325',teal,mint))):
        y = 190+108*j
        rect(673,y-31,284,93,bg,8)
        text(692,y,label,17,fg,600)
        text(692,y+37,value,24,fg,700)
    finish('On each local factor, log₂(1 + residue) recovers the index residue. At 29 the master value has wrapped.')


def faces():
    mods = [5,10,15,30]
    rows = []
    for d in mods:
        w = prod(mersenne(q) for q in primes(5) if d%q==0)
        x,v = 28%d,mersenne(28)%w
        require(mersenne(x)%w == v and 2*x>d)
        rows.append((d,x,w,v))
    require(rows == [(5,3,31,7),(10,8,93,69),(15,13,217,162),(30,28,651,162)])
    require(sum(2*v>w for d,x,w,v in rows) == 2)
    head(50,'The same peg changes sides on different faces',
         'Start at x = 28. Keep the axis 5 and switch the axes 2 and 3 independently. Each strip runs from 0 to 1.',
         'The source on each divisor d is d minus 2, above the midpoint. The transformed fractions are '
         '7/31, 69/93, 162/217 and 162/651. The first and fourth are early.')
    for x,label in ((96,'AXES'),(222,'SOURCE'),(395,'POSITION'),(598,'IMAGE'),(784,'POSITION')):
        center(x,176,label,14,grey,700)
    for x in (395,784):
        line(x,194,x,439,grey,1.2,'4 4')
        center(x,460,'½',16,grey,700)
    for j,(d,x,w,v) in enumerate(rows):
        y = 222+j*65
        box(96,y,109,40,' × '.join(str(q) for q in primes(5) if d%q==0),navy,pale)
        for cx,r,m,xx in ((395,x,d,222),(784,v,w,598)):
            fg = gold if 2*r>m else teal
            center(xx,y+6,f'{r}/{m}',19,fg,700)
            line(cx-104,y,cx+104,y,rule,5)
            u = round(cx-104+208*r/m,2)
            line(cx,y,u,y,fg,5)
            dot(u,y,7,fg)
        right(960,y+6,'late' if 2*v>w else 'early',16,gold if 2*v>w else teal,700)
    center(260,483,'Source modulus d',16,navy,600)
    center(699,483,'Image modulus W(d)',16,navy,600)
    finish('The residue 162 stays fixed when 3 × 5 grows to 2 × 3 × 5. Its denominator triples, taking it below half.')


def histograms():
    n = 10**8+7
    qs = primes(isqrt(n))
    raw = Counter(10*mersenne(n%q)//mersenne(q) for q in qs)
    log = Counter(10*(n%q)//q for q in qs)
    require(len(qs)==sum(raw.values())==sum(log.values())==1229)
    require([raw[i] for i in range(10)] == [1225,1,1,1,1,0,0,0,0,0])
    require([log[i] for i in range(10)] == [123,102,122,124,115,146,110,142,122,123])
    head(51,'One prime list, two local scales',
         'For n = 100,000,007 and r = n mod q, count the same 1,229 primes q ≤ 10,000 in ten equal bins.',
         'Raw counts by decile are 1225, 1, 1, 1, 1, 0, 0, 0, 0, 0. '
         'Logarithmic counts are 123, 102, 122, 124, 115, 146, 110, 142, 122, 123.')
    for j,(data,title,cap,fg,bg) in enumerate((
            (raw,'RAW    M(r) / M(q)',1250,gold,sand),
            (log,'LOG    r / q',150,teal,mint))):
        left = 44+478*j
        text(left,168,title,18,fg,700)
        right(left+430,168,f'count axis to {cap:,}',15,grey,600)
        rect(left,202,430,210,bg,4)
        line(left,412,left+430,412,rule)
        for k in range(10):
            x = left+21.5+43*k
            h = round(210*data[k]/cap,3)
            rect(x-15,412-h,30,h,fg)
            center(x,401-h,data[k],15,fg,700)
            center(x,437,'0' if not k else f'.{k}',15,grey,600)
        center(left+215,474,'lower endpoint of decile',16,grey,600)
    line(498,154,498,482)
    finish('Count scales differ. For M(r) = 2ʳ − 1, the local coordinate log₂(1 + M(r)) / q equals r / q exactly.')


def joint():
    head(52,'Two complete orbits on the same decile grid',
         'Each cell counts a pair of deciles. Read x / P horizontally and (Mₓ mod W) / W vertically.',
         'For P = 210, 78 cells are occupied and the total variation distance from equal cell masses is 0.35048. '
         'For P = 30030, all 100 cells are occupied and the distance is 0.03764.')
    colors = [gold,'#E79770',sand,'#E6E9E8',mint,'#73BDAF',teal]
    for j,(p,exact,occupied) in enumerate(((7,F(184,525),78),(13,F(5651,150150),100))):
        qs = primes(p)
        P,W = prod(qs),prod(map(mersenne,qs))
        C = Counter((10*x//P,10*((pow(2,x,W)-1)%W)//W) for x in range(P))
        require(sum(C.values())==P and len(C)==occupied)
        tv = sum(abs(F(C[i,k],P)-F(1,100)) for k in range(10) for i in range(10))/2
        require(tv==exact)
        x0 = 62+j*327
        center(x0+124,170,f'p = {p}     ·     P = {P:,}',18,navy,700)
        for i in range(10):
            for k in range(10):
                ratio = F(100*C[i,k],P)
                idx = sum(ratio>=F(c,100) for c in (50,80,95,105,120,150))
                rect(x0+25*i,190+(9-k)*25,24,24,colors[idx],1)
        for r,v in ((0,'0'),(.5,'½'),(1,'1')):
            right(x0-8,445-250*r,v,14,grey)
            center(x0+250*r,457,v,14,grey)
        center(x0+125,483,f'TV = {float(tv):.5f}     ·     {occupied} / 100 occupied',16,navy,700)
    line(682,153,682,481)
    text(704,170,'COUNT / (P / 100)',16,navy,700)
    for j,word in enumerate(('< 0.50','0.50 to < 0.80','0.80 to < 0.95','0.95 to < 1.05','1.05 to < 1.20','1.20 to < 1.50','≥ 1.50')):
        rect(705,191+j*33,33,26,colors[j],3)
        text(752,210+j*33,word,16,grey,600)
    text(705,449,'Uniform cell mass',16,grey,600)
    text(705,478,'1 / 100',22,navy,700)
    finish('TV is total variation from uniform cell masses. Two orbits establish no monotonicity or limiting law.')


if __name__ == '__main__':
    clocks()
    orbit()
    faces()
    histograms()
    joint()
    verify()
