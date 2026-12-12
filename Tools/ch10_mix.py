"""Reproduce the exact residue tables and sample the two analytic curves."""
from math import log
from fractions import Fraction
import ch04_geometry as g
from ch10_plate import head, finish, verify
from ch04_geometry import (navy, grey, rule, teal, mint, blue, pale,
                            gold, sand, line, rect, text, center, right,
                            label, dot, arrow, ring, require)


def tables():
    obs = [0, 0, 2, 1, 1, 5]
    rotated = [(x+4*j) % 6 for x in obs for j in range(3)]

    def counts(sample, d):
        return [[sum(x % 2 == i and x % 3 == j for x in sample)//d for j in range(3)]
                for i in range(2)]
    before = counts(obs, 1)
    after = counts(rotated, 3)
    require(before == [[2, 0, 1], [0, 2, 1]])
    require(after == [[1]*3]*2)
    head(5, 'Uniform margins can conceal dependence',
         'The six readings 0, 0, 2, 1, 1, 5 have equal counts in both parities and in all three ternary classes.',
         'Within each parity, average the three shifts by 0, 4 and 2 modulo six. '
         'Rows of counts 2, 0, 1 and 0, 2, 1 both become 1, 1, 1. '
         'The parity and ternary margins stay fixed. Entropy rises by two thirds of log two.')
    for off, vals, name, sub in [(40, before, 'INPUT', 'Joint counts out of six'),
                                 (559, after, 'OUTPUT', 'Average all three shifts')]:
        label(off, 164, name)
        right(off+398, 164, sub, 16, grey)
        center(off+201, 198, 'Residue modulo 3', 15, grey, 600)
        for j in range(3):
            center(off+108+j*93, 227, j, 17, navy, 600)
        center(off+370, 227, 'Total', 15, grey, 600)
        for i in range(2):
            y = 239+i*74
            text(off, y+39, ('Even', 'Odd')[i], 17, grey, 600)
            for j in range(3):
                n = vals[i][j]
                x = off+64+j*93
                stroke, fill = [(gold, sand), (teal, mint), (blue, pale)][n]
                rect(x, y, 88, 69, fill, 5)
                center(x+44, y+44, n, 28, stroke, 700)
            center(off+370, y+41, sum(vals[i]), 19, navy, 600)
        line(off, 393, off+398, 393, rule)
        text(off, 421, 'Total', 15, grey, 600)
        for j in range(3):
            center(off+108+j*93, 421, sum(row[j] for row in vals), 19, navy, 600)
        center(off+370, 421, sum(map(sum, vals)), 19, navy, 600)
    center(500, 300, 'A₃', 24, teal, 700)
    arrow(458, 321, 542, teal)
    for x, val, col, fill in ((239, 'Entropy    log 6 − (2/3) log 2', blue, pale),
                              (758, 'Entropy    log 6', teal, mint)):
        rect(x-199, 441, 398, 40, fill, 4)
        center(x, 467, val, 18, col, 600)
    finish('Averaging the ternary clock removes exactly (2/3) log 2 nats of dependence on parity.')


def curves():
    head(6, 'Which binary averages obey the exact law?',
         'Start at zero. Flip a bit with probability θ and forget the choice. Entropy and divergence are in nats.',
         'The entropy of the binary output and the divergence from the point input to the output '
         'meet at zero and one half. One quarter gives a gap of one quarter log three. '
         'At probability one the divergence is infinite.')
    x = lambda t: round(81+608*t, 3)
    y = lambda n: round(432-175*n, 3)
    for i, (name, col) in enumerate([('Entropy gain', teal), ('Input to output divergence', gold)]):
        a = [81, 303][i]
        line(a, 164, a+27, 164, col, 3)
        text(a+35, 169, name, 16, col, 600)
    for n in (0, 0.25, 0.5, 0.75, 1, 1.25):
        line(x(0), y(n), x(1), y(n), rule)
        right(68, y(n)+5, n, 14, grey)
    for i in range(5):
        t = i/4
        center(x(t), 454, ('0', '1/4', '1/2', '3/4', '1')[i], 15, grey, 600)
        if 0 < t < 1:
            line(x(t), y(0), x(t), y(1.25), rule, 1, '4,5')
    center(385, 481, 'Flip probability θ', 16, grey, 600)
    def entropy(t):
        return -t*log(t)-(1-t)*log(1-t) if 0 < t < 1 else 0
    def divergence(t):
        return -log(1-t)
    for fun, col, stop in ((divergence, gold, 288), (entropy, teal, 400)):
        coords = ' '.join(f'{x(i/400)},{y(fun(i/400))}' for i in range(stop+1))
        g.s.append(f'<polyline points="{coords}" fill="none" stroke="{col}" stroke-width="3"/>')
    line(x(.72), y(divergence(.72)), x(.72)-10, y(divergence(.72))+7, gold, 2.5)
    line(x(.72), y(divergence(.72)), x(.72)+2, y(divergence(.72))+12, gold, 2.5)
    text(x(.72)+12, y(divergence(.72))+4, 'to infinity', 14, gold, 600)
    line(x(.25), y(entropy(.25)), x(.25), y(divergence(.25)), blue, 3)
    for fun, col in ((entropy, teal), (divergence, gold)):
        dot(x(.25), y(fun(.25)), 5, col)
    for t in (0, .5):
        require(entropy(t) == divergence(t))
        ring(x(t), y(entropy(t)), 6, navy, 3)
    text(x(.25)+9, y(.465), '¼ log 3', 15, blue, 600)
    line(715, 152, 715, 477, rule)
    label(738, 168, 'EXACT FOR ALL INPUTS')
    for off, prob, name in [(200, Fraction(0), 'Identity'), (346, Fraction(1, 2), 'Uniform average')]:
        text(738, off+8, f'θ = {prob}', 18, navy, 700)
        text(738, off+33, name, 16, grey, 500)
        for i in range(2):
            for j in range(2):
                v = prob if i != j else 1-prob
                col, fill = {0: (grey, '#EFF1EF'), 1: (blue, pale),
                             Fraction(1, 2): (teal, mint)}[v]
                rect(738+110*j, off+45+40*i, 105, 36, fill, 4)
                center(790+110*j, off+69+40*i, str(v), 18, col, 600)
    finish('At θ = 1/4 the entropy gain exceeds the input to output divergence by (log 3)/4 nats.')


if __name__ == '__main__':
    tables()
    curves()
    verify()
    print('PASS | Figures 10.5 and 10.6, six CRT cells, three shifts and two binary kernels')
