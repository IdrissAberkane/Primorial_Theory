"""Reproduce the decision, additive-box and rooted packet plates for Chapter 6.

ACV words execute left to right. All reported endpoints, residues and counts
come from integer computations. Only the clock drawing uses trigonometry.
"""
from collections import Counter
from html import escape
from itertools import product
from math import tau
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, point, ROOT, require)

files = {}


def head(index, title, sub, desc):
    global number
    number = index
    key = f'pt6-{number}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0, 0, 1000, 560, paper)
    text(40, 34, 'PRIMORIAL THEORY     /     BOOK II', 13, teal, 700, sp=1.6)
    text(960, 34, f'CHAPTER 06      ·      FIG. 6.{index}', 13, grey, 600, 'end', 1)
    text(38, 80, title, 33, navy, 700)
    text(40, 112, sub, 18, grey)
    line(40, 133, 960, 133)


def finish(foot):
    line(40, 498, 960, 498)
    text(40, 534, foot, 17, navy, 600)
    g.s.extend(['</g>', '</svg>'])
    val = '\n'.join(g.s) + '\n'
    ET.fromstring(val)
    files[f'CH06-{number:02}.svg'] = val


def run(x, word):
    require(x > 0 and x % 2 == 1)
    for letter in word:
        if letter == 'V':
            x = 4*x+1
        else:
            require(letter in 'AC')
            x, rem = divmod((2 if letter == 'A' else 4)*x-1, 3)
            require(rem == 0 and x > 0 and x % 2 == 1)
    return x


def block(x, letter, period, j):
    target = 2 if letter == 'A' else 1
    s = next(t for t in range(3) if run(x, 'V'*t) % 3 == target)
    before = s+j*period
    after = 2+(2-j)*period-s
    require(before >= 0 and after >= 0)
    return 'V'*before + letter + 'V'*after


