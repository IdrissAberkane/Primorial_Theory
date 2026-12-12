"""Reproduce the two Chapter 12 plates on complete CRT spin counts."""
from math import comb, prod
import sys
from ch12_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require, dot)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch12_spin import endpoint, bridge


def active():
    axes = (3, 5, 7, 11, 13, 17)
    lift = prod((q-1)//2 for q in axes)
    require(lift == 1440)
    head(1, 'Twenty ways to return to zero',
         'Use 3, 5, 7, 11, 13 and 17. Keep the 92,160 integers with all six residues nonzero in one full block.',
         'The diamond shows counts of six-step return paths through each vertex. Nine of twenty '
         'passes through spin plus one after three active axes. The table counts integer representatives.')
    text(40, 166, 'BRIDGES THROUGH EACH VERTEX', 14, teal, 700, sp=1)
    text(574, 166, 'ALL ACTIVE ENDPOINTS', 14, teal, 700, sp=1)
    line(543, 152, 543, 482)
    xy = lambda s, h: (69+74*s, 312-37*(2*h-s))
    vertices = {(s, h):bridge(6, 3, s, h)
                for s in range(7) for h in range(s+1) if bridge(6, 3, s, h)}
    for s in range(7):
        require(sum(n for (t, h), n in vertices.items() if s == t) == 20)
        center(69+74*s, 470, str(s), 14, grey)
    for s, h in vertices:
        for i in [h, h+1]:
            if (s+1, i) in vertices:
                line(*xy(s, h), *xy(s+1, i), teal if i>h else blue, 2)
    for (s, h), val in vertices.items():
        x, y = xy(s, h)
        color = gold if (s, h)==(3, 2) else navy if s in (0, 6) else pale
        dot(x, y, 18, color)
        center(x, y+6, str(val), 17, paper if color!=pale else navy, 600)
    cols = (619, 738, 889)
    for x, label in zip(cols, ('Spin', 'Sign paths', 'Integers')):
        center(x, 204, label, 17, grey, 600)
    line(574, 216, 960, 216)
    for j in range(7):
        y = 242+33*j
        if j==3:
            rect(574, y-23, 386, 32, mint, 4)
        d = 2*j-6
        for x, label in zip(cols, (str(d).replace('-', '−'), comb(6,j), f'{lift*comb(6,j):,}')):
            center(x, y, label, 18, teal if j==3 else navy, 650 if j==3 else 500)
    center(770, 477, 'Each sign path has 1,440 representatives.', 16, teal, 600)
    finish('After three active steps, 9 of the 20 return paths have spin +1. That is 12,960 integers in the block.')


def modes():
    head(2, 'The parity of the prime count selects the peak',
         'Keep every residue, including zero. Each bar counts integers in one complete prime product.',
         'For 3, 5 and 7 the two highest bars count 24 integers each, one more than the centre. '
         'Adding 11 puts the peak at zero with 263 integers.')
    line(500, 151, 500, 482)
    for c, axes in ((263, (3,5,7)), (738, (3,5,7,11))):
        k = len(axes)
        row = endpoint(axes)
        require(sum(row.values()) == prod(axes))
        peak = max(row.values())
        require(peak == (24 if k == 3 else 263))
        center(c, 167, ' × '.join(map(str, axes)) + f'  =  {prod(axes):,}', 19, navy, 650)
        center(c, 195, 'THREE AXES' if k==3 else 'FOUR AXES', 14, grey, 600)
        line(c-214, 398, c+214, 398)
        step = 58 if k==3 else 47
        for d in range(-k, k+1):
            x = c+step*d
            y = 398-158*row[d]/peak
            color = teal if row[d]==peak else gold if d==0 else blue
            rect(x-17, y, 34, 398-y, color, 3)
            center(x, y-10, row[d], 16, color, 650)
            center(x, 422, str(d).replace('-', '−'), 16, grey)
        center(c, 467, 'Spin −1 and +1 each lead by one.' if k==3 else
               'Spin zero leads by 69.', 18, teal, 650)
    finish('For an odd number of axes the peaks are ±1. The single prime 3 gives the only tie with zero.')


if __name__ == '__main__':
    active()
    modes()
    verify()
    print('PASS | 20 active paths, 16 bridge vertices and two full prime products')
