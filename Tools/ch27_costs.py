"""Recompute the eight illustrations for Chapter 27 I–II. Use --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from html import escape
from math import gcd, log2, prod
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import (ROOT, paper, teal, grey, navy, mint, blue, pale, gold,
                           rule, violet, rect, text, line, dot,
                           center, right, require)
from ch26_window import xy, curve

fog = '#E8EEEE'


def head(index, title, sub, desc):
    key = f'pt27-{index}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0, 0, 1000, 560, paper)
    text(40, 34, 'PRIMORIAL THEORY     /     BOOK IX', 13, teal, 700, sp=1.6)
    right(960, 34, f'CHAPTER 27      ·      FIG. 27.{index}', 13, grey, 650)
    text(38, 80, title, 33, navy, 700)
    text(40, 112, sub, 18, grey)
    line(40, 133, 960, 133)


def finish(index, foot):
    line(40, 498, 960, 498)
    text(40, 534, foot, 17, navy, 600)
    val = '\n'.join(g.s + ['</g>', '</svg>']) + '\n'
    doc = ET.fromstring(val)
    require(doc.get('aria-labelledby').split() == [doc[0].get('id'), doc[1].get('id')])
    path = ROOT / 'Figures' / 'Original' / f'CH27-{index:02}.svg'
    if '--write' in sys.argv:
        path.write_text(val, encoding='utf-8')
    require(path.read_text(encoding='utf-8') == val)


def axes(top):
    x = lambda t: xy(92+842*t)
    y = lambda b: xy(435-244*b/top)
    for i in range(top+1):
        right(73, y(i)+6, i, 17, grey)
        line(x(0), y(i), x(1), y(i), rule if i else grey)
    for i, t in enumerate(('0', '1/4', '1/2', '3/4', '1')):
        line(x(i/4), 435, x(i/4), 442, grey)
        center(x(i/4), 466, t, 17, grey, 600)
    text(44, 168, 'Bits', 18, grey, 700)
    return x, y


def prices():
    head(1, 'The two costs of an answer',
         'The horizontal axis gives the fraction t of addresses where the answer is yes.',
         'The cost of forcing acceptance decreases to zero while that of forcing rejection increases. '
         'They meet at one bit when t is one half. At one quarter they are 2 and about 0.415 bits.')
    x, y = axes(5)
    line(x(.25), y(0), x(.25), y(5), grey, 1.6, '4 4')
    for yes, colour, start, message in ((True, teal, 245, 'Acceptance   −log₂ t'),
                                        (False, blue, 564, 'Rejection   −log₂(1 − t)')):
        line(start, 161, start+35, 161, colour, 4)
        text(start+46, 168, message, 19, colour, 650)
        curve(((x(i/512 if yes else 1-i/512), y(-log2(i/512))) for i in range(16, 513)), colour, 4)
        val = -log2(.25 if yes else .75)
        dot(x(.25), y(val), 7, colour)
        text(x(.25)+15, y(val)-(12 if yes else 20), '2 bits' if yes else f'{val:.3f} bits', 19, colour, 700)
    dot(x(.5), y(1), 7, navy)
    center(x(.5), y(1)-26, '1 bit', 18, navy, 700)
    finish(1, 'At t = 0, forcing acceptance costs infinitely many bits. At t = 1, forcing rejection does.')


def conditioning():
    head(2, 'Paying for a pair, then for one member',
         'Each strip has total mass one. The four addresses start with weights 1, 2, 3 and 6.',
         'The first two addresses occupy one quarter of the original strip. Conditioning on that pair '
         'gives weights one third and two thirds. Keeping only the first address costs another log base two of three bits.')
    labels = ('Original law', 'Keep A and B', 'Keep only A')
    colours = (teal, blue, violet, grey)
    weights = (1, 2, 3, 6)
    original = sum(weights)
    text(44, 170, 'Selection', 18, grey, 650)
    text(223, 170, 'Conditional mass by address', 18, grey, 650)
    right(949, 170, 'Total cost in bits', 18, grey, 650)
    for i, n in enumerate((4, 2, 1)):
        y = 225+90*i
        text(44, y+7, labels[i], 20, navy, 650)
        size = sum(weights[:n])
        left = 223
        for j in range(n):
            width = 528*weights[j]//size
            require(F(width, 528) == F(weights[j], size))
            rect(left, y-27, width, 54, colours[j])
            center(left+width/2, y+7, 'ABCD'[j], 19, paper, 700)
            left += width
        require(left == 751)
        right(949, y+7, ('0', '2', '2 + log₂ 3')[i], 22, navy, 700)
    require(original == 12 and F(sum(weights[:2]), original) == F(1, 4))
    center(487, 478, 'A keeps one third of the mass of the pair.', 18, teal, 650)
    finish(2, 'The two successive selections cost 2 + log₂ 3 = log₂ 12 bits, the direct price of A.')


def lifts():
    head(3, 'Three lifts for each residue',
         'Accept residues 1 and 2 modulo 5. Each column contains all addresses with the same answer.',
         'The five old classes each split into three equal pieces. Classes 1 and 2 give six accepted '
         'addresses out of fifteen. The fraction stays at two fifths.')
    old = {1, 2}
    new = {x for x in range(15) if x % 5 in old}
    require(new == {1, 2, 6, 7, 11, 12} and F(len(new), 15) == F(len(old), 5))
    text(42, 196, 'Modulo 5', 20, navy, 650)
    text(42, 342, 'Modulo 15', 20, navy, 650)
    for j in range(5):
        x = 238+119*j
        col, bg = (teal, mint) if j in old else (grey, fog)
        rect(x-49, 162, 98, 54, col, 5)
        center(x, 196, j, 21, paper, 700)
        line(x, 216, x, 248, col, 2)
        rect(x-49, 248, 98, 177, bg, 5)
        for k in range(3):
            y = 277+59*k
            center(x, y+7, j+5*k, 21, col, 700)
            if k < 2:
                line(x-39, y+30, x+39, y+30, paper, 2)
    for y, msg in ((196, '2 / 5'), (342, '6 / 15')):
        center(887, y, msg, 25, teal, 700)
    center(478, 470, 'The accepted columns carry exactly the same total mass.', 18, teal, 650)
    finish(3, 'Refining the address preserves both costs whenever the answer depends only on the old residue.')


def powers():
    head(4, 'Bracketing the price with powers of two',
         'Repeat a test of mass 3/4 independently. Each dot marks the mass left after n successes.',
         'After five trials the mass is 243 over 1024. This is strictly between one eighth and one quarter. '
         'The cost per trial therefore lies between two fifths and three fifths of a bit.')
    pos = lambda t: xy(166+632*t)
    for d in (1, 2, 4, 8):
        x = pos(1/d)
        line(x, 186, x, 448, rule, 1.5, '5 3')
        center(x, 170, str(F(1, d)), 18, navy, 650)
    text(50, 170, 'Trials', 18, grey, 650)
    right(951, 170, 'Mass', 18, grey, 650)
    for n in range(1, 6):
        p = F(3, 4)**n
        j = next(k for k in range(n+1) if F(1, 2**(k+1)) < p <= F(1, 2**k))
        y = 213+(n-1)*53
        col, bg = (teal, mint) if n == 5 else (blue, pale)
        a, b = pos(2**(-j-1)), pos(2**-j)
        line(a, y, b, y, bg, 17)
        for edge in a, b:
            line(edge, y-10, edge, y+10, col, 2)
        dot(pos(p), y, 7, col)
        center(74, y+7, n, 20, col, 700)
        right(951, y+7, str(p), 19, col, 650)
    require(j == 2 and p == F(243, 1024))
    center(495, 475, '1/8  <  243/1024  <  1/4', 21, teal, 700)
    finish(4, 'The two bounds on the price per trial differ by 1/n bit. At five trials this width is 1/5 bit.')


primes = (2, 3, 5, 7)
P = prod(primes)
starts = [x for x in range(P) if gcd(x*(x+2), P) == 1]


def allowed(q, h):
    bad = {(-v) % q for v in (0, 2, h, h+2)}
    return set(range(q))-bad


def overlap(h):
    both = [x for x in starts if (x+h) % P in starts]
    require(len(both) == prod(len(allowed(q, h)) for q in primes))
    return both


def sieve():
    head(5, 'How one prime can rule out a shift',
         'Keep x when none of x, x + 2, x + h and x + h + 2 is divisible by the row prime q.',
         'For shift six, the prime rows 2, 3, 5 and 7 leave 1, 1, 1 and 3 residues. '
         'For shift two, the prime 3 rules out every residue. Coloured cells survive.')
    line(500, 151, 500, 475)
    for i, h in enumerate((6, 2)):
        x0 = 45+i*475
        col = (teal, blue)[i]
        center(x0+215, 171, f'Shift h = {h}', 22, col, 700)
        for left, name in ((20, 'q'), (204, 'Allowed x in colour'), (406, 'Count')):
            center(x0+left, 205, name, 17, grey, 600)
        counts = []
        for j, q in enumerate(primes):
            y = 243+52*j
            good = allowed(q, h)
            counts.append(len(good))
            center(x0+20, y+7, q, 20, navy, 700)
            for x in range(q):
                left = x0+58+44*x
                rect(left, y-19, 38, 38, col if x in good else fog, 4)
                center(left+19, y+7, x, 18, paper if x in good else grey, 650)
            center(x0+406, y+7, len(good), 21, col if good else gold, 700)
        require(prod(counts) == len(overlap(h)))
        center(x0+215, 467, ' × '.join(map(str, counts)) + f' = {prod(counts)}', 22, col, 700)
    finish(5, 'For h = 2, the offsets 0, 2 and 4 cover all three residues modulo 3.')


def pairs():
    head(6, 'Which of the fifteen starts survive twice?',
         'Each column starts with x and x + 2 both coprime to 210. A filled dot means the shifted pair also passes.',
         'All fifteen starts pass shift zero. Exactly 11, 101 and 191 pass shift six. None pass shift two.')
    require(len(starts) == 15 and overlap(6) == [11, 101, 191] and not overlap(2))
    text(43, 183, 'Start x', 18, grey, 650)
    right(958, 183, 'Total', 18, grey, 650)
    for i, x in enumerate(starts):
        pos = 148+50*i
        if x in overlap(6):
            rect(pos-22, 151, 44, 280, mint, 6)
        center(pos, 183, x, 18, teal if x in overlap(6) else navy, 700)
    for j, h in enumerate((0, 6, 2)):
        both = overlap(h)
        y = 240+78*j
        col = (blue, teal, gold)[j]
        text(43, y+7, f'h = {h}', 20, col, 700)
        for i, x in enumerate(starts):
            pos = 148+50*i
            dot(pos, y, 11, col if x in both else rule)
            if x not in both:
                dot(pos, y, 8, paper)
        right(949, y+7, len(both), 23, col, 700)
    center(500, 470, 'At shift 6 the second pair passes at 3 of 15 starts.', 19, teal, 700)
    finish(6, 'Keeping 11, 101 and 191 costs an additional log₂ 5 bits. The two tests use the same x.')


def counts():
    head(7, 'All 210 shifts of the twin sieve',
         'A shift contributes one count for every start that passes both tests. Only multiples of six contribute.',
         'Of the 210 shifts, 175 have zero common starts. The 35 other shifts have '
         '3, 4, 5, 6, 8, 9, 10, 12 or 15 common starts with respective frequencies 8, 4, 2, 8, 4, 4, 2, 2 and 1.')
    values = [len(overlap(h)) for h in range(P)]
    require(all((n > 0) == (h % 6 == 0) for h, n in enumerate(values)))
    freq = Counter(values)
    require(freq == {0:175, 3:8, 4:4, 5:2, 6:8, 8:4, 9:4, 10:2, 12:2, 15:1})
    require(sum(values) == len(starts)**2)
    text(44, 176, 'All shifts', 18, navy, 650)
    cut = 174+780*freq[0]//P
    rect(174, 149, cut-174, 40, fog, 3)
    rect(cut, 149, 954-cut, 40, teal, 3)
    center((174+cut)/2, 176, '175 with no overlap', 18, navy, 700)
    center((954+cut)/2, 176, '35 others', 18, paper, 700)
    text(44, 233, 'Number of shifts with positive overlap', 18, teal, 650)
    line(64, 413, 947, 413, grey)
    for k in range(1, 16):
        x = 97+58*(k-1)
        n = freq[k]
        if n:
            rect(x-17, 413-18*n, 34, 18*n, teal)
            center(x, 403-18*n, n, 19, teal, 700)
        center(x, 439, k, 17, navy if n else grey, 600)
    center(500, 476, 'Common starts', 18, navy, 650)
    finish(7, 'Counting all common starts over all shifts gives 225, one for each ordered pair of the 15 starts.')


def continuity():
    head(8, 'How far can the cost move?',
         'Both events have mass at least a. The horizontal axis gives the upper bound d on their disagreement.',
         'The largest change in acceptance cost is the log base two of the ratio of min(a + d, 1) to a. '
         'For a equal to one eighth the limit is three bits. For a half it is one bit.')
    x, y = axes(3)
    for a, col, start in ((F(1, 8), teal, 268), (F(1, 2), blue, 535)):
        def bound(d):
            high = min(a+d, 1)
            require(high-a <= d and a <= high <= 1)
            return log2(high/a)
        line(start, 161, start+35, 161, col, 4)
        text(start+47, 168, f'Minimum mass  {a}', 18, col, 650)
        cap = bound(1-a)
        require(bound(F(1)) == cap == -log2(a))
        line(x(1-a), y(cap), x(1-a), y(0), col, 1.5, '4 4')
        curve(((x(i/256), y(bound(F(i, 256)))) for i in range(257)), col, 4)
        dot(x(1-a), y(cap), 7, col)
        if a == F(1, 8):
            center(x(1-a), 466, '7/8', 17, teal, 700)
        center(x(.71), y(cap)+(-16 if cap == 1 else 68), f'Ceiling of {int(cap)} bit' + ('s' if cap > 1 else ''), 18, col, 700)
    finish(8, 'Nested events of masses a and min(a + d, 1) attain the bound. At mass one the curve levels off.')


if __name__ == '__main__':
    prices()
    conditioning()
    lifts()
    powers()
    sieve()
    pairs()
    counts()
    continuity()
    print('CH27 I–II | Eight figures verified for bit costs, shared addresses and twin sieve counts.')
