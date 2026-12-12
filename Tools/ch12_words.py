"""Reproduce the ACV path-integral diagrams by exact integer enumeration."""
import sys
from ch12_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch12_words import phase_table, balance, launch


def types():
    strips = balance()
    rows, counts = phase_table(3, 4, 1, 3)
    require(sum(counts.values()) == 45 and sum(v == 3 for v in counts.values()) == 4)
    head(5, 'Output strips and input trits',
         'Two separate counts. Read the last move backwards on the left. Fix three X moves on the right.',
         'The ACV partition has five strips after reading a final A one step farther. '
         'At three X, four V and one C the 45 formal words occupy 26 of 27 starting phases.')
    text(40, 165, 'OUTPUT COVERAGE  /  MOD 8', 14, teal, 700, sp=1)
    text(506, 165, 'INPUT COUNTS  /  THREE X, FOUR V, ONE C', 14, teal, 700, sp=1)
    line(479, 152, 479, 478)
    colors = [teal, blue, gold]
    for i, (name, members) in enumerate((('C', ['C']), ('V', ['V']), ('A', ['AA', 'CA', 'VA']))):
        x0 = 40 + i*101
        width = 50*sum(strips[w] for w in members)
        rect(x0, 204, width-2, 45, [mint, pale, sand][i], 4)
        center(x0+width/2, 233, name, 19, colors[i], 700)
        x1 = x0
        for w in members:
            xx = strips[w]*50
            rect(x1, 255, xx-2, 63, colors[i], 4)
            center(x1+xx/2-1, 281, w, 17, paper, 700)
            center(x1+xx/2-1, 306, f'{strips[w]}/8', 16, paper, 500)
            x1 += xx
    text(40, 355, 'Every strip occurs once.', 19, navy, 700)
    text(40, 385, 'Replace VA by a second CA.', 17, grey)
    text(40, 411, 'The mass stays at 1 but the gap is 1/8.', 17, grey)
    for i in range(8):
        rect(40+50*i, 432, 47, 34, pale if i < 6 else sand if i == 6 else mint, 4)
        center(63+50*i, 455, '1' if i < 6 else '2' if i == 6 else '0',
               17, navy if i < 6 else gold if i == 6 else teal, 700)
    for i, name in enumerate(('Short waits', 'Turns', 'Words')):
        center((594, 760, 890)[i], 200, name, 16, grey, 600)
    for row, key in enumerate(sorted(rows)):
        yy = 229 + row*32
        if row == 2:
            rect(505, yy-21, 454, 30, mint, 4)
        for i, val in enumerate((',  '.join(map(str, key)), (4-key[1]-2*key[2])//3, rows[key])):
            center((594,760,890)[i], yy, val, 17, teal if row == 2 else navy, 600)
    text(506, 341, 'Legal words at each input phase', 18, navy, 600)
    for i in range(27):
        x = 508 + i*16.8
        n = counts[i]
        for j in range(n):
            rect(x, 430-23*j, 13.5, 20, teal if n == 3 else blue, 2)
        if not n:
            rect(x, 445, 13.5, 5, gold, 1)
        if i % 3 == 0 or i == 26:
            center(x+6, 472, i, 14, grey)
    finish('The 45 words give a mean of 45/27. The starting phase 22 admits none of them.')


def histogram(n):
    rows = [0]*(2*n+1)
    def visit(u, v, k):
        if not k:
            rows[v] += 1
        else:
            for a in range(2):
                d, y = launch(u, a)
                visit(y, v+d, k-1)
    visit(3, 0, n)
    return rows


def cost():
    h = histogram(20)
    keep = sum(h[:22])
    require(sum(h) == 2**20 and keep == 641146 and max(h) == h[20])
    head(6, 'The cost of twenty prescribed moves',
         'Begin at 5 after the first V. For every A or C, take the earliest legal launch.',
         'The histogram counts all 1,048,576 patterns of twenty letters. Those costing at most '
         '21 waits leave enough of the 47 V budget for two more specified letters in each phase.')
    text(40, 164, 'NUMBER OF PATTERNS', 14, teal, 700, sp=1)
    text(641, 164, 'EXACT BUDGET  /  47 MORE Vs', 14, teal, 700, sp=1)
    line(617, 150, 617, 482)
    for y in (0, 40000, 80000, 120000):
        yy = 420-215*y/120000
        line(114,yy,590,yy)
        text(105, yy+5, f'{y:,}', 14, grey, 500, 'end')
    for i, y in enumerate(h):
        x = 118+i*11.7
        height = y*215/120000
        if y:
            rect(x-4.9,420-height,9.8,height,teal if i <= 21 else gold,1)
        if i % 5 == 0:
            center(x,444,i,15,grey,500)
    center(351,475,'Total least waits W',17,navy,600)
    line(118+21.5*11.7,190,118+21.5*11.7,424,navy,1.3,'4 3')
    text(383,195,'W = 21 cut',15,navy,600)
    rect(640,190,319,76,mint,6)
    text(657,220,f'{keep:,}',25,teal,700)
    text(657,247,'prefixes cost at most 21 Vs',17,navy)
    text(644,298,'Leave at least 26 Vs to select',17,grey)
    text(644,321,'any residue modulo 3 with',17,grey)
    text(644,344,'any of the four final pairs.',17,grey)
    for i, pair in enumerate(('AA','AC','CA','CC')):
        rect(641+i*81,363,74,35,pale,4)
        center(678+i*81,387,pair,18,blue,700)
    text(644,437,f'{4*keep:,}',26,navy,700)
    text(644,464,'distinct births per phase',17,teal,600)
    finish('Each birth has exactly 22 X moves and 48 Vs including the initial V. The final move is horizontal.')
    print('PASS | 45 formal words and',sum(h),'greedy patterns,',4*keep,'births per phase')


if __name__ == '__main__':
    types()
    cost()
    verify()
