"""Reproduce the two Legendre angular diagrams from exact interval data."""
from fractions import Fraction as F
from ch20_plate import head, finish, verify, navy, teal, grey, rect, text, line, require
from ch04_geometry import center, blue, mint, pale, violet, lilac, gold, sand

def blend(value):
    ratio=min(1,value)
    start=(233,243,243)
    end=(0,106,98)
    return '#'+''.join(f'{round(x+(y-x)*ratio):02x}' for x,y in zip(start,end))

def grid(x,lo,title):
    p,q,r,b=106,101,103,12
    T=p*p+1-lo
    counts=[[0]*b for _ in range(b)]
    for n in range(lo,p*p+1):
        counts[(n%r)*b//r][(n%q)*b//q]+=1
    flat=[z for row in counts for z in row]
    require(sum(flat)==T)
    text(x,167,title,19,navy,700)
    text(x+275,167,f'{T:,} integers',16,grey,500,'end')
    for j,row in enumerate(counts):
        for i,k in enumerate(row):
            rect(x+i*23,188+(11-j)*23,22,22,blend(F(k*b*b,2*T)) if k else '#EEEEEA',2)
    for i,lab in [(0,'0'),(6,'½'),(12,'1')]:
        center(x+i*23,483,lab,14,grey)
        text(x-10,193+(12-i)*23,lab,14,grey,500,'end')
    return flat.count(0)

head(9,'The same clocks in two different windows',
     'The horizontal angle uses 101 and the vertical angle uses 103. Each axis is divided into twelve equal arcs.',
     'The full Legendre interval fills all 144 boxes. Requiring both clocks to be active leaves a short band along the diagonal.')
e1=grid(74,107,'Fixed cutoff')
e2=grid(659,103**2,'Moving cutoff')
require(e1==0 and e2>0)
center(500,210,'p = 106',20,navy,700)
center(500,250,'Mass per box',16,grey,600)
for i,(c,t) in enumerate([('#EEEEEA','Empty'),(blend(.5),'Haar mass'),(blend(1),'At least twice')]):
    rect(423,269+33*i,23,23,c,3)
    text(457,286+33*i,t,16,navy,550)
center(500,404,'Moving interval',16,grey)
center(500,431,'10,609 to 11,236',17,teal,650)
finish(f'The fixed run fills every box. The moving run leaves {e2} of the 144 boxes empty.')

head(10,'Four primes with two equal sums',
     'The two added angles differ by less than a tenth of a turn throughout both observations at p = 1,450.',
     'The sums 1019 plus 1033 and 1021 plus 1031 agree. Their reciprocal sums leave a small positive difference.')
q,r,s,t=1019,1033,1021,1031
step=F(1,q)+F(1,r)-F(1,s)-F(1,t)
end=1450**2
require(q+r==s+t and 0<step*end<F(1,10))
for x,c,bg,pair in [(40,teal,mint,'1,019 + 1,033'),(520,blue,pale,'1,021 + 1,031')]:
    rect(x,149,440,48,bg,7)
    center(x+220,181,pair+'  =  2,052',23,c,650)
center(500,229,'Signed step per integer    1/1019 + 1/1033 − 1/1021 − 1/1031    ≈    0.00000004445 turns',18,navy,550)

text(40,276,'Run',16,grey,600)
text(217,276,'First tenth of a turn, enlarged',16,grey,600)
text(950,276,'Mean spin product',16,grey,600,'end')
for j,(lo,title,col,num) in enumerate([(1451,'Fixed',teal,656908),(r*r,'Moving',blue,300739)]):
    y=320+j*74
    T=end-lo+1
    text(40,y,title,19,col,650)
    text(40,y+21,f'{T:,} readings',14,grey)
    line(216,y,756,y,'#D6E4E6',5)
    x1,x2=[216+round(5400*n*step) for n in (lo,end)]
    rect(x1,y-7,x2-x1,14,col,6)
    text(950,y+5,f'{num/T:.5f}',22,col,650,'end')
for j in range(6):
    x=216+108*j
    line(x,421,x,429,navy)
    center(x,450,f'{j/50:.2f}',15,navy)
line(216,421,756,421,grey)
finish('Both observations end at the same angle. The moving run begins at 1,033² and omits the first half of the strip.')
verify()
