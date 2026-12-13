"""A single deletion and the cyclic gap census."""
from collections import Counter
from math import gcd
from ch22_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, gold, sand, blue,
                           pale, violet, lilac, rect, text, line, dot, center, right, require)


def deletion():
    head(11, 'What changes when the clock is split?',
         'After clocks 2 and 3, offsets 0 and 2 survive. Clock 5 now acts on the two sites.',
         'The common clock cannot delete both sites. Independent deletions assign '
         'one twenty-fifth to that outcome. Two of twenty-five equal units change.')
    actual = [int(a%5==0) + 2*int((a+2)%5==0) for a in range(5) for _ in range(5)]
    independent = [int(a%5==0) + 2*int((b+2)%5==0) for a in range(5) for b in range(5)]
    ca,ci = Counter(actual),Counter(independent)
    require([ca[k] for k in range(4)]==[15,5,5,0])
    require([ci[k] for k in range(4)]==[16,4,4,1])
    colors = [pale,teal,gold,violet]
    # Match the common mass first so the two disagreements line up.
    left = [0]*15+[1]*5+[2]*5
    rightside = left.copy()
    rightside[19],rightside[24] = 3,0
    require(Counter(left)==ca and Counter(rightside)==ci)
    for x,label,values in ((48,'One shared clock',left),(334,'Independent decisions',rightside)):
        center(x+119,176,label,19,navy,660)
        for i,k in enumerate(values):
            xx, yy = x+48*(i%5),198+48*(i//5)
            if i in (19,24):
                rect(xx-3,yy-3,46,46,navy,7)
                rect(xx-1,yy-1,42,42,paper,6)
            rect(xx,yy,40,40,colors[k],5)
            center(xx+20,yy+26,['–','A','B','AB'][k],16,
                   paper if k else blue,690)
    text(631,176,'Deleted sites',19,navy,660)
    right(886,176,'Shared',15,grey,620)
    right(954,176,'Split',15,grey,620)
    for k,label in enumerate(('Neither','A   /   offset 0','B   /   offset 2','Both sites')):
        y = 218+54*k
        rect(631,y-13,25,25,colors[k],5)
        text(670,y+6,label,16,navy,550)
        right(876,y+6,ca[k],18,navy,670)
        right(947,y+6,ci[k],18,navy,670)
    line(630,413,955,413)
    text(630,445,'Each square carries 1/25.',17,grey)
    text(48,473,'Equal outcomes are paired. The outlined units move to different outcomes.',17,grey)
    finish('Only two squares differ. The exact total variation distance for this replacement is 2/25.')


def gaps():
    P = 30030
    starts = [i for i in range(P) if gcd(i,P)==1]
    G = Counter(b-a for a,b in zip(starts,starts[1:]+[starts[0]+P]))
    v = [sum(max(0,g-k)*n for g,n in G.items()) for k in (5,6)]
    tail = sum(n for g,n in G.items() if g>5)
    require(v==[7170,4380] and tail==v[0]-v[1])
    head(12, 'Counting gaps by empty windows',
         'Zero taboo through 13   /   30,030 starting positions   /   5,760 cyclic gaps',
         'The gap histogram has 2,790 gaps longer than five steps. Empty windows '
         'of length five number 7,170. Of these 4,380 stay empty after a sixth site.')
    text(42,172,'Number of gaps',18,navy,660)
    for k,g in enumerate(range(2,23,2)):
        x = 68+49*k
        n = G[g]
        col = teal if g>5 else blue
        y = round(419-0.123*n,3)
        if n:
            rect(x-17,y,34,round(419-y,3),col,0)
        center(x,y-8,n,13,col,650)
        center(x,444,g,15,navy,540)
    line(43,419,583,419,grey)
    center(313,476,'Gap length in steps',16,grey)
    line(607,160,607,472)
    text(638,172,'Empty windows',18,navy,660)
    for j,val in enumerate(v):
        y = 208+95*j
        text(638,y,'Length '+str(j+5),16,grey,550)
        right(949,y,f'{val:,}',19,navy,670)
        rect(638,y+13,311,32,pale,4)
        width = round(311*v[1]/v[0],3)
        rect(638,y+13,width,32,blue,4)
        if j==0:
            rect(638+width,y+13,311-width,32,teal,3)
            center(638+(311+width)/2,y+35,f'{tail:,}',16,paper,660)
    rect(635,383,316,72,mint,8)
    center(793,413,'7,170 − 4,380 = 2,790',20,teal,680)
    center(793,440,'Gaps longer than five steps',16,teal,540)
    finish('For every gap longer than five steps, precisely one empty five-site window ends just before a survivor.')


if __name__ == '__main__':
    deletion()
    gaps()
    verify()
