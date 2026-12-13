"""Reproduce the two labelled-window plates of Chapter 21."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod
from ch21_plate import head, finish, verify
from ch04_geometry import (center, text, line, rect, dot, navy, teal, grey, rule,
                           gold, blue, mint, pale, violet, lilac, sand, require)


def block():
    head(9, 'Charge each pair of first hits once',
         'At depth two, stop expanding as soon as the second selected position appears.',
         'The terms 110 and 111 share the first two selected factors. Keep their third '
         'coordinate together. The right table computes the two costs for twelve marked primes.')
    text(40, 166, 'THREE POSITIONS', 14, teal, 700, sp=1)
    for i, label in enumerate(('1st', '2nd', '3rd')):
        center(78+56*i, 200, label, 15, grey, 550)
    text(259, 200, 'First pair', 15, grey, 550)
    for i, word in enumerate(('110', '111', '101', '011')):
        y = 216 + 49*i
        for j, v in enumerate(word):
            c, bg = (teal, mint) if v == '1' else (grey, rule)
            if i < 2 and j == 2:
                c, bg = gold, sand
            x = 78+56*j
            rect(x-22, y, 44, 38, bg, 6)
            center(x, y+26, v, 21, c, 700)
        line(217, y+19, 232, y+19, grey, 1.5)
        if i == 0:
            line(232, y+19, 232, y+68, grey, 1.5)
            line(232, y+44, 249, y+44, grey, 1.5)
            text(260, y+40, '1 and 2', 17, gold, 650)
            text(260, y+64, 'Keep 3 intact', 16, grey, 500)
        elif i >= 2:
            line(232, y+19, 249, y+19, grey, 1.5)
            text(260, y+25, '1 and 3' if i == 2 else '2 and 3', 17, teal, 650)
    text(52, 443, '1 selects the difference at a hit.', 16, navy, 600)
    text(52, 469, '0 selects the blank point mass.', 16, navy, 600)
    line(428, 157, 428, 474)
    text(458, 166, 'DIVISIBILITY AT TWELVE PRIMES', 14, teal, 700, sp=1)
    for x, lab in ((526, 'Block'), (678, 'Depth'), (782, 'Count C'), (902, 'Cost β')):
        center(x, 200, lab, 15, grey, 550)
    H, C = 1, 1
    for i, block in enumerate(((131, 137, 139, 149, 151, 157),
                               (101, 103, 107, 109, 113, 127))):
        y = 216+57*i
        bg, c = ((pale, blue), (lilac, violet))[i]
        rect(456, y, 504, 48, bg, 6)
        k = i+2
        n = sum(2**j*comb(len(block), j) for j in range(k+1))
        h = sum(F(2**k, prod(t)) for t in combinations(block, k))
        C *= n
        H *= 1+h
        for x, val in ((526, f'{block[0]}–{block[-1]}'), (678, k),
                       (782, n), (902, f'{float(h):.6f}')):
            center(x, y+31, val, 18, c, 650)
    require(C == 17009)
    v = H-1+F(C-1, 400000)
    require(F(4555, 100000) < v < F(4556, 100000))
    text(458, 359, 'Window of 200,000 integers', 18, navy, 650)
    for i, (lab, val, c) in enumerate((
            ('First omitted selections', H-1, teal),
            ('Joint boundary', F(C-1, 400000), blue),
            ('TV upper bound', v, navy))):
        y = 397 + i*36
        text(458, y, lab, 16, c, 600)
        rect(670, y-13, 146, 12, rule, 3)
        rect(670, y-13, round(146*float(val/v), 1), 12, c, 3)
        text(950, y, f'{float(val):.6f}', 17, c, 650, 'end')
    finish('The block count is 73 × 233 = 17,009. Expanding all degrees gives 531,441.')


def band():
    head(10, 'The first impossible pair',
         'From 1 to 64, record the prime divisors among 7, 11 and 13. The smallest pair has product 77.',
         'Dots give every multiple in the run. The four events with two or three hits '
         'are absent. Out of 1001 Haar classes these events account for 29.')
    text(40, 165, 'THE 64 INTEGERS', 14, teal, 700, sp=1)
    band = (7, 11, 13)
    colours = ((teal, mint), (blue, pale), (violet, lilac))
    x0 = 110
    for i, q in enumerate(band):
        y = 211+i*38
        c, bg = colours[i]
        text(67, y+5, q, 17, c, 650, 'end')
        rect(94, y-14, 861, 28, bg, 6)
        for n in range(1, 65):
            dot(x0+13*(n-1), y, 5 if n % q == 0 else 1.6,
                c if n % q == 0 else rule)
    for n in [1]+list(range(8, 65, 8)):
        x = x0+13*(n-1)
        center(x, 189, n, 13, grey, 500)
    require(max(sum(n % q == 0 for q in band) for n in range(1, 65)) == 1)
    text(40, 345, 'ABSENT PATTERNS', 14, gold, 700, sp=1)
    text(955, 345, 'Haar counts in 1,001 classes', 16, grey, 600, 'end')
    total = 0
    for i, hits in enumerate(list(combinations(band, 2)) + [band]):
        x = 40+233*i
        rect(x, 364, 219, 111, sand, 8)
        for j, q in enumerate(band):
            cx = x+58+51*j
            c, bg = colours[j] if q in hits else (grey, rule)
            rect(cx-21, 378, 42, 34, bg, 6)
            center(cx, 401, q if q in hits else '–', 17, c, 700)
        count = prod(q-1 for q in band if q not in hits)
        total += count
        center(x+110, 451, f'{count} class' + ('es' if count > 1 else ''), 19, gold, 650)
    require(total == 29 and prod(band) == 1001)
    finish('The event of two or more hits has probability zero in the run and 29 / 1,001 under Haar.')


if __name__ == '__main__':
    block()
    band()
    verify()
    print('PASS | Labelled windows 21.9 and 21.10')
