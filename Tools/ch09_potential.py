"""Reproduce the hand certificate and compare three rigorous lower bounds."""
import sys
from math import log10
from ch09_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, blue, gold,
                            line, rect, text, center, right, label, dot, ROOT, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch09_potential import SMALL, small, xlower, count_at, P, Q


def plate():
    small()
    fib = [0, 1]
    for _ in range(19):
        fib.append(fib[-1]+fib[-2])
    series = [[4*a+2*(-1)**i for i, a in enumerate(fib)],
              [count_at(b, 9, 4, SMALL[3], max(SMALL)) for b in range(21)],
              [count_at(b, P, Q, 6740, 46512) for b in range(21)]]
    require([s[-1] for s in series] == [27062, 11057334, 512961578])
    head(11, 'More births from the same V budget',
         'Each excess V closes one block. The number of preceding X steps can vary with the phase.',
         'The nine rows on the left compare the guaranteed next weight to the required weight at rate 9/4. '
         'On the right three lower bounds for births in each phase are compared on a logarithmic scale. '
         'At twenty extra vertical moves the fourteen-trit table guarantees 512,961,578 births per phase.')
    label(40, 165, 'TWO TRITS    /    LOCAL CHECK')
    label(525, 165, 'BIRTHS PER PHASE    /    LOG SCALE')
    line(495, 149, 495, 478, rule)
    center(58, 200, 'u', 16, grey, 600)
    rect(89, 187, 14, 14, blue, 1)
    text(110, 200, '4 f(Vu)', 15, grey, 600)
    rect(178, 187, 14, 14, teal, 1)
    text(199, 200, '9 min f(Xu)', 15, grey, 600)
    line(315, 187, 315, 202, gold, 3)
    text(323, 200, '9 f(u)', 15, grey, 600)
    right(464, 200, 'extra', 15, grey, 600)
    for i, a in enumerate(SMALL):
        y = 225+27*i
        v, x = 4*SMALL[(4*i-1)%9], 9*xlower(SMALL, i)
        delta = v+x-9*a
        require(0 <= delta < 9)
        if i == 3:
            rect(38, y-13, 438, 26, mint, 4)
        center(58, y+5, i, 16, navy, 600)
        rect(89, y-7, v/4, 14, blue)
        if x:
            rect(89+v/4, y-7, x/4, 14, teal)
        line(89+9*a/4, y-10, 89+9*a/4, y+10, gold, 2)
        right(459, y+5, f'+{delta}', 16, navy, 600)
    text(40, 478, 'The first V from 1 starts the highlighted row.', 16, grey, 500)
    def xat(i):
        return 579 + 18*i
    def yat(d):
        return round(422-22*d, 3)
    for d, s in ((0, '1'), (3, '10³'), (6, '10⁶'), (9, '10⁹')):
        y = yat(d)
        line(xat(0), y, xat(20), y, rule)
        right(564, y+5, s, 15, grey)
    for b in range(0, 21, 5):
        center(xat(b), 445, b, 15, grey, 500)
    for r, (bounds, col, name) in enumerate(zip(
            series, (gold, blue, teal), ('Fibonacci', '9/4', '29/10'))):
        x0 = (528, 713, 832)[r]
        line(x0, 195, x0+22, 195, col, 3)
        text(x0+30, 200, name, 15, col, 700)
        for i in range(1, 21):
            line(xat(i-1), yat(log10(bounds[i-1])), xat(i), yat(log10(bounds[i])), col, 3)
        dot(xat(20), yat(log10(bounds[-1])), 4, col)
        right(929, yat(log10(bounds[-1]))+(49, 50, -14)[r], f'{bounds[-1]:,}', 15, col, 700)
    center(759, 478, 'Excess V budget B', 16, grey, 500)
    finish('All nine margins are nonnegative. At B = 20 the fourteen-trit certificate gives over 512 million births per phase.')


if __name__ == '__main__':
    plate()
    verify()
    print('PASS | Figure 9.11, nine local inequalities and three per-phase birth bounds')
