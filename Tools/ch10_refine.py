"""Reproduce the two Chapter 10 refinement plates from residue counts."""
from collections import Counter
from math import log
from ch10_plate import head, finish, verify
from ch04_geometry import (blue, teal, gold, grey, navy, mint, pale, sand, paper,
                           line, dot, text, label, center, right, rect, require)


def entropy(xs, q):
    n = len(xs)
    return sum(c*log(n/c) for c in Counter(x%q for x in xs).values())/n


def panels():
    head(3, 'One refinement, two directions for Haarness',
         'Each circle is one equally weighted integer. The fine grid resolves its residues modulo 2 and 3.',
         'The four integers 0 to 3 gain entropy but lose normalized Haarness. The three even integers 0, 2, 4 gain both.')
    line(500,151,500,473)
    for i, xs in enumerate(((0,1,2,3),(0,2,4))):
        x = 40+470*i
        c, light = [(blue,pale),(teal,mint)][i]
        label(x,166,'POPULATION    ' + '    '.join(map(str,xs)), c)
        center(x+57,203,'Modulo 2',16,navy,600)
        center(x+294,203,'Added residue modulo 3',16,navy,600)
        for k in range(3):
            center(x+208+86*k,229,k,15,grey,600)
        for j in (0,1):
            y = 257+58*j
            rect(x,y-24,116,48,light,4)
            center(x+58,y+6,('Even' if j==0 else 'Odd')+'   '+str(sum(a%2==j for a in xs))+'/'+str(len(xs)),16,c,600)
            line(x+117,y,x+161,y,grey,1.5)
            for k in range(3):
                xx = x+208+86*k
                rect(xx-40,y-24,80,48,light,4)
                cell = [a for a in xs if a%2==j and a%3==k]
                require(len(cell) <= 1)
                if cell:
                    dot(xx,y,17,c)
                    center(xx,y+6,cell[0],17,paper,700)
        a,b = (entropy(xs,q) for q in (2,6))
        require(b>a and (b/log(6)>a/log(2))==bool(i))
        for k,(name,u,v) in enumerate((('Entropy in nats',a,b),('Normalized Haarness',a/log(2),b/log(6)))):
            y = 389+48*k
            text(x,y,name,17,navy,500)
            right(x+270,y,f'{u:.3f}',18,grey,500)
            center(x+301,y,'→',19,navy)
            right(x+377,y,f'{v:.3f}',18,c,700)
            right(x+418,y,'↑' if v>u else '↓',22,c if v>u else gold,700)
    finish('The conditional entropy of the new digit must beat the old fraction of capacity for Haarness to rise.')


def segment():
    head(4, 'A fixed interval under successive refinements',
         'One hundred equally weighted integers, from 0 to 99. Each new prime adds capacity to the observation.',
         'Entropy rises toward log 100 and then stays there. The occupied fraction of entropy capacity falls as the Primorial grows.')
    data = [2,6,30,210,2310,30030]
    xs = list(range(100))
    heights = [entropy(xs,q) for q in data]
    require(all(abs(h-log(100))<1e-12 for h in heights[3:]))
    shares = [a/log(q) for a,q in zip(heights,data)]
    require(all(u>v for u,v in zip(shares,shares[1:])))
    for x,c,name in [(44,teal,'Entropy in nats'), (288,pale,'Unused capacity in nats')]:
        rect(x,154,22,14,c,2)
        text(x+32,167,name,16,navy,500)
    text(662,167,'Normalized Haarness',16,blue,700)
    for i,(q,h,z) in enumerate(zip(data,heights,shares)):
        y = 203+46*i
        right(117,y+6,f'{q:,}',17,navy,600)
        a,b = round(h*43,4),round(log(q)*43,4)
        rect(134,y-13,b,26,pale,2)
        rect(134,y-13,a,26,teal,2)
        right(636,y+5,f'{h:.3f}',15,teal,600)
        rect(665,y-8,207,16,pale,3)
        rect(665,y-8,round(z*207,4),16,blue,3)
        right(956,y+5,f'{100*z:.2f}%',16,blue,600)
    text(40,477,'Modulus',15,grey,500)
    text(134,477,'Stacked length equals log of the modulus',15,grey)
    text(665,477,'Full bar equals 100%',15,grey)
    finish('At modulus 210 every integer is already identified. Finer readings add no information about this sample.')


if __name__ == '__main__':
    panels()
    segment()
    verify()
    print('PASS | two CRT refinements and six successive Primorials for a 100-point interval')
