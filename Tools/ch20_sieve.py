"""Reproduce the two Legendre plates from the p = 13 arithmetic."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from ch20_plate import head, finish, verify
from ch04_geometry import (center, text, line, rect, dot, navy, teal, grey, rule,
                           gold, blue, mint, pale, violet, lilac, sand, require)

p=13
primes=(2,3,5,7,11,13)
rows=range(p+1,p*p+1)
L=len(rows)


def omitted():
    head(11,'Twenty-seven zeros disappear',
         'At p = 13, test each multiple n = qm first at q ≤ 13, then at q² ≤ n.',
         'The four rows show the small cofactors that put a multiple below q squared. '
         'The inclusive lists leave the same 33 integers. The strict test leaves four more.')
    text(40,166,'COFACTOR  m',14,teal,700,sp=1)
    text(40,204,'q',17,navy,700)
    for m in range(1,14):
        center(60+33*m,204,m,15,grey,600)
    center(538,204,'Lost',15,navy,700)
    missing=0
    for i,q in enumerate([5,7,11,13]):
        y=215+43*i
        text(38,y+24,q,18,navy,650)
        count=0
        for m in range(1,14):
            n=q*m
            if n<=p:
                bg,fg,r=rule,grey,'–'
            elif m<q:
                bg,fg,r=sand,gold,'×'
                count+=1
            elif m==q:
                bg,fg,r=lilac,violet,'='
            else:
                bg,fg,r=mint,teal,'+'
            x=60+33*m
            rect(x-15,y,30,34,bg,4)
            center(x,y+24,r,20,fg,650)
        center(538,y+24,count,19,gold,700)
        missing+=count
    require(missing==27)
    for x,y,bg,fg,r,label in [
        (40,404,rule,grey,'–','At or below 13'),
        (282,404,sand,gold,'×','Erased below the square'),
        (40,447,lilac,violet,'=','At the square'),
        (282,447,mint,teal,'+','Still tested above it')]:
        rect(x,y,27,27,bg,4)
        center(x+13,y+20,r,18,fg,650)
        text(x+37,y+20,label,16,navy,550)
    line(577,156,577,474)
    text(606,166,'ROWS WITH NO ZERO',14,teal,700,sp=1)
    text(606,198,'Test',15,grey,550)
    text(820,198,'Count',15,teal,650,'end')
    text(954,198,'Haar mean',15,blue,650,'end')
    for i,title in enumerate(['q ≤ 13','q² ≤ n','q² < n']):
        y=232+90*i
        menus=[tuple(q for q in primes if not i or q*q<=n-(i==2)) for n in rows]
        surv=sum(all(n%q for q in menu) for n,menu in zip(rows,menus))
        mean=sum(prod(F(q-1,q) for q in menu) for menu in menus)
        text(606,y,title,19,navy,650)
        text(820,y,surv,19,teal,700,'end')
        text(954,y,f'{float(mean):.3f}',19,blue,650,'end')
        for b,f,c in [(0,surv,teal),(1,mean,blue)]:
            rect(606,y+12+b*15,348,10,rule,3)
            rect(606,y+12+b*15,round(348*float(f)/40,2),10,c,3)
    finish('The inclusive counts agree. Removing the square itself admits 25, 49, 121 and 169.')


def labelled():
    head(12,'Which prime labels occur together?',
         'The upper band at p = 13 contains 7, 11 and 13. Each row specifies the exact set of divisors in this band.',
         'Actual set counts and Haar probabilities share denominator 156 times 1001. '
         'Four subsets have positive excess, totalling 2145 units or 5/364.')
    band=tuple(q for q in primes if q**3>p*p)
    P=prod(band)
    require(band==(7,11,13) and P==1001)
    text(40,164,'Exact set',16,navy,700)
    text(264,164,'In 156',16,navy,700,'end')
    text(422,164,'Haar in 1,001',16,navy,700,'end')
    center(545,164,'Deficit',16,gold,700)
    center(774,164,'Excess',16,teal,700)
    text(955,164,'Units',16,navy,700,'end')
    line(660,176,660,475,grey,1)
    excess=0
    for i,subset in enumerate(s for k in range(4) for s in combinations(band,k)):
        y=196+37*i
        n=sum(tuple(q for q in band if x%q==0)==subset for x in rows)
        u=prod(q-1 for q in band if q not in subset)
        d=n*P-L*u
        if d>0:
            excess+=d
        text(40,y+6,', '.join(map(str,subset)) if subset else 'Empty',17,navy,600)
        text(264,y+6,n,17,navy,550,'end')
        text(422,y+6,u,17,grey,550,'end')
        width=round(abs(d)*193/1300,2)
        c=teal if d>0 else gold
        rect(660 if d>0 else 660-width,y-9,width,18,c,2)
        text(955,y+6,('+' if d>0 else '−')+f'{abs(d):,}',17,c,650,'end')
    require(F(excess,L*P)==F(5,364))
    finish('One unit is 1 / (156 × 1,001). The four excesses give TV = 2,145 / 156,156 = 5 / 364.')


if __name__=='__main__':
    omitted()
    labelled()
    verify()
    print('PASS | Legendre zero plates 20.11 and 20.12')
