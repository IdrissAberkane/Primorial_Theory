"""Reproduce the Chapter 8 trit census and the two exact budget cuts."""
import sys

from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ROOT, require)
from ch08_plate import head, finish, verify

sys.path.insert(0, str(ROOT/'Certificates'))
from ch08_phasecensus import delays, odd_run, reduced_rows, three_trits


def atlas():
    rows = three_trits()
    require(sum(map(len, rows)) == 125)
    require(rows[1] == ['CCC','CCV','CVA','CVV','VAV','VVV'])
    head(3, 'All 125 legal prefixes of length three',
         'Each row starts at x modulo 27, written in base three. Each coloured block is one chronological word.',
         'The three tables cover x from 000 to 222. Entries are grouped by their first letter. '
         'At residue 001 six paths are legal. At the integer root 1, two survive deletion of the C loop.')
    style = {'A': (blue, pale), 'C': (teal, mint), 'V': (violet, lilac)}
    for j in range(3):
        x0 = 40+311*j
        center(x0+19, 158, 'x', 16, grey, 700)
        label(x0+47, 158, 'WORDS')
        center(x0+282, 158, 'n', 16, grey, 700)
        for i in range(9):
            y = 182+31*i
            idx = j*9+i
            x = f'{j}{i//3}{i%3}'
            center(x0+19, y+5, x, 16, navy, 600)
            for k, w in enumerate(rows[idx]):
                xf = x0+45+37*k
                fg, bg = style[w[0]]
                if idx == 1 and w[0] == 'V':
                    bg, fg = fg, paper
                rect(xf, y-12, 34, 24, bg, 4)
                center(xf+17, y+5, w, 14, fg, 700)
            center(x0+282, y+5, len(rows[idx]), 16, navy, 600)
        if j < 2:
            line(x0+304, 145, x0+304, 445)
    line(40, 452, 960, 452)
    for i, (start, name) in enumerate([('A','A first'), ('C','C first'), ('V','V first')]):
        x = 43+137*i
        c, bg = style[start]
        rect(x, 466, 16, 16, c, 4)
        text(x+24, 480, name, 16, c, 600)
    right(957, 480, 'n counts all prefixes in the row, before pruning.', 17, grey)
    finish('At the integer root 1, removing the initial C loop leaves just VAV and VVV in row 001.')


def sections():
    rows = reduced_rows()
    words = []
    for waits in delays(3, 5):
        path = odd_run(1, waits)
        if waits[0] > 0 and path:
            x, w = path
            words.append((13+w.count('C'), (x+1)//2, w))
    require(rows[2][5] == len(words) == 5)
    require(sum(rows[2][:6]) == 10)
    head(4, 'Pascal and Muhammad meet in five words',
         'Start at 1 and remove the initial C loop. Each word ends in A or C. Both budgets in the grid are exact.',
         'The Pascal row with three X steps meets the Muhammad column with five V steps. '
         'Five words occupy the intersection, or ten if the V count can be any value through five.')
    label(42, 158, 'PASCAL   ·   k = 3', blue)
    label(298, 158, 'MUHAMMAD   ·   v = 5', teal)
    center(64, 194, 'k', 17, navy, 700)
    for v in range(9):
        center(112+48*v, 194, v, 17, teal if v == 5 else grey, 700)
    right(551, 194, 'v', 17, navy, 700)
    for i, row in enumerate(rows):
        y = 221+i*34
        center(64, y+6, i+1, 17, blue if i == 2 else grey, 700)
        for v, n in enumerate(row):
            x = 112+48*v
            if (i, v) == (2, 5):
                c, bg = paper, navy
            elif v == 5:
                c, bg = teal, mint
            elif i == 2:
                c, bg = blue, pale
            else:
                c, bg = ink if n else grey, '#EFF2F2'
            rect(x-22, y-15, 44, 30, bg, 5)
            center(x, y+6, n, 17, c, 700 if i == 2 or v == 5 else 500)
    line(573, 149, 573, 476)
    label(598, 158, 'AT THE INTERSECTION', navy)
    text(598, 194, 'Word', 16, grey, 700)
    for x, name in [(770, 'e'), (839, 'u'), (920, 'u mod 9')]:
        center(x, 194, name, 16, grey, 700)
    for i, (e, u, word) in enumerate(sorted(words)):
        y = 222+i*35
        for j, ch in enumerate(word):
            c = {'A': blue, 'C': teal, 'V': violet}[ch]
            center(606+j*16, y+5, ch, 18, c, 700)
        for x, val in [(770,e), (839,u), (920,u % 9)]:
            center(x, y+5, val, 18, navy, 600)
    line(598, 390, 958, 390)
    text(598, 420, 'e = k + #C + 2v', 17, grey, 600)
    text(598, 451, 'u = (x + 1) / 2 at the endpoint', 17, grey, 600)
    finish('Read across k = 3 through v = 5. The ceiling count is 0 + 0 + 1 + 1 + 3 + 5 = 10.')


if __name__ == '__main__':
    atlas()
    sections()
    verify()
    print('PASS | 2 Chapter 8 plates, 125 prefixes and 72 exact budget cells')
