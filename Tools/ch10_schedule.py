"""Regenerate the two CRT schedules and paired relative deficit plots."""
import sys
from math import log, log2
from ch10_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, blue, pale,
                            gold, sand, dot, line, rect, text, center, right,
                            label, ROOT, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch10_schedule import modes, orders


def exchange():
    sizes = orders()
    head(7, 'Changing the order redistributes the entropy gain',
         'Start uniformly on 0 through 9 modulo 30. Read residues from left to right, ten per row. Colour marks occupation.',
         'Averaging modulo two then three gives 10, 20, 30 occupied cells. Reversing the order gives 10, 30, 30. '
         'In each case the final entropy gain is log 3.')
    label(40, 166, 'ORDER')
    for j, t in enumerate(('START', 'FIRST AVERAGE', 'SECOND AVERAGE')):
        label(189+266*j, 166, t, navy)
    line(40, 324, 960, 324, rule)
    for i, (q, r, mid, gain1, gain2) in enumerate(((2, 3, 1, 'log 2', 'log (3/2)'),
                                                   (3, 2, 2, 'log 3', '0'))):
        y = 185 + 153*i
        text(40, y+35, f'{q} then {r}', 22, navy, 700)
        text(40, y+66, 'Total gain', 16, grey)
        text(40, y+93, 'log 3', 19, teal, 700)
        for j, (n, col, gain) in enumerate(((sizes[0], grey, ''), (sizes[mid], teal, gain1),
                                            (sizes[3], blue, gain2))):
            x = 189+266*j
            active = [k % 15 < 10 if n == 20 else k < n for k in range(30)]
            require(sum(active) == n)
            for k in range(30):
                rect(x+22*(k % 10), y+22*(k//10), 18, 18, col if active[k] else rule, 2)
            text(x, y+90, f'{n} cells', 17, col, 700)
            if gain:
                right(x+216, y+90, 'Gain  '+gain, 17, navy, 600)
            if j < 2:
                line(x+224, y+31, x+254, y+31, navy, 1.8)
                for dy in (-6, 6):
                    line(x+246, y+31+dy, x+254, y+31, navy, 1.8)
    finish('Averaging the ternary coordinate first reaches all 30 cells. The binary average then changes nothing.')


def decay():
    require(modes(4)[0] == 2520)
    head(8, 'Pooling the schedules makes the deficit fall faster',
         'Each step averages one of four prime coordinates, chosen uniformly. The starting bias involves s coordinates.',
         'Three panels show the fraction of initial deficit left after zero to four steps. With the choices recorded '
         'the fraction is lambda to the power t. Pooling loses more information. Vertical distances are measured in halvings.')
    label(40, 164, 'FRACTION OF INITIAL DEFICIT')
    for x, name, col in ((441, 'Recorded', teal), (638, 'Pooled', gold)):
        line(x, 159, x+32, 159, col, 3)
        dot(x+16, 159, 4, col)
        text(x+45, 164, name, 16, col, 600)
    Y = lambda t: round(219+12*t, 3)
    for t, name in ((0, '1'), (4, '1/16'), (8, '1/256'), (12, '1/4096'), (16, '1/65536')):
        right(103, Y(t)+5, name, 15, grey)
    for i, name in enumerate(('3/4', '1/2', '1/4')):
        lam = (3-i)/4
        X = lambda t: 122+292*i+61*t
        center(X(2), 201, f's = {i+1}     ·     λ = {name}', 18, navy, 600)
        for t in range(0, 17, 4):
            line(X(0), Y(t), X(4), Y(t), rule)
        for t in range(5):
            center(X(t), 443, t, 16, grey)
        for j, col in enumerate((teal, gold)):
            pts = []
            for t in range(5):
                a = lam**t
                frac = a if t == 0 or j == 0 else (
                    (1+a)*log(1+a)+(1-a)*log(1-a))/(2*log(2))
                require(0 < frac <= a)
                pts.append((X(t), Y(-log2(frac))))
            for u, v in zip(pts, pts[1:]):
                line(*u, *v, col, 2.8)
            for x, y in pts[1:]:
                dot(x, y, 4.5, col)
        dot(X(0), Y(0), 4, navy)
    center(538, 477, 'Number of steps', 17, grey, 600)
    finish('Each horizontal grid interval is four halvings. A bias involving three axes survives one draw in four.')


if __name__ == '__main__':
    exchange()
    decay()
    verify()
    print("PASS | two averaging orders and six relative deficit traces")
