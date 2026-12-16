"""Reproduce Figures 18.15a and 19.1a from the occupied ticks and the two words."""
from fractions import Fraction
import ch18_plate as rows
import ch19_plate as pairs
from ch04_geometry import (blue, center, dot, gold, grey, line, mint, navy, pale,
                           paper, rect, require, ring, rule, sand, teal, text)


def turns():
    rows.head('15a', 'Where the fifth zero comes from',
              'Each digit gives the remainder of n modulo q. The three runs all end at 100.',
              'The runs start at 94, 95 and 93 for q equal to 3, 5 and 7. '
              'The four complete turns give zeros at 96 and 99, at 95 and at 98 respectively. '
              'Only the last tick modulo five gives an extra zero.')
    x = {n: 182 + 87 * (n - 93) for n in range(93, 101)}
    center(81, 173, 'n', 19, grey, 600)
    for n, pos in x.items():
        center(pos, 173, n, 19, gold if n == 100 else navy, 600)
    center(908, 173, 'Zeros', 18, grey, 600)
    line(746, 149, 746, 430, gold, 1.5, '5 5')
    totals = []
    for i, (q, start) in enumerate(((3, 94), (5, 95), (7, 93))):
        y = 225 + i * 84
        center(81, y+7, f'q = {q}', 20, navy, 600)
        for n in range(93, start):
            line(x[n]-9, y, x[n]+9, y, grey, 2)
        require((100-start) % q == 0)
        for first in range(start, 100, q):
            rect(x[first]-38, y-31, q*87-11, 62, pale, 8)
            for n in range(first+1, first+q):
                line(x[n]-44, y-15, x[n]-44, y+15, '#BCCEE4')
        rect(x[100]-38, y-31, 76, 62, sand, 8)
        hits = []
        for n in range(start, 101):
            r = n % q
            colour = gold if n == 100 else blue
            if r == 0:
                hits.append(n)
                dot(x[n], y, 22, gold if n == 100 else teal)
            center(x[n], y+8, r, 23, colour if r else paper, 650)
        totals.append(hits)
        center(908, y+8, '1 + 1' if 100 in hits else len(hits), 23,
               gold if 100 in hits else teal, 650)
    require(totals == [[96, 99], [95, 100], [98]])
    line(50, 463, 68, 463, grey, 2)
    text(82, 469, 'Outside the run', 17, grey, 550)
    rect(269, 452, 49, 22, pale, 4)
    line(293, 456, 293, 470, '#BCCEE4')
    text(330, 469, 'Complete turn', 17, blue, 550)
    dot(520, 463, 11, teal)
    text(543, 469, 'Zero in a full turn', 17, teal, 550)
    rect(747, 452, 28, 22, sand, 4)
    text(787, 469, 'One tick left over', 17, gold, 550)
    rows.finish('Each complete turn contributes one zero. Of the three final ticks, only 100 modulo 5 adds another.')
    rows.verify()


def endpoints():
    parents = (7, 25, 43)
    values = []
    for x in parents:
        a, b = 64*x - 7, 64*x + 11
        require(a % 9 == b % 9 == 0)
        values.extend((a//9, b//9))
    require(values == [49, 51, 177, 179, 305, 307])
    kept = [v for v in values if v < 307]
    counts = [tuple(sum(v % 3 == r for v in group) for r in range(3))
              for group in (values, kept)]
    tv = sum(abs(Fraction(n, len(kept)) - Fraction(1, 3)) for n in counts[1]) / 2
    require(counts == [(2, 2, 2), (2, 1, 2)] and tv == Fraction(2, 15))

    pairs.head('1a', 'A cut through the last pair',
               'Each circle gives its endpoint’s residue modulo 3. Keep only endpoints below 307.',
               'Parents 7, 25 and 43 give the pairs 49 and 51, 177 and 179, 305 and 307. '
               'Their residues modulo three are 1, 0, 0, 2, 2 and 1. Removing 307 leaves '
               'two intact pairs and the single endpoint 305, with counts 2, 1 and 2.')
    for x, label in ((82, 'Parent'), (218, 'CVC'), (464, 'VAVA')):
        center(x, 175, label, 18, navy, 650)
    line(575, 155, 575, 475)
    for x, label in ((647, 'Residue'), (779, 'Before cut'), (906, 'After cut')):
        center(x, 175, label, 18, navy, 650)
    palette = ((teal, mint), (blue, pale), (gold, sand))
    for i, parent in enumerate(parents):
        y = 228 + 84*i
        center(82, y+7, parent, 21, navy, 600)
        line(283, y, 399, y, grey, 1.5, '4 5' if i == 2 else '')
        rect(320, y-15, 42, 30, paper)
        center(341, y+6, '+2', 17, grey, 550)
        for j, x in enumerate((218, 464)):
            v = values[2*i+j]
            colour, tint = palette[v % 3]
            rect(x-65, y-29, 130, 58, tint if v in kept else '#E9ECEC', 7)
            center(x-22, y+8, v, 23, navy if v in kept else grey, 600)
            if v in kept:
                dot(x+34, y, 18, colour)
            else:
                line(x-49, y+12, x+4, y-12, gold, 2.5)
                ring(x+34, y, 17, colour, 2)
            center(x+34, y+6, v % 3, 18, paper if v in kept else colour, 700)
        colour, tint = palette[i]
        dot(647, y, 18, colour)
        center(647, y+6, i, 18, paper, 700)
        for group, x in enumerate((779, 906)):
            n = counts[group][i]
            rect(x-46, y-23, 92, 46, tint, 6)
            center(x, y+8, n, 23, colour, 700)
    center(218, 464, '305 stays', 17, gold, 600)
    center(464, 464, '307 is removed', 17, grey, 600)
    center(647, 464, 'Votes', 17, grey, 600)
    for group, x in enumerate((779, 906)):
        center(x, 464, sum(counts[group]), 20, navy, 650)
    pairs.finish(f'Two pairs survive and 305 stands alone. The five votes give total variation {tv} from uniform modulo 3.')
    pairs.files['CH19-01a.svg'] = pairs.files.pop('CH19-1a.svg')
    pairs.verify()


if __name__ == '__main__':
    turns()
    endpoints()
    print('PASS | Figures 18.15a and 19.1a. Four full turns and a cut through one of three pairs.')
