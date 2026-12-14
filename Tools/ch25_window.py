"""Recompute the five translated-window figures. Use --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from html import escape
from math import ceil, gcd
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import (ROOT, paper, teal, grey, navy, mint, blue, pale, gold,
                           sand, rule, rect, text, line, dot, center, right, require)


def head(index, title, sub, desc):
    key = f'pt25-{index}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0, 0, 1000, 560, paper)
    text(40, 34, 'PRIMORIAL THEORY     /     BOOK IX', 13, teal, 700, sp=1.6)
    right(960, 34, f'CHAPTER 25      ·      FIG. 25.{index}', 13, grey, 650)
    text(38, 80, title, 33, navy, 700)
    text(40, 112, sub, 18, grey)
    line(40, 133, 960, 133)


def finish(index, foot):
    line(40, 498, 960, 498)
    text(40, 534, foot, 17, navy, 600)
    val = '\n'.join(g.s + ['</g>', '</svg>']) + '\n'
    doc = ET.fromstring(val)
    require(doc.get('aria-labelledby').split() == [doc[0].get('id'), doc[1].get('id')])
    path = ROOT / 'Figures' / 'Original' / f'CH25-{index:02}.svg'
    if '--write' in sys.argv:
        path.write_text(val, encoding='utf-8')
    require(path.read_text(encoding='utf-8') == val)


def counts(H, P=210, twin=True):
    good = [gcd(n*(n+2) if twin else n, P) == 1 for n in range(P)]
    return [sum(good[(a+j) % P] for j in range(H)) for a in range(P)]


def nested():
    head(1, 'Which starts still give an empty window?',
         'Test n and n + 2 at 2, 3, 5 and 7. Extend each of the 210 windows from its original start.',
         'The counts of empty starts for lengths 1, 6, 12, 18 and 40 are 195, 120, 48, 24 and 0. '
         'Among starts empty through six sites, two fifths remain empty through twelve.')
    text(40, 169, 'LENGTH', 14, grey, 700, sp=1)
    text(146, 169, 'STILL EMPTY', 14, gold, 700, sp=1)
    right(671, 169, 'ALL 210 STARTS', 14, grey, 700)
    center(748, 169, 'Count', 16, navy, 650)
    center(880, 169, 'Share of prior', 16, navy, 650)
    prior = set(range(210))
    for j, (H, target) in enumerate([(1, 195), (6, 120), (12, 48), (18, 24), (40, 0)]):
        empty = {a for a, s in enumerate(counts(H)) if s == 0}
        require(empty < prior and len(empty) == target)
        y = 204 + 49*j
        center(71, y+7, H, 21, navy, 700)
        rect(146, y-13, 525, 26, '#E2E9E9', 3)
        if empty:
            rect(146, y-13, 2.5*len(empty), 26, gold, 3)
        center(748, y+7, len(empty), 21, gold, 700)
        center(880, y+7, F(len(empty), len(prior)), 21, teal, 650)
        prior = empty
    rect(40, 438, 920, 41, mint, 5)
    center(500, 465, 'At length 18 the fraction still empty is (13/14) × (8/13) × (2/5) × (1/2) = 4/35.', 19, teal, 650)
    finish(1, 'Each factor measures the additional restriction on starts that passed every earlier emptiness test.')


def six_sites():
    head(2, 'Six consecutive sites under two tests',
         'Each test uses every starting residue modulo 210 exactly once. S counts the surviving sites.',
         'The numbers of starts with zero, one or two survivors are 12, 108, 90 for one taboo '
         'and 120, 90, 0 for twin taboos. The second count is Bernoulli and attains the variance bound.')
    samples = [counts(6, twin=twin) for twin in (False, True)]
    laws = [Counter(s) for s in samples]
    require(laws == [{0: 12, 1: 108, 2: 90}, {0: 120, 1: 90}])
    for j, (x, label, col) in enumerate([(175, 'Test n alone', blue), (415, 'Test n and n + 2', teal)]):
        rect(x, 154, 19, 17, col, 3)
        text(x+30, 169, label, 17, col, 650)
    right(954, 168, 'NUMBER OF STARTS', 14, grey, 700)
    for k in range(3):
        y = 211 + 74*k
        center(91, y+14, f'S = {k}', 21, navy, 650)
        for j, col in enumerate((blue, teal)):
            val = laws[j][k]
            top = y + 24*j - 15
            if val:
                rect(175, top, 6*val, 19, col, 3)
            text(185 + 6*val, top+16, val, 18, col, 700)
    mu = F(sum(samples[1]), 210)
    var = F(sum(x*x for x in samples[1]), 210) - mu**2
    require((mu, var, var/(mu**2+var)) == (F(3, 7), F(12, 49), F(4, 7)))
    rect(40, 419, 920, 57, mint, 6)
    center(500, 454, 'Twin test      μ = 3/7      ·      Var(S) = 12/49      ·      Pr(S = 0) = 120/210 = 4/7', 20, teal, 650)
    finish(2, 'Equality in the Cauchy bound holds here because every nonempty twin window has exactly one survivor.')


def sieving():
    head(3, 'How many sites can one prime remove?',
         'Follow the same forty positions from 8 to 47. A prime q removes a remaining n if it divides n or n + 2.',
         'There are 40 sites, then 20, 7, 5 and 4 after the successive prime tests. '
         'The test at five deletes 23 and 35. Seven deletes 47. Both losses are at most four.')
    dot(53, 161, 7, teal)
    text(69, 167, 'Still present', 16, teal, 650)
    text(221, 168, '×', 23, gold, 700)
    text(244, 167, 'Removed at this step', 16, gold, 650)
    center(905, 167, 'Remaining', 16, navy, 650)
    row = list(range(8, 48))
    for i, n in enumerate(row):
        if i % 5 == 0 or i == 39:
            center(153+17*i, 200, n, 14, grey, 600)
    kept = set(row)
    for i, q in enumerate((None, 2, 3, 5, 7)):
        y = 226 + 42*i
        new = {n for n in kept if q is None or n*(n+2) % q}
        require(len(new) == [40, 20, 7, 5, 4][i])
        if q == 3:
            require(sorted(new) == [11, 17, 23, 29, 35, 41, 47])
        if q in (5, 7):
            require(kept-new == ({23, 35} if q == 5 else {47}))
            require(len(kept-new) <= 2*ceil(len(row)/(6*q)) <= 4)
        text(40, y+6, f'q = {q}' if q else 'Start', 18, navy, 650)
        for j, n in enumerate(row):
            x = 153+17*j
            if n in new:
                dot(x, y, 6.4, teal)
            elif n in kept:
                line(x-4.5, y-4.5, x+4.5, y+4.5, gold, 2.8)
                line(x-4.5, y+4.5, x+4.5, y-4.5, gold, 2.8)
            else:
                dot(x, y, 2.3, rule)
        center(905, y+7, len(new), 22, teal, 700)
        kept = new
    rect(40, 431, 920, 46, sand, 6)
    center(500, 460, 'Five removes 23 and 35. Seven removes 47. Each step can delete at most four sites.', 18, gold, 650)
    finish(3, 'After 2 and 3 only n ≡ 5 mod 6 remains. Each of the two forbidden classes then meets it at most twice.')


def square():
    head(4, 'A cutoff limits the cost of adding a prime',
         'Use threshold 2 and rational weights 1/3, 1/2, 3/4 and 1 for the primes 2, 3, 5 and 7.',
         'For every divisor d of 30 the weight h(d) drops by at most one upon adding the prime seven. '
         'The drops for d equal to 10, 15 and 30 are 11/12, 3/4 and 5/12 respectively.')
    weights = {2: F(1, 3), 3: F(1, 2), 5: F(3, 4), 7: F(1)}
    def h(d):
        return max(F(0), 2-sum(w for q, w in weights.items() if d % q == 0))
    center(71, 168, 'd', 18, navy, 650)
    for x, name, col in [(130, 'RETAINED', teal), (300, 'LOST', gold)]:
        rect(x, 155, 16, 15, col, 2)
        text(x+25, 168, name, 14, col, 700, sp=1)
    for x, name, col in [(640, 'h(d)', navy), (765, 'h(7d)', teal), (895, 'Loss', gold)]:
        center(x, 168, name, 17, col, 650)
    line(340, 181, 340, 449, grey, 1, '3 4')
    for j, d in enumerate([i for i in range(1, 31) if 30 % i == 0]):
        y = 199 + 33*j
        v, u = h(d), h(7*d)
        require(0 <= v-u <= weights[7] and v-u == min(v, weights[7]))
        center(71, y+6, d, 17, navy, 650)
        if u:
            rect(130, y-9, float(210*u), 18, teal)
        rect(float(130+210*u), y-9, float(210*(v-u)), 18, gold)
        for x, value, col in [(640, v, navy), (765, u, teal), (895, v-u, gold)]:
            center(x, y+6, value, 17, col, 650)
    for x, num in ((130, 0), (340, 1), (550, 2)):
        center(x, 470, num, 15, grey, 600)
    finish(4, 'Subtract the weights of the prime divisors from 2 and stop at zero. Thus h(d) − h(7d) = min{1, h(d)}.')


def physical():
    head(5, 'The arithmetic window and the mean over starts',
         'Each pair has z < n and n + 2 ≤ z². The count at the prescribed start z + 1 is compared with all shifts.',
         'At cutoff five the starts 11 and 17 give two pairs versus mean 9/5. At cutoff seven the '
         'starts 11, 17, 29 and 41 give four pairs versus mean 20/7.')
    text(40, 171, 'WINDOW', 14, grey, 700, sp=1)
    text(168, 171, 'SURVIVING PAIRS', 14, teal, 700, sp=1)
    for x, name, col in ((634, 'Actual count', teal), (808, 'Mean', blue)):
        rect(x, 157, 17, 16, col, 2)
        text(x+25, 171, name, 16, col, 650)
    for i, (z, P, target, avg) in enumerate([(5, 30, [11, 17], F(9, 5)), (7, 210, [11, 17, 29, 41], F(20, 7))]):
        y = 249 + 139*i
        H = z*z-z-2
        sites = [n for n in range(z+1, z*z-1) if gcd(n*(n+2), P) == 1]
        law = counts(H, P)
        mean = F(sum(law), P)
        require(sites == target and mean == avg and law[z+1] == len(sites))
        text(40, y-3, f'z = {z}', 22, navy, 700)
        text(40, y+24, f'H = {H}', 17, grey, 600)
        for j, n in enumerate(sites):
            x = 186 + j*112
            line(x, y, x+51, y, teal, 3)
            for k in range(2):
                dot(x+51*k, y, 19, teal)
                center(x+51*k, y+6, n+2*k, 17, paper, 700)
        for offset, val, col in [(-17, len(sites), teal), (17, mean, blue)]:
            w = round(float(val*61), 3)
            rect(634, y+offset-12, w, 24, col, 3)
            text(644+w, y+offset+6, val, 18, col, 700)
    line(40, 318, 960, 318)
    line(609, 196, 609, 452)
    finish(5, 'At the prescribed start, sieving through z tests primality of both endpoints. A shift can change that meaning.')


if __name__ == '__main__':
    nested()
    six_sites()
    sieving()
    square()
    physical()
    print('CH25 I | Verified five translated-window figures against exact counts and rational weights.')
