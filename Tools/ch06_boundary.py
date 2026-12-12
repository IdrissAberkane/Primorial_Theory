"""Three exact examples in Chapter 6, recomputed from integer data.
All discrepancies, face averages and Walsh variances use rational arithmetic.
The finite upper envelope uses rational bounds on 24th roots.
"""
from fractions import Fraction as F
from html import escape
from itertools import product
from math import ceil, comb, isqrt, prod
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, ROOT, require)

files = {}


def head(index, title, sub, desc):
    global number
    number = index
    key = f'pt6-{number}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0, 0, 1000, 560, paper)
    text(40, 34, 'PRIMORIAL THEORY     /     BOOK II', 13, teal, 700, sp=1.6)
    text(960, 34, f'CHAPTER 06      ·      FIG. 6.{index}', 13, grey, 600, 'end', 1)
    text(38, 80, title, 33, navy, 700)
    text(40, 112, sub, 18, grey)
    line(40, 133, 960, 133)


def finish(foot):
    line(40, 498, 960, 498)
    text(40, 534, foot, 17, navy, 600)
    g.s.extend(['</g>', '</svg>'])
    val = '\n'.join(g.s)+'\n'
    ET.fromstring(val)
    files[f'CH06-{number:02}.svg'] = val


def primes(limit):
    sieve = bytearray([1])*(limit+1)
    sieve[:2] = b'\0\0'
    for p in range(2, isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = b'\0'*((limit-p*p)//p+1)
    return [q for q in range(2, limit+1) if sieve[q]]


def abel():
    weights = [1]*4+[0]*4
    paths = [[0, 1]*4, [0]*4+[1]*4]
    data = [[F(seq[:i].count(0)) - F(i, 2) for i in range(9)] for seq in paths]
    err = [sum(F(w)*(int(bit == 0)-F(1,2)) for w,bit in zip(weights,s)) for s in paths]
    require(err == [0,2] and all(D[-1] == 0 for D in data))
    for D, e in zip(data, err):
        require(sum((a-b)*z for a,b,z in zip(weights,weights[1:]+[0],D[1:])) == e)
        require(max(map(abs,D)) == max(D))
    head(8, 'The same period total, different prefix errors',
         'Count zeros and subtract half the prefix length. Give the first four terms weight one and the rest zero.',
         'Both binary strings contain four zeros. Alternating zero and one keeps the prefix error below one. '
         'In 00001111 the error reaches two after four steps. The weight drops at this exact prefix, '
         'so the weighted errors are zero and two respectively.')
    x = lambda i: 139+67*i
    y = lambda e: 420-84*float(e)
    rect(x(1)-29,144,259,80,mint,6)
    for k,(s,col,name) in enumerate(zip(paths,(teal,gold),('Alternating','Grouped'))):
        yy=174+k*35
        text(40,yy,name,17,col,650)
        for i,v in enumerate(s,1):
            center(x(i),yy,v,21,col,700)
    line(723,150,723,476)
    for tick in range(5):
        e=F(tick,2)
        line(x(0),y(e),x(8),y(e),rule if tick else grey,1.1)
        right(x(0)-15,y(e)+6,str(e),15,grey,500)
    for i in range(9):
        center(x(i),446,i,16,grey,600)
    line(x(4),228,x(4),425,blue,1.9,'5 4')
    for s,col in zip(data[::-1],(gold,teal)):
        for i in range(1,9):
            line(x(i-1),y(s[i-1]),x(i),y(s[i]),col,2.7)
        for i,v in enumerate(s):
            dot(x(i),y(v),4.4,col)
            if i==4:
                g.s.append(f'<circle cx="{x(i)}" cy="{y(v)}" r="9" stroke="{col}" stroke-width="1.7" fill="none"/>')
    center(x(4),478,'Prefix length',16,grey,500)
    label(747,169,'WEIGHTED COUNTS')
    text(747,201,'Target',17,grey,500)
    right(941,201,'2',19,ink,700)
    for yy,col,bg,name,e in zip((226,328),(teal,gold),(mint,sand),('Alternating','Grouped'),err):
        rect(744,yy,214,85,bg,6)
        text(760,yy+29,name,17,col,600)
        right(942,yy+29,str(2+e),19,col,700)
        text(760,yy+64,'Error',18,ink,500)
        right(942,yy+64,'+2' if e else '0',23,col,700)
    text(747,447,'Shading marks the four',16,grey,500)
    text(747,469,'terms with weight one.',16,grey,500)
    finish('The weight drops just after term four. Abel summation selects the entire error at that prefix.')


axes = (2,3,5,7,11,13)
N = prod(axes)
basis = primes(isqrt(N))


def defect(n):
    x=sorted(F(n%q,q) for q in basis if q*q <= n)
    if not x:
        return F(1)
    z=[F(i,len(x))-t for i,t in enumerate(x)]
    return max(z)-min(z)+F(1,len(x))


def cube():
    pts = {5:(111,424),10:(437,424),15:(111,259),30:(437,259)}
    pts.update({v*7:(x+141,y-81) for v,(x,y) in pts.items()})
    D={n:defect(n) for n in pts}
    mean=sum(D.values())/len(pts)
    require(mean == F(469,624) and D[15]==F(1,2) and D[30]==1)
    head(11, 'An edge can climb inside a contracting bound',
         'Start at 5 and independently include 2, 3 or 7. Each card gives the divisor d and its angular discrepancy D(d).',
         'The front square contains 5, 10, 15 and 30. Multiply each by 7 to reach the rear square. '
         + ', '.join(f'D({n}) = {D[n]}' for n in pts)
         + f'. The eight values average {mean}. The discrepancy doubles from 15 to 30.')
    for q,c in zip((7,3,2),(violet,teal,blue)):
        for v,(x,y) in pts.items():
            if v*q in pts:
                x1,y1=pts[v*q]
                if v==15 and q==2:
                    line(x,y,x1,y1,gold,5)
                    g.polygon([(x1-63,y-7),(x1-49,y),(x1-63,y+7)],gold,gold)
                else:
                    line(x,y,x1,y1,c,2.6,'6 4' if v%7==0 else '')
    for v,(x,y) in pts.items():
        col,fill = (gold,sand) if v in (15,30) else ((violet,lilac) if v%7==0 else (blue,pale))
        rect(x-48,y-29,96,59,fill,7)
        center(x,y-7,f'd = {v}',15,ink,550)
        center(x,y+18,str(D[v]),21,col,700)
    line(669,154,669,473)
    label(698,169,'MULTIPLY BY')
    for j,(tag,name,col) in enumerate(((2,'to the right',blue),(3,'upward',teal),(7,'to the rear',violet))):
        yy=201+32*j
        line(698,yy-5,724,yy-5,col,3)
        text(737,yy,f'{tag}',18,col,700)
        text(770,yy,name,17,ink,550)
    rect(692,289,267,88,sand,6)
    text(707,318,'Highlighted edge',16,gold,700)
    text(707,354,'D(15) = 1/2',18,gold,700)
    text(814,354,'→',20,gold,600)
    right(946,354,'D(30) = 1',18,gold,700)
    label(698,412,'EIGHT-VERTEX MEAN')
    text(698,452,str(mean),25,teal,700)
    text(818,452,f'≈ {float(mean):.5f}',19,grey,550)
    finish('At 15 the angles are 1/2 and 0. At 30 all three are zero. The bound can fall while the error rises.')


def power(x):
    """Integer bracketing for certified display of the upper bound."""
    n=10**12
    a,b=0,2*n
    while b-a>1:
        m=(a+b)//2
        if m**24*x.denominator < x.numerator*n**24:
            a=m
        else:
            b=m
    require(F(a,n)**24<=x<=F(b,n)**24)
    return F(a,n),F(b,n)


def faces():
    k = len(axes)
    vals={bits:defect(prod(q for q,b in zip(axes,bits) if b))
          for bits in product((0,1), repeat=k)}
    require(max(prod(q for q,b in zip(axes,bits) if b)*v**24 for bits,v in vals.items()) == 30)
    avg=sum(vals.values())/len(vals)
    by_m=[[] for _ in range(k+1)]
    for face in product((0,1,2), repeat=k):
        m=face.count(2)
        arr=[v for bits,v in vals.items() if all(a==2 or a==b for a,b in zip(face,bits))]
        require(len(arr)==2**m)
        by_m[m].append(sum(arr)/len(arr))
    walsh=[F(0)]*(k+1)
    for choose in vals:
        coeff=sum((-1)**sum(a*b for a,b in zip(choose,bits))*v
                  for bits,v in vals.items())/len(vals)
        walsh[sum(choose)]+=coeff**2
    require(sum(len(arr) for arr in by_m)==729 and walsh[0]==avg**2)
    top=[]
    for m,arr in enumerate(by_m):
        require(len(arr)==comb(k,m)*2**(k-m) and sum(arr)/len(arr)==avg)
        var=sum((x-avg)**2 for x in arr)/len(arr)
        spectral=sum(w*F(comb(k-j,m),comb(k,m)) for j,w in enumerate(walsh) if j)
        require(var==spectral and var <= F(k-m,k)*sum(walsh[1:]))
        if m:
            require(min(arr)>=min(by_m[m-1]) and max(arr)<=max(by_m[m-1]))
        # For fixed m the largest product uses base 1 and the m smallest primes.
        hi=[power(F(30))[i]*prod((1+power(F(1,q))[i])/2 for q in axes[:m])
            for i in range(2)]
        require(ceil(hi[0]*1000)==ceil(hi[1]*1000) and max(arr) <= hi[1])
        top.append(ceil(hi[1]*1000))
    head(12, 'Every face of the 30,030 divisor cube',
         'Group all 729 faces by the number m of free primes. Every row has the same average, about 0.55558.',
         'Every blue dot is the mean angular discrepancy of one face. The range narrows as more primes become free. '
         'A green line marks the average. Orange ticks bound every face of that dimension using the constant '
         'calibrated only on this cube. The three empty rows have discrepancy one.')
    line(41,162,69,162,blue,2.4)
    dot(55,162,4,blue)
    text(78,168,'Face means',16,ink,550)
    line(232,151,232,172,teal,3)
    text(246,168,'Common average',16,ink,550)
    line(446,151,446,172,gold,3)
    text(461,168,'Largest product bound at this dimension',16,ink,550)
    center(56,206,'m',16,grey,700)
    right(147,206,'Faces',16,grey,650)
    right(947,206,'Bound',16,grey,650)
    x = lambda v: round(176+565*float(v),3)
    y = lambda m: 231+39*m
    for j in range(7):
        a = F(j,5)
        line(x(a),214,x(a),481,rule,1)
        center(x(a),205,f'{float(a):.1f}',15,grey,550)
    line(x(avg),214,x(avg),481,teal,2.1,'5 4')
    for m,arr in enumerate(by_m):
        yy=y(m)
        center(56,yy+6,m,17,navy,700)
        right(147,yy+6,len(arr),16,grey,600)
        line(x(min(arr)),yy,x(max(arr)),yy,blue,1.1)
        # Deterministic vertical offsets separate nearby means.
        for j,a in enumerate(sorted(arr)):
            off=((j*7)%11-5)*1.58 if len(arr)>1 else 0
            dot(x(a),round(yy+off,2),2.65 if len(arr)>30 else 3.8,blue)
        xb=x(F(top[m],1000))
        line(xb,yy-10,xb,yy+10,gold,3.2)
        right(947,yy+6,f'{top[m]/1000:.3f}',17,gold,650)
        ring(x(avg),yy,5,teal,2.4)
        if m==k:
            dot(x(avg),yy,2.7,blue)
    finish('On this cube, the largest value of d × D(d)²⁴ is 30. The bounds use this value and round up.')


if __name__ == '__main__':
    for plate in (abel,cube,faces):
        plate()
    require(len(files)==3)
    for name,val in files.items():
        path=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:
            path.write_text(val,encoding='utf-8')
        require(path.read_text(encoding='utf-8')==val)
    print('PASS | 3 Chapter 6 plates, exact prefix errors and 729 divisor faces with Walsh variance checks')
