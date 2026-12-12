"""Reproduce the canonical Pascal response plates with rational phase laws."""
from fractions import Fraction
from math import log2
import sys
from ch11_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, navy, grey, rule, teal, mint, blue, pale,
                           gold, sand, require, center, text, line, rect, right, dot)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch11_pascal import law, bound, periods, variation, low_rows


def cells():
    head(7, 'Two independent waits mix the same trit',
         'Start at 1, take the required V, then one A with arbitrary waits before and after it. Each extra V halves the weight.',
         'The pre-action wait is a multiple of three. Its packet residue has weights 64, 8, 1. '
         'The terminal wait has weights 4, 2, 1. Every row and column visits each output exactly once.')
    z = Fraction(1, 2)
    q = 3
    p, mass = law(5, 'A', 1, q, z)
    require(mass*z == Fraction(8, 7))
    R = periods('A', 1)
    require(R == [3, 1] and low_rows(5, 'A', 1) == [((0, 0), 3)])
    require(variation(p) == Fraction(44, 219) and bound(R, q, z) == Fraction(80, 219))
    colours = [(teal, mint), (blue, pale), (gold, sand)]
    text(40, 160, 'TERMINAL WAIT    /    RESIDUE AND MASS', 13, teal, 700, sp=0.8)
    line(506, 149, 506, 480)
    for j in range(3):
        center(196+113*j, 189, f'{j}     {4>>j}/7', 17, navy, 600)
    text(41, 183, 'Earlier', 15, grey, 500)
    text(41, 201, 'packets', 15, grey, 500)
    sums = [0]*3
    for i, wi in enumerate((64, 8, 1)):
        y = 247+84*i
        center(83, y-6, i, 19, navy, 700)
        center(83, y+18, f'{wi}/73', 16, grey)
        for j, wj in enumerate((4, 2, 1)):
            x = 196+113*j
            residue = (2*i+j) % 3
            col, bg = colours[residue]
            rect(x-52, y-37, 104, 74, bg, 6)
            center(x, y-3, residue, 26, col, 700)
            center(x, y+20, f'{wi*wj}/511', 15, col, 500)
            sums[residue] += wi*wj
    require(sums == [273, 140, 98] and all(s == 511*v for s, v in zip(sums, p)))
    text(40, 478, 'Each cell shows its output residue and probability.', 16, grey)
    text(536, 160, 'FINAL RESIDUE    /    MASS', 13, teal, 700, sp=1)
    x0 = 588
    scale = 492
    for i, v in enumerate(p):
        col, bg = colours[i]
        y = 244+67*i
        center(553, y+7, i, 21, col, 700)
        rect(x0, y-13, round(float(v)*scale, 4), 26, col, 3)
        right(955, y+7, v, 19, navy, 600)
    line(x0+164, 206, x0+164, 408, navy, 1.7, '4,4')
    center(x0+164, 197, 'Haar   1/3', 16, navy, 500)
    line(536, 428, 958, 428)
    text(536, 463, 'Total variation', 18, grey, 500)
    right(955, 463, '44/219', 21, navy, 700)
    finish('Every row and every column contains 0, 1 and 2. Either wait alone would give Haar if it were uniform.')


def power():
    head(8, 'One more power of cancellation',
         'The two patterns start from 1 after the compulsory V. Both allow a terminal wait. The weight per V is z = 1 − 2⁻ⁿ.',
         'At each n, total variation is calculated by rational summation on the full phase box, with the geometric tails included. '
         'The AC error is asymptotic to twice the cube of 1 minus z. AA has fourth power and coefficient five.')
    data = {}
    for pattern, d, colour in (('AC', 3, teal), ('AA', 4, blue)):
        values = []
        for n in range(1, 11):
            z = 1-Fraction(1, 2**n)
            p, W = law(5, pattern, 1, 3, z)
            v = variation(p)
            require(sum(p) == 1 and 0 < v <= bound([9, 3, 1], 3, z))
            values.append((n, v, v/(1-z)**d))
        data[pattern] = values
    require(all(abs(row[-1][2]-c) < Fraction(1, 100)
                for row, c in zip(data.values(), (2, 5))))
    def X(n):
        return 81+52*(n-1)
    def Y(e):
        return round(202+5.4*e, 3)
    text(40, 160, 'TOTAL VARIATION    /    LOG SCALE', 13, teal, 700, sp=0.7)
    line(615, 148, 615, 481)
    for e, val in zip(range(0, 41, 8), ('1', '2⁻⁸', '2⁻¹⁶', '2⁻²⁴', '2⁻³²', '2⁻⁴⁰')):
        line(X(1), Y(e), X(10), Y(e))
        right(70, Y(e)+5, val, 15, grey)
    for j in range(1, 11):
        center(X(j), 445, j, 15, navy, 500)
    for pattern, col in (('AC', teal), ('AA', blue)):
        xy = [(X(n), Y(-log2(v))) for n, v, val in data[pattern]]
        for (x,y), (u,w) in zip(xy, xy[1:]):
            line(x, y, u, w, col, 2.5)
        for x,y in xy:
            dot(x, y, 4, col)
        text(xy[-1][0]+12, xy[-1][1]+6, pattern, 17, col, 700)
    center(310, 476, 'n    /    each step halves 1 − z', 16, grey)
    text(640, 160, 'ERROR DIVIDED BY ITS POWER', 13, teal, 700, sp=0.6)
    for x, val, col in ((662, 'n', navy), (767, 'AC   /   (1 − z)³', teal), (906, 'AA   /   (1 − z)⁴', blue)):
        center(x, 199, val, 15, col, 700)
    line(640, 210, 960, 210)
    for i, n in enumerate((2, 4, 6, 8, 10)):
        y = 240+39*i
        center(662, y, n, 17, navy, 500)
        for x, pat, col in ((767, 'AC', teal), (906, 'AA', blue)):
            center(x, y, f'{float(data[pat][n-1][2]):.4f}', 18, col, 600)
    rect(635, 417, 327, 50, mint, 5)
    for x, val, col in ((666, 'Limit', navy), (767, '2', teal), (906, '5', blue)):
        center(x, 449, val, 19, col, 700)
    finish('The AA representatives already cover all three residues equally. This changes the error from cubic to quartic.')


if __name__ == '__main__':
    cells()
    power()
    verify()
    print('PASS | all nine conditional trit entries and twenty exact two-action phase laws')
