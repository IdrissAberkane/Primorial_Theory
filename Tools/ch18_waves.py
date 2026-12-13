"""Prime multipliers and exact sector errors under repeated box averaging."""
from collections import Counter
from fractions import Fraction as F
from math import log10, tan, pi
from ch18_plate import head, finish, verify, text, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, blue, pale, mint, paper, rect, dot, right, violet, lilac, rule


head(11, 'Three stretches between full turns',
     'Frequency 15 on the odd primes up to 31. Every finite reciprocal has real part −½.',
     'Primes 3 and 5 give constant waves. At 7, at 11 and 13, and from 17 to 31, the imaginary part of the reciprocal decreases within each stretch.')
B = [q for q in range(3, 32, 2) if all(q % k for k in range(2, q))]
require([q for q in B if 15 % q == 0] == [3, 5])
rect(40,158,143,300,sand,12)
center(111,189,'Full turns',17,gold,650)
for i,q in enumerate(B[:2]):
    center(111,255+61*i,'q = '+str(q),24,gold,650)
center(111,389,'Wave = 1',17,gold,650)
center(111,415,'at every n',16,gold)
x0,step=310,85
axis=lambda a: 324-83*a
for k in [-1,0,1]:
    y=axis(k)
    right(243,y+5,['0','+1','−1'][k],16,grey)
    line(255,y,956,y,navy if k==0 else rule,1)
for k,c,bg in [(2,violet,lilac),(1,blue,pale),(0,teal,mint)]:
    group=[(x0+i*step,q) for i,q in enumerate(B[2:]) if 15//q==k]
    first,last=group[0][0],group[-1][0]
    rect(first-38,153,last-first+76,35,bg,6)
    center((first+last)/2,177,'k = '+str(k),18,c,650)
    lastxy=None
    for x,q in group:
        v=round(axis(-0.5/tan(pi*15/q)),3)
        if lastxy:
            require(v>lastxy[1])
            line(lastxy[0],lastxy[1],x,v,c,3)
        dot(x,v,7,c)
        center(x,453,str(q),20,c,700)
        lastxy=(x,v)
right(243,453,'q',17,grey,600)
center(606,481,'Prime clock',15,grey)
finish('Vertical scale   ·   Imaginary part of 1 / (exp(2πi · 15/q) − 1).  Each band has k < 15/q < k + 1.')


head(12, 'What repeated averaging removes',
     'Start at 169. Each step adds a uniform integer from 0 to 12. The four clocks are 5, 7, 11 and 13.',
     'The address counts at step four peak at 1469 for the integer 193. Across seven steps the error against the grid mixture drops below one millionth, while the error against length stays near 0.128.')
clocks=[5,7,11,13]
grid=Counter()
for q in clocks:
    for j in range(q):
        grid[F(j,q)]+=F(1,4*q)
counts=Counter({169:1})
observed=[]
for r in range(1,8):
    counts=Counter({i:sum(counts[i-j] for j in range(13)) for i in range(169,170+r*12)})
    if r==4:
        panel=counts.copy()
    mu=Counter()
    for q in clocks:
        for i,k in counts.items():
            mu[F(i%q,q)]+=F(k,4*13**r)
    a=b=F(0)
    d=[F(0)]
    e=[F(0)]
    for x in sorted(grid):
        d.extend([a-x,a+mu[x]-x])
        a+=mu[x]
        b+=grid[x]
        e.append(a-b)
    observed.append((max(d)-min(d),max(e)-min(e)))
require(observed[3]==(F(7291,57122),F(5449,43983940)))
require(panel[193]==max(panel.values())==1469)
text(42,170,'Step 4   /   address counts',19,navy,650)
text(539,170,'Sector discrepancy  ·  logarithmic scale',18,navy,650)
line(504,159,504,473)
for m in [0,500,1000,1500]:
    y=430-m*.145
    right(85,y+4,str(m),14,grey)
    line(93,y,479,y)
for i,m in panel.items():
    x=99+(i-169)*7.8
    rect(round(x-3.1,2),round(430-m*.145,3),6.2,round(m*.145,3),teal if i!=193 else gold,1)
    if (i-169)%12==0:
        center(round(x,2),453,i,15,grey)
center(286,479,'Integer reached',15,grey)
center(286,201,'1,469',15,gold,700)
for idx,col,name,x in [(0,gold,'Continuous length',543),(1,teal,'Clock mixture',752)]:
    dot(x,201,5,col)
    text(x+13,206,name,15,col,600)
for i,label in [(1,'0.1'),(3,'0.001'),(5,'1e−5'),(7,'1e−7')]:
    y=204+i*32
    right(590,y+5,label,14,grey)
    line(602,y,961,y)
for idx,col in enumerate((gold,teal)):
    prev=None
    for r,val in enumerate(observed):
        x=610+r*57
        y=round(204-32*log10(val[idx]),3)
        if prev:
            line(*prev,x,y,col,2.5)
        dot(x,y,5,col)
        prev=(x,y)
        if idx==0:
            center(x,453,r+1,15,grey)
center(780,479,'Number of steps',15,grey)
finish('The clocks share the zero tick. Its mass in the grid mixture is 639/5005, about 0.128.')
verify()
print('PASS | Chapter 18 · Figures 11 and 12')
