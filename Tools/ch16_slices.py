"""Reproduce the two conditional census tables of Chapter 16."""
from itertools import product
from ch16_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, blue, pale, violet, lilac, gold, sand, mint, paper, rule


def complete():
    head(9, 'Uniform margins, restricted slices',
         'Each of the 144 pairs gives a row b = u + v and a column x = u + 5v modulo 12.',
         'All margins are twelve. Every row occupies three cells of multiplicity four. Row two reaches 2, 6 and 10.')
    table = [[0]*12 for _ in range(12)]
    for u, v in product(range(12), repeat=2):
        table[(u+v) % 12][(u+5*v) % 12] += 1
    center(52, 164, 'b', 15, grey, 700)
    for x in range(12):
        center(92+40*x, 164, x, 15, grey, 600)
    for b, row in enumerate(table):
        y = 185+25*b
        if b == 2:
            rect(33, y-12, 521, 24, sand, 5)
        center(52, y+5, b, 15, gold if b == 2 else grey, 700)
        for x, v in enumerate(row):
            require(v == 4*((x-b) % 4 == 0))
            c = gold if b == 2 else teal
            rect(74+40*x, y-10, 36, 20, c if v else (paper if b == 2 else pale), 3)
            if v:
                center(92+40*x, y+5, 4, 14, paper, 700)
    line(587, 163, 587, 468)
    text(622, 188, 'OUTPUT COLUMNS   /   x', 14, grey, 700, sp=1.3)
    text(622, 234, 'x − b = 4v', 30, navy, 700)
    text(622, 271, 'Each row selects one class mod 4.', 18, navy)
    text(622, 319, 'ROW   /   b = 2', 14, gold, 700, sp=1.3)
    for i, x in enumerate([2, 6, 10]):
        rect(622+109*i, 341, 88, 59, sand, 6)
        center(666+109*i, 380, x, 26, gold, 700)
    text(622, 443, '3 columns × 4 visits = 12', 21, navy, 600)
    finish('The two marginal laws are uniform. Conditioning on a row reduces the output from 12 cells to 3.')


def truncated():
    head(10, 'The exact cost of a missing cell',
         'The box has lengths 3, 3 and 4. Count b = u + w against x = v + 2w modulo 5.',
         'A grid of five rows of counts. The only hole lies in row zero and column four. The squared count excess is two.')
    table = [[0]*5 for _ in range(5)]
    for u, v, w in product(range(3), range(3), range(4)):
        table[(u+w) % 5][(v+2*w) % 5] += 1
    for i, name in enumerate(['b', '0', '1', '2', '3', '4', 'Total', 'Excess']):
        center(56+68*i, 174, name, 15, grey, 700)
    for b, row in enumerate(table):
        y = 214+55*b
        center(56, y+6, b, 17, gold if not b else navy, 700)
        for x, k in enumerate(row):
            fg, bg = [(gold, sand), (teal, mint), (blue, pale)][k]
            rect(94+x*68, y-22, 60, 44, bg, 5)
            center(124+x*68, y+7, k, 21, fg, 700)
        n = sum(row)
        e = sum(k*k for k in row)-(5+3*(n-5))
        require(e == (2 if not b else 0))
        center(464, y+6, n, 18, navy, 600)
        center(532, y+6, e, 18, gold if e else grey, 700)
    line(592, 158, 592, 465)
    text(622, 179, 'SIX VISITS   /   ROW 0', 14, gold, 700, sp=1.3)
    for y, row, name, c, bg in [(230, [2, 1, 1, 1, 1], 'Balanced', teal, mint),
                                (344, [2, 2, 1, 1, 0], 'One hole', violet, lilac)]:
        text(622, y, name, 19, navy, 600)
        for j, v in enumerate(row):
            rect(622+44*j, y+15, 37, 39, bg, 4)
            center(640+44*j, y+41, v, 18, c, 700)
        text(853, y+42, 'Σ n² = ' + str(sum(k*k for k in row)), 18, c, 600)
    text(622, 451, '10 − 8 = 2', 26, gold, 700)
    finish('Only (0, 4) is absent. Extending the first side from 3 to 4 admits the address (3, 0, 2).')


if __name__ == '__main__':
    complete()
    truncated()
    verify()
