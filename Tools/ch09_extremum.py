"""Reproduce the two Chapter 9 finite ACV plates from integer arithmetic."""
import sys
from ch09_plate import ROOT, head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, blue, pale,
                           gold, sand, ink, line, text, rect, dot, center,
                           right, label, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch09_extremum import scan, staircase, coeffs


def frontier():
    counts, visited, depths, leaders = scan()
    require(sum(visited.values()) == 1305413 and depths[-1] == 70)
    require([len(row) for row in leaders] == [0]+[1]*12+[2])
    require(leaders[-1] == [(81147, 127), (1187907243, 141)])
    head(9, 'The first tie at the greatest X depth',
         'From root 1, V ceilings 1 to 12 give a unique deepest birth. At 13, two births reach depth 70.',
         'The left panel plots the certified maxima. At right, among the candidates modulo nine, the last '
         'letter fixes one u at each of depths 38, 39 and 40 under the eight-V ceiling.')
    label(40, 165, 'MAXIMUM  X  DEPTH')
    right(490, 165, 'V ceiling along the bottom', 15, grey)
    line(509, 153, 509, 477)
    for k in range(0, 71, 10):
        y = 438-3.25*k
        line(72, y, 490, y, rule)
        right(62, y+5, k, 14, grey)
    for v in range(1,14):
        k = depths[v]
        x, y = 91+31.5*(v-1), 438-3.25*k
        c = gold if v == 13 else (blue if v == 8 else teal)
        rect(x-10, y, 20, 438-y, c, 2)
        center(x, y-7, k, 15, c, 700)
        center(x, 462, v, 15, c, 700)
    label(535, 165, 'EIGHT  V  ACTIONS')
    right(958, 165, 'Two trits and the last letter', 15, grey)
    for i, (k, last) in enumerate([(38,'A'), (39,'C'), (40,'A')]):
        cell = coeffs(counts, k, 8)
        require(len(cell) == 1)
        ((e, b), n), = cell.items()
        cap = 2**e // 3**k
        require(n == 1 and b+27 > cap >= b)
        y = 229+i*93
        c, bg = (blue,pale) if last == 'A' else (teal,mint)
        rule_text = 'even' if last == 'A' else '1 mod 4'
        text(535, y-21, f'k = {k}     u ≤ {cap}', 16, ink, 600)
        right(958, y-21, f'{last} requires u {rule_text}' if last == 'A'
              else f'{last} requires u ≡ {rule_text}', 16, c, 600)
        line(541, y, 541+11*(cap-1), y, rule, 2)
        keep = []
        for u in range(1,cap+1):
            px = 541+11*(u-1)
            if u%9 != b%9:
                dot(px, y, 1.8, grey)
                continue
            ok = u%2 == 0 if last == 'A' else u%4 == 1
            if ok:
                keep.append(u)
            dot(px, y, 7.5 if ok else 5.5, c if ok else grey)
            if not ok:
                dot(px, y, 3.5, paper)
            center(px, y+24, u, 16, c if ok else grey, 700 if ok else 400)
        require(keep == [b])
        rect(831, y+12, 127, 26, bg, 6)
        center(894, y+31, f'x = {2*b-1}', 16, c, 700)
    finish('The two tied endpoints are 81,147 and 1,187,907,243. Both have 70 X actions and 13 Vs.')


def rails():
    rows = staircase()
    require(len(rows) == 11 and [r[1] for r in rows] == [4,5,2,4,0,4,3,2,1,5,2])
    head(10, 'Eleven choices from 769 to 27',
         'Factor 4u − 1 as 3ʳm before each move. Read each column from the odd input down to the odd output.',
         'Two upper rails lead to 319. One isolated V takes 111 to 445. Four consecutive lower rails of '
         'depths 4, 3, 2 and 1 lead to 121. The last two lower rails produce 31 and 27.')
    label(40, 163, 'PINCER  DEPTH')
    for x, color, name in [(389,blue,'Upper rail'), (571,teal,'Lower rail'), (759,gold,'Single V')]:
        dot(x, 158, 6, color)
        text(x+14, 164, name, 16, ink, 600)
    x0 = 188
    for y, t in [(206,'Input x'), (301,'Depth r'), (373,'Core m'), (413,'Word'), (463,'Output x')]:
        text(40, y, t, 16, grey, 600)
    line(40, 221, 960, 221)
    line(40, 346, 960, 346)
    line(40, 432, 960, 432)
    for i, (u,d,m,step,out) in enumerate(rows):
        if i:
            require(u == rows[i-1][-1])
        x = x0+73*i
        c, bg = (gold,sand) if not d else ((teal,mint) if step[0]=='C' else (blue,pale))
        center(x, 206, 2*u-1, 18, navy, 600)
        h = 18*d
        if d:
            rect(x-22, 345-h, 44, h, c, 2)
        else:
            line(x-22, 344, x+22, 344, c, 4)
        center(x, 338-h, d, 17, c, 700)
        center(x, 373, m, 17, grey)
        short = step[0]+['','A','A²','A³','A⁴','A⁵'][len(step)-1]
        rect(x-31, 389, 62, 33, bg, 5)
        center(x, 412, short, 17, c, 700)
        center(x, 463, 2*out-1, 19, c, 700)
    finish('The suffix spends 32 X actions and 3 Vs. The four lower rails with depths 4, 3, 2, 1 lead to 121.')


if __name__ == '__main__':
    frontier()
    rails()
    verify()
    print('PASS | Chapter 9 plates, 13 maxima, three binary filters and eleven pincer rows')
