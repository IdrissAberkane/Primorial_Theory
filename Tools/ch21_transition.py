"""Reproduce the weighted tents and the finite sector comparison of CH21 G."""
from fractions import Fraction as F
from math import isqrt, prod
from ch21_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, dot, gold, sand, blue, mint, rule, violet, pale, paper


def odd_primes(p):
    return [q for q in range(3,p+1,2) if all(q%r for r in range(3,isqrt(q)+1,2))]


def profile(qs,L):
    turns=[(q,L%q) for q in qs]
    bends=sorted({F(0),F(1)}|{F(j,q) for q,j in turns})
    return [(t,sum(min(j,q*t)-j*t for q,j in turns)) for t in bends]


def weighted():
    p=251
    qs=odd_primes(p)
    keep=[q for q in qs if q*q>p]
    N=prod(keep)
    A=p*len(qs)
    require((len(qs),len(keep),keep[0],len(str(N)))==(53,48,17,97))
    require(all((3*N-1)//2%q==(q-1)//2 for q in keep))
    head(13,'Three lengths on the same prime grids',
         'At cutoff 251, N is the product of the 48 primes from 17 to 251. Each curve uses all 53 odd primes.',
         'The weighted sum of the tents for length 63,001 peaks near 0.061 after normalization. The nearly simultaneous half turn reaches 0.114. The common return on the retained primes stays below 0.0004.')
    xx=lambda t:round(94+565*float(t),3)
    yy=lambda a:round(425-2000*float(a),3)
    for k in range(6):
        y=yy(k/40)
        line(xx(0),y,xx(1),y,rule)
        text(82,y+5,f'{k/40:.3f}',14,grey,520,'end')
    for k in range(5):
        x=xx(k/4)
        line(x,175,x,425,rule,1,'4 4')
        center(x,449,f'{k/4:g}',14,grey,550)
    center(376,477,'Arc length in turns',16,navy,570)
    text(95,160,'Weighted excess divided by pK',15,grey,620)
    for i,(L,desc,title,c,bg) in enumerate([
        ((3*N-1)//2,'Half turn','(3N − 1) / 2',teal,mint),
        (p*p,'Short window','63,001',blue,pale),
        (N,'Common return','N',gold,sand)]):
        values=profile(qs,L)
        peak,t=max((h/A,t) for t,h in values)
        require(values[0][1]==values[-1][1]==0)
        require(round(float(peak),6)==(.113583,.060553,.000393)[i])
        for (u,r),(v,s) in zip(values,values[1:]):
            line(xx(u),yy(r/A),xx(v),yy(s/A),c,2.7)
        dot(xx(t),yy(peak),5.2,c)
        y=157+104*i
        rect(692,y,268,91,bg,9)
        text(711,y+27,desc,17,c,690)
        text(711,y+52,'L = '+title,15,navy,540)
        text(711,y+75,'Peak',15,grey,520)
        text(939,y+76,f'{float(peak):.6f}',20,c,680,'end')
    finish('At L = N the 48 retained primes contribute exactly zero. The five smaller primes supply the orange curve.')


def scores(qs,L):
    # At start zero, read the sorted angles rather than formula (20).
    ticks=sorted(F(i%q,q) for q in qs for i in range(L))
    Z=ticks.count(0)
    D,t=max((i+1-len(ticks)*x,x) for i,x in enumerate(ticks))
    require(Z==sum((L+q-1)//q for q in qs))
    return Z,D,t


def transition():
    qs=odd_primes(13)
    data={L:scores(qs,L) for L in range(13,53)}
    wins=[L for L,(z,d,t) in data.items() if d>z]
    require(wins==[17,18,19])
    require(data[17]==(17,18,F(2,5)) and data[26]==(24,24,0))
    head(14,'Only three lengths beat the zero angle here',
         'Cutoff 13 gives five odd-prime grids. The two markers coincide whenever the zero score is optimal.',
         'At the forty lengths from thirteen through fifty-two, the best positive sector excess exceeds the zero score only at seventeen, eighteen and nineteen. Its largest gain is nineteen thirteenths at length eighteen.')
    xx=lambda t:round(80+562*(t-13)/39,2)
    yy=lambda a:round(426-7.15*(float(a)-12),2)
    for x,col,desc in [(81,teal,'Zero score'),(271,gold,'Best sector excess')]:
        dot(x+5,158,5,col)
        text(x+20,164,desc,16,navy,570)
    rect(xx(17)-7,yy(47),xx(19)-xx(17)+14,yy(12)-yy(47),sand,5)
    for y in (12,20,28,36,44):
        line(80,yy(y),642,yy(y))
        text(67,yy(y)+5,str(y),14,grey,520,'end')
    for t in (13,18,23,28,33,38,43,48,52):
        center(xx(t),450,t,14,gold if t==18 else grey,560)
    center(361,478,'Window length L',16,navy,570)
    for L,(z,d,t) in data.items():
        x=xx(L)
        line(x,yy(z),x,yy(d),gold,1.8)
        dot(x,yy(z),5.3,teal)
        dot(x,yy(d),3.6 if d>z else 2.6,gold)
    rect(678,181,282,260,sand,9)
    text(698,216,'Best sector above zero',18,gold,710)
    for x,label in [(710,'L'),(803,'Length t'),(906,'Gain')]:
        center(x,255,label,15,grey,610)
    for i,L in enumerate(wins):
        z,d,t=data[L]
        y=286+41*i
        line(697,y-22,940,y-22,'#EDCBB6')
        for x,label in [(710,L),(803,str(t)),(906,str(d-z))]:
            center(x,y+5,label,18,gold if x==906 else navy,640)
    text(698,406,'Each length t uses the',15,navy,530)
    text(698,426,'score just to its right.',15,navy,530)
    finish('At L = 17 a sector just longer than two fifths of a turn gains one visit over the shrinking arc at zero.')


if __name__=='__main__':
    weighted()
    transition()
    verify()
    print('PASS CH21 transition figures | 21.13 and 21.14')
