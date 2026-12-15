"""Recompute the seven physical mirror figures. Run with --write to publish."""
from fractions import Fraction as F
from html import escape
from itertools import combinations
from math import log2, comb
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import (ROOT, paper, teal, grey, navy, mint, blue, pale,
                           rule, violet, rect, text, line, dot, arrow,
                           center, right, require)

numbers = {9: (2, '10'), 10: (2, '11'), 12: (2, '12'),
           22: (3, '4a'), 23: (3, '6a'), 24: (7, '2a'), 31: (15, '2a')}
books = {2: 'I', 3: 'I', 7: 'III', 15: 'V'}
red = '#AC3441'
fog = '#E6ECEE'
# Odd x residues 0, 1, 2 in that order.
colours = (red, teal, blue)


def head(source, title, sub, desc):
    ch, index = numbers[source]
    key = f'pt{ch}-{index}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0, 0, 1000, 560, paper)
    text(40, 34, f'PRIMORIAL THEORY     /     BOOK {books[ch]}', 13, teal, 700, sp=1.6)
    right(960, 34, f'CHAPTER {ch:02}      ·      FIG. {ch}.{index}', 13, grey, 650)
    text(38, 80, title, 33, navy, 700)
    text(40, 112, sub, 18, grey)
    line(40, 133, 960, 133)


def finish(source, foot):
    line(40, 498, 960, 498)
    text(40, 534, foot, 17, navy, 600)
    val = '\n'.join(g.s + ['</g>', '</svg>']) + '\n'
    doc = ET.fromstring(val)
    require(doc.get('aria-labelledby').split() == [doc[0].get('id'), doc[1].get('id')])
    ch, index = numbers[source]
    path = ROOT / 'Figures' / 'Original' / f'CH{ch:02}-{index.zfill(3 if index[-1].isalpha() else 2)}.svg'
    if '--write' in sys.argv:
        path.write_text(val, encoding='utf-8')
    require(path.read_text(encoding='utf-8') == val)


def orbit(x, word):
    points = [x]
    for op in word:
        if op == 'V':
            x = 4*x+1
        else:
            require(op in 'AC' and x % 3 == (2 if op == 'A' else 1))
            x = ((2 if op == 'A' else 4)*x-1)//3
        points.append(x)
    return points


def pincer():
    head(9, 'The polar pincer at 121',
         'The two paths start with C and VA. Then they take four A steps together.',
         'The upper path goes from 121 to 485, 323, 215, 143, 95 and 63. '
         'The lower path visits 161, 107, 71, 47 and 31. From the first aligned pair onward, '
         'the upper value is twice the lower value plus one.')
    low = orbit(121, 'CAAAA')
    high = orbit(121, 'VAAAAA')
    require(high[2:] == [2*y+1 for y in low[1:]])
    require(low[-1] == 31 and high[-1] == 63 and orbit(63, 'V')[-1] == 253)
    first, last = 216, 399
    at = lambda i: 85+131*i
    for i in range(2, 7):
        x = at(i)
        line(x, first+31, x, last-32, grey, 1.7, '5 4')
        for s in (-1, 1):
            line(x, first+31, x+s*6, first+41, grey, 2)
        dot(x, 309, 17, paper)
        center(x, 316, 'S', 19, navy, 650)
        for y in (first, last):
            if y == last and i == 2:
                continue
            arrow(at(i-1)+34, y, x-34, grey)
            center(x-65, y-13, 'A', 18, navy, 700)
    line(at(0), first, at(0), last, grey, 2)
    for i, y, op in ((1, first, 'V'), (2, last, 'C')):
        arrow(at(0), y, at(i)-34, grey)
        center((at(i)+at(0))/2, y-13, op, 18, navy, 700)

    def point(i, y, n):
        dot(at(i), y, 29, colours[n % 3])
        center(at(i), y+7, n, 20, paper, 700)

    point(0, 308, 121)
    for i, n in enumerate(high[1:], 1):
        point(i, first, n)
    for i, n in enumerate(low[1:], 2):
        point(i, last, n)
    center(at(6), 169, 'B landing', 18, red, 700)
    center(at(6), 464, 'C landing', 18, teal, 700)
    text(45, 468, 'S(y) = 2y + 1', 20, navy, 650)
    for i, n in enumerate((2, 0, 1)):
        dot(335+119*i, 461, 8, colours[n])
        text(351+119*i, 468, f'{"BCA"[n]} = {n}', 18, navy, 650)
    finish(9, 'Both A runs end here. One V step takes the B landing at 63 to the C launch at 253.')


