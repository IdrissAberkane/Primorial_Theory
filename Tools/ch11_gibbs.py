"""The small reduced ACV ensemble and the exact rank threshold."""
from fractions import Fraction as F
import sys
from ch11_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch11_gibbs import box, moments, predicted, feature_rank


def small():
    rows = sorted(box(2, 2), key=lambda row: (row[2], row[3]))
    mu, cov = moments(rows, F(1), F(1), F(1), 0)
    require(len(rows) == 6 and cov[0][1] == F(5, 18))
    head(1, 'Six addresses determine the first responses',
         'Start at 1. Allow up to two X moves and up to two V moves. Count the empty word once.',
         'The six endpoints are 1, 5, 21, 3, 13 and 17. The matrix gives the covariance of '
         'the counts of horizontal, vertical and C moves, multiplied by 36.')
    text(40, 166, 'ALL ENDPOINTS', 14, teal, 700, sp=1)
    text(553, 166, '36 × COVARIANCE', 14, teal, 700, sp=1)
    line(526, 151, 526, 482)
    cols = (84, 174, 259, 351, 411, 471)
    for x, label in zip(cols, ('Word', 'y', '3y + 1', 'k', 'v', 'c')):
        center(x, 201, label, 17, grey, 600)
    line(40, 211, 500, 211)
    for j, (w, y, k, v, c) in enumerate(rows):
        yy = 232 + j*36
        if j == 5:
            rect(40, yy-16, 460, 32, mint, 4)
        for i, (x, label) in enumerate(zip(cols, (w or 'Empty', y, 3*y+1, k, v, c))):
            center(x, yy+6, label, 17, navy if i < 3 else teal, 600 if i == 0 else 500)
    line(40, 433, 500, 433)
    text(44, 467, 'Means under equal counts', 17, navy, 600)
    for x, val in zip(cols[3:], mu[:3]):
        center(x, 467, str(val), 17, teal, 700)
    for i, label in enumerate(('k', 'v', 'c')):
        center(668+112*i, 201, label, 18, grey, 600)
        center(574, 251+72*i, label, 18, grey, 600)
        for j in range(3):
            val = 36*cov[i][j]
            require(val.denominator == 1)
            bg = teal if i == j else blue if val == 10 else pale
            rect(614+112*j, 211+72*i, 108, 68, bg, 4)
            center(668+112*j, 254+72*i, int(val), 23,
                   paper if bg != pale else navy, 700)
    center(754, 450, 'A higher V price lowers the mean X count.', 16, navy, 500)
    center(754, 475, 'Initial slope    −10/36 = −5/18', 17, blue, 700)
    finish('The position of 17 fixes its own response. The derivative of its log probability in the V price is −2/3.')


def ranks():
    head(2, 'When can we recover all four prices?',
         'The covariance rank is the number of independent prices visible in the mean vector.',
         'The minimum full-rank pairs of X and V ceilings are (3, 2), (2, 3) and (1, 4). '
         'Each includes two launches of one X type with unequal physical ratios.')
    text(40, 165, 'RANK BY BUDGET', 14, teal, 700, sp=1)
    text(551, 165, 'FIRST FULL-RANK BOXES', 14, gold, 700, sp=1)
    line(521, 151, 521, 481)
    center(285, 193, 'X ceiling K', 16, navy, 600)
    text(40, 219, 'V cap', 16, navy, 600)
    for k in range(6):
        center(131+k*62, 219, k, 16, grey, 600)
    first = []
    for b in range(6):
        y = 247+b*42
        center(64, y+6, b, 17, grey, 600)
        for k in range(6):
            r = feature_rank(list(box(k, b)))
            require(r == predicted(k, b))
            decisive = r == 4 and k+b == 5
            if decisive:
                first.append((k, b))
            bg = gold if decisive else ('#EBEEEF', '#DAE4EE', pale, mint, teal)[r]
            fg = paper if r == 4 else (grey, navy, blue, teal)[r]
            x = 131+k*62
            rect(x-29, y-19, 58, 38, bg, 4)
            center(x, y+7, r, 19, fg, 700)
    require(first == [(3, 2), (2, 3), (1, 4)])
    est = {w: 3*x+1 for w, x, *_ in box(3, 4)}
    for j, ((k, b), (a, c)) in enumerate(zip(first, (('VA', 'VAVCA'),
                                                    ('VAVC', 'VVVC'),
                                                    ('VA', 'VVVVA')))):
        lhs, rhs = [est[w] for w in (a, c)]
        den, other = [est[w[:-1]] for w in (a, c)]
        require(lhs*other != rhs*den and a[-1] == c[-1])
        y = 204 + 98*j
        rect(551, y-18, 82, 31, sand, 4)
        center(592, y+4, f'({k}, {b})', 18, gold, 700)
        text(651, y+4, f'{a}   and   {c}', 18, navy, 600)
        text(556, y+44, f'{a[-1]} ratios', 16, grey, 500)
        text(651, y+44, f'{lhs} / {den}    ≠    {rhs} / {other}', 19, teal, 600)
        if j < 2:
            line(551, y+64, 949, y+64)
    finish('Full rank first occurs with five moves of combined allowance. The prices track k, v, c and log(3y + 1).')


if __name__ == '__main__':
    small()
    ranks()
    verify()
    print('PASS | six endpoint responses, nine covariance entries and 36 exact ranks')
