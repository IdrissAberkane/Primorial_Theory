"""Recompute the complete two-wait AC phase grid for Chapter 7."""
from collections import Counter
from itertools import product

from ch04_geometry import (paper, navy, ink, grey, rule, teal, blue, line,
                           rect, text, center, label, ROOT, require)

from ch07_plate import head, finish, files, verify


def V(u, t):
    for _ in range(t):
        u = 4*u - 1
    return u


def compute():
    cells = {}
    keyed = {}
    for i, j in product(range(27), range(9)):
        x, r = divmod(2*V(1, i), 3)
        if r:
            cells[i,j] = -2
            continue
        y, s = divmod(4*V(x, j)-1, 3)
        if s:
            cells[i,j] = -1
            continue
        cells[i,j] = y % 3
        key = x % 9, y % 3
        require(key not in keyed)
        keyed[key] = i, j
    require(Counter(cells.values()) == {-2:162, -1:54, 0:9, 1:9, 2:9})
    require(set(keyed) == set(product(range(9), range(3))))
    for a in range(9):
        require(len({keyed[a,z][0] for z in range(3)}) == 1)
    return cells, keyed


def clock_grid():
    cells, keyed = compute()
    head(4, 'Two waits give every pair of phases exactly once',
         'Start at u = 1. Wait i steps of V, take A, wait j steps of V, then take C. Both waits can be zero.',
         'The 27 columns give the wait before A and the nine rows give the wait before C. '
         'Of 243 choices, 162 fail at A, 54 fail at C, and 27 are legal. '
         'For each of the nine intermediate residues after A, the three output colours each occur once. '
         'The right table recovers the first and second waits from the two residues.')
    colours = (blue, teal, '#B53335')
    names = ('A', 'C', 'B')
    bad = ('#E7ECEC', '#B6C7CD')
    label(40,162,'ALL 243 WAIT PAIRS')
    text(307,162,'Column i before A     ·     Row j before C',16,grey,500)
    line(691,151,691,479)
    label(711,162,'RECOVER THE WAITS')
    for i in range(27):
        cx = 78 + 22.5*i
        center(cx,191,i,13,grey if cells[i,0] == -2 else navy,650)
        for j in range(9):
            cy = 213 + 27*j
            z = cells[i,j]
            rect(cx-10,cy-12,20,24,bad[z+2] if z < 0 else colours[z],3)
            if z >= 0:
                center(cx,cy+5,names[z],15,paper,700)
    center(48,191,'j',15,ink,700)
    for j in range(9):
        center(48,218+27*j,j,15,grey,600)
    for x, name, shade in ((41,'A fails',bad[0]),(148,'C fails',bad[1]),
                           (273,'A = 0',blue),(380,'C = 1',teal),(487,'B = 2',colours[2])):
        rect(x,460,18,18,shade,3)
        text(x+25,475,name,15,grey if shade in bad else shade,600)
    center(734,191,'a',16,navy,700)
    center(779,191,'i',16,navy,700)
    for z in range(3):
        center(836+50*z,191,'j · '+names[z],14,colours[z],700)
    for a in range(9):
        cy = 213 + 27*a
        rect(712,cy-12,88,24,'#E7ECEC',3)
        center(734,cy+5,a,15,grey,600)
        center(779,cy+5,keyed[a,0][0],16,navy,700)
        for z in range(3):
            cx = 836+50*z
            rect(cx-23,cy-12,46,24,colours[z],3)
            center(cx,cy+5,keyed[a,z][1],16,paper,700)
    text(711,475,'a is the residue after A modulo 9.',15,grey,500)
    finish('The 27 legal pairs give nine of each colour. For a = 1 and final C, the waits are i = 7 and j = 0.')


if __name__ == '__main__':
    clock_grid()
    verify()
    print('PASS | Chapter 7 two-wait grid, all 243 choices and 27 inverse phase pairs')
