"""Finite-difference obstruction and complementary worst errors for CH22 G."""
from math import gcd, prod
from fractions import Fraction as F
from ch22_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, dot, gold, sand, blue, mint, rule, violet, pale, paper


def obstruction():
    head(13,'A missing double hit changes the curvature',
         'Among 1 through 64, exactly 18 integers meet one of the primes 7, 11 and 13. None meets two of them.',
         'The empirical mean of z to the number of hits is linear. The independent model is convex. Their respective second differences on the half grid are zero and 59 over 4004.')
    qs=(7,11,13)
    h=[sum(n%q==0 for q in qs) for n in range(1,65)]
    require(h.count(0)==46 and h.count(1)==18)
    def f(z):
        return sum(z**i for i in h)/64
    def g(z):
        return prod(1-(1-z)/q for q in qs)
    grid=(F(0),F(1,2),F(1))
    v=[f(t) for t in grid]
    w=[g(t) for t in grid]
    require(v==[F(23,32),F(55,64),1] and w==[F(720,1001),F(75,88),1])
    require(v[0]-2*v[1]+v[2]==0 and w[0]-2*w[1]+w[2]==F(59,4004))
    xx=lambda z:round(93+483*float(z),3)
    yy=lambda a:round(439-840*(float(a)-.7),3)
    for x,c,t in [(45,teal,'Measured f'),(254,blue,'Independent g')]:
        line(x,159,x+35,159,c,3)
        text(x+49,165,t,17,navy,570)
    for i in range(4):
        y=yy(F(7+i,10))
        line(93,y,576,y)
        text(80,y+6,f'{(7+i)/10:.1f}',14,grey,520,'end')
    for t in grid:
        line(xx(t),187,xx(t),439,rule,1,'4 4')
        center(xx(t),462,str(t),15,navy,600)
    center(335,484,'Weight z per hit',15,grey,580)
    line(93,yy(v[0]),576,yy(1),teal,2.4)
    for i in range(80):
        a,b=F(i,80),F(i+1,80)
        line(xx(a),yy(g(a)),xx(b),yy(g(b)),blue,2.4)
    for t in grid:
        dot(xx(t),yy(f(t)),4.4,teal)
        dot(xx(t),yy(g(t)),3.2,blue)
    rect(611,156,350,312,pale,10)
    for x,c,t in [(654,grey,'z'),(756,teal,'f'),(883,blue,'g')]:
        center(x,190,t,18,c,700)
    for j,t in enumerate(grid):
        y=230+39*j
        line(628,y-24,944,y-24,'#C6D9E7')
        for x,c,a in [(654,grey,t),(756,teal,f(t)),(883,blue,g(t))]:
            center(x,y+3,str(a),17,c,650)
    line(628,331,944,331,'#BBCEDE',1.5)
    center(786,365,'Second difference',17,navy,620)
    for x,c,t in [(704,teal,'0'),(870,blue,'59 / 4,004')]:
        center(x,404,t,23,c,710)
    center(786,440,'First − twice middle + last',15,grey,550)
    finish('The measured curve exceeds the independent one by 5 / 704 at z = 1/2. Their endpoint at z = 1 is shared.')


def errors():
    head(14,'The same count error in two complementary runs',
         'Forbid zero at every prime through 13. Each maximum uses all 30,030 starts. Complementary runs fill one cycle.',
         'Seven pairs of complementary lengths and one half cycle have equal maximum absolute count errors within each pair. The relative errors at lengths 64 and 29,966 differ by a factor of 29,966 over 64.')
    P=30030
    c=[0]
    for n in range(2*P):
        c.append(c[-1]+(gcd(n,P)==1))
    N=c[P]
    require(N==5760)
    def extrema(L):
        v=[c[i+L]-c[i] for i in range(P)]
        lo,hi=min(v),max(v)
        dev=max(L*N-P*lo,P*hi-L*N)
        return lo,hi,F(dev,P),F(dev,L*N)
    for x,label in [(87,'L'),(206,'P − L'),(392,'Worst count error'),(684,'Relative at L'),(864,'At P − L')]:
        center(x,164,label,16,navy,660)
    for j,L in enumerate((1,13,64,156,1001,5005,10010,15015)):
        y=193+36*j
        lo,hi,err,r=extrema(L)
        clo,chi,cerr,cr=extrema(P-L)
        require((N-hi,N-lo,err)==(clo,chi,cerr) and L*r==(P-L)*cr)
        if L==64:
            require((lo,hi,r,cr)==(9,16,F(233,768),F(233,359592)))
            rect(41,y-17,919,34,sand,4)
        if L==156:
            require((lo,hi,r,cr)==(26,33,F(151,1152),F(151,220608)))
        if L==15015:
            require((lo,hi,r)==(2874,2886,F(1,480)))
        color=gold if L==64 else navy
        for x,n in [(87,L),(206,P-L)]:
            center(x,y+6,f'{n:,}',16,color,620)
        # Each bar gives the common worst absolute count discrepancy.
        rect(294,y-6,184,12,rule,2)
        rect(294,y-6,round(184*float(err)/6,2),12,gold if L==64 else teal,2)
        text(551,y+5,f'{float(err):.3f}',15,color,590,'end')
        for x,v,col in [(684,r,teal),(864,cr,blue)]:
            center(x,y+6,f'{float(v):.5%}',16,gold if L==64 else col,630)
    line(41,464,960,464)
    center(500,486,'The length 64 run contains 9 to 16 survivors. Its complement contains 5,744 to 5,751.',16,grey,550)
    finish('At length 64 the worst relative error is 233 / 768. Its complement has the same count error divided by a larger mean.')


if __name__=='__main__':
    obstruction()
    errors()
    verify()
    print('PASS CH22 extremes figures | 22.13 and 22.14')