def survivors(d, j):
    """Start at the original unpruned gear, retaining only d successive pure actions."""
    result = {}
    for t in range(j*3**d, (j+1)*3**d):
        y = (4**(t+1)-1)//3
        word = ''
        while len(word) < d and y % 3:
            word += 'BCA'[y % 3]
            y = orbit(y, word[-1])[-1]
        if len(word) == d:
            result[t] = word, y
    require(len(result) == 2**d)
    return result


def alternating():
    head(10, 'Adjacent survivors in three successive blocks',
         'Each row lists the output digits in launch order. Colour marks pairs that started one V step apart.',
         'At depths one, two and three the highlighted digits are respectively 13 22 31, 31 22 13 '
         'and 13 22 31. Six entries stay highlighted while the row length grows from 6 to 12 to 24. '
         'Digit 3 denotes residue zero. The first launch keeps the loop at one.')
    center(85, 173, 'Depth', 18, grey, 650)
    center(909, 173, 'Paired share', 18, grey, 650)
    for j in range(3):
        center(264+j*229, 173, f'Block {j}', 18, navy, 650)
    for d in range(1, 4):
        y = 224+(d-1)*88
        center(85, y+8, d, 23, navy, 650)
        extracted = []
        for j in range(3):
            values = survivors(d, j)
            pairs = [t for t in values if t+1 in values]
            require(pairs == [(3**d-3)//2+j*3**d])
            t = pairs[0]
            require(values[t][0] == 'C'+'A'*(d-1) and values[t+1][0] == 'A'*d)
            require(values[t+1][1] == 2*values[t][1]+1)
            mid = 264+j*229
            rect(mid-108, y-30, 216, 60, fog, 4)
            step = min(43, 208//len(values))
            for k, (idx, (_, n)) in enumerate(values.items()):
                x = mid+(k-(len(values)-1)/2)*step
                digit = str(n % 3 or 3)
                if idx in (t, t+1):
                    rect(x-step/2+1, y-23, step-2, 46, colours[n % 3], 3)
                    center(x, y+8, digit, 22, paper, 700)
                    extracted.append(digit)
                else:
                    center(x, y+7, digit, 20, grey, 550)
        require(''.join(extracted) == ('132231' if d % 2 else '312213'))
        share = F(len(extracted), 3*2**d)
        require(share == F(2, 2**d))
        center(909, y+8, str(share), 22, navy, 700)
    text(45, 472, 'Output modulo 3', 18, navy, 650)
    for i, n in enumerate((1, 2, 0)):
        dot(310+225*i, 465, 8, colours[n])
        text(327+225*i, 472, f'Digit {n or 3}  ·  {"BCA"[n]}  ·  residue {n}', 17, navy, 600)
    finish(10, 'The row includes the C loop at 1. As depth increases by one, the paired share halves.')


def phase():
    head(12, 'Matching the waits of complementary words',
         'In the cycle of nine phases, shifting the start and the legal launch by five keeps their distance fixed.',
         'For AA the start is phase 2 and the launch is phase 4. For CC they are 7 and 0. '
         'Each wait takes two steps. The inverse shift is four steps forward, or five backward.')
    seats = {word: t for t, (word, _) in survivors(2, 0).items()}
    require((seats['AA'], seats['CC']) == (4, 0))
    at = lambda r: 192+88*r
    for i, (word, col, bg) in enumerate((('AA', blue, pale), ('CC', teal, mint))):
        y = 226+165*i
        start = 2+5*i
        stop = seats[word]
        require((stop-start) % 9 == 2)
        text(45, y+8, word, 24, col, 700)
        line(at(0), y, at(8), y, rule, 3)
        for r in range(9):
            active = 2 <= r <= 4
            if r in (2, 3):
                arrow(at(r)+24, y, at(r+1)-24, col)
            dot(at(r), y, 22, col if r in (2, 4) else bg if active else fog)
            center(at(r), y+7, (r+5*i) % 9, 20, paper if r in (2, 4) else col if active else grey, 650)
    for r, label in ((2, 'Start'), (4, 'Launch')):
        x = at(r)
        center(x, 178, label, 18, navy, 650)
        line(x, 255, x, 363, grey, 1.5, '5 4')
        for dx in (-5, 5):
            line(x+dx, 354, x, 363, grey, 1.8)
        rect(x-26, 292, 52, 33, paper)
        center(x, 315, '+5', 19, navy, 650)
    text(658, 314, 'Shift modulo 9', 18, navy, 600)
    center(500, 468, 'Both waits last two V steps. Adding four restores the original phases.', 19, navy, 650)
    finish(12, 'AA costs two numerator bits and CC costs four. The two waits contribute eight more bits in total.')


def descent():
    head(22, 'The return from 121 to 31',
         'The vertical coordinate is log₂(y + 1). The dashed segment starts at the auxiliary value 2x + 1.',
         'The actual path rises under C from 121 to 161, then falls by four equal log steps via 107, '
         '71 and 47 to 31. Starting at 2 times 121 plus one, five multiplications by two thirds '
         'give 32, exactly the final value plus one.')
    vals = orbit(121, 'CAAAA')
    effective = 2*vals[0]+1
    require(all(F(effective)*F(2, 3)**i == y+1 for i, y in enumerate(vals) if i))
    require(vals[-1]+1 == 2**5 and effective == 3**5)
    at = lambda i: 162+145*i
    pos = lambda n: round(427-82*(log2(n)-5), 3)
    for k in range(5, 9):
        yy = pos(2**k)
        if k == 8:
            right(88, yy+7, k, 18, grey, 600)
            line(109, yy, 192, yy, rule)
            line(400, yy, 953, yy, rule)
        else:
            right(88, yy+7, k, 18, grey, 600)
            line(109, yy, 953, yy, navy if k == 5 else rule, 1.5 if k == 5 else 1)
    dot(at(0), pos(effective), 7, violet)
    text(199, pos(effective)+2, '2x + 1 = 243', 18, violet, 650)
    line(at(0), pos(effective), at(1), pos(vals[1]+1), violet, 2.5, '6 5')
    for i, (a, b) in enumerate(zip(vals, vals[1:])):
        line(at(i), pos(a+1), at(i+1), pos(b+1), navy, 3)
    for i, y in enumerate(vals):
        x, yy = at(i), pos(y+1)
        dot(x, yy, 9, colours[y % 3])
        label_y = yy+(35 if i == 0 else -21)
        rect(x-24, label_y-18, 48, 23, paper)
        center(x, label_y, y, 21, colours[y % 3], 700)
        center(x, 471, ('Start', 'C', 'A', 'A', 'A', 'A')[i], 18, grey, 650)
    text(125, 412, 'y + 1 = 32', 19, navy, 650)
    right(941, 211, 'Each A step multiplies y + 1 by 2/3.', 18, navy, 650)
    finish(22, 'With x = 121, the five factors of 2/3 take 243 to 32. The endpoint 31 is just below the cutoff.')


def parse(y):
    t = 0
    while y % 8 == 5:
        y = (y-1)//4
        t += 1
    a = 0
    m = y+1
    while m % 2 == 0:
        a += 1
        m //= 2
    side = int(3**a*m % 4 != 3)
    ell = a-side
    require(ell >= 1 and 3**ell*m % 4 == 3)
    return (ell, 2*t+side), (3**ell*m-1)//2


def family():
    head(23, 'Two rails and the root exception',
         'Every column to the right of a seed adds one V step. The X count uses the reduced path from 1.',
         'For x equal to 13, the rails begin at 7 and 15 and both have X count four. '
         'For x equal to 1 they begin at 1 and 3, with X counts zero and one. '
         'The first four entries are shown on each rail.')
    at = lambda i: 342+131*i
    text(48, 169, 'Parent x', 18, grey, 650)
    center(213, 169, 'Rail', 18, grey, 650)
    for i, lbl in enumerate(('Seed', 'V', 'V²', 'V³')):
        center(at(i), 169, lbl, 18, grey, 650)
    center(897, 169, 'X count', 18, grey, 650)
    require(orbit(1, 'VAV')[-1] == 13)
    for k, (x, ell) in enumerate(((13, 3), (1, 1))):
        y = 225+158*k
        center(85, y+28, x, 24, navy, 700)
        center(85, y+55, f'ℓ = {ell}', 17, grey, 600)
        line(155, y, 155, y+64, grey, 2)
        for side in range(2):
            word = ('VA' if side else 'C')+'A'*(ell-1)
            seed = orbit(x, word)[-1]
            require(seed == 2**(ell+side)-1)
            values = orbit(seed, 'VVV')
            depth = (1 if x == 13 else 0)+ell-int(x == 1 and side == 0)
            yy = y+64*side
            line(155, yy, 166, yy, grey, 2)
            center(213, yy+7, ('Lower', 'Upper')[side], 18, navy, 650)
            for i, n in enumerate(values):
                require(parse(n) == ((ell, 2*i+side), x))
                if i < 3:
                    arrow(at(i)+43, yy, at(i+1)-43, grey)
                rect(at(i)-37, yy-22, 74, 44, colours[n % 3], 5)
                center(at(i), yy+7, n, 20, paper, 700)
            text(at(3)+47, yy+3, '…', 22, grey, 650)
            center(897, yy+8, depth, 24, violet if k else navy, 700)
        if k == 0:
            line(40, y+111, 960, y+111)
    finish(23, 'Deleting the loop C(1) = 1 gives the lower root rail depth zero. Both root rails are present at budget one.')


def compositions(n, k):
    for cuts in combinations(range(1, n), k-1):
        edges = (0,)+cuts+(n,)
        yield tuple(b-a for a, b in zip(edges, edges[1:]))


def histories():
    head(24, 'A grid of 150 mirror histories',
         'Each cell combines two ordered splits into three positive parts. Their totals are 6 and 7.',
         'Ten rows split six into three lengths. Fifteen columns split seven into three values of j plus one. '
         'The selected splits 2, 3, 1 and 2, 1, 4 yield labels (2,1), (3,0), (1,3). '
         'All 150 histories have binary depth 13.')
    rows, cols = (list(compositions(n, 3)) for n in (6, 7))
    require(len(rows) == comb(5, 2) == 10 and len(cols) == comb(6, 2) == 15)
    target = ((2, 1), (3, 0), (1, 3))
    require(sum(a+b+1 for a, b in target) == 13)
    for n in range(2):
        y = 10935+2**14*n
        for label in target:
            actual, y = parse(y)
            require(actual == label)
        require(y == 973+2*3**6*n)
    center(258, 171, '15 ways to split seven', 18, navy, 650)
    for i, row in enumerate(rows):
        for j, col in enumerate(cols):
            targetrow = row == tuple(a for a, b in target)
            targetcol = col == tuple(b+1 for a, b in target)
            color = violet if targetrow and targetcol else teal if targetrow else blue if targetcol else fog
            rect(58+27*j, 189+27*i, 23, 23, color, 3)
    center(258, 480, '10 ways to split six', 18, navy, 650)
    x0 = 524
    for i, (parts, col, title) in enumerate((((2, 3, 1), teal, 'Row     ·     ℓ values'),
                                             ((2, 1, 4), blue, 'Column     ·     j + 1 values'))):
        yy = 173+103*i
        text(x0, yy, title, 18, col, 700)
        x = x0
        for n in parts:
            rect(x, yy+14, n*60-4, 43, col, 3)
            center(x+n*30-2, yy+43, n, 19, paper, 700)
            x += n*60
    text(x0, 378, 'Selected history    (ℓ, j)', 18, violet, 700)
    text(x0, 419, '(2, 1)     →     (3, 0)     →     (1, 3)', 21, violet, 650)
    text(x0, 466, 'Binary depth   4 + 4 + 5 = 13', 18, navy, 650)
    finish(24, 'The selected cell takes 10935 + 16384n to the third parent 973 + 1458n for every integer n ≥ 0.')


def weights():
    head(31, 'How much mass stays with colour A?',
         'The seeds 17 and 35 both have type A. The two rails follow the same colour cycle under V.',
         'For the historical exponent three halves, the shares in A, B and C have ratio 64 to 8 to 1. '
         'At the current exponent nine eighths the shares are approximately 79.72, 16.76 and 3.52 percent. '
         'The bars show the total normalized mass of the pair at each exponent.')
    seeds = (17, 35)
    require([parse(y) for y in seeds] == [((1, i), 13) for i in range(2)])
    require(all([v % 3 for v in orbit(y, 'VVV')] == [2, 0, 1, 2] for y in seeds))
    palette = (blue, red, teal)
    for i, label in enumerate(('A   ·   residue 2', 'B   ·   residue 0', 'C   ·   residue 1')):
        x = 258+243*i
        dot(x, 169, 8, palette[i])
        text(x+17, 175, label, 18, navy, 650)
    for k, (name, exp, rho) in enumerate((('Historical', '3/2', F(1, 8)),
                                          ('Current', '9/8', 4**(-9/8)))):
        yy = 236+k*142
        text(45, yy-7, name, 18, grey, 650)
        text(45, yy+25, f's = {exp}', 23, navy, 700)
        x = 218
        shares = [rho**i/(1+rho+rho**2) for i in range(3)]
        if k == 0:
            require(shares == [F(n, 73) for n in (64, 8, 1)] and shares[0] == F(448, 511))
        total = 0
        for i, part in enumerate(shares):
            next_x = 218+round(730*float(total+part), 3)
            rect(x, yy-26, round(next_x-x, 3), 52, palette[i])
            x = next_x
            total += part
            num = f'{float(part)*100:.2f}%'
            if k == 0:
                num = f'{part}   ≈   {num}'
            text(251+243*i, yy+65, f'{"ABC"[i]}    {num}', 19, palette[i], 700)
        require(x == 948)
        if not k:
            line(40, yy+87, 960, yy+87)
    finish(31, 'Each bar sums both V rails and divides by their combined weight. The historical A share is 448/511.')


if __name__ == '__main__':
    pincer()
    alternating()
    phase()
    descent()
    family()
    histories()
    weights()
    print('Physical mirrors | Seven SVGs verified for legality, launches, histories and colour weights.')
