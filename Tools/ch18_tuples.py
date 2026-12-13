"""Reproduce the two ordered-prime tensor examples of Chapter 18, Part E."""
from itertools import accumulate
from ch04_geometry import center, text, rect, dot, line, teal, navy, mint, gold, sand, grey, rule, pale, blue, require
from ch18_plate import head, finish, verify

def clock(n, q):
    return 1 if 2*(n%q) < q else -1

def token(x, y, v, w):
    fg, bg = (teal, mint) if v > 0 else (gold, sand)
    rect(x-w/2, y-w/2, w, w, bg, 4)
    center(x, y+7, '+' if v>0 else '−', 21, fg, 700)

ns = range(26,41)
rows = [[clock(n,q) for n in ns] for q in (3,5)]
rows.append([a*b for a,b in zip(*rows)])
sums=list(accumulate(rows[-1]))
require(sum(rows[-1])==1 and max(sums)==2 and min(sums)==-2)
head(9,'One full turn of the two prime clocks',
     'The left half of the circle, including zero, scores +1. The right half scores −1.',
     'Integers 26 to 40. Two binary half-circle tests yield eight positive products and seven negative ones.')
x0=164
text(40,166,'Integer n',16,grey,600)
for j,n in enumerate(ns):
    x=x0+j*55
    center(x,166,n,16,navy,600)
    for i,row in enumerate(rows):
        token(x,197+48*i,row[j],41)
for i,name in enumerate(('Clock 3','Clock 5','Product')):
    text(40,203+48*i,name,17,navy,650)
line(40,327,960,327)
text(40,358,'Running sum of the products',17,navy,600)
line(x0-55,419,x0+14*55,419,grey,1.2)
for t in range(-2,3):
    center(65,424-22*t,str(t).replace('-','−'),15,grey,500)
px,py=x0-55,419
dot(px,py,4,navy)
for j,t in enumerate(sums):
    x,y=x0+55*j,419-22*t
    line(px,py,x,y,blue,2.4)
    dot(x,y,5,blue)
    px,py=x,y
center(px,py-15,'+1',16,blue,700)
finish('The last sum is 1. Dividing by 15 gives the product of the grid means, (1/3) × (1/5).')

ps=[3,5,7,11,13,17,19,23]
require(all(536%q for q in ps))
ps.sort(key=lambda q:-clock(536,q))
require(ps==[5,13,19,23,3,7,11,17])
head(10,'The same marginal law in both tables',
     'At n = 536, each row fixes the first prime and each column fixes the second. A dot excludes a repeat.',
     'The full table of ordered distinct pairs has 56 entries. The retained table has 24 entries, all positive.')
for off,title in ((0,'All distinct pairs'),(468,'Only equal signs')):
    x0=151+off
    center(x0+3.5*34,165,title,20,navy,700)
    for j,p in enumerate(ps):
        x=x0+34*j
        center(x,195,p,15,grey,650)
        center(x0-38,223+34*j,p,15,grey,650)
        for i,q in enumerate(ps):
            y=218+34*i
            v=clock(536,p)*clock(536,q)
            if i==j:
                dot(x,y,3,grey)
            elif v>0 or not off:
                token(x,y,v,30)
            else:
                rect(x-15,y-15,30,30,'#EEF1F2',3)
    line(x0+119,201,x0+119,473,grey,1.1)
    line(x0-17,337,x0+255,337,grey,1.1)
line(500,156,500,473)
finish('Each prime has seven partners on the left and three on the right. The mean product rises from −1/7 to 1.')
verify()
print('PASS | Chapter 18.9–10 · joint grid drift and balanced marginal counts')
