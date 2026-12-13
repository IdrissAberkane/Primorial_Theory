"""Reproduce the two Chapter 23 plates on physical weighting."""
from ch23_plate import head, finish, verify
from ch04_geometry import (rect, line, text, center, navy, grey, teal, mint,
                           gold, sand, blue, pale, violet, lilac, require, rule)
from itertools import product


def moments():
    ns = [i+4*j for i,j in product(range(3), repeat=2)]
    rows = [sorted(n for n in ns if n%3 == i) for i in range(3)]
    masses = [[sum(n**k for n in row) for k in range(3)] for row in rows]
    require(masses == [[3,15,117],[3,15,117],[3,15,93]])
    head(9, 'Which moment exposes the imbalance?',
         'Nine odd integers at offsets n = i + 4j in the odd list, with i and j ranging from 0 to 2.',
         'The three rows are labelled by offset modulo three. They agree in counts and sums. '
         'The sums of squares in the first two rows are 24 higher than in the last.')
    for x,label in [(99,'n mod 3'), (302,'Offsets n'), (507,'Count'), (656,'Sum'), (851,'Sum of squares')]:
        center(x,173,label,17,grey,600)
    for i,(fg,bg) in enumerate([(teal,mint),(blue,pale),(violet,lilac)]):
        y = 191+i*72
        rect(58,y,82,57,fg,5)
        center(99,y+37,i,25,'#FFFFFF',700)
        for t,n in enumerate(rows[i]):
            rect(172+89*t,y,82,57,bg,5)
            center(213+89*t,y+37,n,24,fg,700)
        for col,x in enumerate([507,656]):
            center(x,y+37,masses[i][col],25,navy,700)
        rect(761,y+7,round(182*masses[i][-1]/117),43,teal if i<2 else gold,4)
        center(830,y+36,masses[i][-1],23,'#FFFFFF',700)
    line(40,411,960,411,rule)
    text(58,451,'Equal-weight comparison',19,navy,600)
    for x,label,color in [(507,'Equal',teal),(656,'Equal',teal),(851,'First difference',gold)]:
        center(x,451,label,18,color,700)
    finish('With physical weights (H + 6n)⁻ˢ, the TV error times H² tends to 32s(s + 1).')


def endpoint(i,j):
    x = 5
    h = 0
    for wait in (9*i,20+3*j):
        x = ((3*x+1)*4**(wait-h)-1)//3
        require(x%3 == 2)
        x = (2*x-1)//3
        h = wait
    return ((3*x+1)*4**(28-h)-1)//3


def cuts():
    values = [endpoint(i,j) for i,j in product(range(3),repeat=2)]
    require(len(set(values)) == 9)
    head(10, 'A complete line protects one power of height',
         'The AA timing square from 5 uses 28 V letters. Each cell shows the endpoint residue modulo three.',
         'The nine votes have order two, a subset of six forming two full lines has order one and eight votes '
         'have order zero. The same schedules are used on the roots 5 plus 54 times z.')
    for col,(n,name,color) in enumerate([(9,'Full square',teal),(6,'One line removed',blue),(8,'One vote removed',gold)]):
        x = 194+col*305
        center(x,169,name,21,navy,700)
        if col:
            line(x-153,153,x-153,474,rule)
        for slot,y in enumerate(values):
            i,j = divmod(slot,3)
            fg,bg = [(gold,sand),(teal,mint),(blue,pale)][y%3]
            left,top = x-87+60*j,189+60*i
            if slot<n:
                rect(left,top,54,54,bg,6)
                center(left+27,top+36,y%3,25,fg,700)
            else:
                rect(left,top,54,54,'#E6E9EA',6)
                line(left+18,top+36,left+36,top+18,grey,2)
        counts = [sum(v%3==b for v in values[:n]) for b in range(3)]
        center(x,399,'Counts   '+',  '.join(map(str,counts)),18,navy,500)
        k = next(t for t in range(3) if len(set(sum(v**t for v in values[:n] if v%3==b) for b in range(3)))>1)
        require(k == [2,1,0][col])
        center(x,445,f'{n} votes     ·     Order {k}',21,color,700)
    finish('On roots 5 + 54z the TV error decays as H⁻² or H⁻¹ in the first two cases. At right it tends to 1/12.')


if __name__ == '__main__':
    moments()
    cuts()
    verify()
