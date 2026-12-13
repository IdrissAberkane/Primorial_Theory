"""Reproduce the short-interval incidence table and the hidden-prime example."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from ch04_geometry import (rect, line, text, center, right, dot,
                           navy, grey, teal, mint, blue, pale, gold, sand,
                           require)
from ch24_plate import head, finish, verify

primes=[q for q in range(26,101) if all(q%j for j in range(2,isqrt(q)+1))]


def incidences():
    cells=[(m,q) for q in primes for m in range(9901,10001) if m%q==0]
    totals=Counter(m for m,q in cells)
    repeated=sorted(m for m,j in totals.items() if j>1)
    require(len(cells)==28 and len(totals)==25 and repeated==[9916,9964,9976])
    head(3,'When two primes mark the same integer',
         'Each dot marks a multiple in the last hundred integers through 10,000. The rows are primes above 25 through 100.',
         'Sixteen rows mark 28 prime incidences. Three columns have two dots, '
         'so there are 25 distinct integers with a divisor in the band.')
    X=lambda m:round(85+(m-9901)*5.85,3)
    Y=lambda q:187+17*primes.index(q)
    for m in repeated:
        rect(X(m)-5,175,10,285,sand,4)
        center(X(m),164,f'{m:,}',14,gold,650)
    for m in range(9920,10001,20):
        line(X(m),178,X(m),455)
        center(X(m),481,f'{m:,}',14,grey,600)
    center(X(9901),481,'9,901',14,grey,600)
    for q in primes:
        right(65,Y(q)+5,q,14,grey,600)
        line(X(9901)-5,Y(q),X(10000)+5,Y(q))
    for m,q in cells:
        dot(X(m),Y(q),4.5,gold if m in repeated else teal)
    line(700,152,700,479)
    text(725,165,'COUNTING THE HITS',14,teal,700,sp=1)
    for i,(label,n,c) in enumerate([('Prime incidences',28,teal),
                                 ('Double hits',3,gold),('Distinct integers',25,navy)]):
        y=207+i*43
        text(725,y,label,18,c,600)
        right(957,y,n,23,c,700)
    line(725,313,960,313)
    text(725,345,'SHARED COLUMNS',14,gold,700,sp=1)
    for i,m in enumerate(repeated):
        q,r=[q for q in primes if m%q==0]
        c=m//(q*r)
        require(c*q*r==m)
        text(725,381+i*40,f'{m:,} = {c} × {q} × {r}',18,navy,600)
    finish('The factors 4 and 8 explain why two different prime divisors can fit beneath the square-root cutoff.')


def hidden():
    ns=(9973,9944)
    colors=(teal,blue)
    angles=[[F(n%q,q) for q in primes] for n in ns]
    require(set(angles[0])&set(angles[1])=={F(26,29)})
    bins=[Counter(int(4*v) for v in A) for A in angles]
    require(sum((bins[0]&bins[1]).values())==12)
    head(4,'What four sectors lose',
         'Compare the prime 9,973 and the composite 9,944. Each reading uses a hidden prime chosen uniformly from 16.',
         'Only the exact angle 26/29 occurs in both rows. Four quarter-turn bins instead '
         'let twelve of sixteen observations match. The total variation drops from 15/16 to 1/4.')
    X=lambda t:round(170+585*float(t),3)
    text(40,161,'EXACT READINGS',14,teal,700,sp=1)
    right(754,161,'Shared angle   26/29',16,gold,650)
    line(785,152,785,476)
    for i in range(5):
        x=X(F(i,4))
        line(x,180,x,279)
        center(x,299,('0','¼','½','¾','1')[i],15,grey,650)
    line(X(F(26,29)),180,X(F(26,29)),278,gold,2,'4 4')
    for j,n in enumerate(ns):
        y=202+j*54
        c=colors[j]
        text(40,y+6,f'{n:,}',19,c,700)
        line(X(0),y,X(1),y)
        for t in angles[j]:
            if t==F(26,29):
                dot(X(t),y,6,gold)
            else:
                line(X(t),y-13,X(t),y+13,c,2)
    for j,(value,desc) in enumerate([('15/16','1 shared vote'),('1/4','12 shared votes')]):
        y=176+j*170
        center(880,y,'TOTAL VARIATION',13,grey,700)
        center(880,y+43,value,30,navy,700)
        center(880,y+76,desc,17,grey,600)
    line(40,314,755,314)
    text(40,343,'VOTES IN EACH QUARTER',14,teal,700,sp=1)
    for j,n in enumerate(ns):
        y=380+j*54
        text(40,y+6,f'{n:,}',19,colors[j],700)
        for i in range(4):
            cx=X(F(2*i+1,8))
            rect(cx-68,y-22,136,44,(mint,pale)[j],4)
            center(cx,y+7,bins[j][i],21,colors[j],700)
    finish('Both numbers avoid every prime in this band. An exact nonzero fraction reveals the prime in its denominator.')


if __name__ == '__main__':
    incidences()
    hidden()
    verify()
