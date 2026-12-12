"""Reproduce the overlap matrix and the two inverse-multiplier balances."""
from fractions import Fraction as F
import sys
import ch04_geometry as geometry
from ch08_plate import head, finish, verify
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, blue, pale,
                           violet, gold, sand, line, rect, text, center, right, label,
                           dot, ROOT, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch08_dual import brackets, crossing, schedules_at, follow


def overlap():
    head(5, 'One V gives 24 addresses on 20 input phases',
         'Each row places the single V before a different X. The other three letters are forced by the starting residue.',
         'The four input residues 4, 6, 10 and 16 each support two legal addresses. Seven phases are unused. '
         'At forty X steps the mean first reaches one at a budget of seven V steps.')
    hits = schedules_at(3, 1)
    counts = [sum(i in h for h in hits) for i in range(27)]
    require(counts.count(2) == 4 and counts.count(1) == 16 and counts.count(0) == 7)
    require(follow(4, (1, 0, 0)) == ('ACC', 17) and follow(4, (0, 1, 0)) == ('CCC', 33))
    text(41, 167, 'u mod 27', 16, grey, 600)
    for i, count in enumerate(counts):
        x = 148+30.6*i
        center(x, 167, i, 16, gold if count == 2 else grey, 700)
        for j, h in enumerate(hits):
            y = 196+35*j
            col = (gold if count == 2 else teal) if i in h else '#E9EEEF'
            rect(round(x-13.5, 1), y-14, 27, 28, col, 4)
            if i in h:
                dot(round(x, 1), y, 4, paper)
        center(x, 313, count, 18, (grey, teal, gold)[count], 700)
    for j, name in enumerate(('VXXX', 'XVXX', 'XXVX')):
        text(41, 203+35*j, name, 19, navy, 700)
    line(40, 287, 960, 287)
    text(41, 313, 'Hits', 18, navy, 600)
    rect(40, 335, 920, 43, sand, 5)
    text(55, 363, 'At u = 4', 18, gold, 700)
    text(185, 363, 'VACC  →  17', 18, ink, 600)
    text(382, 363, 'CVCC  →  33', 18, ink, 600)
    text(602, 363, 'The second output is 2 × 17 − 1.', 18, ink, 500)
    text(41, 417, 'Horizontal depth  k', 18, grey, 600)
    text(41, 460, 'First exact V count with mean ≥ 1', 18, blue, 600)
    for j, k in enumerate((3, 8, 16, 40, 80, 160, 320, 640)):
        x = 400+75*j
        center(x, 417, k, 17, grey, 600)
        rect(x-30, 433, 60, 39, pale, 5)
        center(x, 460, crossing(k), 21, blue, 700)
    finish('The mean counts all legal addresses and averages over the starting residue modulo 3ᵏ.')


def power(x, i):
    # A rational approximation below x^(i/64), with error below 10^(-10).
    scale = 10**10
    target = x**i * scale**64
    lo, hi = 0, 4*scale
    require(hi**64 > target)
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**64 > target:
            hi = m
        else:
            lo = m
    return F(lo, scale)


def pressure(i):
    return (power(F(3, 2), i) + power(F(3, 4), i))/3 + power(F(1, 4), i)


def point(i):
    return round(93+5.5*(i-48), 2), round(float(326-1900*(pressure(i)-1)), 4)


def rounded(pair):
    low, high = map(lambda x: round(x*10**6), pair)
    require(low == high)
    return f'{low//10**6}.{low%10**6:06}'


def balances():
    head(6, 'The inverse multiplier balances twice',
         'Average over input phases, weight each address by its inverse multiplier to the power s and end in X.',
         'At s equal to 1 and 2, the ratio between successive length sums is exactly one. '
         'At nine eighths the vertical, horizontal and total length ratios are each strictly below one.')
    label(42, 165, 'RATIO OF SUCCESSIVE LENGTH SUMS')
    line(648, 155, 648, 473)
    rect(181, 174, 352, 258, mint)
    for y in (108, 104, 100, 96):
        pos = 326-19*(y-100)
        right(81, pos+6, f'{y/100:.2f}', 16, navy if y == 100 else grey, 600)
        line(93, pos, 621, pos, navy if y == 100 else rule, 1.5 if y == 100 else 1)
    for i, s in zip((48, 64, 80, 96, 112, 128, 144), ('¾', '1', '1¼', '1½', '1¾', '2', '2¼')):
        x, y = point(i)
        center(x, 458, s, 17, ink, 600)
        if i in (64, 128):
            line(x, 174, x, 432, teal, 1.5, '4,4')
    center(356, 483, 'Exponent s', 16, grey, 500)
    for left, end, color in [(48, 64, gold), (64, 128, teal), (128, 144, gold)]:
        points = ' '.join(f'{x},{y}' for x, y in (point(i) for i in range(left, end+1)))
        geometry.s.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3.5"/>')
    for i in (64, 128):
        x, y = point(i)
        dot(x, y, 6, navy)
    x, y = point(72)
    dot(x, y, 6, violet)
    line(x, y-8, x, 281, violet, 1.5)
    text(x+10, 287, 's = 9/8', 17, violet, 700)
    center(357, 212, 'Finite total mass', 20, teal, 700)
    center(357, 238, '1 < s < 2', 17, teal, 600)
    label(669, 165, 'AT THE TWO BALANCES')
    for j, (name, left, rightval) in enumerate((
            ('Exponent', '1', '2'), ('Mass per k', '1', '1'), ('Mass per v', '3', '15'))):
        yy = 200+32*j
        text(670, yy, name, 17, grey if j == 0 else ink, 500)
        center(859, yy, left, 18, navy, 700)
        center(935, yy, rightval, 18, navy, 700)
    line(670, 281, 960, 281)
    label(669, 312, 'AT NINE EIGHTHS', violet)
    numbers = brackets()
    for j, (name, i) in enumerate((('Per added X', 3), ('Per added V', 4),
                                   ('Per extra letter', 2), ('Total mass', 5))):
        y = 347+38*j
        text(669, y, name, 17, ink, 500)
        right(954, y, rounded(numbers[i]), 19, violet, 700)
    finish('Each ratio sums over the other free counts. These weights use the slope alone, before affine corrections.')


if __name__ == '__main__':
    overlap()
    balances()
    verify()
    print('PASS | 2 Chapter 8 plates, one-V overlap matrix and both inverse-multiplier balances')
