"""Reproduce the two legal ACV words and the complete pair of gap triangles."""
import sys
from ch08_plate import head, finish, verify
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, blue, pale,
                           violet, lilac, line, rect, text, center, right, label,
                           arrow, ROOT, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch08_directions import placements


def partition(word, marks):
    groups = []
    part = ''
    for a in word:
        part += a
        if a in marks:
            groups.append(part)
            part = ''
    groups.append(part)
    require(''.join(groups) == word)
    return groups


def walks(rows):
    head(1, 'Two ways to read the same legal paths',
         'Start at u = 1 with the C loop removed. Spend exactly one A, one C and three V steps. Read left to right.',
         'Only VAVCV and VVVCA survive. Their outputs are 35 and 38. Cutting each '
         'word after every X or after every V preserves all actions in the same order.')
    label(41, 162, 'THE TWO SURVIVORS')
    label(785, 162, 'OUTPUT PHASES')
    center(831, 185, 'mod 3', 15, grey)
    center(917, 185, 'mod 9', 15, grey)
    colors = {'A': blue, 'C': teal, 'V': violet}
    line(751, 154, 751, 296)
    for i, (_, _, w, track) in enumerate(rows):
        y = 206 + 66*i
        for j, u in enumerate(track):
            x = 70 + 124*j
            col = colors[w[-1]] if j == len(w) else ink
            rect(x-28, y-18, 56, 38, col if j == len(w) else '#E8EDEE', 6)
            center(x, y+7, u, 22, paper if j == len(w) else col, 700)
            if j < len(w):
                c = colors[w[j]]
                center(x+62, y-7, w[j], 18, c, 700)
                arrow(x+34, y+5, x+90, c)
        for j, m in enumerate((3, 9)):
            x = 831 + 86*j
            rect(x-36, y-15, 72, 32, mint if j == 0 else pale, 5)
            center(x, y+7, track[-1] % m, 20, teal if j == 0 else blue, 700)
    line(40, 311, 960, 311)
    label(42, 342, 'WORD')
    label(208, 342, 'PASCAL    /    CUT AFTER A OR C', teal)
    label(598, 342, 'MUHAMMAD    /    CUT AFTER V', violet)
    for i, (_, _, w, _) in enumerate(rows):
        y = 377 + 42*i
        text(42, y+7, w, 20, navy, 700)
        for origin, step, marks, bg, col in [(208, 100, 'AC', mint, teal),
                                               (598, 92, 'V', lilac, violet)]:
            for j, group in enumerate(partition(w, marks)):
                x = origin + j*step
                rect(x, y-16, step-8, 34, bg if group else '#E8EDEE', 5)
                center(x+(step-8)//2, y+7, group or '–', 19, col if group else grey, 700)
    text(42, 474, 'A dash is an empty final run. Both words cost nine numerator bits.', 17, grey, 500)
    finish('The two paths agree modulo three. One more trit separates the endpoints.')


def triangles(rows):
    head(2, 'Twenty placements of three V steps',
         'Each cell gives the waits (i, j, ℓ) before the first X, between the two X letters and after the last X.',
         'The AC and CA orders give ten triples each. The two dark cells represent the legal paths '
         'VAVCV and VVVCA. The eight base cells have zero terminal waits.')
    for j, stencil in enumerate(('AC', 'CA')):
        mid = 206 + 350*j
        center(mid, 170, stencil[0]+' then '+stencil[1], 22, navy, 700)
        for pattern, (a, b, tail), w, track in rows:
            if stencil != pattern:
                continue
            x, y = mid + (a-b)*42, 387 - tail*58
            col, bg = (teal, mint) if tail == 0 else (violet, lilac)
            if tail > 0:
                for s in (-1, 1):
                    line(x, y, x+s*42, y+58, rule, 2)
            rect(x-37, y-19, 74, 38, col if track else bg, 7)
            center(x, y+6, f'{a}, {b}, {tail}', 17, paper if track else col, 700 if track else 500)
        legal = [(w, t[-1]) for p, _, w, t in rows if p == stencil and t]
        require(len(legal) == 1)
        w, end = legal[0]
        center(mid, 454, f'{w}   →   {end}', 22, violet if w.endswith('V') else teal, 700)
    line(740, 152, 740, 475)
    label(770, 170, 'LAST ACTION')
    for j, (name, col, bg) in enumerate([('A or C', teal, mint), ('V', violet, lilac)]):
        y = 208 + 95*j
        rect(770, y-17, 26, 22, bg, 4)
        rect(783, y-17, 13, 22, col, 3)
        text(808, y+1, name, 19, col, 700)
        selected = [(w, tr) for _, _, w, tr in rows if w[-1] in name]
        text(770, y+32, f'{len(selected)} placements', 17, ink, 500)
        text(770, y+54, f'{sum(bool(t) for _, t in selected)} legal', 17, col, 700)
    line(770, 379, 952, 379)
    text(770, 414, 'Dark cells survive', 18, navy, 700)
    text(770, 441, 'from u = 1 after', 17, grey, 500)
    text(770, 464, 'loop removal.', 17, grey, 500)
    finish('The base of each triangle ends at X. Allowing up to three V steps adds one legal path, VAVC → 9.')


if __name__ == '__main__':
    rows = list(placements(3))
    legal = [r for r in rows if r[-1]]
    require(len(rows) == 20 and [(w, t[-1]) for _, _, w, t in legal] ==
            [('VAVCV', 35), ('VVVCA', 38)])
    require(sum(bool(r[-1]) for v in range(3) for r in placements(v)) == 1)
    walks(legal)
    triangles(rows)
    verify()
    print('PASS | Chapter 8 directional cuts, two legal paths and 20 free placements')