def decisions():
    grids, endpoints, words = {}, set(), set()
    sizes = Counter()
    for word in ('AA', 'AC', 'CA', 'CC'):
        rows = []
        for i in range(3):
            prefix = block(5, word[0], 9, i)
            partial = run(5, prefix)
            row = []
            for j in range(3):
                w = prefix + block(partial, word[1], 3, j)
                require(w.count('V') == 28 and w.replace('V', '') == word)
                x = run(5, w)
                row.append(x % 3)
                words.add(w)
                endpoints.add(x)
                sizes[word.count('C')] += 1
            rows.append(row)
        require(all(sorted(line) == [0,1,2] for line in rows + list(zip(*rows))))
        grids[word] = rows
    require(len(words) == len(endpoints) == 36 and sizes == {0:9, 1:18, 2:9})
    colours = ('#B43B36', teal, blue)
    head(1, 'A decision square with nine timings at each corner',
         'Start at x = 5. Each of the 36 schedules uses 28 vertical steps. The colours give the endpoint modulo 3.',
         'The four A/C words form a square. Inside each corner the row selects the first timing and the '
         'column selects the second. Every row and column has all three phases. ' +
         '. '.join(word + ' reads ' + ', '.join(''.join('BCA'[v] for v in row) for row in rows)
                   for word, rows in grids.items()) + '.')
    # The outer edges change one letter. Each inner tile shows a legal endpoint.
    for y in (222, 408):
        line(251, y, 316, y, violet, 2.4)
    for x in (145, 422):
        line(x, 294, x, 336, violet, 2.4)
    for n, (word, rows) in enumerate(grids.items()):
        x, y = 40 + (n % 2)*277, 151 + (n // 2)*186
        rect(x, y, 212, 142, '#EDF0F1', 9)
        for u, v in ((x+212 if n%2 == 0 else x, y+71), (x+106, y+142 if n < 2 else y)):
            dot(u, v, 4, violet)
        text(x+15, y+67, word, 28, navy, 700)
        text(x+16, y+92, f'e = {58+word.count("C")}', 15, grey, 500)
        for i in range(3):
            center(x+105+37*i, y+21, i, 13, grey, 600)
            center(x+77, y+50+36*i, i, 13, grey, 600)
            for j, v in enumerate(rows[i]):
                cx, cy = x+105+37*j, y+44+36*i
                rect(cx-16, cy-16, 33, 32, colours[v], 5)
                center(cx, cy+6, 'BCA'[v], 18, paper, 700)
    line(563, 154, 563, 478, rule, 1.4)
    label(597, 171, 'TWO INDEPENDENT TIMINGS')
    text(597, 201, 'Rows select the first timing, in steps of 9.', 17)
    text(597, 226, 'Columns select the second, in steps of 3.', 17)
    for j, col in enumerate(colours):
        x = 597+120*j
        rect(x, 247, 102, 36, col, 5)
        center(x+51, 271, f'{"BCA"[j]}  ≡  {j}', 17, paper, 700)
    line(597, 310, 956, 310, rule)
    label(597, 343, 'COUNT BY NUMBER OF C LETTERS')
    for j in range(3):
        y = 378+39*j
        text(597, y+6, ('AA', 'AC, CA', 'CC')[j], 17, navy, 600)
        rect(682, y-11, 12*sizes[j], 22, lilac, 4)
        for k in range(sizes[j]//9):
            rect(682+108*k, y-11, 105, 22, violet, 4)
        right(948, y+6, sizes[j], 20, violet, 700)
    finish('Every row and every column visits B, C and A once. Each of the 36 schedules reaches a distinct odd integer.')


def crt():
    values = {(i,j,k): (15*i+10*j+6*k) % 30 for i,j,k in product(range(2), range(3), range(5))}
    require(sorted(values.values()) == list(range(30)))
    require(all((n%2,n%3,n%5) == triple for triple,n in values.items()))
    require(values[1,2,3] == 23)
    head(2, 'Three short cycles fill all 30 residues',
         'Take 15i + 10j + 6k modulo 30. Each panel fixes i, each row fixes j and each column fixes k.',
         'Two panels of three rows and five columns. The even residues occur in the first panel, '
         'the odd ones in the second. The highlighted address i = 1, j = 2, k = 3 gives residue 23. '
         'A sorted strip shows that each residue occurs exactly once.')
    for i, (colour, bg) in enumerate(((teal,mint), (blue,pale))):
        x = 40 + i*480
        label(x+3, 170, f'i = {i}    /    {"EVEN" if i == 0 else "ODD"} RESIDUES', colour)
        right(x+437,170, f'15i = {15*i}', 16, colour, 700)
        for k in range(5):
            center(x+97+76*k, 205, f'k = {k}', 15, grey, 600)
        for j in range(3):
            y = 236+50*j
            text(x+3, y+6, f'j = {j}', 15, grey, 600)
            for k in range(5):
                n = values[i,j,k]
                cx = x+97+76*k
                rect(cx-35, y-21, 70, 42, violet if n==23 else bg, 6)
                center(cx, y+8, n, 22, paper if n==23 else colour, 700)
    line(500, 151, 500, 359, rule, 1.4)
    label(43, 403, 'SORTED OUTPUT')
    right(957, 403, '15 + 20 + 18 = 53 ≡ 23  (mod 30)', 17, violet, 600)
    for n in range(30):
        x = 43+30.5*n
        rect(x, 424, 28, 44, violet if n==23 else (teal, blue)[n%2], 4)
        center(x+14, 452, n, 16, paper, 700)
    finish('To recover the three digits, reduce the output modulo 2, 3 and 5. The highlighted residue 23 gives (1, 2, 3).')


def adjacent():
    rows = []
    for j in range(9):
        t = 6+9*j
        x = run(1, 'V'*t)
        s, rem = divmod(x-7,18)
        require(rem == 0 and s >= 0)
        a, b = run(x, 'CVC'), run(x, 'VAVA')
        require(a == 49+128*s and b == a+2)
        rows.append((j,t,s%9,a%36,b%36))
    require(sorted(row[2] for row in rows) == list(range(9)))
    require(sorted(y for row in rows for y in row[-2:]) == list(range(1,36,2)))
    head(3, 'One launch clock and two legal words',
         'Start at 1. After t = 6 + 9j vertical steps the input is 7 + 18s. Read both outputs modulo 36.',
         'Nine times feed the two chronological words CVC and VAVA. The first output is 49 + 128s, '
         'the second is two larger. Each arc connects one pair. Its inner label is the launch time. '
         'Together the pairs visit every odd residue modulo 36 exactly once.')
    cols = (64, 130, 226, 334, 437)
    for x, name, col in zip(cols, ('j', 't', 's mod 9', 'CVC', 'VAVA'), (grey, violet, grey, teal, blue)):
        center(x, 174, name, 16, col, 700)
    line(42, 189, 481, 189, rule)
    for j,t,s,a,b in rows:
        y = 209+31*j
        if j%2 == 0:
            rect(42, y-14, 439, 29, '#EFF2F1', 4)
        rect(295, y-14, 78, 29, mint, 4)
        rect(398, y-14, 78, 29, pale, 4)
        for x, value, col in zip(cols, (j,t,s,a,b), (grey, violet, navy, teal, blue)):
            center(x, y+6, value, 17, col, 600)
    line(516, 152, 516, 478, rule, 1.4)
    cx, cy = 746, 316
    ring(cx, cy, 125, rule, 1.5)
    for _, t, _, a, b in rows:
        angle1, angle2 = tau*(a-2)/36, tau*(b-2)/36
        start, end = point(cx,cy,125,angle1), point(cx,cy,125,angle2)
        g.s.append(f'<path d="M {start[0]} {start[1]} A 125 125 0 0 1 {end[0]} {end[1]}" '
                   f'fill="none" stroke="{violet}" stroke-width="3.5"/>')
        for n, theta, col, pos in ((a,angle1,teal,start), (b,angle2,blue,end)):
            dot(*pos, 9.5, paper)
            dot(*pos, 7, col)
            x, y = point(cx,cy,151,theta)
            center(x,y+6,n,17,col,700)
        x, y = point(cx,cy,94,(angle1+angle2)/2)
        center(x,y+5,t,15,violet,700)
    center(cx, cy-10, 'Time t', 16, violet, 600)
    center(cx, cy+17, 'Output', 19, navy, 700)
    center(cx, cy+39, 'mod 36', 17, navy, 600)
    finish('The inner labels give launch times. Each arc joins a CVC output to its VAVA neighbour two places higher.')


if __name__ == '__main__':
    for plate in (decisions, crt, adjacent):
        plate()
    require(len(files) == 3)
    for name,val in files.items():
        path = ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:
            path.write_text(val, encoding='utf-8')
        require(path.read_text(encoding='utf-8') == val)
    print('PASS | 3 Chapter 6 figures, 36 legal schedules, all 30 CRT addresses and 9 rooted pairs')
