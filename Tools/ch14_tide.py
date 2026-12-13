"""Reproduce the two translation laws from integer arrays and exact counts."""
from collections import Counter
from fractions import Fraction
from math import exp, isqrt, pi, sqrt
from ch14_plate import head, finish, verify
from ch04_geometry import (rect, line, text, center, dot, require, ink, navy,
                           grey, rule, teal, mint, blue, pale, gold, sand)


def interval():
    head(7, 'Four spins through a full period',
         'The starting residue moves one step at a time. Each of the thirteen starts has the same weight.',
         'Cyclic sums for length four modulo thirteen. The values plus four and minus four '
         'each occur three times. Every intermediate integer occurs just once.')
    row = [0]+[1]*6+[-1]*6
    vals = [sum((row*2)[t:t+4]) for t in range(13)]
    counts = Counter(vals)
    require(counts[4] == counts[-4] == 3 and sum(x*x for x in vals)==124)
    text(40,167,'Window sum by start',20,navy,700)
    line(572,153,572,471)
    text(602,167,'Starts per sum',20,navy,700)
    for k in [4,2,0,-2,-4]:
        y = 309-24*k
        line(72,y,542,y,rule if k else grey)
        text(60,y+5,str(k).replace('-','−'),15,grey,400,'end')
    for t, val in enumerate(vals):
        x = 89+t*36.5
        col = teal if val>0 else gold if val<0 else grey
        y = 309-24*val
        line(x,309,x,y,col,3)
        dot(x,y,6,col)
        center(x,436,t,15,ink)
        rect(x-15,451,30,27,mint if row[t]>0 else sand if row[t]<0 else pale,4)
        center(x,471,('0','+','−')[row[t]],18,col if not row[t] else teal if row[t]>0 else gold,700)
    text(40,436,'t',16,grey,700)
    text(40,471,'s(t)',15,grey,600)
    for n in (1,2,3):
        y = 410-n*61
        line(632,y,960,y,rule)
        text(619,y+5,n,15,grey,400,'end')
    for value in range(-4,5):
        x = 650+(value+4)*36.5
        col = teal if value>0 else gold if value<0 else grey
        h = counts[value]*61
        rect(x-13,410-h,26,h,col,3)
        center(x,400-h,counts[value],16,col,700)
        center(x,436,str(value).replace('-','−'),15,ink)
    line(632,410,960,410,grey)
    center(796,471,'Window sum',16,grey,600)
    finish('At starts 1, 2 and 3 all four spins are positive. At starts 7, 8 and 9 they are all negative.')


def unit():
    head(8,'Adding primes one spin at a time',
         'Exact counts from a common translation through the product period, with unit weights and length one.',
         'For four and sixty-four odd primes, the bar height is the atom mass times '
         'the standard deviation. An orange curve shows the standard normal density.')
    law = {0:1}
    variance = Fraction()
    total = 1
    primes = [q for q in range(3,314,2) if all(q%p for p in range(2,isqrt(q)+1))]
    require(len(primes)==64)
    line(501,154,501,473)
    for i, q in enumerate(primes,1):
        m = (q-1)//2
        law = {k:law.get(k,0)+m*(law.get(k-1,0)+law.get(k+1,0)) for k in range(-i,i+1)}
        total *= q
        variance += Fraction(q-1,q)
        require(sum(law.values())==total and sum(k*k*n for k,n in law.items())==total*variance)
        if i not in (4,64):
            continue
        x0 = 286 if i==4 else 754
        c = blue if i==4 else teal
        sigma = sqrt(variance)
        text(x0-235,170,f'{i} primes',20,navy,700)
        text(x0+200,170,f'3 to {q}     ·     σ ≈ {sigma:.3f}',16,grey,500,'end')
        for k in range(1,6):
            y = 420-42*k
            line(x0-201,y,x0+201,y,rule)
            text(x0-208,y+4,f'{k/10:.1f}',14,grey,400,'end')
        for k,n in sorted(law.items()):
            mid = x0+61*k/sigma
            width = 61/sigma
            start = max(x0-201,mid-width/2)
            stop = min(x0+201,mid+width/2)
            height = n/total*sigma*420
            if stop>start:
                rect(round(start,3),round(420-height,3),round(stop-start,3),round(height,3),c)
        line(x0-201,420,x0+201,420,navy)
        for k in range(-3,4):
            center(x0+61*k,443,str(k).replace('-','−'),15,ink)
        for dx in range(-201,202):
            pt = x0+dx, round(420-420*exp(-.5*(dx/61)**2)/sqrt(2*pi),3)
            if dx>-201:
                line(*prev,*pt,gold,2.7)
            prev = pt
        center(x0,475,'Spin sum in standard deviations',16,grey,500)
    finish('Bar area gives probability. The orange curve is the standard normal density. Both panels show the centre.')


if __name__ == '__main__':
    interval()
    unit()
    verify()
