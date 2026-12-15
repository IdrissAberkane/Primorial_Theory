"""Recompute the thirteen Chapter 27 VII–IX illustrations. Use --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, gcd, log, log2

from ch04_geometry import (paper, teal, grey, navy, mint, blue, pale, gold, sand,
                           rule, violet, rect, text, line, dot, center, right, require)
from ch26_window import curve, xy
from ch27_costs import head, finish, fog
from ch27_readings import M, V, v, w, qs


def repetition():
    head(19, 'One success or every success?',
         'On one draw the chance of reading index 2 is 4/15. Repeat the first-nonzero reading independently.',
         'The probability of at least one success increases to one. The probability of success every time '
         'decreases to zero. At three draws the two probabilities are 2044/3375 and 64/3375.')
    u = w[2]
    single = [1-(1-u)**r for r in range(1, 9)]
    every = [u**r for r in range(1, 9)]
    counts = Counter(sum(i < 4 for i in row) for row in product(range(15), repeat=3))
    require(u == F(4, 15) and single[2] == 1-F(counts[0], 3375) == F(2044, 3375))
    require(every[2] == F(counts[3], 3375) == F(64, 3375))
    x = lambda i: 112+68*i
    y = lambda p: xy(420-225*p)
    rect(x(2)-28, 186, 56, 273, fog, 5)
    for i in range(5):
        h = F(i, 4)
        line(86, y(h), 616, y(h), grey if not i else rule)
        right(70, y(h)+5, str(h), 17, grey)
    for i in range(8):
        center(x(i), 449, i+1, 17, navy, 700 if i == 2 else 500)
    for data, col, start, label in ((single, teal, 110, 'At least once'), (every, blue, 398, 'Every time')):
        line(start, 162, start+28, 162, col, 3)
        dot(start+14, 162, 5, col)
        text(start+40, 168, label, 19, col, 650)
        curve(((x(i), y(p)) for i, p in enumerate(data)), col, 2.5)
        for i, p in enumerate(data):
            dot(x(i), y(p), 6 if i == 2 else 4.5, col)
    dot(x(0), y(u), 6, navy)
    center(350, 479, 'Number of draws', 17, navy, 600)
    line(646, 155, 646, 475)
    text(675, 185, 'Three draws', 22, navy, 700)
    for i, (val, label, col) in enumerate(((single[2], '1 − (11/15)³', teal), (every[2], '(4/15)³', blue))):
        h = 241+126*i
        text(677, h, label, 22, col, 650)
        text(677, h+35, f'= {val}', 23, col, 700)
        text(677, h+65, f'≈ {float(val):.3%}', 18, grey)
    finish(19, 'The same single draw answers both questions. A longer list separates their probabilities.')


def digits():
    head(20, 'Two independent readings from one integer',
         'Choose uniformly modulo 225. At each prime read the low digit first, then the high digit.',
         'For integer 129, the two digits at prime 3 are 0 and 1, and those at prime 5 are 4 and 0. '
         'The first nonzero is at index 2 in column one and index 1 in column two. '
         'After assigning unresolved readings to index 1, each column has counts 11 and 4 out of 15.')
    def grid(n):
        return tuple((n % q, n//q % q) for q in qs[:2])
    def read(col):
        return next((j for j, a in enumerate(col, 1) if a), 1)
    pairs = Counter(tuple(map(read, zip(*grid(n)))) for n in range(225))
    require(len({grid(n) for n in range(225)}) == 225)
    require(pairs == {(1, 1):121, (1, 2):44, (2, 1):44, (2, 2):16})
    sample = grid(129)
    require(sample == ((0, 1), (4, 0)))
    text(47, 171, '129 modulo 225', 21, navy, 700)
    for i, label in enumerate(('Low digit', 'High digit')):
        center(279+i*137, 213, label, 18, grey, 650)
    for i, (q, row) in enumerate(zip(qs, sample)):
        y = 257+67*i
        text(47, y+6, f'129 mod {q*q} = {129%(q*q)}', 18, navy, 550)
        for j, a in enumerate(row):
            x = 279+j*137
            col, bg = ((teal, mint) if i else (blue, pale)) if a else (grey, fog)
            rect(x-63, y-28, 126, 56, bg, 4)
            center(x, y+8, a, 25, col, 700)
    line(46, 376, 484, 376)
    text(47, 419, 'Index returned', 18, navy, 650)
    for j, col in enumerate(zip(*sample)):
        center(279+j*137, 421, read(col), 25, (teal, blue)[j], 700)
    line(510, 155, 510, 475)
    text(541, 171, 'Each column has 15 possibilities', 21, navy, 700)
    for i, (label, n, col) in enumerate((('Stops at 3', 10, blue), ('Stops at 5', 4, teal),
                                         ('Both digits zero', 1, gold))):
        y = 213+i*38
        rect(544, y-13, 15, 15, col, 2)
        text(571, y, label, 18, navy)
        right(933, y, n, 19, col, 700)
    for j in range(15):
        rect(543+26*j, 310, 23, 36, blue if j < 10 else teal if j < 14 else gold, 2)
        rect(543+26*j, 398, 23, 36, blue if j < 10 or j == 14 else teal, 2)
    center(737, 378, 'Send the all-zero column to index 1', 17, grey, 550)
    center(664, 466, '11 at index 1', 18, blue, 700)
    center(853, 466, '4 at index 2', 18, teal, 700)
    finish(20, 'Each ordered pair of columns occurs exactly once. Sixteen of the 225 integers return index 2 twice.')


def fallback():
    head(21, 'How much can the fallback change a probability?',
         'Two readings use 15 addresses each. Put the unresolved address last on both axes.',
         'A 15 by 15 square has 196 cells in which both readings stop. Each of the last row and column has '
         '15 cells. Their common corner counts once, giving 29 of 225 cells affected by the fallback.')
    counts = Counter()
    for i, j in product(range(15), repeat=2):
        hit = (i == 14)+(j == 14)
        counts[hit] += 1
        rect(92+19*j, 179+19*i, 17, 17, (mint, blue, gold)[hit], 1)
    require(counts == {0:196, 1:28, 2:1})
    require(F(counts[1]+counts[2], 225) == 1-(1-F(1, 15))**2 == F(29, 225))
    center(234, 165, 'Second reading', 17, grey, 650)
    text(43, 307, 'First', 17, grey, 650)
    text(43, 330, 'draw', 17, grey, 650)
    line(421, 155, 421, 475)
    text(454, 179, 'Of the 225 ordered pairs', 22, navy, 700)
    for i, label in enumerate(('Both stop', 'One is unresolved', 'Both are unresolved')):
        y = 218+37*i
        rect(457, y-15, 18, 18, (mint, blue, gold)[i], 1)
        text(489, y, label, 19, navy)
        right(925, y, counts[i], 20, (teal, blue, gold)[i], 700)
    line(454, 318, 933, 318)
    text(454, 359, 'Probability of any fallback', 19, grey, 600)
    text(454, 399, '1 − (14/15)² = 29/225', 26, navy, 700)
    text(454, 453, 'The sum 2/15 counts the corner twice.', 18, gold, 600)
    finish(21, 'The event that at least one true index exceeds 2 loses all 29 cells. No test can lose more.')


def shared():
    head(22, 'One witness list for two outer choices',
         'For x = 1 and x = 2, the test asks for y = x. Both choices consult the same two independent draws of y.',
         'Rows and columns distinguish 1, 2 and later values. The shared list covers both choices '
         'only on the two off-diagonal cells of weight 40/225 each. Giving each choice a fresh '
         'two-entry list changes the success probability from 16/45 to 832/2025.')
    weights = [w[1], w[2], F(1, M[2])]
    require(sum(weights) == 1)
    shared_p = 2*weights[0]*weights[1]
    fresh_p = (1-(1-w[1])**2)*(1-(1-w[2])**2)
    require(shared_p == F(16, 45) and fresh_p == F(832, 2025))
    center(316, 167, 'Second draw', 18, navy, 650)
    text(45, 205, 'First draw', 18, navy, 650)
    for i, lab in enumerate(('1', '2', '> 2')):
        center(196+120*i, 205, lab, 18, grey, 650)
        center(83, 257+76*i, lab, 18, grey, 650)
    for i, j in product(range(3), repeat=2):
        hit = {i, j} == {0, 1}
        x, y = 196+120*j, 250+76*i
        n = weights[i]*weights[j]*225
        require(n.denominator == 1)
        rect(x-57, y-34, 114, 68, teal if hit else fog, 4)
        center(x, y+8, n, 22, paper if hit else navy, 700 if hit else 500)
    center(277, 470, 'Weights in units of 1/225', 17, grey, 600)
    line(528, 155, 528, 475)
    text(560, 183, 'Shared list', 22, teal, 700)
    text(560, 219, 'Only (1, 2) and (2, 1) work.', 18, navy)
    text(560, 261, f'(40 + 40)/225 = {shared_p}', 22, teal, 700)
    line(560, 295, 949, 295)
    text(560, 339, 'A fresh list for each x', 22, blue, 700)
    text(560, 375, 'The two tests are then independent.', 18, navy)
    text(560, 417, '(8/9) × (104/225)', 21, blue, 650)
    text(560, 454, f'= {fresh_p}', 22, blue, 700)
    finish(22, 'Sharing the list keeps both tests on one grid. A second list changes the finite experiment.')


def names():
    head(23, 'Two names can lead to the same object',
         'Each tile carries 1/15 of the first-nonzero law. The tail after the first two names fills one tile.',
         'Index 1 has weight ten fifteenths, index 2 has four fifteenths, and later names have one fifteenth. '
         'Assigning the first two names to the same object increases its mass from two thirds to fourteen fifteenths.')
    units = [15*w[1], 15*w[2], F(15, M[2])]
    require(units == [10, 4, 1] and sum(units) == 15)
    for left, n, title, col in ((0, 10, 'Name 1', teal), (10, 4, 'Name 2', blue), (14, 1, 'Tail', grey)):
        x = 66+57*left
        center(x+57*n/2-2, 174, title, 18, col, 650)
        line(x, 188, x+57*n-5, 188, col, 2)
    for i, (label, n) in enumerate((('Only name 1 denotes A', 10), ('Names 1 and 2 both denote A', 14))):
        y = 204+153*i
        for j in range(15):
            x = 66+57*j
            col = teal if j < n else blue if j < 14 else grey
            rect(x, y, 52, 48, col, 3)
            center(x+26, y+32, 'A' if j < n else 'B' if j < 14 else '…', 22, paper, 700)
        text(66, y+85, label, 19, navy, 550)
        right(914, y+86, f'Mass of A   {F(n, 15)}', 22, teal, 700)
    line(66, 323, 914, 323)
    finish(23, 'In both listings later names reach every other object. Repetition changes the mass of A by 4/15.')


def maximum():
    head(24, 'The same comparison gives opposite limits',
         'Use the first-nonzero law. Each entry gives the chance that max y > max x for list lengths a and b.',
         'Read each row to the right as b grows to obtain limit one. Read a column downwards as a grows '
         'to obtain limit zero. At a and b both one the probability is about 0.24055. At a and b both 105 '
         'it is about 0.28045. Ties are excluded.')
    sizes = [1, 3, 15, 105]
    H = [1-F(1, m) for m in M[:12]]
    require(M[11] == 3710369067405)
    def rounded(a, b):
        # The omitted positive terms require the maximum y to exceed index 11.
        lo = sum(x**a*(y**b-x**b) for x, y in zip(H, H[1:]))
        hi = lo + 1-H[-1]**b
        n = round(lo*100000)
        require(0 < lo < hi < 1 and hi-lo <= F(b, M[11]))
        require(n-F(1, 2) < lo*100000 and hi*100000 < n+F(1, 2))
        return n
    values = [[rounded(a, b) for b in sizes] for a in sizes]
    require(values == [[24055, 52063, 84483, 97012], [13475, 30967, 65033, 91549],
                       [2927, 8238, 29976, 68952], [401, 1191, 5646, 28045]])
    center(364, 165, 'Length b of the y list', 18, teal, 650)
    center(72, 200, 'a', 19, blue, 700)
    for j, b in enumerate(sizes):
        center(178+124*j, 200, b, 18, teal, 650)
    for i, a in enumerate(sizes):
        y = 243+66*i
        center(72, y+7, a, 18, blue, 650)
        for j, n in enumerate(values[i]):
            x = 178+124*j
            col, bg = ((paper, teal) if n >= 75000 else (teal, mint) if n >= 50000
                       else (navy, fog) if n >= 20000 else (blue, pale) if n >= 5000 else (paper, blue))
            rect(x-59, y-30, 118, 60, bg, 4)
            center(x, y+7, f'0.{n:05d}', 19, col, 650)
    line(640, 155, 640, 472)
    for i, (label, left, limit, col) in enumerate((('Along a row', 'Fix a and let b grow.', 1, teal),
                                                  ('Down a column', 'Fix b and let a grow.', 0, blue))):
        y = 185+165*i
        text(674, y, label, 21, col, 700)
        text(674, y+37, left, 18, navy)
        text(674, y+79, f'Limit   {limit}', 25, col, 700)
    line(674, 302, 942, 302)
    finish(24, 'The entries are rounded to five places. Increasing both lengths together leaves ties in the comparison.')


def diagonal():
    head(25, 'Equal list lengths and the chance of a strict win',
         'Let r grow with the odd primorial. The horizontal axis gives their limiting ratio c > 0.',
         'For the first nonzero the limiting chance that the second maximum is larger is '
         'exp of minus c times one minus exp of minus c. The peak is one quarter at the natural logarithm of two. '
         'The first-zero chance tends to one half.')
    x = lambda c: xy(92+206*c)
    y = lambda p: xy(422-455*p)
    def f(c):
        return exp(-c)*(1-exp(-c))
    require(f(log(2)) == .25 and all(0 <= f(i/100) <= .25 for i in range(401)))
    for i in range(5):
        h = F(i, 8)
        line(x(0), y(h), x(4), y(h), grey if not i else rule)
        right(76, y(h)+6, h, 17, grey)
    for c in range(5):
        line(x(c), y(0), x(c), y(0)+7, grey)
        center(x(c), 454, c, 17, grey)
    line(x(0), y(.5), x(4), y(.5), blue, 3)
    text(90, 173, 'First zero  ·  1/2', 19, blue, 700)
    line(x(log(2)), y(.25), x(log(2)), y(0), gold, 1.5, '5 4')
    center(x(log(2)), 454, 'log 2', 17, gold, 650)
    curve(((x(i/100), y(f(i/100))) for i in range(401)), teal, 4)
    for p, col in ((0, teal), (.5, blue)):
        dot(x(0), y(p), 6, col)
        dot(x(0), y(p), 3.5, paper)
    dot(x(log(2)), y(.25), 6, gold)
    center(x(log(2)), 283, 'Maximum  1/4', 19, gold, 700)
    text(490, 269, 'First nonzero', 20, teal, 700)
    text(490, 300, 'exp(−c) × (1 − exp(−c))', 19, teal, 600)
    center(500, 481, 'Limiting ratio c of list length to odd primorial', 17, navy, 600)
    finish(25, 'For the first nonzero, every value from 0 to 1/4 occurs as a subsequential limit.')


def twins():
    head(26, 'The cost of missing every twin start',
         'With x = 1, a draw succeeds if its index y exceeds 1 and both y and y + 2 are prime.',
         'The two successful indices through five are 3 and 5. Their first-nonzero weights total 58/1001. '
         'Even assigning all later weight to success gives at most 67/1155. The rejection cost of ten '
         'independent trials lies between 0.861 and 0.863 bits.')
    prime = lambda n: n >= 2 and all(n%d for d in range(2, n))
    starts = [i for i in range(2, 6) if prime(i) and prime(i+2)]
    lo = sum(w[i] for i in starts)
    hi = lo + F(1, M[5])
    require(starts == [3, 5] and lo == F(58, 1001) and hi == F(67, 1155))
    # Bound -10 log2(1-u) strictly using rational powers with integer exponents.
    require((1-lo)**10000 < F(1, 2**861) and (1-hi)**10000 > F(1, 2**863))
    for j, (label, val) in enumerate((('1', w[1]), ('2', w[2]), ('3', w[3]),
                                      ('4', w[4]), ('5', w[5]), ('> 5', F(1, M[5])))):
        x = 119+152*j
        col, bg = (teal, mint) if j+1 in starts else (blue, pale) if j == 5 else (grey, fog)
        rect(x-73, 158, 146, 117, bg, 4)
        center(x, 189, f'y = {label}' if j < 5 else 'y > 5', 19, col, 650)
        center(x, 222, val, 20, col, 700)
        center(x, 254, 'Pass' if j+1 in starts else 'Unread' if j == 5 else 'Fail', 17, col, 500)
    text(52, 321, 'Mass of successes through 5', 18, teal, 600)
    text(52, 362, f'{w[3]} + {w[5]} = {lo}', 21, teal, 700)
    line(485, 303, 485, 379)
    text(519, 321, 'Including the entire unread tail', 18, blue, 600)
    text(519, 362, f'{lo} + 1/{M[5]} = {hi}', 21, blue, 700)
    line(45, 404, 953, 404)
    center(500, 457, 'Ten draws   ·   0.861 < rejection cost in bits < 0.863', 22, navy, 700)
    finish(26, 'At this fixed threshold a witness already exists. The cost of missing every witness grows linearly with r.')


def admissibility():
    head(27, 'A change of one bit for each answer',
         'Two presentations of the same yes-or-no test give opposite weights to the two answers.',
         'The yes share falls from two thirds to one third, raising the price by one bit. '
         'The no share doubles, lowering the price by one bit. '
         'Checking both outcomes gives the multiplicative comparison on every event of this binary test.')
    u, new = F(2, 3), F(1, 3)
    require(u/new == (1-new)/(1-u) == 2)
    for i, (name, p) in enumerate((('Original', u), ('Recoded', new))):
        y = 181+82*i
        text(47, y+7, name, 19, navy, 650)
        for j in range(3):
            rect(194+j*248, y-27, 245, 54, teal if j < p*3 else blue, 3)
            center(316+j*248, y+7, 'Yes' if j < p*3 else 'No', 19, paper, 650)
    line(48, 320, 934, 320)
    for x, name in ((98, 'Answer'), (303, 'Mass ratio'), (567, 'Cost in bits'), (849, 'Change')):
        center(x, 355, name, 18, grey, 650)
    for i, (name, p, q, col) in enumerate((('Yes', u, new, teal), ('No', 1-u, 1-new, blue))):
        y = 405+i*53
        center(98, y, name, 20, col, 700)
        center(303, y, f'({q}) / ({p}) = {q/p}', 19, navy, 500)
        center(567, y, f'{-log2(p):.3f}   →   {-log2(q):.3f}', 19, navy, 500)
        center(849, y, '+1 bit' if i == 0 else '−1 bit', 20, col, 700)
    finish(27, 'Halving the mass adds a bit. Doubling it saves a bit. The two displayed prices are rounded to three places.')


def products():
    head(28, 'How independent repetitions multiply the gap',
         'Require yes on every draw. On one draw the original mass is 2/3 and the recoded mass is 1/3.',
         'One, two, three, four, five and six independent draws give gaps of one through six bits. '
         'At four draws the original and recoded masses are 16/81 and 1/81. '
         'A cap fixed at one bit is exceeded from the second draw on.')
    old, new = F(2, 3), F(1, 3)
    x = lambda r: 65+78*r
    y = lambda p: 420-37*p
    text(55, 169, 'Price gap in bits', 19, navy, 650)
    for i in [0, 1, 2, 4, 6]:
        right(81, y(i)+6, i, 17, grey)
        line(95, y(i), 585, y(i), grey if not i else rule)
    for r in range(1, 7):
        gap = log2(old**r/new**r)
        require(old**r/new**r == 2**r and gap == r)
        rect(x(r)-19, y(r), 38, y(0)-y(r), teal if r == 4 else blue, 2)
        center(x(r), 448, r, 17, navy, 600)
    line(95, y(1), 585, y(1), gold, 2.5, '7 5')
    center(342, 480, 'Number of draws', 17, navy, 600)
    line(614, 155, 614, 475)
    text(645, 182, 'Four draws', 22, teal, 700)
    for i, (label, p) in enumerate((('Original', old), ('Recoded', new))):
        h = 227+44*i
        text(645, h, label, 18, navy)
        right(949, h, f'({p})⁴ = {p**4}', 19, navy, 650)
    text(645, 321, 'Mass ratio   16', 21, teal, 700)
    text(645, 356, 'Price gap   4 bits', 21, teal, 700)
    line(646, 401, 695, 401, gold, 2.5, '7 5')
    text(706, 407, 'Fixed cap of 1 bit', 18, gold, 650)
    text(645, 453, 'The gap grows by one bit per draw.', 16, grey)
    finish(28, 'A uniform bound over all repetitions forces the two one-draw masses to agree.')


def adjacent():
    head(29, 'The price of exchanging neighbouring names',
         'For each pair of successive indices, divide the weight of the earlier name by that of the later one.',
         'The first ratio equals five halves for both readings. At the second pair the first-nonzero '
         'ratio is 14/3 and the first-zero ratio is 7/4. The first-nonzero ratio exceeds the earlier prime '
         'minus one for every pair.')
    require(w[1]/w[2] == v[1]/v[2] == F(5, 2))
    require(w[2]/w[3] == F(14, 3) and v[2]/v[3] == F(7, 4))
    x = lambda a: xy(273+28*a)
    for j in range(0, 21, 5):
        line(x(j), 196, x(j), 202, grey)
        center(x(j), 191, j, 16, grey)
    for i, (name, col, start) in enumerate((('First zero', blue, 336), ('First nonzero', teal, 566))):
        dot(start, 157, 6, col)
        text(start+16, 164, name, 18, col, 650)
    text(49, 191, 'Indices', 17, grey, 650)
    center(187, 191, 'Primes', 17, grey, 650)
    for i in range(7):
        j = i+1
        q, r = qs[i:i+2]
        a, b = v[j]/v[j+1], w[j]/w[j+1]
        require(a == F(r, q-1) and b == F((q-1)*r, r-1) > q-1)
        h = 218+39*i
        text(53, h+6, f'{j}, {j+1}', 17, navy, 550)
        center(187, h+6, f'{q}, {r}', 17, grey, 550)
        if i:
            line(x(a), h, x(b), h, rule, 3)
            dot(x(a), h, 5, blue)
            dot(x(b), h, 5, teal)
            text(x(b)+14, h+6, b, 17, teal, 650)
        else:
            dot(x(a), h, 8, teal)
            dot(x(a), h, 5, paper)
            dot(x(a), h, 3.5, blue)
            text(x(a)+18, h+6, 'Both ratios are 5/2', 17, navy, 650)
    finish(29, 'For the first nonzero, a late swap can change a singleton price by arbitrarily many bits.')


def tails():
    head(30, 'The growing gap between the two tail prices',
         'A reading continues beyond k primes if no stopping digit has appeared. Compare the costs in bits.',
         'Among 105 addresses, 48 units continue under the first-zero reading. Only zero continues under '
         'the first-nonzero reading. Their price gap is about 5.585 bits. The gap at each stage equals '
         'the base-two logarithm of the number of units.')
    require(M[3] == 105)
    text(47, 171, 'Three primes   ·   105 addresses', 20, navy, 700)
    for i in range(M[3]):
        col = blue if i == 0 else teal if gcd(i, M[3]) == 1 else fog
        rect(48+25*(i%15), 196+25*(i//15), 22, 22, col, 2)
    units = sum(gcd(i, M[3]) == 1 for i in range(M[3]))
    require(units == 48)
    for j, (name, n, col) in enumerate((('First zero', units, teal), ('First nonzero', 1, blue))):
        h = 409+36*j
        rect(48, h-15, 17, 17, col, 2)
        text(78, h, name, 18, navy, 600)
        right(417, h, f'{n} continue' if n > 1 else '1 continues', 18, col, 700)
    line(456, 154, 456, 475)
    text(492, 171, 'Price gap in bits', 20, navy, 700)
    x = lambda k: 518+k*50
    y = lambda p: xy(418-8*p)
    for tick in range(0, 29, 7):
        right(526, y(tick)+6, tick, 16, grey)
        line(537, y(tick), 950, y(tick), rule if tick else grey)
    count = 1
    for k in range(1, 9):
        count *= qs[k-1]-1
        require(V[k]*M[k] == count)
        val = log2(count)
        require(0 < val < 28)
        rect(x(k)-13, y(val), 26, xy(y(0)-y(val)), gold if k == 3 else teal, 2)
        center(x(k), 442, k, 16, grey)
    center(x(3), y(log2(units))-19, f'{log2(units):.3f}', 18, gold, 700)
    center(741, 474, 'Number k of primes read', 17, navy, 600)
    finish(30, 'The first-nonzero tail costs log₂ 48 more bits at k = 3. Each new prime q adds log₂(q − 1) to the gap.')


def symmetry():
    head(31, 'When symmetry determines the experiment',
         'Transitivity forces equal point masses. Can those masses add up to one?',
         'The six uniform residues reduce in pairs to the three residues modulo three, each with mass one third. '
         'On the infinite integer line, translation invariance would give every point the same mass. '
         'Any positive value gives unbounded finite sums. Zero gives total mass zero by countable additivity.')
    for m in (3, 6):
        require(all({(j+d)%m for d in range(m)} == set(range(m)) for j in range(m)))
    center(262, 174, 'Reduction from 6 to 3', 21, teal, 700)
    for j in range(3):
        x = 120+j*143
        fibre = [d for d in range(6) if d%3 == j]
        require(fibre == [j, j+3] and F(len(fibre), 6) == F(1, 3))
        for t, d in enumerate(fibre):
            a = x-28+56*t
            line(a, 243, x, 318, teal, 2)
            dot(a, 235, 22, mint)
            center(a, 242, d, 19, teal, 700)
        dot(x, 324, 25, teal)
        center(x, 331, j, 20, paper, 700)
        center(x, 383, '2/6 = 1/3', 18, teal, 650)
    center(263, 450, 'Each pair has the same total mass.', 18, navy, 600)
    line(491, 155, 491, 475)
    center(730, 174, 'Translations on the integers', 21, blue, 700)
    line(566, 235, 894, 235, blue, 2)
    for x in (537, 924):
        center(x, 238, '…', 22, blue, 700)
    for d in range(-2, 3):
        x = 730+76*d
        dot(x, 235, 22, pale)
        center(x, 242, str(d).replace('-', '−'), 19, blue, 700)
        center(x, 289, 'p', 19, blue, 650)
    center(730, 346, 'Any n points have mass n × p.', 19, navy, 650)
    text(534, 404, 'If p > 0, some finite sum exceeds 1.', 18, navy)
    text(534, 450, 'If p = 0, the entire line has mass 0.', 18, navy)
    finish(31, 'No countably additive probability on the integers is invariant under every shift.')


if __name__ == '__main__':
    repetition()
    digits()
    fallback()
    shared()
    names()
    maximum()
    diagonal()
    twins()
    admissibility()
    products()
    adjacent()
    tails()
    symmetry()
    print('CH27 VII–IX | Thirteen figures verified for shared lists, limit order and recoding costs.')
