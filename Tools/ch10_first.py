"""Reproduce the two Chapter 10 equilibrium plates from their populations."""
from collections import Counter
import ch04_geometry as g
from ch04_geometry import (paper, teal, grey, navy, rect, text, line, require,
                           blue, pale, mint, sand, gold, label, center, right, rule)
from ch10_plate import head, finish, verify


def addresses():
    head(1, 'Which observation carries the entropy?',
         'Eight equally likely addresses lead to six integers and three occupied cells modulo 6.',
         'The integer zero occurs twice, as does six. One and seven have the same residue, '
         'as do two and eight. The area of a band measures probability.')
    xs = [0, 0, 6, 6, 1, 7, 2, 8]
    rows = (list(range(1, 9)), xs, [x % 6 for x in xs])
    require([list(Counter(z).values()) for z in rows] == [[1]*8, [2, 2, 1, 1, 1, 1], [4, 2, 2]])
    positions = [66, 415, 764]
    levels = []
    for pos, items, title in zip(positions, rows, ['ADDRESS', 'INTEGER', 'RESIDUE']):
        center(pos+85, 165, title, 15, grey, 700)
        group = Counter(items)
        gap = (262-8*28)/(len(group)-1)
        height = 181
        level = []
        for j, (val, count) in enumerate(group.items()):
            for k in range(count):
                level.append(round(height+k*28, 2))
            height += count*28 + gap
        levels.append(level)
    palette = [(teal, mint), (blue, pale), (gold, sand)]
    for i, x in enumerate(xs):
        c, bg = palette[x % 6]
        for j in range(2):
            a, b = positions[j]+170, positions[j+1]
            y, z = levels[j][i], levels[j+1][i]
            g.s.append(f'<path d="M {a} {y} C {a+85} {y} {b-85} {z} {b} {z} '
                       f'L {b} {z+28} C {b-85} {z+28} {a+85} {y+28} {a} {y+28} Z" '
                       f'fill="{bg}" stroke="{paper}" stroke-width="1"/>')
    for j, (a, items) in enumerate(zip(positions, rows)):
        idx = 0
        for val, n in Counter(items).items():
            c = palette[xs[idx] % 6][0]
            y = levels[j][idx]
            rect(a, y, 170, 28*n, c, 4)
            text(a+20, y+14*n+6, f'a{val}' if j == 0 else str(val), 17, paper, 700)
            right(a+150, y+14*n+6, f'{n}/8', 16, paper)
            idx += n
    for pos, s in zip(positions, ('3 log 2', '(5/2) log 2', '(3/2) log 2')):
        center(pos+85, 479, s, 19, navy, 700)
    finish('Merging repeated integers removes half a bit. Reduction modulo 6 removes one more bit.')


def hidden():
    head(2, 'Uniform margins can conceal a joint defect',
         'Each table counts six observations. Rows show parity and columns show the residue modulo 3.',
         'The left table is a complete period. The right table attains the largest possible '
         'entropy deficit with the same uniform margins. Only the middle column has both parities.')
    for start, xs, title, subtitle, deficit in [
        (46, list(range(6)), 'CRT EQUILIBRIUM', '0, 1, 2, 3, 4, 5', '0'),
        (535, [0, 0, 1, 4, 5, 5], 'LARGEST DEFICIT', '0, 0, 1, 4, 5, 5', '(2/3) log 2')]:
        label(start, 165, title)
        right(start+415, 165, subtitle, 17, grey)
        counts = Counter((x % 2, x % 3) for x in xs)
        for k in range(3):
            col = start+54+95*k
            center(col+45, 205, k, 17, navy, 600)
            tot = sum(counts[i, k] for i in range(2))
            require(tot == 2)
            center(col+45, 396, tot, 19, grey, 600)
        for j in range(2):
            y = 218+76*j
            center(start+17, y+43, j, 17, navy, 600)
            tot = sum(counts[j, k] for k in range(3))
            require(tot == 3)
            center(start+385, y+43, tot, 19, grey, 600)
            for k in range(3):
                n = counts[j, k]
                col = start+54+95*k
                c, bg = [(grey, '#E8EDEE'), (teal, mint), (paper, blue)][n]
                rect(col, y, 90, 71, bg, 5)
                center(col+45, y+45, n, 28, c, 700)
        center(start+385, 205, 'Sum', 15, grey, 500)
        center(start+17, 394, 'Sum', 15, grey, 500)
        center(start+385, 396, 6, 19, navy, 700)
        line(start+350, 184, start+350, 410)
        line(start, 374, start+415, 374)
        rect(start, 427, 415, 49, mint if start == 46 else sand, 5)
        text(start+20, 458, 'Joint deficit', 18, navy, 500)
        right(start+393, 458, deficit, 20, teal if start == 46 else gold, 700)
    line(499, 160, 499, 477)
    finish('On the right, two columns determine parity. The third must split its mass to balance the rows.')


if __name__ == '__main__':
    addresses()
    hidden()
    verify()
    print('PASS | eight addresses, six integers and two joint laws with equal marginals')
