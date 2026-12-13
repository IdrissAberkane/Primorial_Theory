"""Reproduce the conditional TV comparisons and nested divisor table."""
from fractions import Fraction as F
from collections import Counter
from math import gcd
from ch04_geometry import center, mint, blue, pale, ink, gold, sand, rule, lilac, violet
from ch23_plate import head, finish, verify, text, line, teal, grey, navy, rect, require


def budgets():
    head(7, 'How many votes must cross the uniform quota?',
         'The two parity rows have masses 1/4 and 3/4. Both conditional TV distances must reach at least 1/2.',
         'The minimum joint TV is seven sixteenths for divisible mass and one half with eight votes.')
    line(500, 148, 500, 481)
    for i, (n, rows) in enumerate([(16, [[2, 2, 0, 0], [9, 1, 1, 1]]),
                                  (8, [[1, 1, 0, 0], [5, 1, 0, 0]])]):
        x = 42 + 475*i
        text(x, 166, ('DIVISIBLE MASS IN SIXTEENTHS', 'EIGHT WHOLE VOTES')[i], 15, teal, 700, sp=1)
        w = n//8
        text(x, 195, f'Quota per cell     {w} / {n}', 17, grey, 500)
        text(x+419, 195, 'Row TV', 16, grey, 500, 'end')
        total = 0
        for j, row in enumerate(rows):
            y = 257 + j*136
            tv = F(sum(abs(4*c-sum(row)) for c in row), 8*sum(row))
            text(x, y-2, ('Even', 'Odd')[j], 17, navy, 600)
            text(x, y+20, f'{sum(row)} / {n}', 15, grey, 500)
            text(x+420, y+5, str(tv), 21, ink, 600, 'end')
            for k, count in enumerate(row):
                cx = x+101+69*k
                rect(cx-30, y-35, 60, 59, mint if count <= w else sand, 5)
                for v in range(count):
                    rect(cx-24+17*(v % 3), y+4-17*(v//3), 14, 14,
                         teal if v < w else gold, 3)
                total += max(0, count-w)
                center(cx, y+46, count, 18, navy, 600)
            require(tv >= F(1, 2))
        line(x, 318, x+425, 318)
        line(x, 451, x+425, 451)
        text(x, 482, 'Joint TV', 18, navy, 600)
        text(x+423, 482, f'{total} / {n}', 23, gold, 700, 'end')
        require(total == [7, 4][i])
    finish('Each square is one mass unit. The orange squares above quota alone determine the joint distance.')


def nested_table():
    Q = 45
    units = [u for u in range(Q) if gcd(u, Q) == 1]
    divs = [x for x in range(1, Q+1) if Q % x == 0]
    hist = Counter(t*u % Q for u in units for t in divs)
    head(8, 'Which digits still carry a divisibility bias?',
         'The divisor population covers all 45 cells. Each entry is the largest conditional TV over the disclosed residues.',
         'A matrix of nested moduli and the three conditional distributions of the second trit.')
    text(41, 167, 'DISCLOSE  B     /     THEN READ  R', 14, teal, 700, sp=1)
    text(46, 209, 'B', 17, grey, 650)
    for j, R in enumerate(divs):
        center(133+81*j, 209, R, 17, grey, 650)
    for i, B in enumerate(divs):
        y = 241+43*i
        center(52, y+6, B, 17, grey, 650)
        for j, R in enumerate(divs):
            x = 133+81*j
            if R % B:
                center(x, y+6, '–', 17, rule)
                continue
            counts = [sum(hist[v] for v in range(r, Q, R)) for r in range(R)]
            tvs = []
            for b in range(B):
                row = counts[b::B]
                tvs.append(F(sum(abs(c*len(row)-sum(row)) for c in row), 2*len(row)*sum(row)))
            tv = max(tvs)
            require(tvs[0] == tv)
            fg, bg = ((grey, '#EDF0EF') if not tv else (teal, mint)
                      if tv < F(1, 4) else (blue, pale) if tv <= F(1, 3) else (gold, sand))
            rect(x-38, y-18, 76, 37, bg, 4)
            center(x, y+6, tv, 18, fg, 650)
    line(606, 151, 606, 479)
    text(630, 167, 'THE NEXT TRIT', 14, teal, 700, sp=1)
    text(630, 205, 'First trit', 16, grey, 600)
    for j, label in enumerate(['0', '1', '2', 'TV']):
        center(740+65*j, 205, label, 16, grey, 600)
    for b in range(3):
        y = 246+60*b
        counts = [sum(hist[i] for i in range(b+3*j, 45, 9)) for j in range(3)]
        law = [F(c, sum(counts)) for c in counts]
        tv = sum(abs(x-F(1, 3)) for x in law)/2
        require(tv == (F(1, 6) if b == 0 else 0))
        center(659, y+6, b, 18, grey, 600)
        for j, v in enumerate(law + [tv]):
            x = 740+65*j
            fg, bg = (violet, lilac) if j == 3 else (gold, sand) if v > F(1, 3) else (teal, mint)
            rect(x-30, y-20, 60, 42, bg, 5)
            center(x, y+6, v, 18, fg, 650)
    text(629, 435, 'A nonzero first trit fixes the valuation.', 17, navy, 530)
    text(629, 460, 'The next trit is then uniform.', 17, navy, 530)
    finish('Only nested moduli are compared. Reading all the way from 1 to 45 gives a distance of 17/45.')


if __name__ == '__main__':
    budgets()
    nested_table()
    verify()
