"""Reproduce the two parity witnesses and the full interval of possible answers."""
from fractions import Fraction as F
from ch04_geometry import (rect, line, text, center, right, dot, polygon,
                           navy, grey, teal, mint, blue, pale, gold, sand,
                           paper, require)
from ch23_plate import head, finish, verify

copies = (9, 1, 1, 9)


def launches():
    head(1, 'Two equal parity splits yield different final shares',
         'Sites 0 and 3 supply nine copies each. Sites 1 and 2 supply one each. Every copy keeps its parity.',
         'Two populations start with one even site and one odd site. Sites 0 and 1 give nine even '
         'copies and one odd copy. Sites 2 and 3 give one even copy and nine odd copies.')
    line(500,151,500,481)
    for start,left in [(0,40),(2,520)]:
        site = (start,start+1)
        n,m = (copies[s] for s in site)
        require(n+m==10 and F(n,n+m)==(F(9,10) if start==0 else F(1,10)))
        text(left,167,'SITES   '+str(start)+'   AND   '+str(start+1),14,teal,700,sp=1)
        right(left+437,167,'At launch     1/2 even',18,navy,600)
        for j,(color,bg,label) in enumerate([(teal,mint,'Even'),(gold,sand,'Odd')]):
            y=223+76*j
            rect(left,y-29,114,58,bg,6)
            dot(left+22,y,14,color)
            center(left+22,y+6,site[j],17,paper,700)
            text(left+48,y+7,label,18,color,650)
            center(left+154,y+7,'× '+str(copies[site[j]]),20,navy,600)
            for k in range(copies[site[j]]):
                dot(left+198+28*k,y,11,color)
        line(left,351,left+437,351)
        text(left,386,'At the exit',18,grey,600)
        right(left+437,386,f'{n}/10 even',24,teal,700)
        for k in range(n+m):
            rect(left+k*44,405,41,38,teal if k<n else gold,4)
        center(left+218,473,f'{n} even  +  {m} odd  =  10 copies',17,navy,550)
    finish('The hidden site labels change the final even share by 9/10 − 1/10 = 4/5.')


def bounds(t):
    outcomes=[t*copies[i]/(t*copies[i]+(1-t)*copies[j]) for i in (0,2) for j in (1,3)]
    lo,hi = min(outcomes),max(outcomes)
    require(lo==t/(9-8*t) and hi==9*t/(1+8*t))
    require((F(4,5)-(hi-lo))*5*(9-8*t)*(1+8*t) == 36*(1-2*t)**2)
    return lo,hi


def odds():
    head(2,'How much can the hidden copies change the answer?',
         'The shaded band contains every possible final even share for each reported launch share.',
         'The upper and lower curves meet at zero and one. They are farthest apart at one half, '
         'where the final even share can be anywhere between one tenth and nine tenths.')
    table=[(F(i,200),*bounds(F(i,200))) for i in range(201)]
    require(table[100]==(F(1,2),F(1,10),F(9,10)))
    line(42,160,79,160,teal,3)
    text(90,166,'Largest   9t / (1 + 8t)',17,navy,600)
    line(350,160,387,160,gold,3)
    text(398,166,'Smallest   t / (9 − 8t)',17,navy,600)
    line(726,160,763,160,grey,2,'5 4')
    text(775,166,'Unchanged share',17,navy,600)
    X = lambda t: round(float(95+831*t),3)
    Y = lambda t: round(float(421-224*t),3)
    path_hi=[(X(t),Y(hi)) for t,lo,hi in table]
    path_lo=[(X(t),Y(lo)) for t,lo,hi in table]
    polygon(path_hi+list(reversed(path_lo)),pale,pale,0)
    for i,lab in enumerate(('0','¼','½','¾','1')):
        tick=F(i,4)
        line(X(0),Y(tick),X(1),Y(tick),'#CCD9DB' if i in (0,4) else '#D6DFE2')
        line(X(tick),Y(0),X(tick),Y(1))
        right(77,Y(tick)+6,lab,17,grey,600)
        center(X(tick),446,lab,17,grey,600)
    line(X(0),Y(0),X(1),Y(1),grey,2,'6 5')
    for points,color in ((path_hi,teal),(path_lo,gold)):
        for a,b in zip(points,points[1:]):
            line(*a,*b,color,3)
    xx=X(F(1,2))
    line(xx,Y(F(1,10)),xx,Y(F(9,10)),blue,3)
    for y,c,label,dy in [(F(9,10),teal,'9/10',23),(F(1,10),gold,'1/10',-12)]:
        dot(xx,Y(y),6,c)
        text(xx+13,Y(y)+dy,label,18,c,700)
    rect(xx+23,288,236,42,paper,5)
    center(xx+141,316,'Largest gap   4/5',21,blue,700)
    center(xx,479,'Even share at launch, t',17,navy,650)
    finish('At equal launch shares the two extreme exit odds are 1 to 9 and 9 to 1. Their ratio is 81.')


if __name__ == '__main__':
    launches()
    odds()
    verify()
