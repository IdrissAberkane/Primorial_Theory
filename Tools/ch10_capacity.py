"""Regenerate the ACV packets and the two KL envelopes at floor 2/3."""
from math import log
import sys
from ch10_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, blue, pale,
                            gold, sand, dot, line, rect, text, center, right,
                            label, ROOT, require, ring)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch10_capacity import example, rounding


def packets():
    rows = example()
    head(9, 'Two complete packets survive the next two arrivals',
         'Root 1 with at most two V actions. Each row includes all depths up to the indicated X ceiling.',
         'The colour counts change from (2,2,2) to (3,2,2), (3,2,3) and (3,3,3). '
         'The balanced mass stays at six then reaches nine. The deficit in nats rises from zero to 0.01962 and falls to zero.')
    label(40, 166, 'X CAP')
    for j, (name, col) in enumerate(zip(('A', 'B', 'C'), (teal, blue, gold))):
        center(186+j*152, 166, name, 17, col, 700)
    label(586, 166, 'CORE')
    label(690, 166, 'ENTROPY DEFICIT    /    NATS')
    for i, row in enumerate(rows):
        y = 206 + i*70
        center(61, y+7, i+2, 22, navy, 600)
        core = 3*min(map(len, row))
        total = sum(map(len, row))
        for j, (col, light) in enumerate(((teal, mint), (blue, pale), (gold, sand))):
            x = 186 + j*152
            rect(x-69, y-27, 138, 54, light, 6)
            numbers = list(rows[0][j]) + sorted(set(row[j])-set(rows[0][j]))
            for k in range(3):
                u = x + (k-1)*43
                if k < len(numbers):
                    dot(u, y, 18, col)
                    center(u, y+6, numbers[k], 17, paper, 700)
                else:
                    ring(u, y, 17, col, 1)
        center(609, y+6, f'{core} / {total}', 18, navy, 600)
        value = sum(len(col)/total*log(3*len(col)/total) for col in row)
        require(f'{value:.5f}' == ['0.00000', '0.01962', '0.01642', '0.00000'][i])
        rect(690, y-8, 177, 16, rule)
        if value > 0:
            rect(690, y-8, round(value*8850, 3), 16, gold)
        right(960, y+6, f'{value:.5f}', 17, navy, 600)
    text(40, 476, 'Each disk is one odd endpoint. The core counts three endpoints per complete packet.', 17, grey)
    finish('The seventh endpoint is 11. It breaks the tie. The arrivals of 7 and 9 restore it.')


def envelopes():
    rounding()
    a, b = 2*log(1.5), 3*log(1.5)
    peak = a-1-log(a)
    F = lambda m: a*(1-1/m)-log(m)
    G = lambda m: b*(1-m)+log(m)
    require(max(abs(F(a)-peak), abs(G(1/b)-peak)) < 1e-14)
    head(10, 'Two directions of relative entropy, one sharp bound',
         'Every cell is at least two thirds full. Each curve gives the greatest possible cost at a fixed mean fill.',
         'Forward and reverse KL divergence peak at mean fills 0.810930 and 0.822101. '
         'Both stay below 0.020504 nats. Three equal cells filled only at the two limits give the four marked means.')
    label(40, 165, 'COST    /    NATS')
    for x, name, col in ((271, 'Occupied to ambient', teal), (478, 'Ambient to occupied', gold)):
        line(x, 160, x+20, 160, col, 3)
        text(x+28, 165, name, 15, col, 600)
    X = lambda m: round(105+(3*m-2)*539, 3)
    Y = lambda t: round(418-9900*t, 3)
    for k in range(5):
        d = k/200
        line(105, Y(d), 644, Y(d), rule)
        right(91, Y(d)+5, f'{d:.3f}', 15, grey)
    line(105, Y(peak), 644, Y(peak), navy, 1, '4,4')
    for j, s in enumerate(('2/3', '7/9', '8/9', '1')):
        m = (j+6)/9
        line(X(m), 207, X(m), 424, rule)
        center(X(m), 444, s, 16, navy, 600)
    for curve, col in ((F, teal), (G, gold)):
        for i in range(120):
            m, n = (240+i)/360, (241+i)/360
            line(X(m), Y(curve(m)), X(n), Y(curve(n)), col, 2.8)
        for j in (7, 8):
            dot(X(j/9), Y(curve(j/9)), 4.5, col)
    for m in (2/3, 1):
        dot(X(m), Y(0), 4, navy)
    center(375, 476, 'Mean fill m', 17, grey, 600)
    line(685, 185, 685, 470, rule)
    label(716, 208, 'COMMON MAXIMUM')
    text(716, 243, f'{peak:.7f} nats', 24, navy, 700)
    for j, (col, fill, m) in enumerate(((teal, mint, a), (gold, sand, 1/b))):
        y = 270 + 88*j
        rect(715, y, 240, 74, fill, 6)
        text(729, y+26, 'Peak at mean fill', 16, col, 600)
        text(729, y+57, f'{m:.6f}', 23, col, 700)
    finish('Dots mark the four possible means when each of three equal cells is either two thirds full or full.')


if __name__ == "__main__":
    packets()
    envelopes()
    verify()
    print("PASS | four ACV rows and both sharp entropy envelopes")
