"""Reproduce the two Chapter 22 rigidity figures from exact weighted residue counts."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, sqrt
from ch04_geometry import center, right, mint, ink, blue, pale, gold, sand, rule, dot
from ch22_plate import head, finish, verify, text, line, teal, grey, navy, rect, require


def rigidity():
    n=30
    h=[(-1 if i%2 else 1)*(-1 if i%3 else 3)*(-1 if i%5 else 7) for i in range(n)]
    weights=[21+v for v in h]
    require(sum(weights)==630 and min(weights)==0 and max(weights)==42)
    require(weights[0]==42 and weights[15]==0)
    units=[a for a in range(n) if gcd(n,a)==1]
    require(len(units)==8)
    # Both plotted responses are in units of 1/21.
    response=[F(sum(weights[(u+a)%n] for u in units),8)-21 for a in range(n)]
    require(Counter(response)==Counter({1:15,-1:15}))
    head(15,'A missing cell seen through thirty translations',
         'The upper bars measure density relative to uniform. The lower bars measure the change in survival.',
         'The density doubles at zero and vanishes at fifteen. Each translated zero menu averages over eight cells and has error plus or minus one twenty-first.')
    text(41,160,'DENSITY DEVIATION     ·     30 TIMES CELL MASS MINUS ONE',14,teal,700,sp=1)
    right(957,160,'One cell per residue',15,grey,550)
    X=lambda i:103+29*i
    for v in (1,0,-1):
        y=248-v*68
        line(87,y,960,y,rule if v else grey)
        right(73,y+5,('+1','0','−1')[1-v],15,grey)
    for i,w in enumerate(h):
        bar=round(68*abs(w)/21,2)
        rect(X(i)-9,round(248-(bar if w>0 else 0),2),18,bar,blue if w>0 else gold,2)
    text(X(0)+18,198,'Twice the uniform mass',16,blue,650)
    text(X(15)+18,307,'Empty cell',16,gold,650)
    line(41,330,959,330)
    text(41,355,'RELATIVE SIEVE ERROR     ·     ZERO MENU AT EACH SHIFT',14,teal,700,sp=1)
    right(957,355,'Vertical scale enlarged',15,grey,550)
    for v,label in [(1,'+1/21'),(0,'0'),(-1,'−1/21')]:
        y=406-31*v
        line(87,y,960,y,rule if v else grey)
        right(73,y+5,label,15,grey)
    for i,w in enumerate(response):
        rect(X(i)-9,375 if w>0 else 406,18,31,blue if w>0 else gold,2)
        center(X(i),461,i,14,ink,550)
    center(523,484,'Cell in the upper plot and menu shift in the lower plot',15,grey,550)
    finish('All thirty menus average eight cells. Fifteen shifts read an excess of 1/21 and fifteen read a deficit of 1/21.')


def stride_scores(addresses,units):
    n=210
    require(len(addresses)==209)
    # Visits retain the multiplicity of each address.
    freq=Counter(z%n for z in addresses)
    hist=Counter(sum(freq[(a+u)%n] for u in units) for a in range(n))
    mean=F(len(addresses)*len(units),n)
    require(sum(v*k for v,k in hist.items())==mean*n)
    rms2=sum(k*(v/mean-1)**2 for v,k in hist.items())/n
    worst=max(abs(v/mean-1) for v in hist)
    return rms2,worst,hist


def directions():
    n=210
    units=[d for d in range(n) if gcd(n,d)==1]
    require(len(units)==48)
    scores={d:stride_scores([i+d*j for i in range(11) for j in range(19)],units)
            for d in units}
    require(all(scores[d]==scores[n-d] for d in units))
    require(scores[11]==stride_scores(range(209),units))
    require(scores[11]==(F(27,349448),F(27,1672),Counter({47:48,48:162})))
    require(scores[1][:2]==(F(8143,524172),F(241,836)))
    require((min(scores[1][2]),max(scores[1][2]))==(34,58))
    require(all(scores[11][0]<scores[d][0]<scores[1][0] for d in units if d not in (1,11,199,209)))
    head(16,'How two directions share 209 visits',
         'Use all 11 × 19 addresses i + d j modulo 210. Each bar combines the two unit strides d and −d.',
         'Relative root mean square survival error across all 210 menu shifts for each of 48 unit strides. The two signs of eleven attain the interval error.')
    text(41,161,'ROOT MEAN SQUARE OF RELATIVE ERROR',14,teal,700,sp=1)
    right(957,161,'Zero forbidden at 2, 3, 5 and 7',16,grey,550)
    X=lambda i:108+36*i
    Y=lambda v:round(417-1720*v,3)
    for t in (0,3,6,9,12):
        line(87,Y(t/100),957,Y(t/100),rule)
        right(74,Y(t/100)+5,f'{t}%',15,grey)
    for i,d in enumerate(units[:24]):
        v=sqrt(scores[d][0])
        color=gold if d==1 else teal if d==11 else blue
        y=Y(v)
        rect(X(i)-11,y,22,round(417-y,3),color,2)
        center(X(i),441,d,15,color,650)
    y=Y(sqrt(scores[11][0]))
    line(87,y,957,y,teal,2,'5 4')
    text(131,194,'±1     12.4639%',17,gold,700)
    text(131,231,'±11     0.8790%',17,teal,700)
    line(144,244,144,394,teal,1.5,'3 4')
    dot(144,y,4,teal)
    rect(574,186,369,46,mint,7)
    line(593,209,643,209,teal,2,'5 4')
    text(657,215,'Interval of length 209',17,teal,650)
    center(519,477,'Unit stride d, paired with 210 − d',16,grey,550)
    finish('With stride 11 the rows fit end to end. Exactly one of the 210 residues is absent.')


if __name__=='__main__':
    rigidity()
    directions()
    verify()
