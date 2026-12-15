"""Recompute the ten Chapter 27 III–VI illustrations. Use --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, gcd, log, log2, prod

from ch04_geometry import (paper, teal, grey, navy, mint, blue, pale, gold, sand,
                           rule, violet, rect, text, line, dot, center, right, require)
from ch26_layers import gamma
from ch27_costs import head, finish, fog, xy


qs = [p for p in range(3, 42, 2) if all(p % q for q in range(2, p))]
M = [1]
V = [F(1)]
v, w = [F(0)], [F(0)]
for q in qs:
    M.append(M[-1]*q)
    V.append(V[-1]*F(q-1, q))
    v.append(V[-2]/q)
    w.append(F(q-1, M[-1]))
    require(v[-1] == V[-2]-V[-1] and w[-1] == F(1, M[-2])-F(1, M[-1]))


def stop(x, zero, k=3):
    return next((j for j, p in enumerate(qs[:k], 1) if (x % p == 0) == zero), k+1)


table = Counter((stop(x, True), stop(x, False)) for x in range(M[3]))


def scans():
    head(9, 'Two stopping rules on the same 105 addresses',
         'Read residues modulo 3, 5 and 7 in order. Each strip groups the addresses by the first place the scan stops.',
         'The first zero occurs at 3, 5 or 7 for 35, 14 or 8 addresses and 48 remain. '
         'For the first nonzero the corresponding counts are 70, 28 and 6, with one address left.')
    colours = (teal, blue, violet, grey)
    for i, label in enumerate(('First zero', 'First nonzero')):
        y = 201+153*i
        counts = [sum(n for pair, n in table.items() if pair[i] == j) for j in range(1, 5)]
        masses = v[1:4]+[V[3]] if i == 0 else w[1:4]+[F(1, M[3])]
        require(counts == [105*t for t in masses] == ([35, 14, 8, 48], [70, 28, 6, 1])[i])
        text(51, y-19, label, 22, navy, 700)
        x = 81
        for j, n in enumerate(counts):
            rect(x, y, 8*n, 48, colours[j])
            if n > 1:
                center(x+4*n, y+31, n, 20, paper, 700)
            else:
                line(x+4, y-15, x+4, y, grey, 2)
                center(x+4, y-22, n, 18, grey, 700)
            x += 8*n
        require(x == 921)
    for j, name in enumerate(('At 3', 'At 5', 'At 7', 'Still reading')):
        x = 129+209*j
        rect(x, 449, 20, 20, colours[j], 3)
        text(x+30, 466, name, 18, colours[j], 650)
    finish(9, 'The first scan continues on the 48 units modulo 105. The second continues only at residue zero.')


def joint():
    head(10, 'Exactly one scan stops at 3',
         'Rows give the first zero index. Columns give the first nonzero index. A count in the last row or column is a tail.',
         'The first row contains 0, 28, 6, 1. The first column contains 0, 14, 8, 48. '
         'All other entries vanish. Address 15 has indices 1 and 3. Address 10 has indices 2 and 1.')
    require(table == Counter({(1, 2):28, (1, 3):6, (1, 4):1, (2, 1):14, (3, 1):8, (4, 1):48}))
    labels = ('1', '2', '3', '> 3')
    center(331, 163, 'First nonzero', 18, blue, 700)
    text(44, 203, 'First zero', 18, teal, 700)
    for j, label in enumerate(labels):
        center(181+100*j, 203, label, 18, blue, 650)
        center(81, 249+58*j, label, 18, teal, 650)
    for i, j in product(range(4), repeat=2):
        c = table[i+1, j+1]
        x, y = 181+100*j, 242+58*i
        col, bg = (grey, fog) if not c else (blue, pale) if not i else (teal, mint)
        rect(x-47, y-26, 94, 52, bg, 3)
        center(x, y+7, c, 20, col, 700 if c else 400)
    line(566, 158, 566, 474)
    center(761, 186, 'Residues at 3, 5 and 7', 19, navy, 650)
    for n, (x, colour) in enumerate(((15, blue), (10, teal))):
        y = 240+132*n
        residues = tuple(x % q for q in qs[:3])
        pair = (stop(x, True), stop(x, False))
        require(pair == ((1, 3), (2, 1))[n])
        center(761, y, f'x = {x}     →     {residues}', 21, colour, 700)
        center(761, y+38, f'Index pair  {pair}', 18, colour, 600)
    finish(10, 'Of the 105 addresses, 35 start with a zero modulo 3. The other 70 start with a nonzero residue.')


def greedy():
    head(11, 'Two overlapping choices at every step',
         'For a target of 1/2, each row shows which residuals permit exclusion or inclusion of index j.',
         'At each step the exclusion interval goes from 0 to the remaining tail. The inclusion interval '
         'extends from the next weight to the old tail. The greedy rule includes 1 and 2, then excludes 3.')
    x = lambda z: xy(156+535*z)
    for pos, fill, name in ((157, blue, 'Exclude'), (319, teal, 'Include'), (482, gold, 'Residual')):
        if fill == gold:
            dot(pos+10, 162, 6, gold)
        else:
            line(pos, 162, pos+20, 162, fill, 7)
        text(pos+30, 168, name, 17, fill, 650)
    center(842, 168, 'Greedy choice', 18, navy, 700)
    r = F(1, 2)
    for j in range(1, 4):
        y = 212+98*(j-1)
        require(0 <= r <= V[j-1] and v[j] < V[j])
        text(41, y+9, f'j = {j}', 19, navy, 700)
        text(41, y+37, f'v = {v[j]}', 16, grey, 600)
        line(x(0), y, x(V[j]), y, blue, 9)
        line(x(v[j]), y+21, x(V[j-1]), y+21, teal, 9)
        for t in (0, V[j-1]):
            center(x(t), y+50, str(t), 16, grey, 550)
        line(x(r), y-12, x(r), y+32, gold, 2)
        dot(x(r), y if r < v[j] else y+21, 6, gold)
        take = r >= v[j]
        after = r-v[j] if take else r
        center(842, y+6, ('Include' if take else 'Exclude') + f' {j}', 19, teal if take else blue, 700)
        center(842, y+36, f'{r}   →   {after}', 19, navy, 650)
        r = after
    require(r == F(1, 30) and v[1:4] == [F(1, 3), F(2, 15), F(8, 105)])
    finish(11, 'After the first two choices, 1/3 + 2/15 = 7/15. The remaining 1/30 is smaller than the third weight 8/105.')


def gaps():
    head(12, 'Every new answer opens a gap',
         'A horizontal segment contains all possible codes with one fixed prefix. The three rows share the same scale.',
         'After one, two and three answers, the code lies in 2, 4 and 8 disjoint intervals. '
         'Each interval has length 1/3, 1/15 or 1/105. Later digits cannot close the open gaps.')
    x = lambda z: xy(130+784*z)
    for j in range(1, 4):
        row = 182+107*(j-1)
        text(43, row+20, f'k = {j}', 19, navy, 700)
        starts = sorted(sum((w[i+1]*bit for i, bit in enumerate(bits)), F(0))
                        for bits in product(range(2), repeat=j))
        length = F(1, M[j])
        gap = F(qs[j-1]-2, M[j])
        require(min(b-a-length for a, b in zip(starts, starts[1:])) == gap)
        require(starts[0] == 0 and starts[-1]+length == 1)
        line(x(0), row+13, x(1), row+13)
        for a in starts:
            rect(x(a), row, xy(784*length), 26, blue if a < F(1, 2) else teal, 1)
        if j == 1:
            for a in (F(0), F(1, 3), F(2, 3), F(1)):
                center(x(a), row-10, str(a), 16, grey, 650)
        center(522, row+59, f'{len(starts)} intervals of length {length}     ·     smallest gap {gap}', 18, navy, 600)
    finish(12, 'At depth three the intervals occupy just 8/105 of the unit line. Their endpoints are attainable codes.')


def exception():
    head(13, 'The first exception occurs at index three',
         'After two zeros, the third answer contributes 6/105. Subsequent answers together contribute at most 1/105.',
         'If the first exception is at the third index, the code lies between 6/105 and 7/105. '
         'The corresponding price decreases from about 4.1293 bits to 3.9069 bits. Both extremes occur.')
    lo, hi = w[3], w[3]+F(1, M[3])
    require(lo == F(6, 105) and hi == F(1, 15))
    x = lambda n: 108+112*n
    for start, end, c, title in ((0, 1, blue, 'Third absent'), (6, 7, teal, 'Third present')):
        center((x(start)+x(end))/2, 189, title, 18, c, 700)
        line(x(start), 222, x(end), 222, c, 14)
    line(x(1), 222, x(6), 222, rule, 2, '5 4')
    center(x(3.5), 207, 'Open gap of length 5/105', 18, grey, 650)
    for n in (0, 1, 6, 7):
        dot(x(n), 222, 8, blue if n <= 1 else teal)
        center(x(n), 262, '0' if n == 0 else f'{n}/105', 18, navy, 650)
    for pos, title in ((211, 'Exception indices'), (511, 'Code'), (793, 'Price in bits')):
        center(pos, 328, title, 18, grey, 650)
    for i, (msg, price) in enumerate((('Only 3', lo), ('All indices from 3', hi))):
        y = 373+65*i
        line(74, y-30, 926, y-30)
        center(211, y+7, msg, 19, navy, 600)
        center(511, y+7, f'{int(price*105)}/105', 20, teal, 700)
        center(793, y+7, f'{-log2(price):.4f}', 20, teal, 700)
    finish(13, 'The two endpoints differ in price by log₂(7/6) bits. A larger code gives a smaller price.')


def conjunction():
    head(14, 'Intersection can double the distance',
         'Take A = {1} and B = {2, 3, …}. Intersect each set with the same set C = {1}.',
         'The codes for B and A are one third and two thirds. Intersecting both sets with the singleton '
         'containing 1 sends the code for B to zero and leaves the code for A at two thirds.')
    a, b = w[1], F(1, M[1])
    require(a == 2*b and a == 2*(a-b))
    x = lambda n: 264+198*n
    for n, name in enumerate(('0', '1/3', '2/3', '1')):
        center(x(n), 175, name, 18, grey, 650)
        line(x(n), 190, x(n), 436, rule, 1.5, '4 4')
    for i, (name, left, label) in enumerate((('Original sets', 1, 'B'), ('After intersection', 0, 'B ∩ C'))):
        y = 250+125*i
        text(43, y+6, name, 19, navy, 700)
        line(x(0), y, x(3), y)
        line(x(left), y, x(2), y, navy, 3)
        dot(x(left), y, 9, blue)
        dot(x(2), y, 9, teal)
        center(x(left), y+38, label, 19, blue, 700)
        center(x(2), y+38, 'A' if not i else 'A ∩ C', 19, teal, 700)
        center((x(left)+x(2))/2, y-16, f'Distance  {(i+1)}/3', 18, navy, 650)
    finish(14, 'The common intersection removes all the mass of B. The input distance 1/3 becomes 2/3, attaining the factor two.')


def diameters():
    head(15, 'Matching the two extreme continuations',
         'Keep the first k answers fixed. Compare excluding every later index with including every later index.',
         'At k equal to 1, 2 and 3, the code distances are 1/3, 1/15 and 1/105. '
         'The output distances are 2/3, 8/15 and 16/35. A second pair across the first gap gives only 1/3 in output.')
    for x, name in ((210, 'Common prefix'), (554, 'Code distance'), (820, 'Output distance')):
        center(x, 175, name, 18, grey, 650)
    for i in range(4):
        k = i+1 if i < 3 else 1
        ds, dt = (F(1, M[k]), V[k]) if i < 3 else (w[1]-F(1, 3), V[1]-v[1])
        require(dt == [F(2, 3), F(8, 15), F(16, 35), F(1, 3)][i])
        y = 225+68*i
        line(44, y-32, 955, y-32)
        label = ('First answer', 'First two answers', 'First three answers', 'Across the first gap')[i]
        center(210, y+7, label, 19, navy if i < 3 else gold, 650)
        for x, value, colour, bg in ((554, ds, blue, pale), (820, dt, teal, mint)):
            rect(x-104, y-22, 208, 44, bg if i < 3 else sand, 5)
            center(x, y+7, str(value), 20, colour if i < 3 else gold, 700)
    finish(15, 'The codes 1/3 and 2/3 straddle the first gap. Their output distance is smaller than the first row’s 2/3.')


def plateaus():
    head(16, 'Exact values of the modulus on five scales',
         'Moving right shrinks the radius δ. The modulus is constant along each segment. Blank intervals are omitted.',
         'On a base two logarithmic axis for the reciprocal radius the known plateaus are at heights '
         '2/3, 8/15, 16/35, 32/77 and 384/1001. The first is a single point. The right ends mark primorial radii.')
    x = lambda z: xy(142+57*z)
    y = lambda z: xy(450-804*(z-.35))
    text(58, 166, 'Modulus', 17, grey, 650)
    for n in range(0, 15, 2):
        line(x(n), 435, x(n), 442, grey)
        center(x(n), 462, n, 16, grey)
    line(x(0), 435, x(14), 435, grey)
    center(520, 485, 'log₂(1/δ)', 17, navy, 650)
    for k in range(1, 6):
        gap = F(qs[k-1]-2, M[k])
        radius = F(1, M[k])
        # Every earlier split has a strictly larger gap. At this gap only the inner
        # endpoints can meet, with t-difference V[k] - v[k] at most V[k].
        require(all(F(qs[i-1]-2, M[i]) > gap for i in range(1, k)))
        require(radius <= gap and 0 <= V[k]-v[k] <= V[k])
        a, b, level = x(-log2(gap)), x(log2(M[k])), y(float(V[k]))
        right(127, level+6, str(V[k]), 17, navy, 600)
        line(x(0), level, b, level, rule, 1.1, '4 4')
        if a < b:
            line(a, level, b, level, teal, 5)
            dot(a, level, 5, teal)
        dot(b, level, 7, blue)
        center(b if k == 1 else (a+b)/2, level-14, f'k = {k}', 16, navy, 650)
    dot(618, 171, 7, blue)
    text(634, 177, 'Radius 1 / odd primorial', 17, blue, 600)
    finish(16, 'Both endpoints are included. For k = 3 the modulus equals 16/35 throughout the radius interval [1/105, 5/105].')


def prices():
    head(17, 'What it costs to keep reading',
         'Both panels count bits after k primes. The vertical scales differ so that both sequences are visible.',
         'At twelve odd primes, keeping only all-zero prefixes costs 47.112 bits and keeping the units '
         'costs 1.785 bits. The two rising sequences are plotted on separate scales.')
    require(qs[-1] == 41 and len(qs) == 12)
    for index, (title, top, col) in enumerate((('First nonzero', 50, blue), ('First zero', 2, teal))):
        x0 = 85+476*index
        y = lambda b: xy(418-201*b/top)
        text(x0, 173, title, 20, col, 700)
        for b in (0, top/2, top):
            line(x0, y(b), x0+387, y(b), rule if b else grey)
            right(x0-10, y(b)+6, f'{b:g}', 16, grey)
        for k in range(1, 13):
            b = log2(M[k]) if index == 0 else -log2(V[k])
            require(0 < b <= top)
            x = x0+32*k-16
            rect(x-9, y(b), 18, xy(y(0)-y(b)), col)
            center(x, 442, k, 15, grey, 500)
        right(x0+375, 198, f'{b:.3f} bits', 17, col, 700)
        center(x0+192, 474, 'Number of primes read', 16, navy, 600)
    line(495, 155, 495, 475)
    finish(17, 'Only the zero address keeps the first-nonzero scan going. Every unit keeps the first-zero scan going.')


def robin():
    head(18, 'The strict margin at 10,080',
         'For n = 2⁵ × 3² × 5 × 7, the odd wheel has 105 addresses. Including the prime 2 doubles its size.',
         'The density 48 over 105 becomes 48 over 210. The ratio of 156 over 175 to this full density '
         'is 39 over 10. The modulus 16 over 35 exceeds the threshold by approximately 0.006483.')
    exps = (5, 2, 1, 1)
    ps = [2]+qs[:3]
    n = prod(q**a for q, a in zip(ps, exps))
    B = prod(1-F(1, q**(a+1)) for q, a in zip(ps, exps))
    units = [sum(gcd(i, m) == 1 for i in range(m)) for m in (M[3], 2*M[3])]
    ratio = F(sum(d for d in range(1, n+1) if n % d == 0), n)
    require(n == 10080 and B == F(156, 175) and units == [48, 48])
    require(ratio == 2*B/V[3] == F(39, 10))
    threshold = 2*exp(-gamma)*B/log(log(n))
    margin = float(V[3])-threshold
    require(.4506599 < threshold < .4506600 and .0064829 < margin < .0064830)
    for i, (name, value, col) in enumerate((('Odd unit density', '48/105 = 16/35', teal),
                                            ('Full unit density', '48/210 = 8/35', blue),
                                            ('Divisor ratio', '(156/175) / (8/35) = 39/10', navy))):
        x = (160, 445, 776)[i]
        center(x, 178, name, 18, grey, 650)
        center(x, 214, value, 21, col, 700)
    line(42, 245, 955, 245)
    x = lambda a: xy(112+76000*(a-.449))
    for j in range(6):
        z = .449+.002*j
        center(x(z), 423, f'{z:.3f}', 16, grey, 500)
        line(x(z), 383, x(z), 394, grey)
    line(x(.449), 383, x(.459), 383, grey)
    line(x(threshold), 357, x(V[3]), 357, navy, 3)
    for pos, name, col in ((threshold, 'Robin threshold', gold), (float(V[3]), 'Modulus', teal)):
        center(x(pos), 285, name, 18, col, 700)
        center(x(pos), 314, f'{pos:.7f}', 19, col, 700)
        line(x(pos), 330, x(pos), 384, col, 2)
        dot(x(pos), 357, 7, col)
    center(500, 468, f'Margin  +{margin:.7f}', 21, navy, 700)
    finish(18, 'The comparison uses the odd density. The numerator consequently carries the factor 2.')


if __name__ == '__main__':
    scans()
    joint()
    greedy()
    gaps()
    exception()
    conjunction()
    diameters()
    plateaus()
    prices()
    robin()
    print('CH27 III–VI | Ten figures verified for the two readings, continuity and the Robin example.')
