"""Reproduce the de Finetti examples and limiting profile in Chapter 23."""
from collections import Counter
from fractions import Fraction as F
from math import erf, exp, log1p, pi, prod, sqrt
import ch04_geometry as g
from ch04_geometry import center, text, line, dot, rect, require, polygon
from ch04_geometry import teal, mint, blue, pale, gold, sand, grey, navy
from ch23_plate import head, finish, verify, cells


def orbit():
    states = [6100]
    squares = []
    for _ in range(4):
        squares.append(f'{states[-1]**2:08d}')
        states.append(int(squares[-1][2:6]))
    require(states == [6100, 2100, 4100, 8100, 6100])
    bits = ''.join(str(int(x >= 5000)) for x in states[:-1])
    require(bits == '1001')
    adjacent = [b + bits[(j+1) % 4] for j, b in enumerate(bits)]
    lag_two = [b + bits[(j+2) % 4] for j, b in enumerate(bits)]
    require(sorted(adjacent) == ['00', '01', '10', '11'])
    require(Counter(lag_two) == {'10': 2, '01': 2})
    head(17, 'A four-state clock passes the adjacent-pair test',
         'Square each state and read the central four digits. Record 1 for a state of at least 5000.',
         'The states 6100, 2100, 4100 and 8100 give the cyclic word 1001. '
         'Each adjacent bit pair occurs once. Two steps apart, the bits always differ.')
    for x, label in [(105, 'State'), (310, 'Eight-digit square'), (510, 'Bit'),
                     (693, 'One step apart'), (873, 'Two steps apart')]:
        center(x, 173, label, 17, grey, 650)
    for i, x in enumerate(states[:-1]):
        y = 214 + 62*i
        center(105, y+8, x, 24, navy, 600)
        rect(253, y-20, 114, 40, mint, 6)
        for j, digit in enumerate(squares[i]):
            mid = 2 <= j < 6
            center(310 + 25*(j-3.5), y+8, digit, 23, teal if mid else grey, 700 if mid else 400)
        center(510, y+8, bits[i], 24, navy, 650)
        for cx, word, fg, bg in [(693, adjacent[i], blue, pale), (873, lag_two[i], gold, sand)]:
            rect(cx-59, y-20, 118, 40, bg, 6)
            center(cx, y+8, word, 23, fg, 650)
    line(40, 440, 960, 440)
    text(55, 472, 'The last square returns the clock to 6100.', 17, teal, 650)
    center(693, 472, '4 distinct pairs', 17, blue, 650)
    center(873, 472, '2 distinct pairs', 17, gold, 650)
    finish('From a uniform phase the third bit is independent of the second and always opposite to the first.')


def blocks():
    prices = (F(1, 4), F(3, 4))
    majority = [3*p**2*(1-p)+p**3 for p in prices]
    require(majority == [F(5, 32), F(27, 32)])
    require(sum(prices) == sum(majority) == 1)
    diag = sum(p*p for p in majority)/2
    off = sum(p*(1-p) for p in majority)/2
    require((diag, off, 2*(diag-off)) == (F(377, 1024), F(135, 1024), F(121, 256)))
    head(18, 'Two majorities can detect a shared price',
         'Choose either price with equal weight. Given that price, six independent votes form two blocks of three.',
         'At prices one quarter and three quarters, the chances of a positive majority are 5/32 and 27/32. '
         'With a shared price each diagonal cell has mass 377/1024. With a fresh price per block all four cells have mass one quarter.')
    text(40, 170, 'ONE BLOCK GIVEN THE PRICE', 15, teal, 700, sp=1)
    text(538, 170, 'TWO BLOCKS AT A SHARED PRICE', 15, teal, 700, sp=1)
    line(498, 158, 498, 469)
    for x, label in [(101, 'Price'), (246, 'P(+ majority)'), (400, 'Mean sign')]:
        center(x, 220, label, 17, grey, 650)
    for i, p in enumerate(majority):
        cells(40, 242+73*i, 434, [prices[i], p, str(2*p-1).replace('-', '−')],
              [(navy, pale), (teal, mint), (gold, sand)], 58)
    center(258, 426, 'The two mean signs cancel.', 18, navy, 650)
    center(258, 457, 'Each block alone looks fair.', 17, grey)
    for i, sign in enumerate(['+', '−']):
        center(726+154*i, 220, 'Block B   '+sign, 17, grey, 650)
        center(588, 278+73*i, 'Block A   '+sign, 17, grey, 650)
        row = [off, diag] if i else [diag, off]
        cells(649, 242+73*i, 308, row, [(teal, mint) if p == diag else (gold, sand) for p in row], 58)
    center(750, 426, 'Correlation = 121/256', 18, navy, 650)
    center(750, 457, 'Each price gives the same square.', 17, grey)
    finish('Draw the price afresh for each block and all four cells have mass 1/4. The correlation falls to zero.')


