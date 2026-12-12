"""CH06. Recompute the three suffix and precision plates from integer arithmetic."""
from html import escape
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint,
                           blue, pale, line, rect, text, center,
                           right, label, arrow, dot, ROOT, require)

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
    val = '\n'.join(g.s)+'\n'
    ET.fromstring(val)
    files[f'CH06-{number:02}.svg'] = val


def mixed():
    row = []
    for x in range(1, 226):
        z, r = divmod(2*x-1, 3)
        if r:
            continue
        y, s = divmod(4*z-1, 5)
        if not s:
            row.append((x, z, y))
    require(row == [(14+15*j, 9+10*j, 7+8*j) for j in range(15)])
    require(len({y % 15 for _, _, y in row}) == 15)
    head(4, 'One surviving class, fifteen different outputs',
         'Set z = (2x − 1)/3, then y = (4z − 1)/5. Exactly 15 of the integers 1 through 225 pass both divisions.',
         'The survivors have x = 14 + 15j, intermediate z = 9 + 10j, and output y = 7 + 8j. '
         'As j runs from 0 to 14 the residues modulo 15 are ' +
         ', '.join(str(y % 15) for _, _, y in row) +
         '. Every pair of residues modulo 3 and 5 appears once.')
    label(42, 166, 'INDEX', grey)
    for x, name, eq, c in ((185, 'INPUT', 'x = 14 + 15j', ink),
                           (444, 'FIRST', 'z = 9 + 10j', blue),
                           (700, 'OUTPUT', 'y = 7 + 8j', teal)):
        label(x, 166, name, c)
        text(x+80, 166, eq, 17, c, 600)
    line(40, 181, 960, 181)
    for y, t, c in ((207, 'j', grey), (246, 'x', ink), (285, 'z', blue),
                    (324, 'y', teal), (373, 'y mod 15', navy),
                    (414, 'y mod 3', blue), (455, 'y mod 5', teal)):
        text(45, y+5, t, 17, c, 600)
    line(40, 346, 960, 346)
    for j, (x, z, y) in enumerate(row):
        cx = 169+55*j
        for cy, value, c in ((207, j, grey), (246, x, ink), (285, z, blue), (324, y, teal)):
            center(cx, cy+5, value, 17, c, 600 if cy != 207 else 500)
        rect(cx-25, 356, 50, 34, navy, 4)
        center(cx, 379, y % 15, 18, paper, 700)
        for cy, q, bg, fg in ((414, 3, pale, blue), (455, 5, mint, teal)):
            value = y % q
            rect(cx-25, cy-17, 50, 34, bg, 4)
            center(cx, cy+4, value, 16, fg, 600)
            width = 6*(q-1)
            for k in range(q):
                dot(cx-width/2+6*k, cy+11, 1.8, fg if k == value else '#A8B9C2')
    finish('The output step 8 is a unit modulo 15. Every pair of residues modulo 3 and 5 occurs in one column.')


colours = {0: ('B', '#AB3435', '#FAE4E2'),
           1: ('C', '#126B4E', '#D9F0E7'),
           2: ('A', blue, pale)}


def v(x, t):
    for _ in range(t):
        x = 4*x+1
    return x


def take_a(x, T, t):
    require(0 <= t <= T)
    y, r = divmod(2*v(x, t)-1, 3)
    require(r == 0)
    return v(y, T-t)


def take_c(x):
    y, r = divmod(4*x-1, 3)
    return None if r else y


def chip(x, y, n):
    if n is None:
        rect(x, y-20, 183, 40, '#F1F1EB', 5)
        center(x+91, y+6, 'C is illegal', 17, grey, 600)
        return
    letter, fg, bg = colours[n % 3]
    rect(x, y-20, 183, 40, bg, 5)
    rect(x, y-20, 34, 40, fg, 5)
    center(x+17, y+6, letter, 17, paper, 700)
    right(x+169, y+6, f'{n:,}', 18, fg, 700)


