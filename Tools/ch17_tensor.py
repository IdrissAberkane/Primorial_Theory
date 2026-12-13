"""Recompute the signed rail and integer envelope examples in Part A."""
from fractions import Fraction as F
from itertools import product
from ch17_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, gold, blue, violet


def tv(h):
    return F(sum(abs(len(h)*x-sum(h)) for x in h), 2*len(h)*sum(h))


def energy(h, q):
    return F(q*sum(sum(h[i::q])**2 for i in range(q)), sum(h)**2)-1


def rails():
    head(1, 'Move the starts, keep the prime counts',
         'Each coloured rail visits three consecutive cells. The bottom row counts all nine visits.',
         'Three aligned rails fill cells zero, one and two. Starts at zero, two and four give alternating counts of two and one. Total variation falls from one half to one sixth.')
    line(500,151,500,473)
    for i, starts in enumerate(((0,0,0),(0,2,4))):
        x = 40+480*i
        text(x,172,('ALIGNED','STAGGERED')[i],15,teal,700,sp=1)
        cols = [x+116+j*56 for j in range(6)]
        text(x,209,'Cell',17,grey)
        for j,c in enumerate(cols):
            center(c,209,j,18,navy,600)
        counts = [0]*6
        for row,(start,fg) in enumerate(zip(starts,(teal,blue,violet))):
            y = 225+row*36
            text(x,y+18,f'Start {start}',17,fg,650)
            for j,c in enumerate(cols):
                hit = (j-start)%6 < 3
                counts[j] += int(hit)
                rect(c-24,y,48,23,fg if hit else '#E8ECEB',5)
        require([sum(counts[r::2]) for r in range(2)] == [6,3])
        require([sum(counts[r::3]) for r in range(3)] == [3]*3)
        text(x,364,'Visits',18,navy,600)
        for c,n in zip(cols,counts):
            center(c,364,n,22,navy,650)
        line(x,384,x+430,384)
        joint = energy(counts,6)-energy(counts,2)-energy(counts,3)
        e = tv(counts)
        require(joint == (F(8,9),0)[i] and e == (F(1,2),F(1,6))[i])
        text(x,421,'Total variation',18,grey)
        text(x,460,'Order-six energy',18,grey)
        text(x+415,421,e,23,gold if not i else teal,700,'end')
        text(x+415,460,joint,23,gold if not i else teal,700,'end')
    finish('Both placements give 6 even and 3 odd visits. Modulo three, each residue receives 3 visits.')


def budget():
    head(2, 'Six votes on five cells',
         'The dashed line marks the uniform count of 6/5. Orange marks votes above it, including fractions.',
         'Counts three and three and counts four, one and one have equal squared total but different excess above the uniform line. The final row attains the best total variation under an energy cap of one half.')
    for x,label in [(40,'COUNTS'),(493,'SQUARE SUM'),(680,'ENERGY'),(847,'TV ERROR')]:
        text(x,167,label,14,teal,700,sp=1)
    line(450,148,450,473)
    for i,h in enumerate(((3,3,0,0,0),(4,1,1,0,0),(2,2,1,1,0))):
        y = 256+i*104
        line(47,y,411,y)
        for j,n in enumerate(h):
            x = 82+j*73
            if n:
                rect(x-20,y-16*min(n,1.2),40,16*min(n,1.2),teal,0)
                if n>1.2:
                    rect(x-20,y-16*n,40,16*(n-1.2),gold,0)
            center(x,y+20,n,17,navy,600)
        line(47,y-19.2,411,y-19.2,navy,1.4,'4 4')
        b=sum(v*v for v in h)
        center(546,y-17,b,24,navy,650)
        center(713,y-17,energy(h,5),23,blue,650)
        center(887,y-17,tv(h),23,gold,650)
        require(b==(18,18,10)[i] and tv(h)==(F(3,5),F(7,15),F(4,15))[i])
    line(464,386,951,386)
    text(713,413,'Budget ≤ 1/2',15,grey,600,'middle')
    candidates=[h for h in product(range(7),repeat=5) if sum(h)==6]
    require(max(tv(h) for h in candidates if 2*energy(h,5)<=1)==F(4,15))
    require(max(tv(h) for h in candidates if 2*energy(h,5)<=3)==F(3,5))
    finish('At energy at most 1/2 the square sum is at most 10. The final row gives the largest possible TV error.')


if __name__ == '__main__':
    rails()
    budget()
    verify()
    print('CH17 tensor figures OK | 17.1 and 17.2')
