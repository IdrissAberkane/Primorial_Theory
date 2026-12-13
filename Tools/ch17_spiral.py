"""The slowest six-cycle wave and the common-stride example at two precisions."""
from math import tau, cos, sin
from fractions import Fraction as F
from ch17_plate import head, finish, verify, text, line, require, navy, teal, grey, cells
from ch04_geometry import center, gold, sand, blue, pale, mint, paper, rect, dot, point, polygon


def colours(row):
    return [(teal,mint) if x>0 else (gold,sand) if x<0 else (grey,paper) for x in row]


head(11,'The slowest wave around a six-cycle',
     'Multiplication by 3 modulo 7 fixes zero. Each moving residue passes its weight to the next.',
     'The orbit 1, 3, 2, 6, 4, 5 surrounds zero. Three successive copies move a cosine one place and retain four ninths of its energy.')
cycle = [pow(3,i,7) for i in range(6)]
h = [5,4,2,1,2,4]
before = [3*(v-3) for v in h]
after = [sum(h[i-j] for j in range(3))-9 for i in range(6)]
require(before == [6,3,-3,-6,-3,3] and after == [2,4,2,-2,-4,-2])
require(F(sum(x*x for x in after),sum(x*x for x in before)) == F(4,9))
points = [point(211,315,128,tau*i/6) for i in range(6)]
for i,(x,y) in enumerate(points):
    X,Y = points[(i+1)%6]
    dx,dy = (X-x)/128,(Y-y)/128
    X,Y = round(X-31*dx,3),round(Y-31*dy,3)
    line(round(x+32*dx,3),round(y+32*dy,3),X,Y,grey,2)
    polygon([(X,Y),(X-11*dx+5*dy,Y-11*dy-5*dx),(X-11*dx-5*dy,Y-11*dy+5*dx)],grey,grey)
    fg,bg=colours(before)[i]
    dot(x,y,25,bg)
    center(x,y+8,cycle[i],23,fg,700)
dot(211,315,22,navy)
center(211,322,'0',21,paper,700)
center(211,363,'fixed',16,grey,550)
line(389,160,389,468)
text(420,181,'RESIDUES IN ORBIT ORDER',15,teal,700,sp=1)
cells(420,199,540,cycle,[(navy,'#EEF1F2')]*6)
for y,label,data in [(288,'Before    ·    9 × defect',before),(391,'After three copies    ·    9 × defect',after)]:
    text(420,y,label,18,navy,600)
    cells(420,y+14,540,[f'{n:+}'.replace('-','−') for n in data],colours(data))
finish('Both rows use the same scale. The sum of squares drops from 108 to 48, exactly four ninths of the initial value.')

head(12,'One stride serves two levels',
     'Multiply each pair by successive powers of 6. Start with indices 0 and 1 and pool three copies.',
     'A stride of one gives four occupied positions on both cycles. Stride two fills five positions modulo 25 and six modulo 125.')
def visits(m,b):
    v=[(i+t*b)%m for t in range(3) for i in range(2)]
    return [v.count(i) for i in range(m)]


def blocks(y,m,b):
    n=visits(m,b)
    colours=[(grey,'#EEF1F2') if not k else (teal,mint) if k==1 else (gold,sand) for k in n]
    text(40,y+26,'Stride '+str(b),18,navy,650)
    if m == 5:
        cells(150,y,575,n,colours,40)
    else:
        for i,k in enumerate(n):
            x = 150+i*23
            fg,bg=colours[i]
            rect(x+1,y,21,40,bg,3)
            center(x+11.5,y+26,k,16,fg,600)
    energy=F(4,5)*(F(m*sum(x*x for x in n),36)-1)
    require(energy=={(5,1):F(14,45),(5,2):F(4,45),(25,1):F(214,45),(25,2):F(38,15)}[m,b])
    text(955,y+27,'C = '+str(energy),19,blue if b==1 else teal,700,'end')


for y,m in [(170,5),(343,25)]:
    text(40,y,f'MODULO {m*5}      /      INDICES 0 TO {m-1}',15,teal,700,sp=1)
    text(955,y,'TOTAL ENERGY',14,grey,650,'end',1)
    blocks(y+18,m,1)
    blocks(y+70,m,2)
line(40,303,960,303)
finish('Each row counts six visits on one cycle. The energy includes all four moving cycles and the balanced fifth class.')
verify()
