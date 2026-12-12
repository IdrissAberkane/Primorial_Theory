"""Physical outgoing ratios, cut fluxes and child entropy, at s = 9/8."""
from fractions import Fraction as F
from math import log
import ch04_geometry as g
from ch04_geometry import (paper, navy, grey, rule, teal, mint, blue, pale, gold,
                            sand, line, dot, arrow, polygon, rect, text, center,
                            right, label, require)
from ch11_plate import head, finish, verify


def children(y):
    """Include the physical root loop. Each pair is (child, Z(parent)/Z(child))."""
    v = 4*y + 1
    xs = [v]
    if y % 3:
        xs.append((2 if y % 3 == 2 else 4) * y // 3)
    return [(x, F(3*y+1, 3*x+1)) for x in xs]


def weight(r):
    value = float(r)**(9/8)
    require(abs(value**8 - float(r**9)) < 1e-12)
    return value


def split(y):
    parts = [weight(r) for x, r in children(y)]
    p = parts[0]/sum(parts)
    entropy = -sum(a/sum(parts)*log(a/sum(parts)) for a in parts)
    require(abs(entropy - (0 if p == 1 else -p*log(p)-(1-p)*log(1-p))) < 1e-14)
    return p, (entropy if p < 1 else 0)


def node(x, y, value, radius=23):
    dot(x, y, radius, navy)
    center(x, y+7, value, 20, paper, 700)


def ratios():
    head(13, 'A child can outweigh its parent',
         'At zero move prices and s = 9/8, each arrow gives the child weight divided by the parent weight.',
         'The vertical step from 1 to 5 has ratio 0.21022. From 5, the A step to 3 has ratio 1.69682. '
         'Restoring the loop at 1 raises its outgoing sum by one. The sums at 5 and 3 stay fixed.')
    label(40, 165, 'OUTGOING RATIOS')
    label(538, 165, 'SUMS AT THREE PARENTS')
    line(509, 151, 509, 480)
    d = weight(F(1,4))
    a = weight(F(8,5))
    require(children(1) == [(5,F(1,4)), (1,F(1))])
    require(children(5) == [(21,F(1,4)), (3,F(8,5))])
    require(children(3) == [(13,F(1,4))])
    for x, y, val in [(91,284,1), (260,284,5), (429,284,3),
                      (260,430,21), (429,430,13)]:
        node(x, y, val)
    g.s.append(f'<path d="M 75 265 C 16 188 164 188 107 265" '
               f'stroke="{gold}" fill="none" stroke-width="2.4" stroke-dasharray="5 4"/>')
    polygon([(107,265), (109,251), (119,258)], gold, gold, 0)
    text(147, 222, 'C loop    1', 17, gold, 600)
    for x, letter, val, col in [(91, 'V', d, blue), (260, 'A', a, teal)]:
        arrow(x+26,284,x+143,col)
        center(x+85,270,letter,17,col,700)
        center(x+85,310,f'{val:.5f}',17,col,600)
    for x in [260,429]:
        line(x,310,x,402,blue,2)
        polygon([(x,405),(x-6,394),(x+6,394)],blue,blue,0)
        right(x-15,350,'V',17,blue,700)
        right(x-15,374,f'{d:.5f}',17,blue,600)
    for x, name in [(574,'Parent'), (729,'Reduced R'), (887,'With loop R*')]:
        center(x, 218, name, 17, grey, 600)
    line(538, 232, 960, 232)
    for i, y in enumerate((1,5,3)):
        cy = 263+53*i
        pairs = children(y)
        r = sum(weight(q) for x,q in pairs if x != y)
        star = sum(weight(q) for x,q in pairs)
        require(abs(star-r-int(y==1))<1e-14)
        if i < 2:
            rect(538, cy-21, 422, 43, (sand,mint)[i], 4)
        center(574, cy+7, y, 20, navy, 600)
        center(729, cy+7, f'{r:.5f}', 20, navy, 600)
        center(887, cy+7, f'{star:.5f}', 20, (gold,teal,navy)[i], 700)
    line(538,402,960,402)
    text(545,437,'At 5, the A step lowers 3y + 1 from 16 to 10.',17,teal,600)
    text(545,467,'Its weight ratio is (16/10) raised to 9/8.',17,grey)
    finish('Every nonroot state has one incoming edge. The loop gives 1 an incoming edge too, restoring mean R* to one.')


def flux():
    head(14, 'Which edges cross the first count thresholds?',
         'At s = 9/8 and zero prices, each crossing carries its child’s mass. The loop crosses neither threshold.',
         'Only the edge from 1 to 5 enters v at least one. The edge from 5 to 3 is one way into k at least one. '
         'Conditional V probabilities at parents 1, 5 and 3 are 17.37, 11.02 and 100 percent.')
    label(40, 165, 'FIRST CROSSINGS ON ONE PATH')
    label(535, 165, 'CHILD GIVEN ITS PARENT')
    line(504, 151, 504, 480)
    route = [1,5,3,13]
    q = F(1)
    for i,y in enumerate(route):
        x = 75+i*125
        node(x,253,y,21)
        if i == 3:
            break
        q *= dict(children(y))[route[i+1]]
        col = (blue, teal, blue)[i]
        arrow(x+24,253,x+101,col)
        center(x+62,242,('V','A','V')[i],16,col,700)
        if i < 2:
            line(x+62,263,x+62,293,col,2,'4 3')
            center(x+62,314,('v ≥ 1','k ≥ 1')[i],17,col,700)
            if i == 0:
                d = weight(q)
            else:
                first_x = weight(q)
    require(q == F(1,10) and d == weight(F(1,4)) and first_x == weight(F(2,5)))
    require(F(35671,100000)**8 < F(2,5)**9)
    # A second birth of an X after three vertical moves.
    require(113 in dict(children(85)) and 85 in dict(children(21)))
    line(40,330,478,330)
    text(42,363,'V flux',19,blue,700)
    text(159,363,f'≈ {d:.5f} × root mass',18,navy,600)
    text(42,391,'Every path with a V starts with 1 → 5.',16,grey)
    text(42,432,'X flux',19,teal,700)
    text(159,432,f'≥ {first_x:.5f} × root mass',18,navy,600)
    text(42,460,'5 → 3 alone gives the bound. 85 → 113 adds more.',16,grey)
    for x,col,name in [(536,blue,'V child'),(661,teal,'A or C child')]:
        rect(x,196,14,14,col,2)
        text(x+23,209,name,16,col,600)
    right(960,209,'Entropy (nats)',16,grey,600)
    for i,y in enumerate((1,5,3)):
        cy = 248+i*82
        p,h = split(y)
        kids = [x for x,r in children(y)]
        msg = f'Parent {y}     →     ' + '  or  '.join(map(str,kids))
        text(535,cy,msg,17,navy,600)
        right(960,cy,f'{h:.5f}',18,navy,700)
        width = round(280*p,4)
        rect(535,cy+12,280,22,blue,0)
        if p < 1:
            rect(535+width,cy+12,280-width,22,teal,0)
        right(960,cy+30,f'{100*p:.2f}%  V',16,blue,600)
    finish('A parent with just one child loses no information. At 1, the two possibilities are V and the restored C loop.')


if __name__ == '__main__':
    ratios()
    flux()
    verify()
    print('PASS | 5 outgoing ratios, 2 first cuts and 3 conditional entropies')
