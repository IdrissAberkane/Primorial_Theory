"""Recompute the eleven Chapter 26 I–III illustrations. Use --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from html import escape
from itertools import product
from math import exp, factorial, gcd, isqrt, log, log1p, prod
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import (ROOT, paper, teal, grey, navy, mint, blue, pale, gold,
                           sand, rule, violet, lilac, rect, text, line, dot,
                           center, right, require, arrow)

fog = '#E8EEEE'
gamma = 0.57721566490153286
primes = (2, 3, 5, 7, 11, 13)


def head(index, title, sub, desc):
    key = f'pt26-{index}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0, 0, 1000, 560, paper)
    text(40, 34, 'PRIMORIAL THEORY     /     BOOK IX', 13, teal, 700, sp=1.6)
    right(960, 34, f'CHAPTER 26      ·      FIG. 26.{index}', 13, grey, 650)
    text(38, 80, title, 33, navy, 700)
    text(40, 112, sub, 18, grey)
    line(40, 133, 960, 133)


def finish(index, foot):
    line(40, 498, 960, 498)
    text(40, 534, foot, 17, navy, 600)
    val = '\n'.join(g.s + ['</g>', '</svg>']) + '\n'
    doc = ET.fromstring(val)
    require(doc.get('aria-labelledby').split() == [doc[0].get('id'), doc[1].get('id')])
    path = ROOT / 'Figures' / 'Original' / f'CH26-{index:02}.svg'
    if '--write' in sys.argv:
        path.write_text(val, encoding='utf-8')
    require(path.read_text(encoding='utf-8') == val)


def ratio(n):
    return F(sum(d + (n//d if d*d != n else 0)
                 for d in range(1, isqrt(n)+1) if n % d == 0), n)


def exponent(n, q):
    j = 0
    while n % q == 0:
        n //= q
        j += 1
    return j


def gain(q, j):
    return log1p(1/sum(q**k for k in range(1, j+1)))


def scores():
    head(1, 'Which side of Euler’s constant?',
         'The score is F(n) = log R(n) − log log log n. Each stem starts at the same threshold.',
         'The excluded endpoint 5040 is above Euler’s constant. The scores at 7560, 10080, '
         '15120 and 55440 are below it. The last three scores fall and then rise.')
    ns = (5040, 7560, 10080, 15120, 55440)
    ys = lambda x: round(228+(gamma-x)*7150, 3)
    for t in (0.55, 0.56, 0.57, 0.58):
        line(111, ys(t), 952, ys(t))
        right(92, ys(t)+5, f'{t:.2f}', 16, grey)
    line(111, ys(gamma), 952, ys(gamma), navy, 2.2)
    right(92, ys(gamma)+7, 'γ', 23, navy, 700)
    rect(683, 206, 256, 20, paper)
    right(935, 222, f'γ = {str(gamma)[:10]}…', 18, navy, 650)
    for i, n in enumerate(ns):
        x = 186+168*i
        f = log(float(ratio(n)))-log(log(log(n)))
        require((f > gamma) == (n == 5040))
        c = gold if n == 5040 else blue if n == 7560 else teal
        line(x, 228, x, ys(f), c, 5)
        dot(x, ys(f), 9, c)
        label = ys(f)+(-18 if f > gamma else 30)
        rect(x-48, label-16, 96, 19, paper)
        center(x, label, f'{f:.6f}', 19, c, 700)
        center(x, 461, f'{n:,}', 20, navy, 700)
        center(x, 483, ('Excluded', 'Interval maximum', 'Record', 'Record', 'Record')[i], 15, c, 650)
    finish(1, 'The names below the integers refer to R(n). Setting a record for R does not fix the direction of F.')


def entrance():
    head(2, 'The first 5,039 integers after 5,040',
         'Each dot gives the largest divisor ratio in its interval. The dashed line is Robin’s threshold at 5,041.',
         'The largest ratio from 5041 through 10079 is 80/21 at 7560. This is less than '
         'the lowest threshold, approximately 3.816919. The next record is 39/10 at 10080.')
    floor = exp(gamma)*log(log(5041))
    pos = lambda t: round(374+960*(float(t)-3.4), 3)
    for x, v in ((40, 'Interval'), (207, 'Maximizer')):
        text(x, 165, v, 17, grey, 700)
    right(948, 165, 'Max. R', 17, grey, 700)
    for j in range(4):
        t = 3.4+j/10
        line(pos(t), 178, pos(t), 431)
        center(pos(t), 165, f'{t:.1f}', 16, grey, 600)
    line(pos(floor), 178, pos(floor), 431, gold, 2, '5 4')
    center(pos(floor), 165, f'{floor:.6f}', 17, gold, 700)
    winners = []
    for i in range(7):
        a, b = max(5041, 5040+720*i), 5759+720*i
        n = max(range(a, b+1), key=ratio)
        winners.append(n)
        value = ratio(n)
        c = teal if n == 7560 else blue
        y = 194+37*i
        text(40, y+6, f'{a:,} – {b:,}', 17, navy, 550)
        center(248, y+6, f'{n:,}', 18, c, 700)
        line(pos(3.4), y, pos(value), y, c, 3)
        dot(pos(value), y, 7, c)
        right(948, y+6, f'{float(value):.6f}', 18, c, 700)
    require(winners == [5460, 6300, 6720, 7560, 7920, 9240, 9360])
    require(max(map(ratio, winners)) == F(80, 21) < floor < ratio(5040) == F(403, 105))
    require(max(map(ratio, range(1, 5041))) == ratio(5040) < ratio(10080) == F(39, 10))
    center(500, 472, 'R(5,040) = 403/105           R(7,560) = 80/21           R(10,080) = 39/10', 19, navy, 650)
    finish(2, 'Every intervening ratio is below the first threshold. The threshold increases throughout this range.')


def digits():
    head(3, 'One more digit buys a smaller gain',
         'For n = 180, the three trains end after two, two and one fractional digits. All logarithms are natural.',
         'Each bar shows the increase of log R when a digit one is added in its base. The gains '
         'decrease to the right in every row, and downwards in every column. Grey bars are unbought digits.')
    n = 180
    values = []
    for x, t in ((66, 'Base'), (177, 'Train'), (282, 'Factor')):
        center(x, 166, t, 17, grey, 700)
    for j in range(3):
        center(459+198*j, 166, f'Gain at digit {j+1}', 17, grey, 700)
    for i, q in enumerate((2, 3, 5)):
        y = 221+82*i
        a = exponent(n, q)
        f = sum(F(1, q**k) for k in range(a+1))
        values.append(f)
        c, bg = ((teal, mint), (blue, pale), (violet, lilac))[i]
        center(66, y+6, q, 20, c, 700)
        rect(120, y-24, 114, 48, bg, 6)
        center(177, y+7, '1.'+'1'*a, 22, c, 700)
        center(282, y+7, f, 20, navy, 650)
        for j in range(1, 4):
            x = 375+(j-1)*198
            g0 = gain(q, j)
            col = c if j <= a else grey
            center(x+84, y-4, f'{g0:.4f}', 18, col, 700)
            rect(x, y+10, 168, 13, fog, 2)
            rect(x, y+10, round(g0*400, 3), 13, col, 2)
            require(gain(q+1, j) < g0 and gain(q, j+1) < g0)
    require(prod(values) == ratio(n) == F(91, 30))
    line(40, 438, 960, 438)
    text(42, 475, 'R(180) = (7/4) × (13/9) × (6/5) = 91/30', 20, navy, 700)
    rect(541, 460, 28, 12, grey, 2)
    text(582, 473, 'Grey bars show possible later digits.', 18, grey, 600)
    finish(3, 'Bars share a single scale. Each new digit in base q adds log q to the logarithm of the integer.')


def exchange():
    head(4, 'Three choices under a budget of 210',
         'The greedy rule buys the affordable digit with greatest gain in log R per unit of log size.',
         'The square-free winner is 210. Replacing 7 by 2 times 3 gives the unrestricted winner 180. '
         'Greedy spending takes the path 1, 2, 6, 12, 60, 120 and leaves the smaller ratio 3.')
    path = [1]
    available = [p for p in range(2, 211) if all(p % d for d in range(2, isqrt(p)+1))]
    while True:
        n = path[-1]
        qs = [q for q in available if n*q <= 210]
        if not qs:
            break
        q = max(qs, key=lambda p: gain(p, 1+exponent(n, p))/log(p))
        path.append(n*q)
    require(path == [1, 2, 6, 12, 60, 120])
    square_free = [n for n in range(1, 211) if all(n % (p*p) for p in available)]
    require(max(square_free, key=ratio) == 210)
    require(max(range(1, 211), key=ratio) == 180)
    require(210//7*6 == 180 and ratio(180)/ratio(210) == F(637, 576))
    text(40, 165, 'STRATEGY', 14, grey, 700, sp=1)
    center(481, 165, 'Choice of factors', 17, grey, 650)
    right(811, 165, 'Integer', 17, grey, 650)
    right(955, 165, 'Ratio R', 17, grey, 650)
    for i, (n, name, col, bg) in enumerate(((210, 'Square-free', blue, pale),
                                            (180, 'Exchange', teal, mint),
                                            (120, 'Greedy', gold, sand))):
        y = 216+93*i
        text(40, y+7, name, 20, col, 700)
        if i < 2:
            rect(232, y-27, 247, 54, fog, 5)
            center(355, y+8, '2 × 3 × 5', 22, navy, 600)
            center(501, y+8, '×', 22, grey, 650)
            rect(524, y-27, 168, 54, bg, 5)
            center(608, y+8, '7' if i == 0 else '(2 × 3)', 22, col, 700)
        else:
            for j, t in enumerate(path):
                x = 237+j*85
                if j:
                    arrow(x-60, y, x-27, gold)
                center(x, y+7, t, 19, col, 650)
        right(811, y+8, n, 22, navy, 650)
        right(955, y+8, ratio(n), 22, col, 700)
        line(40, y+45, 960, y+45)
    center(500, 479, 'From 60 the greedy step buys 2. Buying 3 instead gives 180 and a larger final ratio.', 18, navy, 650)
    finish(4, 'Replacing 7 by 6 multiplies the integer by 6/7 and the ratio by 637/576.')


def layers():
    head(5, 'Two records, each with four primorial layers',
         'Read each horizontal row as a product of the primes it contains. The bottom row is the first layer.',
         'The layers of 55440 are the primorials ending at 11, 3, 2 and 2. For 10810800 the endpoints '
         'are 13, 5, 3 and 2. The residual products 24 and 360 behave differently as products of factorials.')
    line(500, 153, 500, 480)
    for i, n in enumerate((55440, 10810800)):
        off = 48+475*i
        aa = [exponent(n, q) for q in primes]
        require(max(aa) == 4 and aa == sorted(aa, reverse=True))
        layers = [[q for q, a in zip(primes, aa) if a >= j] for j in range(1, 5)]
        require(prod(prod(row) for row in layers) == n)
        require(tuple(row[-1] for row in layers) == [(11, 3, 2, 2), (13, 5, 3, 2)][i])
        center(off+211, 176, f'n = {n:,}', 23, navy, 700)
        for j, row in enumerate(layers):
            y = 383-52*j
            col, bg = ((teal, mint), (blue, pale), (violet, lilac), (gold, sand))[j]
            for k, q in enumerate(row):
                x = off+54*k
                rect(x, y-22, 49, 44, bg, 4)
                center(x+24.5, y+7, q, 21, col, 700)
            line(off+54*len(row)+4, y, off+353, y, rule)
            right(off+416, y+6, f'{row[-1]}#', 19, col, 700)
        value = n//prod(layers[0])
        require(value == (24, 360)[i])
        require(value == factorial(4) if not i else
                value == 3*factorial(5) < factorial(6))
        line(off, 422, off+418, 422)
        center(off+209, 458, ('55,440 / 11# = 24 = 4!', '10,810,800 / 13# = 360 = 3 × 5!')[i], 19, navy, 650)
    finish(5, 'A factorial supplying 5 must reach 5! and 6! already exceeds 360. The remaining 3 cannot be supplied.')


def projective(q, a):
    """Normalized projective points grouped by the number of initial zeros."""
    return [(0,)*j+(1,)+w for j in range(a+1)
            for w in product(range(q), repeat=a-j)]


def binary_lines():
    points = projective(2, 2)
    require(len(points) == len(set(points)) == 7)
    require(set(points) == set(product(range(2), repeat=3))-{(0, 0, 0)})
    head(6, 'The first 1 divides seven lines into three groups',
         'Each nonzero binary triple spans a different line through the origin, hence a different projective point.',
         'The four triples starting with 1 form the open chart. The two starting with 01 and '
         'the single triple 001 give the other strata. The chart fraction is four sevenths.')
    for x, name in ((98, 'Initial zeros'), (409, 'Normalized triples'), (712, 'Free digits'), (880, 'Lines')):
        center(x, 164, name, 17, grey, 650)
    for j, (c, bg) in enumerate(((teal, mint), (blue, pale), (violet, lilac))):
        y = 216+83*j
        center(98, y+7, j, 22, c, 700)
        group = [v for v in points if v.index(1) == j]
        require(len(group) == 2**(2-j))
        for k, v in enumerate(group):
            x = 408+108*(k-(len(group)-1)/2)
            rect(x-48, y-27, 96, 54, bg, 6)
            for h, digit in enumerate(v):
                cx = x+27*(h-1)
                if h == j:
                    rect(cx-12, y-19, 24, 38, c, 4)
                center(cx, y+8, digit, 22, paper if h == j else navy, 700 if h == j else 500)
        center(712, y+7, 2-j, 21, navy, 600)
        center(880, y+7, len(group), 22, c, 700)
    line(40, 430, 960, 430)
    center(500, 471, 'Whole space / open chart     =     (4 + 2 + 1) / 4     =     1 + 1/2 + 1/4', 21, navy, 650)
    finish(6, 'A dark cell marks the first 1. Digits to its right can be chosen independently.')


def labels():
    head(7, 'The 28 points above the integer 12',
         'Pair a binary triple with a ternary pair. Each cell gives the divisor d from their initial zero counts.',
         'Four binary columns and three ternary rows meet in 12 open-chart cells of label 1. '
         'The six labels 1, 2, 3, 4, 6 and 12 occur respectively 12, 6, 4, 3, 2 and 1 times.')
    binary = projective(2, 2)
    ternary = projective(3, 1)
    colours = {1:(paper, teal), 2:(blue, pale), 3:(violet, lilac),
               4:(gold, sand), 6:(teal, mint), 12:(paper, navy)}
    text(54, 177, 'Base 3', 17, grey, 650)
    center(399, 164, 'Base 2', 17, grey, 650)
    for j, v in enumerate(binary):
        center(182+72*j, 198, ''.join(map(str, v)), 18, navy, 650)
    counts = Counter()
    for i, w in enumerate(ternary):
        y = 237+58*i
        center(84, y+7, ''.join(map(str, w)), 19, navy, 650)
        for j, v in enumerate(binary):
            x = 182+72*j
            d = 2**v.index(1)*3**w.index(1)
            counts[d] += 1
            col, bg = colours[d]
            rect(x-34, y-27, 68, 54, bg, 3)
            center(x, y+7, d, 21, col, 700)
    require(counts == {d: 12//d for d in colours})
    require(sum(counts.values()) == 12*ratio(12))
    line(696, 154, 696, 477)
    center(768, 173, 'Label d', 17, grey, 650)
    center(898, 173, 'Count 12/d', 17, grey, 650)
    for i, (d, (c, bg)) in enumerate(colours.items()):
        y = 207+i*43
        rect(733, y-18, 70, 36, bg, 5)
        center(768, y+6, d, 18, c, 700)
        center(898, y+6, counts[d], 19, navy, 650)
    center(400, 471, 'Open chart    12 / 28 = 3/7', 21, teal, 700)
    line(730, 449, 948, 449)
    center(768, 477, 'Total', 17, grey, 650)
    center(898, 477, sum(counts.values()), 20, navy, 700)
    finish(7, 'Each initial binary zero contributes a factor 2 to d. An initial ternary zero contributes a factor 3.')


def crt_grid():
    head(8, 'A complete arithmetic model modulo 72',
         'Each cell displays the unique residue with the given coordinates modulo 8 and modulo 9.',
         'The excluded row and column have 16 cells. The 56 eligible residues map two to one to 28 '
         'projective points. The 24 units map two to one to the 12 points of the open chart.')
    text(43, 163, 'Mod 8', 16, grey, 650)
    center(388, 159, 'Mod 9', 17, grey, 650)
    for i in range(9):
        center(144+60*i, 186, i, 16, grey, 650)
    counts, classes = Counter(), Counter()
    for b in range(8):
        y = 208+37*b
        center(69, y+6, b, 17, grey, 650)
        for t in range(9):
            x = 144+60*t
            r = next(k for k in range(t, 72, 9) if k % 8 == b)
            kind = 0 if not b or not t else (2 if gcd(r, 72) == 1 else 1)
            col, bg = ((grey, fog), (blue, pale), (paper, teal))[kind]
            rect(x-28, y-16.5, 56, 33, bg, 3)
            center(x, y+6, r, 17, col, 650 if kind == 2 else 500)
            counts[kind] += 1
            if kind:
                v = tuple(b//(2**j) % 2 for j in range(3))
                w = (t % 3, t//3)
                scalar = w[0] or w[1]
                z = tuple((digit*scalar) % 3 for digit in w)
                require((kind == 2) == (v[0] == z[0] == 1))
                classes[v, z] += 1
    require(counts == {0:16, 1:32, 2:24})
    require(classes == {k:2 for k in product(projective(2, 2), projective(3, 1))})
    line(680, 155, 680, 478)
    for i, (n, label, c) in enumerate(((24, 'Units', teal), (32, 'Other eligible', blue), (16, 'Excluded', grey))):
        y = 209+55*i
        rect(713, y-14, 28, 28, (teal, pale, fog)[i], 4)
        text(755, y+6, label, 18, navy, 600)
        right(947, y+7, n, 21, c, 700)
    line(709, 361, 949, 361)
    center(830, 402, 'Chart fraction', 17, grey, 650)
    center(830, 445, '24/56 = 12/28', 24, teal, 700)
    finish(8, 'Exclude multiples of 8 or 9. On the other cells, the two nonzero ternary scalars give two lifts per point.')


def extension():
    head(9, 'What survives when the last digit is erased?',
         'Passing from 12 to 24 adds one binary coordinate. Each old point has two lifts.',
         'Of 60 points above 24, the 56 with a nonzero binary prefix project two to one onto the 28 '
         'points above 12. All 24 chart points project. The four remaining points have no parent.')
    positions = (('Above 12', 7, 4), ('Above 24', 15, 8))
    groups = []
    for i, (name, width, chart) in enumerate(positions):
        binary = projective(2, 2+i)
        ternary = projective(3, 1)
        cells = list(product(binary, ternary))
        groups.append(cells)
        require(len(binary) == width and sum(v[0] for v in binary) == chart)
        start = (54, 411)[i]
        cx = start+(width*36-4)/2
        center(cx, 177, name, 21, navy, 700)
        for j, v in enumerate(binary):
            for k, w in enumerate(ternary):
                col = teal if v[0] and w[0] else (gold if not any(v[:3]) else pale)
                rect(start+j*36, 211+36*k, 32, 32, col, 3)
        center(cx, 392, ('12/28 = 3/7', '24/60 = 2/5')[i], 21, teal, 700)
    arrow(326, 281, 389, navy)
    center(357, 263, '× 2', 17, navy, 700)
    parents = Counter((v[:3], w) for v, w in groups[1] if any(v[:3]))
    require(parents == {key:2 for key in groups[0]})
    require(F(56, 60) == ratio(12)/ratio(24) == F(14, 15))
    for j in range(1, 8):
        line(409+72*j, 205, 409+72*j, 357, rule, 1.5)
    line(40, 418, 960, 418)
    for x, name, c in ((77, 'Open chart', teal), (347, 'Other retained points', pale),
                       (709, 'No parent', gold)):
        rect(x, 442, 25, 25, c, 3)
        text(x+36, 461, name, 18, navy, 650)
    finish(9, 'The chart fraction changes by the factor (2/5) / (3/7) = 14/15. Exactly 56 of 60 points have a parent.')


def margin():
    head(10, 'How much room does the open chart have?',
         'A positive gap means the chart fraction exceeds the required lower bound. The endpoint 5,040 is excluded.',
         'At 5040 the gap is negative. At 10080, 15120 and 55440 the gaps in probability units '
         'are approximately +0.003636, +0.006064 and +0.004000.')
    text(40, 166, 'Integer', 17, grey, 650)
    dot(254, 161, 7, teal)
    text(272, 167, 'Chart mass', 17, navy, 650)
    rect(460, 154, 14, 14, navy, 1)
    text(485, 167, 'Robin threshold', 17, navy, 650)
    right(957, 166, 'Signed gap', 17, grey, 650)
    axis = lambda z: round(160+19800*(z-.232), 3)
    for i in range(7):
        x = axis(.235+.005*i)
        line(x, 184, x, 443)
        center(x, 472, f'{.235+.005*i:.3f}', 16, grey, 600)
    for j, n in enumerate((5040, 10080, 15120, 55440)):
        y = 214+j*67
        mass = float(1/ratio(n))
        limit = exp(-gamma)/log(log(n))
        diff = mass-limit
        c = teal if diff > 0 else gold
        require((diff < 0) == (n == 5040))
        text(40, y+7, f'{n:,}', 20, navy, 650)
        if j == 0:
            text(40, y+28, 'Excluded', 15, gold, 600)
        line(axis(mass), y, axis(limit), y, c, 4)
        dot(axis(mass), y, 8, c)
        rect(axis(limit)-7, y-7, 14, 14, navy, 1)
        right(957, y+7, f'{diff:+.6f}'.replace('-', '−'), 20, c, 700)
    finish(10, 'The chart fraction is n/σ(n). Compare it with the reciprocal of the threshold for σ(n)/n.')


def lcm_scores():
    head(11, 'Every fixed train grows in both families',
         'Start with the least common multiple L of 1 through y. In the second family add y² binary digits.',
         'The score for L tends to Euler’s constant. For L times 2 raised to y squared, it tends '
         'to Euler’s constant minus log 2. Both plots use the same logarithmic horizontal scale.')
    upper = 100000
    sieve = bytearray([1])*(upper+1)
    for p in range(2, isqrt(upper)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((upper-p*p)//p+1)
    ps = [q for q in range(2, upper+1) if sieve[q]]
    require(len(ps) == 9592)
    rows = []
    for i in range(73):
        y = round(100*10**(i/24))
        x = 164+round(228*log(y/100)/log(10), 3)
        terms = []
        for q in ps:
            if q > y:
                break
            power = q
            while power*q <= y:
                power *= q
            terms.append((q, power))
        t = sum(log(power) for q, power in terms)
        log_r = sum(log1p(-1/(q*power))-log1p(-1/q) for q, power in terms)
        # 2^(-y²) < 10^-3000 here, too small to affect any plotted value.
        extra = -log1p(-1/(2*terms[0][1]))
        f0 = log_r-log(log(t))
        f1 = log_r+extra-log(log(t+y*y*log(2)))
        require(.535 < f0 < .58 and -.125 < f1 < -.075)
        rows.append((x, f0, f1))
    require(tuple(round(v, 6) for v in rows[-1][1:]) == (0.576917, -0.100133))
    for j, (cx, name) in enumerate(((164, '100'), (392, '1,000'), (620, '10,000'), (848, '100,000'))):
        line(cx, 156, cx, 268)
        line(cx, 315, cx, 427)
        center(cx, 470, name, 17, grey, 600)
    text(106, 470, 'y', 18, navy, 700)
    for i, (name, lim, col) in enumerate((('L', gamma, teal), ('L × 2', gamma-log(2), blue))):
        top = 156+i*159
        transform = lambda v: round(top+2400*((.58, -.075)[i]-v), 3)
        text(40, top+38, name, 19, col, 700)
        if i:
            text(86, top+28, 'y²', 15, col, 700)
        text(40, top+69, 'F(n)', 17, grey, 600)
        for v in ((.54, .56), (-.08, -.10))[i]:
            line(164, transform(v), 848, transform(v), fog, 1.4)
            right(957, transform(v)+5, f'{v:.2f}'.replace('-', '−'), 16, grey, 500)
        line(164, transform(lim), 848, transform(lim), gold, 1.5, '5 4')
        right(957, transform(lim)+6, ('γ', 'γ − log 2')[i], 18, gold, 650)
        for x, a, b in rows:
            dot(x, transform((a, b)[i]), 3.2, col)
    finish(11, 'The two vertical scales have the same magnification. Dashed lines mark the limiting scores.')


if __name__ == '__main__':
    scores()
    entrance()
    digits()
    exchange()
    layers()
    binary_lines()
    labels()
    crt_grid()
    extension()
    margin()
    lcm_scores()
    print('CH26 I–III | Eleven figures verified for Robin, primorial layers and projective charts.')
