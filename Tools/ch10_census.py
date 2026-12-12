"""First input trit under a uniform draw of unpruned ACV birth words."""
from fractions import Fraction as F
from math import comb

from ch10_plate import head, finish, verify
from ch04_geometry import (rect, line, text, label, center, right, dot,
                          grey, navy, teal, gold, blue, paper, rule, require)


def words(u, k, v):
    if k == 0:
        return int(v == 0)
    count = words(4*u-1, k, v-1) if v else 0
    if u % 3 == 0:
        count += words(2*u//3, k-1, v)
    if u % 3 == 1:
        count += words((4*u-1)//3, k-1, v)
    return count


def trits(k, v):
    row = [comb(k+v-j-2, v-j) for j in range(v+1)]
    w = [sum(row[i::3]) for i in range(3)]
    return [F(w[i]+w[i-1], 2*sum(w)) for i in range(3)]


def plate():
    head(13, 'Which starting trit does a random word require?',
         'Every word gets one vote. A phase with two legal words receives twice the mass of a phase with one.',
         'The left grid shows 24 formal words on 27 phases. The three bars on the right compare their first-trit law, the law at depth 40 and its proportional limit with uniform thirds.')
    counts = [words(a+27, 3, 1) for a in range(27)]
    require(counts.count(2) == 4 and counts.count(1) == 16 and counts.count(0) == 7)
    colors = (teal, blue, gold)
    label(40, 167, '3 X ACTIONS    /    1 V')
    text(40, 198, 'Words per phase modulo 27', 17, grey)
    for i, col in enumerate(colors):
        y = 247 + i*77
        for j in range(9):
            a = i+3*j
            m = counts[a]
            x = 56+38*j
            rect(x-16, y-19, 32, 35, rule if not m else col, 5)
            if not m:
                rect(x-15, y-18, 30, 33, paper, 4)
            if m:
                center(x, y+5, m, 18, paper, 700)
            center(x, y+35, a, 13, grey)
        right(431, y+6, sum(counts[i::3]), 21, col, 700)
    line(390, 219, 390, 431, rule)
    center(412, 218, 'Sum', 13, grey)
    text(40, 470, 'Small labels give the input residue u.', 16, grey)
    line(460, 151, 460, 478, rule)
    label(487, 167, 'SHARE OF WORDS BY INITIAL TRIT')
    for i, col in enumerate(colors):
        x = 487+i*117
        dot(x+6, 196, 6, col)
        text(x+20, 202, 'Trit '+str(i), 16, col, 600)
    rows = (trits(3, 1), trits(40, 8), [F(n, 86) for n in (37, 42, 7)])
    require(rows[0] == [F(sum(counts[i::3]), 24) for i in range(3)])
    require(F(1, 3)-rows[2][2] == F(65, 258))
    for j, (row, title) in enumerate(zip(rows, ('3 X   /   1 V', '40 X   /   8 V', 'Limit at 1 V per 5 X'))):
        require(sum(row) == 1)
        y = 245 + j*80
        text(487, y-10, title, 16, navy, 600)
        x = 487
        for i, p in enumerate(row):
            size = round(471*float(p), 3)
            rect(x, y, size, 36, colors[i])
            center(round(x+size/2, 3), y+24, f'{100*float(p):.1f}', 15, paper, 700)
            x = round(x+size, 3)
        for i in (1, 2):
            line(487+157*i, y+37, 487+157*i, y+45, navy, 2)
    text(487, 470, 'Percentages. Ticks mark equal thirds.', 16, grey)
    finish('At one V per five X actions, the mean grows exponentially while the third trit class receives only 7/86 in the limit.')


if __name__ == '__main__':
    plate()
    verify()
    print('PASS | Figure 10.13, 27 phase multiplicities and three first-trit laws')