def paired():
    source = 5
    rows = []
    for T in (4, 10):
        for t in (0, T-1):
            y = take_a(source, T, t)
            rows.append((T, t, y, take_c(y)))
    require([z[2:] for z in rows] == [(853, 1137), (909, None),
                                     (3495253, 4660337), (3728269, 4971025)])
    head(6, 'Saving one ternary digit for a common C',
         'From 5, move A along a fixed number of V steps in each pair. Each coloured tag gives the endpoint type.',
         'In the first pair A comes after zero or three of four V steps. Only 853 admits C. '
         'The shifted endpoint 909 is type B. In the second pair A comes after zero or nine of ten V steps. '
         'Both 3,495,253 and 3,728,269 admit C. Their images differ by 310,688, a unit modulo three.')
    label(42, 166, 'SHIFT', grey)
    label(170, 166, 'CHRONOLOGICAL WORD', grey)
    label(490, 166, 'BEFORE C', grey)
    label(764, 166, 'AFTER C', grey)
    for i, (T, t, y, z) in enumerate(rows):
        cy = (207, 259, 365, 417)[i]
        if i % 2 == 0:
            text(44, cy+17, f'+{T-1} V', 21, navy, 700)
            text(44, cy+41, f'T = {T}', 16, grey, 500)
            line(136, cy, 136, cy+52, rule, 2)
            line(136, cy, 146, cy, rule, 2)
            line(136, cy+52, 146, cy+52, rule, 2)
        for j in range(T+1):
            cx = 176+26*j
            chosen = j == t
            rect(cx-11, cy-15, 23, 30, blue if chosen else '#E7EDF0', 4)
            center(cx, cy+5, 'A' if chosen else 'V', 15,
                   paper if chosen else grey, 700 if chosen else 500)
        chip(489, cy, y)
        if z is not None:
            arrow(689, cy, 742, teal)
        else:
            line(689, cy, 742, cy, grey, 1.5, '4,4')
            line(711, cy-6, 721, cy+6, colours[0][1], 2.5)
            line(711, cy+6, 721, cy-6, colours[0][1], 2.5)
        chip(762, cy, z)
    text(169, 306, '909 − 853 = 56. This difference is nonzero modulo 3.', 17, ink, 500)
    line(40, 327, 960, 327)
    text(169, 465, '3,728,269 − 3,495,253 = 233,016. This difference is divisible by 3 exactly once.', 17, ink, 500)
    finish('Both lower paths take C. Their final gap is 4 × 233,016 / 3 = 310,688, which is 2 modulo 3.')


def amplified():
    T = 26
    rows = []
    for x in (5, 7, 9):
        t = next(i for i in range(3) if v(x, i) % 3 == 2)
        row = [take_a(x, T, t+3*j) % 9 for j in range(9)]
        require(sorted(row) == list(range(9)))
        rows.append((x, t, row))
    require([r[1] for r in rows] == [0, 1, 2])
    head(7, 'From three input classes to nine output classes',
         'Take A after t + 3j of the 26 V steps. Use the first legal wait t for each parent. Cells show residues mod 9.',
         'Each parent uses its smallest legal wait for A, plus three times the column number. '
         + ' '.join(f'Parent {x}, wait {t}, residues {", ".join(map(str,row))}.'
                    for x, t, row in rows) +
         ' Each residue occurs three times among the 27 labelled outputs.')
    label(44, 168, 'PARENT', grey)
    label(165, 168, 'WAIT  t', grey)
    label(277, 168, 'EXCHANGE INDEX  j', grey)
    for j in range(9):
        center(310+76*j, 200, j, 17, grey, 600)
    for i, (x, t, row) in enumerate(rows):
        cy = 241+66*i
        letter, fg, bg = colours[x % 3]
        rect(41, cy-26, 108, 52, bg, 5)
        center(95, cy+7, f'{x}   ·   {letter}', 20, fg, 700)
        center(191, cy+7, t, 20, navy, 600)
        arrow(221, cy, 258, grey)
        for j, value in enumerate(row):
            cx = 310+76*j
            _, fg, bg = colours[value % 3]
            rect(cx-34, cy-26, 68, 52, bg, 5)
            center(cx, cy+8, value, 23, fg, 700)
    line(40, 420, 960, 420)
    label(43, 459, 'RESIDUES MOD 3')
    for j, r in enumerate((2, 0, 1)):
        cx = 277+227*j
        name, fg, bg = colours[r]
        dot(cx, 454, 6, fg)
        text(cx+16, 460, f'{name}    {r}, {r+3}, {r+6}', 18, fg, 600)
    finish('Every row visits 0 through 8 exactly once. Across all 27 labelled outputs, every residue occurs three times.')


if __name__ == '__main__':
    for plate in (mixed, paired, amplified):
        plate()
    require(len(files) == 3)
    for name,val in files.items():
        path = ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:
            path.write_text(val, encoding='utf-8')
        require(path.read_text(encoding='utf-8') == val)
    print('PASS | 3 Chapter 6 transport plates from exact mixed and ACV suffix calculations')
