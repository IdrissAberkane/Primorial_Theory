"""Reproduce the two Chapter 24 sieve plates from counts and retained mass."""
from fractions import Fraction as F
from math import gcd
from ch04_geometry import center, blue, pale, ink, gold, sand, rule, dot
from ch24_plate import head, finish, verify, text, line, teal, grey, navy, rect, require


def boundaries():
    head(5, 'How much error can one boundary carry?',
         'Sieve by 2, 3 and 5. Each dot gives the largest signed count deviation at one interval length.',
         'The positive and negative envelopes both reach eight fifths. The shaded comparison uses length six.')
    row = [int(gcd(i, 30) == 1) for i in range(60)]
    for i, sign in enumerate([1, -1]):
        start = 80+472*i
        color = (teal, gold)[i]
        X = lambda n: round(start+13*n, 2)
        Y = lambda t: round(435-134*float(t), 2)
        values = [max(sign*(sum(row[j:j+n])-F(4*n, 15)) for j in range(30)) for n in range(31)]
        points = ([0, 1, 3, 9], [0, 5, 21])[i]
        require(values[points[-1]] == max(values) == F(8, 5))
        text(start-35, 164, ('SURPLUS', 'DEFICIT')[i], 15, color, 700, sp=1)
        text(start+388, 164, ('At six     7/5', 'At six     27/20')[i], 18, navy, 600, 'end')
        for k in range(5):
            y = Y(F(2*k, 5))
            line(start, y, X(30), y)
            text(start-10, y+5, str(F(2*k, 5)), 15, grey, 500, 'end')
        for j in range(0, 31, 6):
            center(X(j), 460, j, 16, grey, 550)
        for t, u in zip(points, points[1:]+[30]):
            a = values[t]
            b = values[u] if u < 30 else a
            for n in range(t, u+1):
                y = (a*(u-n)+b*(n-t))/(u-t)
                require(y >= values[n])
                if n == 6:
                    require(y == [F(7, 5), F(27, 20)][i])
                    line(X(n), Y(y), X(n), Y(0), blue, 1.5, '5 4')
                    dot(X(n), Y(y), 5, blue)
            line(X(t), Y(a), X(u), Y(b), color, 2.8)
        for j, v in enumerate(values):
            dot(X(j), Y(v), 4 if j in points else 3.2, color)
        center(X(15), 486, 'Interval length', 16, ink, 550)
    finish('At length six the blue marks allow a mixture of intervals. A single flat run reaches only 2/5 above or 3/5 below.')


def clips():
    head(6, 'Which votes can be removed?',
         'One full period of 30 positions contains eight survivors. Removing three votes can have opposite effects.',
         'The two curves are the extreme fractions remaining after removing up to 29 votes from a period.')
    text(43, 168, 'THREE DELETIONS', 15, teal, 700, sp=1)
    for i, (count, label, shade) in enumerate([(5, 'Remove three survivors', gold),
                                              (8, 'Remove three failures', teal)]):
        y = 219+142*i
        text(43, y-15, label, 18, navy, 600)
        text(446, y-15, f'{count} / 27', 21, shade, 700, 'end')
        for j in range(27):
            rect(43+44*(j % 9), y+25*(j//9), 39, 20, shade if j < count else rule, 4)
    text(44, 467, 'Coloured cells are surviving votes.', 17, grey, 550)
    line(471, 149, 471, 478)
    text(502, 168, 'EXTREMES AFTER DELETION', 15, teal, 700, sp=1)
    X = lambda n: round(547+13.6*float(n), 2)
    Y = lambda t: round(424-218*float(t), 2)
    for r in [0, F(4, 15), F(1, 2), 1]:
        line(X(0), Y(r), X(29), Y(r), blue if r == F(4, 15) else rule, 1.3,
             '4 4' if r == F(4, 15) else '')
        text(537, Y(r)+5, r, 15, grey, 500, 'end')
    for n in [0, 3, 8, 15, 22, 29]:
        center(X(n), 450, n, 16, grey, 550)
    for i, color in enumerate([gold, teal]):
        for n in range(30):
            y = max(0, F(8-n, 30-n)) if i == 0 else min(1, F(8, 30-n))
            if n:
                line(X(n-1), Y(last), X(n), Y(y), color, 2.5)
            if n == 3:
                dot(X(n), Y(y), 5, color)
            last = y
    text(660, 281, 'Upper', 16, teal, 600)
    text(682, 409, 'Lower', 16, gold, 600)
    center(744, 481, 'Votes removed', 16, ink, 550)
    finish('The dotted line gives the initial share, 4/15. Removing three survivors lowers it by 11/36 of that share.')


if __name__ == '__main__':
    boundaries()
    clips()
    verify()
