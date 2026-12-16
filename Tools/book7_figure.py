"""Reproduce the two cutoff histograms and the ternary supports of selected launches."""
from collections import Counter
from math import gcd
import ch20_plate as window
import ch21_plate as slice_plot
from ch04_geometry import (blue, center, dot, gold, grey, line, mint, navy, pale,
                           paper, rect, require, rule, sand, teal, text)


def histogram():
    period = 30030

    def scores(parts):
        total = [0]*period
        for start, end, modulus in parts:
            n = sum(gcd(i, modulus) == 1 for i in range(start, end))
            for a in range(period):
                total[a] += n
                n += (gcd(a+end, modulus) == 1) - (gcd(a+start, modulus) == 1)
        return total

    f = scores([(14, 170, period)])
    r = scores([(14, 25, 6), (25, 49, 30), (49, 121, 210),
                (121, 169, 2310), (169, 170, period)])
    require(max(f) == min(r) == 33)
    require([a for a in range(period) if f[a] == r[a]] == [0])
    window.head('10a', 'One window at both extremes',
                'Shift the integers 14 to 169 together. Keep the two prime lists attached to their original rows.',
                'At a fixed cutoff of thirteen, 348 shifts attain 33 survivors. '
                'At the inclusive moving cutoff six do. The only overlap is the original placement.')
    xpos = lambda n: 74+65*(n-26)
    rect(xpos(33)-30, 148, 60, 332, sand, 9)
    line(40, 288, 960, 288)
    line(40, 326, 960, 326)
    for n in range(26, 40):
        center(xpos(n), 314, n, 19, gold if n == 33 else navy, 700)
    for counts, direction, base, colour in ((Counter(f), -1, 287, teal),
                                             (Counter(r), 1, 327, blue)):
        for n, v in counts.items():
            height = max(1.5, v/94)
            x = xpos(n)
            rect(x-22, base-height if direction < 0 else base,
                 44, height, gold if n == 33 else colour, 1)
            center(x, base + direction*(height+16)+5, f'{v:,}', 15.5,
                   gold if n == 33 else colour, 650)
    text(610, 186, 'Fixed cutoff', 22, teal, 700)
    text(610, 215, 'All primes through 13 on every row', 17, grey)
    text(610, 246, 'Maximum of 33 at 348 shifts', 18, navy, 600)
    text(51, 376, 'Moving cutoff', 22, blue, 700)
    text(51, 405, 'Each prime enters at its square', 17, grey)
    text(51, 436, 'Minimum of 33 at six shifts', 18, navy, 600)
    window.finish('Read survivors across the centre and the number of shifts on each bar. Only shift zero gives 33 on both lists.')
    window.verify()


def supports():
    slice_plot.head('11a', 'Which ternary cells survive a numerical cut?',
                    'Start at 1. Keep the launches with the first output’s residue modulo 109, then read the result modulo 27.',
                    'The empty word, A and AA visit 3, 9 and 27 cells. '
                    'Requiring launch indices divisible by three reduces the AA support to nine.')
    text(40, 169, 'Word', 16, grey, 650)
    center(140, 169, 'Stride', 16, grey, 650)
    center(225, 169, 'Step', 16, grey, 650)
    center(570, 169, 'Output residue modulo 27', 16, grey, 650)
    center(923, 169, 'Cells', 16, grey, 650)
    for j in range(27):
        center(284+22*j, 199, j, 13.5, grey, 500)
    for i, (k, h, expected) in enumerate(((0, 1, 3), (1, 1, 9), (2, 1, 27), (2, 3, 9))):
        def endpoint(j):
            t = (3**k-1)//2+3**k*j
            z = (4**(t+1)-1)//3
            for _ in range(k):
                require(z % 3 == 2)
                z = (2*z-1)//3
            return z

        t = 18//gcd(18, 3**k)
        step = t*h//gcd(t, h)
        z0 = endpoint(0)
        js = [n for n in range(0, 27*step, h) if (endpoint(n)-z0) % 109 == 0]
        require(js == list(range(0, 27*step, step)))
        cells = {endpoint(n) % 27 for n in js[:expected]}
        require(len(cells) == expected and endpoint(js[-1]+step) % 27 == z0 % 27)
        y = 232+i*57
        color = gold if i == 3 else teal
        text(40, y+6, ('Empty', 'A', 'AA')[k], 17, navy, 600)
        center(140, y+6, h, 18, color, 650)
        center(225, y+6, step, 18, navy, 600)
        for j in range(27):
            x = 284+22*j
            rect(x-9, y-15, 18, 30, color if j in cells else '#E4EBEB', 3)
        center(923, y+7, expected, 21, color, 700)
    text(40, 468, 'Stride restricts the initial index list. Step measures the spacing after both restrictions.', 17, grey)
    slice_plot.finish('At depth two the numerical period is two. A further stride of three changes the step to six and fixes one trit.')
    slice_plot.verify()


if __name__ == '__main__':
    histogram()
    supports()
    print('PASS | 30,030 aligned shifts, a unique tie and four numerical slices on the ternary clock.')
