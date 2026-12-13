"""Numerical window, depth section and recent ancestors, Chapter 14."""
from ch14_plate import head, finish, verify, text, line, rect, navy, grey, teal, paper, require
from ch04_geometry import blue, pale, mint, gold, sand, dot, center, rule


def parent(u):
    if u % 2 == 0:
        return 3*u//2
    return (3*u+1)//4 if u%4 == 1 else (u+1)//4


def depth(u):
    d = 0
    for _ in range(500):
        if u == 1:
            return d
        d += u % 4 != 3
        u = parent(u)
    raise ArithmeticError(u)


head(15, 'Two cuts of the same eight odd integers',
     'The first cut sees every parent. The second keeps only endpoints still missing at depth k.',
     'The parent imbalance of the first i endpoints is nonnegative. At three depth levels '
     '20 of 24 cells are missing. Sixteen units enter from outside and 33 leave.')
text(40, 165, 'AMBIENT', 14, teal, 700, sp=1)
text(40, 204, 'Parent', 17)
text(40, 244, 'Prefix sum', 17)
text(40, 309, 'MISSING', 14, blue, 700, sp=1)
U = range(9,17)
running = 0
for i,u in enumerate(U):
    x = 183+59*i
    p = parent(u)
    inc = int(p<=8)-int(p>16)
    running += inc
    fg,bg = (teal,mint) if inc>0 else (gold,sand) if inc<0 else (grey,'#EDF0F1')
    center(x,165,2*u-1,18,navy,700)
    rect(x-26,181,52,32,bg,4)
    center(x,204,2*p-1,18,fg,700)
    center(x,244,running,18,navy,600)
    center(x,309,2*u-1,18,navy,700)
    for k in range(3):
        y = 418-44*k
        rect(x-26,y,52,38,blue if depth(u)>k else pale,4)
        center(x,y+26,int(depth(u)>k),18,paper if depth(u)>k else blue,600)
for k in range(3):
    text(40,444-44*k,f'k = {k}',18)
line(40,268,960,268)
line(645,150,645,252)
line(645,288,645,468)
text(674,165,'PARENT LOCATION',14,teal,700,sp=1)
for i,(c,t) in enumerate([(teal,'+1    Below the band'),(grey,'  0    Within the band'),(gold,'−1    Above the band')]):
    text(674,194+25*i,t,17,c,600)
for x,t in [(674,'ENTER'),(834,'LEAVE')]:
    text(x,309,t,14,blue,700,sp=1)
for i,(a,b) in enumerate([('6   Floor','5   Roof'),('4   Below','4   Below'),('6   Above','24   Above')]):
    text(674,346+32*i,a,17)
    text(834,346+32*i,b,17)
line(674,425,960,425)
text(674,453,'16  in',20,teal,700)
text(834,453,'33  out',20,gold,700)
finish('Enter through the floor first in a tie. Count an exit through the roof first. The net current is −17.')

head(16, 'How high do three parent steps go?',
     'For each odd endpoint x the dot marks the greatest half-coordinate reached over steps 1 to 3.',
     'The band 65 through 128 in half-coordinates has 15 peaks above 192. '
     'Five of these are A endpoints in odd phase zero modulo three.')
X = lambda u: 89+(u-65)*13.55
Y = lambda y: 450-.64*y
for t in [0,64,128,192,256,320,384,448]:
    line(77,Y(t),958,Y(t),gold if t == 192 else rule,1.8 if t==192 else 1)
    text(65,Y(t)+5,t,15,gold if t==192 else grey,600,'end')
values = []
for u in range(65,129):
    v = u
    trajectory = []
    for _ in range(3):
        v = parent(v)
        trajectory.append(v)
    peak = max(trajectory)
    phase = (2*u-1)%3 == 0 and u%2==0
    values.append((peak>192,phase))
    x,y = X(u),Y(peak)
    if peak>192:
        line(x,Y(192),x,y,teal if phase else gold,1.6)
    dot(x,y,5.6 if peak>192 else 4.1,(teal if phase else gold) if peak>192 else blue)
    if u in (65,72,80,88,96,104,112,120,128):
        text(x,477,2*u-1,15,grey,500,'middle')
require(sum(a for a,b in values)==15 and sum(a and b for a,b in values)==5)
rect(87,163,362,81,paper,4)
for i,(c,t) in enumerate([(teal,'5 above, last A and x divisible by 3'),(gold,'10 other peaks above 192'),(blue,'49 peaks at or below 192')]):
    dot(100,179+25*i,5,c)
    text(117,185+25*i,t,16,navy,500)
finish('At x = 255 the half-coordinate rises from 128 to 192, 288 and 432. Equality at 192 is allowed.')
verify()
