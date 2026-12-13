"""One-sided angular count traces and the joint losses on clocks three and five."""
from collections import Counter
from fractions import Fraction as F
from ch18_plate import head, finish, verify, text, line, require, navy, teal, grey, rect
from ch04_geometry import center, gold, sand, blue, pale, mint, rule, dot, ring, right

def trace(length):
    counts=Counter(F(n%q,q) for n in range(100,100+length)
                   for q in (3,5,7,11,13) if q*q<=n)
    mass=sum(counts.values())
    sums=[]
    total=0
    for x,k in sorted(counts.items()):
        sums.append((x,total-mass*x,total+k-mass*x))
        total+=k
    return mass,counts[0],sums+[(F(1),F(0),F(0))]

def signed(x):
    return str(x).replace('-', '−')

head(7,'When the jump at zero spans the full range',
     'Count below t minus M × t. One vote per cell for 100 ≤ n < 100 + L and odd primes q with q² ≤ n.',
     'For two integers the trace runs from minus one fifth to seventeen sevenths, a range larger than the unit jump at zero. For one hundred integers the jump from zero to 78 spans the full range.')
line(500,153,500,473)
for length,left in [(2,40),(100,521)]:
    mass,zero,steps=trace(length)
    low=min(row[1] for row in steps)
    high=max(row[2] for row in steps)
    require((mass,zero,low,high)=={2:(6,1,F(-1,5),F(17,7)),100:(410,78,0,78)}[length])
    text(left,175,f'L = {length}',23,navy,700)
    right(left+434,175,f'{mass} cells',19,grey,600)
    def X(t):
        return round(float(left+52+372*t),3)
    def Y(v):
        return round(float(211+187*(high-v)/(high-low)),3)
    for v in (low,high):
        line(X(0),Y(v),X(1),Y(v),rule,1.5,'5 4')
        right(X(0)-11,Y(v)+5,signed(v),16,teal,650)
    line(X(0),Y(0),X(1),Y(0),grey,1)
    ticks=[F(0),F(1,5),F(3,7),F(2,3),F(1)] if length==2 else [F(0),F(1,5),F(2,5),F(3,5),F(4,5),F(1)]
    for t in ticks:
        line(X(t),403,X(t),409,grey)
        center(X(t),428,str(t),16,grey,500)
    for (t,a,b),(u,c,_) in zip(steps,steps[1:]):
        line(X(t),Y(b),X(u),Y(c),teal,2.4)
        line(X(t),Y(a),X(t),Y(b),gold if not t else blue,5 if not t else 1.5,
             '' if not t else '3 3')
    for t,a,b in steps:
        if b==high or not t:
            ring(X(t),Y(b),4.6,gold if not t else teal,2.5)
        if a==low or not t:
            dot(X(t),Y(a),4.6,gold if not t else teal)
    rect(left,446,192,36,sand,5)
    rect(left+201,446,233,36,mint,5)
    center(left+96,470,f'Zero jump   {zero}',17,gold,650)
    center(left+317,470,f'Range   {high-low}',17,teal,650)
finish('Each jump begins at the recorded count and ends at its right limit. The range equals M times D.')

def deficit(t):
    return sum((q*t%1)/q for q in (3,5))

head(8,'The two small clocks force a gap',
     'For arc length ℓ, compare the grid deficit d(ℓ) = {3ℓ} / 3 + {5ℓ} / 5 with the correction bound when T ≤ L / 2.',
     'The deficit rises with slope two between consecutive resets. At lengths two fifths and two thirds it returns to one fifteenth. The correction bound peaks at one sixteenth.')
cuts=sorted({F(i,q) for q in (3,5) for i in range(q+1)})
require(cuts[1]==F(1,5) and min(map(deficit,cuts[1:-1]))==F(1,15))
require([t for t in cuts if deficit(t)==F(1,15)]==[F(2,5),F(2,3)])
def X(t):
    return round(float(94+535*t),3)
def Y(v):
    return round(float(408-430*v),3)
for t in (0,F(1,15),F(1,5),F(2,5)):
    right(81,Y(t)+5,str(t),16,grey,550)
    line(X(0),Y(t),X(1),Y(t),rule,1.1,'4 4' if t else '')
line(X(0),Y(0),X(0),Y(F(8,15)),grey,1.1)
line(X(F(1,5)),Y(F(1,15)),X(1),Y(F(1,15)),blue,1.6,'6 4')
for t,u in zip(cuts,cuts[1:]):
    a=deficit(t)
    b=a+2*(u-t)
    require(b==sum((u-(q*t//1)/q) for q in (F(3),F(5))))
    if u<1:
        line(X(u),Y(b),X(u),Y(deficit(u)),grey,1.25,'4 5')
    line(X(t),Y(a),X(u),Y(b),teal,3)
    ring(X(u),Y(b),4.4,teal,2)
for i in range(200):
    t=F(i,200)
    u=F(i+1,200)
    bound=lambda z:z*(1-z)/4
    require(bound(t)<=deficit(t))
    line(X(t),Y(bound(t)),X(u),Y(bound(u)),gold,1.8)
for t in cuts:
    if t<1:
        dot(X(t),Y(deficit(t)),2.3 if deficit(t)==F(1,15) else 4.6,teal)
    line(X(t),409,X(t),415,grey)
    center(X(t),436,str(t),15,grey,550)
center(362,472,'Arc length ℓ',17,navy,600)
line(665,156,665,476)
for y,c,label in [(174,teal,'Grid deficit'),(207,gold,'Upper bound   ℓ(1 − ℓ) / 4')]:
    line(689,y-5,717,y-5,c,3)
    text(729,y,label,17,c,650)
rect(687,235,272,99,mint,6)
text(703,264,'Before the first reset',17,teal,650)
text(703,294,'0 < ℓ < 1/5',17,navy,500)
text(703,318,'d(ℓ) = 2ℓ > ℓ / 4',18,navy,650)
rect(687,347,272,123,pale,6)
text(703,376,'From the first reset on',17,blue,650)
text(703,405,'1/5 ≤ ℓ < 1',17,navy,500)
text(703,431,'d(ℓ) ≥ 1/15 > 1/16',18,navy,650)
text(703,455,'Gap at least 1/240',16,blue,600)
finish('Filled dots give the actual values. Open circles are left limits. The correction never reaches d(ℓ) for 0 < ℓ < 1.')
verify()
