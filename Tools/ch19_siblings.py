"""Recompute the equal-expenditure triple and the optimal endpoint charge."""
from math import comb
from fractions import Fraction as F
from ch19_plate import head, finish, verify
from ch04_geometry import (rect, text, line, center, dot, rule, navy, teal, mint,
                           gold, sand, blue, pale, grey, violet, lilac, require)


def walk(y):
    a = [y]
    exps = []
    for _ in range(3):
        z = 3*a[-1] + 1
        g = (z & -z).bit_length() - 1
        a.append(z >> g)
        exps.append(g)
    return a, exps


def meeting():
    head(3, 'Three odd integers meet at 47',
         'Each step removes all the twos from 3y + 1. The small labels count those twos.',
         '1749, 1763 and 1777 each spend ten bits and meet at their third odd successor.')
    ranks = [204,311,418]
    colours = [(teal,mint),(blue,pale),(gold,sand)]
    xs = [181,401,618,838]
    for x,label in zip(xs,['INPUT','STEP  1','STEP  2','STEP  3']):
        center(x,160,label,14,grey,650)
    ends = {}
    for i,y in enumerate([1749,1763,1777]):
        path, exps = walk(y)
        require(path[-1]==47 and sum(exps)==10)
        fg,bg = colours[y%3]
        center(71,ranks[i]+6,f'{y%3} mod 3',16,fg,650)
        ys = [ranks[i],ranks[i],258 if path[2]==31 else 418,338]
        for j,g in enumerate(exps):
            a,b = xs[j]+51,xs[j+1]-51
            u,v = ys[j:j+2]
            ink = fg if j<2 else navy
            line(a,u,b,v,ink,2.4)
            cx,cy = (a+b)/2,(u+v)/2
            dot(cx,cy,15,ink)
            center(cx,cy+6,g,16,'white',700)
        for j,(x,z) in enumerate(zip(xs,path)):
            ends[(x,ys[j])] = (z,fg,bg) if j<2 else (z,navy,lilac if j==2 else '#CBE0F3')
    for (x,y),(z,fg,bg) in ends.items():
        rect(x-52,y-26,104,52,bg,9)
        center(x,y+8,z,24,fg,700)
    finish('One vote in each residue. Any label read at the third successor is constant on the triple.')


def costs():
    k=3
    L=2**15
    vals=[]
    for e in range(9,18):
        t=F(sum(comb(e,i) for i in range(k)),2**e)
        b=F(2*comb(e,k),L)
        vals.append((e,t,b))
    low=min(t+b for e,t,b in vals)
    require(low==F(940,L) and [e for e,t,b in vals if t+b==low]==[13,14])
    head(4, 'Where to stop the expenditure count',
         'Three odd steps in any run of 32,768 odd integers. A taller bar means a larger error allowance.',
         'The tail shrinks with the cutoff. The endpoint charge rises. The two smallest totals are at 13 and 14 bits.')
    for x,c,s in [(100,teal,'Expenditure above cutoff'),(405,gold,'Siblings at the two ends')]:
        rect(x,149,14,14,c,3)
        text(x+23,162,s,16,navy,600)
    text(945,162,'Total in percent',16,grey,550,'end')
    floor=431
    for i in [0,2,4,6,8]:
        y=floor-24*i
        line(88,y,952,y,rule)
        text(77,y+5,f'{i}%',14,grey,500,'end')
    for i,(e,t,b) in enumerate(vals):
        x=137+95*i
        h=2400*float(t)
        z=2400*float(b)
        rect(x-28,floor-h,56,h,teal)
        rect(x-28,floor-h-z,56,z,gold)
        center(x,floor-h-z-8,f'{100*float(t+b):.2f}',16,navy,680)
        if t+b==low:
            rect(x-30,440,60,31,lilac,7)
        center(x,462,e,19,violet if t+b==low else navy,700)
    text(77,461,'Bits',16,grey,600,'end')
    finish('Either 13 or 14 bits costs 940 votes at most, in addition to the intrinsic sibling discrepancy.')


if __name__ == '__main__':
    meeting()
    costs()
    verify()