def rows():
    primes = (3, 5, 7, 11, 13)
    sums = range(-5, 6, 2)
    wheel = 2*prod(primes)
    def histogram(population):
        counts = Counter(sum(1 if 2*(n % q) < q else -1 for q in primes) for n in population)
        return [counts[s] for s in sums]
    window = histogram(range(14, 170))
    full = histogram(range(wheel))
    require(window == [1, 13, 42, 53, 34, 13])
    require(full == [360, 2592, 7382, 10408, 7272, 2016])
    require(sum(window) == 156 and sum(full) == wheel == 30030)
    head(21, 'Five prime clocks in the Legendre window',
         'For q = 3, 5, 7, 11, 13 the sign is positive when twice the least residue is below q. No sign is flipped.',
         'Bars show population shares for sums from minus five to five in steps of two. '
         f'Counts in the window are {window}. Counts in the wheel are {full}.')
    for x, color, label in [(104, teal, 'Legendre window   ·   14 to 169'), (531, blue, 'Full wheel   ·   30,030 rows')]:
        rect(x, 154, 18, 15, color, 2)
        text(x+28, 168, label, 17, color, 650)
    for j in range(5):
        y = 390-47*j
        line(95, y, 957, y)
        text(85, y+5, f'{10*j}%', 14, grey, 600, 'end')
    for j, s in enumerate(sums):
        x = 165 + 144*j
        for offset, counts, col in [(-26, window, teal), (26, full, blue)]:
            height = round(470*counts[j]/sum(counts), 2)
            rect(x+offset-23, 390-height, 46, height, col, 2)
            center(x+offset, 381-height, counts[j], 15, col, 650)
        center(x, 418, f'{s:+}'.replace('-', '−'), 18, navy, 700)
    center(526, 459, 'Sum of the five signs on one row', 18, navy, 650)
    center(526, 482, 'Heights give percentages. Labels give row counts.', 16, grey)
    finish('Draw primes uniformly with replacement. On a fixed row of sum +3 the chance of a + is 4/5.')


def profile():
    def tv(c):
        if c == 0:
            return 0.
        a = sqrt(log1p(c)/(2*c))
        return erf(a*sqrt(1+c))-erf(a)
    require([round(tv(c), 6) for c in (1, 2, 4, 8)] == [.166064, .259359, .369793, .484328])
    head(22, 'How many reports expose a shared row?',
         'For almost every fixed choice of prime signs, let k reports and K primes grow with k/K tending to c.',
         'At c equal to one, the central excess of the standard normal over the normal with variance two is '
         '16.61 percent. Limiting total variation rises to 48.43 percent at c equal to eight.')
    text(40, 168, 'NORMAL DENSITIES AT c = 1', 15, teal, 700, sp=.7)
    text(541, 168, 'LIMITING TOTAL VARIATION', 15, teal, 700, sp=.7)
    for x, col, label in [(53, blue, 'Fair coins'), (244, teal, 'Hidden row')]:
        line(x, 198, x+23, 198, col, 3)
        text(x+32, 204, label, 16, col, 650)
    def coord(t, var):
        density = exp(-t*t/(2*var))/sqrt(2*pi*var)
        return round(260+53*t, 2), round(415-435*density, 2)
    crossing = sqrt(2*log1p(1))
    inner = [crossing*j/50 for j in range(-50, 51)]
    polygon([coord(t, 1) for t in inner]+[coord(t, 2) for t in reversed(inner)], sand, sand, 0)
    line(48, 415, 472, 415)
    for i in range(-4, 5, 2):
        center(260+53*i, 437, str(i).replace('-', '−'), 15, grey, 550)
    for x in (-crossing, crossing):
        line(*coord(x, 1), coord(x, 1)[0], 415, gold, 1.5, '4 4')
    def curve(points, col, width):
        coords = ' '.join(f'{x},{y}' for x, y in points)
        g.s.append(f'<polyline points="{coords}" fill="none" stroke="{col}" stroke-width="{width}"/>')
    for var, col in [(1, blue), (2, teal)]:
        curve([coord(j/30, var) for j in range(-120, 121)], col, 2.5)
    center(260, 474, 'Shaded excess = 16.61%', 17, gold, 650)
    for j in range(6):
        y = 415-42*j
        line(591, y, 951, y)
        text(581, y+5, f'{10*j}%', 14, grey, 600, 'end')
    def point(c):
        return round(591+45*c, 2), round(415-420*tv(c), 2)
    curve([point(i/25) for i in range(201)], teal, 3)
    for i in (0, 1, 2, 4, 6, 8):
        x, y = point(i)
        center(x, 437, i, 15, grey, 550)
        if i in (1, 2, 4, 8):
            dot(x, y, 5, gold)
            text(x+(9 if i < 8 else -8), y+21, f'{tv(i):.2%}', 15, gold, 650,
                 'start' if i < 8 else 'end')
    center(770, 474, 'Reports per prime   c', 17, navy, 650)
    finish('The hidden row is uniform in the Legendre window. The curve compares limiting variances 1 and 1 + c.')


if __name__ == '__main__':
    orbit()
    blocks()
    rows()
    profile()
    verify()
