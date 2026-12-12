"""Reproduce the first six illustrations of the Chinese Central Theorem.

Residues, sector endpoints, spin paths and bin counts are exact. Printed
means in Figure 5.5 and critical percentages in Figure 5.6 have rational
rounding checks.
Coordinates and drawings of circles use ordinary floating point.
"""
from collections import Counter
from fractions import Fraction as F
from html import escape
from itertools import accumulate
from math import isqrt, tau
import sys
import xml.etree.ElementTree as ET

import ch04_geometry as g
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, gold, sand,
                           blue, pale, violet, lilac, line, rect, text, center,
                           right, label, ring, dot, point, ROOT, require)

files = {}


def head(index, title, sub, desc):
    global number
    number = index
    key = f'pt5-{number}'
    g.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="{key}-title {key}-desc">',
           f'<title id="{key}-title">{escape(title)}</title>',
           f'<desc id="{key}-desc">{escape(desc)}</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0, 0, 1000, 560, paper)
    text(40, 34, 'PRIMORIAL THEORY     /     BOOK II', 13, teal, 700, sp=1.6)
    text(960, 34, f'CHAPTER 05      ·      FIG. 5.{index}', 13, grey, 600, 'end', 1)
    text(38, 80, title, 33, navy, 700)
    text(40, 112, sub, 18, grey)
    line(40, 133, 960, 133)


def finish(foot):
    line(40, 498, 960, 498)
    text(40, 534, foot, 17, navy, 600)
    g.s.extend(['</g>', '</svg>'])
    val = '\n'.join(g.s)+'\n'
    ET.fromstring(val)
    files[f'CH05-{number:02}.svg'] = val


def primes(limit):
    sieve = bytearray([1])*(limit+1)
    sieve[:2] = b'\0\0'
    for p in range(2, isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = b'\0'*((limit-p*p)//p+1)
    return [q for q in range(2, limit+1) if sieve[q]]


def spin(n, q):
    require(q % 2 == 1)
    a = n % q
    return (1 if 2*a < q else -1) if a else 0


def overshoot():
    n = 209
    qs = primes(isqrt(n))
    xs = [F(n % q, q) for q in qs]
    first = sum(xs[:4])/4
    whole = sum(xs)/len(qs)
    require(qs == [2, 3, 5, 7, 11, 13] and xs[-2:] == [0, F(1,13)])
    require(first == F(593,840) and whole == F(7919,16380))
    require(all((n+1) % q == 0 for q in qs[:4]))
    head(1, 'The four prescribed clocks of 209',
         '209 = 2 × 3 × 5 × 7 − 1. Its square root lies between 14 and 15, so the row also includes 11 and 13.',
         'Read each angle clockwise from the top. The prescribed residues give one half, two thirds, '
         'four fifths and six sevenths. The extra angles at 11 and 13 are zero and one thirteenth. '
         f'The first mean is {first}. The full mean is {whole}.')
    label(45, 166, 'RESIDUE  −1', blue)
    line(178, 161, 628, 161, blue, 1.6)
    label(676, 166, 'TWO MORE PRIMES')
    line(850, 161, 955, 161, teal, 1.6)
    line(652, 159, 652, 361, rule, 1.3)
    y = 248
    for i, (q, v) in enumerate(zip(qs, xs)):
        x = 110+151*i+(24 if i >= 4 else 0)
        c = blue if i < 4 else teal
        ring(x, y, 52, rule, 1.6)
        for k in range(q):
            a = tau*k/q
            line(*point(x,y,48,a), *point(x,y,57,a), grey, 1.6)
        if v:
            a = float(v)*tau
            ex, ey = point(x,y,41,a)
            g.s.append(f'<path d="M {x} {y-41} A 41 41 0 {int(2*v>1)} 1 {ex} {ey}" '
                       f'fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')
            dot(x, y-41, 3.5, navy)
        dot(*point(x,y,52,float(v)*tau), 5, c)
        center(x, y+7, str(v), 20, c, 700)
        center(x, 336, f'q = {q}', 17, navy, 600)
    text(45, 377, 'Angles increase clockwise from the top. Each arc shows the fraction of a turn.', 16, grey)
    for x, name, mean, c, bg in [(40,'First four',first,blue,pale), (510,'All six',whole,teal,mint)]:
        rect(x, 398, 450, 76, bg, 6)
        text(x+20, 444, name, 19, c, 600)
        right(x+430, 444, f'{mean}  ≈  {float(mean):.5f}', 23, c, 700)
    finish('At 11 the angle is zero. At 13 it is 1/13. Together they bring the mean below one half.')


def endpoint():
    n = 49
    qs = primes(isqrt(n))
    xs = [F(n % q, q) for q in qs]
    require(xs == [F(1,2), F(1,3), F(4,5), 0])
    strict, inclusive = sum(xs[:-1])/3, sum(xs)/4
    require(strict == F(49,90) and inclusive == F(49,120))
    moves = [spin(n,q) for q in qs[1:]]
    require(moves == [1, -1, 0])
    head(2, 'The endpoint of a prime square',
         'For n = 49, the cutoff is exactly 7. The inclusive convention contributes one more angle, equal to zero.',
         'The angles on the clocks 2, 3, 5 and 7 are one half, one third, four fifths and zero. '
         'Only the three odd clocks give spins. The signed sum is zero for both conventions. '
         f'The mean changes from {strict} to {inclusive}.')
    label(44, 166, 'ANGLE   /   FRACTION OF A TURN')
    label(502, 166, 'SPIN')
    for j in range(6):
        x = 133+65*j
        line(x, 188, x, 415, rule, 1.2)
        center(x, 438, ('0','0.2','0.4','0.6','0.8','1')[j], 14, grey)
    for i, (q, value, c, bg, sign) in enumerate(zip(
            qs, xs, (violet, teal, blue, gold), (lilac, mint, pale, sand),
            ('omit', '+1', '−1', '0'))):
        x = 133+325*float(value)
        y = 213+60*i
        text(45, y+6, f'q = {q}', 17, ink, 600)
        line(133, y, 458, y, rule)
        line(133, y, x, y, c, 3.4)
        dot(x, y, 6, c)
        text(x+14, y+6, str(value), 17, c, 600)
        rect(495, y-18, 62, 36, bg, 5)
        center(526, y+6, sign, 17, c, 600)
    text(44, 474, 'At q = 2 the half-turn counts in the angular mean.', 16, violet, 500)
    line(589, 151, 589, 479, rule, 1.3)
    for y, desc, mean, k, c, bg in [(152, 'q < 7', strict, 3, teal, mint),
                                   (320, 'q ≤ 7', inclusive, 4, gold, sand)]:
        rect(618, y, 340, 153, bg, 6)
        text(638, y+35, desc, 22, c, 700)
        right(936, y+35, f'{k} angles', 17, c, 600)
        text(638, y+79, 'Mean', 17, ink)
        right(936, y+79, str(mean), 23, c, 700)
        line(638, y+97, 936, y+97, paper, 1.8)
        text(638, y+130, f'Spin sum over {k-1} odd primes', 16, ink)
        right(936, y+130, '0', 19, c, 700)
    finish('Including q = 7 multiplies the mean by 3/4. It adds a neutral step to the spin walk.')


def empirical():
    n = 1000
    xs = [F(n % q, q) for q in primes(isqrt(n))]
    k = len(xs)
    levels = sorted(Counter(xs).items())
    j = 0
    traces = []
    for value, count in levels:
        traces.append((value, F(j,k), F(j+count,k)))
        j += count
    low, at_low = min((l-x,x) for x,l,r in traces)
    high, at_high = max((r-x,x) for x,l,r in traces)
    gap = high-low
    require((k,low,at_low,high,at_high,gap) == (11,F(-35,187),F(14,17),F(2,11),0,F(69,187)))
    require(sum(0 < x < at_low for x in xs) == 5)
    head(3, 'Angular discrepancy is a range',
         'At n = 1,000 there are eleven angles. The staircase gives the fraction below t. The diagonal is uniform.',
         'The largest positive gap is two elevenths immediately after zero. The lowest gap is minus '
         '35 over 187 at fourteen seventeenths, before its jump. The difference is 69 over 187. '
         'The sector from a small positive number to fourteen seventeenths contains five angles.')
    def x(v): return round(82+490*float(v),3)
    def y(v): return round(437-269*float(v),3)
    for i in range(5):
        a = F(i,4)
        line(x(0), y(a), x(1), y(a), rule)
        line(x(a), y(0), x(a), y(1), rule)
        right(68, y(a)+5, str(a), 14, grey)
        center(x(a), 463, str(a), 14, grey)
    text(590, 463, 't', 16, ink, 600)
    line(x(0),y(0),x(1),y(1),grey,1.8,'6 4')
    for i, (v, l, r) in enumerate(traces):
        nxt = traces[i+1][0] if i+1 < len(traces) else 1
        line(x(v), y(l), x(v), y(r), blue, 1.5, '2 3')
        line(x(v), y(r), x(nxt), y(r), blue, 2.3)
    # Narrow the markers at the two jumps separated by only 3/667 of a turn.
    for i, (v, l, r) in enumerate(traces):
        prev = traces[i-1][0] if i else -1
        nxt = traces[i+1][0] if i+1 < len(traces) else 1
        dot(x(v), y(l), 0.94 if x(v)-x(prev) < 4 else 3.2, blue)
        if x(nxt)-x(v) < 4:
            ring(x(v), y(r), 0.75, blue, 0.52)
        else:
            ring(x(v), y(r), 3.1, blue, 1.6)
    dot(x(1), y(1), 3.2, blue)
    for v, delta, col, dx, dy, desc in [(at_high, high, teal, 26, -14, '+2/11'),
                                        (at_low, low, gold, 14, 17, '−35/187')]:
        xa = x(v) if delta > 0 else x(v)-13
        if delta < 0:
            line(xa, y(v), x(v), y(v), col, 1.3, '3 2')
            line(xa, y(v+delta), x(v), y(v+delta), col, 1.3)
        line(xa, y(v), xa, y(v+delta), col, 3.4)
        line(xa-5, y(v), xa+5, y(v), col, 1.9)
        line(xa-5, y(v+delta), xa+5, y(v+delta), col, 1.9)
        if delta > 0:
            ring(x(v),y(v+delta),4.3,col,2.4)
        else:
            dot(x(v),y(v+delta),4.3,col)
        text(x(v)+dx, y(v+delta)+dy, desc, 16, col, 700)
    line(622, 155, 622, 473, rule, 1.3)
    label(652, 174, 'SIGNED GAPS')
    for yy, name, value, col in [(215, 'Just after 0', '+2/11', teal),
                                 (256, 'At 14/17', '−35/187', gold)]:
        text(652, yy, name, 17, ink)
        right(950, yy, value, 20, col, 700)
    rect(641, 279, 319, 81, pale, 6)
    text(656, 309, 'Discrepancy', 16, blue, 600)
    text(656, 343, f'{gap}  ≈  {float(gap):.5f}', 23, navy, 700)
    dot(657,398,4,blue)
    text(674, 404, 'Value before the jump', 16, ink)
    ring(657,434,4,blue,2)
    text(674, 440, 'Limit just after the jump', 16, ink)
    finish('The sector [ε, 14/17) contains five angles for small ε > 0. Its deficit tends to 14/17 − 5/11 as ε falls to zero.')


def prefixes():
    n = 10**8 + 1
    qs = primes(isqrt(n))[1:]
    moves = [spin(n,q) for q in qs]
    walk = list(accumulate(moves, initial=0))
    k = len(qs)
    lo, hi = min(walk), max(walk)
    jl, jh = walk.index(lo), walk.index(hi)
    require((k,walk[-1],lo,jl,hi,jh,qs[jl-1],qs[jh-1]) == (1228,-51,-59,1152,5,18,9319,67))
    require((moves.count(1),moves.count(-1),moves.count(0)) == (588,639,1))
    ratio = F(max(hi,-lo), k)
    head(4, 'The entire walk over odd primes',
         'At n = 100,000,001 each step uses the next odd prime below 10,000. The horizontal axis counts steps.',
         'The 1,228 steps give 588 positive, 639 negative and one neutral. The first maximum is +5 at '
         'step 18. The minimum is −59 at step 1,152, prime 9,319. The final sum is −51. '
         'The largest absolute sum divided by the full number of steps is 59 over 1,228.')
    def x(i): return round(78+575*i/k,3)
    def y(v): return round(215-3.74*v,3)
    for v in range(10, -70, -10):
        line(x(0), y(v), x(k), y(v), grey if v==0 else rule, 1.4 if v==0 else 1)
        right(65, y(v)+5, str(v).replace('-', '−'), 14, grey)
    for j in (0, 300, 600, 900, k):
        line(x(j), y(10), x(j), y(-61), rule)
        center(x(j), 467, f'{j:,}', 14, grey)
    data = ' '.join(f'{x(i)},{y(v)}' for i,v in enumerate(walk))
    g.s.append(f'<polyline points="{data}" fill="none" stroke="{blue}" stroke-width="1.5" '
               'stroke-linecap="round" stroke-linejoin="round"/>')
    for j, c in [(jh,teal), (jl,gold), (k,violet)]:
        dot(x(j), y(walk[j]), 5.2, c)
    line(684, 153, 684, 477, rule, 1.3)
    label(708, 173, 'PREFIX SUM')
    require(qs[-1] == 9973)
    for yy, name, value, note, c in [(208,'First high','+5','Step 18   ·   prime 67',teal),
                                   (276,'Low','−59','Step 1,152   ·   prime 9,319',gold),
                                   (344,'Finish','−51','Step 1,228   ·   prime 9,973',violet)]:
        dot(715, yy-5, 5, c)
        text(730, yy, name, 17, c, 600)
        right(950, yy, value, 21, c, 700)
        text(730, yy+23, note, 15, grey)
    rect(703, 389, 257, 88, pale, 6)
    text(717, 418, 'Largest absolute sum / total', 15, blue, 600)
    text(717, 456, f'59 / 1,228  ≈  {float(ratio):.2%}', 21, navy, 700)
    finish('All prefixes use the same denominator of 1,228. There are 588 positive steps, 639 negative and one neutral.')


def binned(n, moduli):
    # The sum of floors divided by scale gives a lower bound for the sum.
    # Adding one per observation gives a strict upper bound.
    scale = 10**12
    counts = [0]*10
    total = 0
    for m in moduli:
        rem = n % m
        counts[10*rem//m] += 1
        total += scale*rem//m
    k = len(moduli)
    mean = round(F(total*10**6, scale*k))
    require(mean == round(F((total+k)*10**6, scale*k)))
    require(sum(counts)==k)
    return k, counts, f'{mean/10**6:.6f}'


def powers():
    n = 10**12 + 3
    cap = isqrt(n)
    layers = [[] for _ in range(cap.bit_length())]
    for q in primes(cap):
        m, a = q, 1
        while m <= cap:
            layers[a].append(m)
            m *= q
            a += 1
    pooled = [m for layer in layers[1:] for m in layer]
    require(len(layers)==20 and len(set(pooled))==len(pooled))
    data = [binned(n,x) for x in [*layers[1:4], pooled]]
    require([count for count, bins, mean in data] == [78498,168,25,78734])
    require([mean for count, bins, mean in data] == ['0.497698','0.486077','0.386687','0.497549'])
    names = ('a = 1','a = 2','a = 3','All powers')
    desc = 'Each row has ten consecutive equal bins. Their exact counts from left to right are as follows. '
    desc += ' '.join(f'{name} has mean near {mean} and counts '+', '.join(map(str,bins))+'.'
                     for name, (_,bins,mean) in zip(names,data))
    head(5, 'One cutoff, several prime-power layers',
         'At n = 10¹² + 3 take every prime power up to 1,000,000. Each row gives the counts in ten equal sectors.', desc)
    label(43, 171, 'LAYER')
    label(172, 171, 'SIZE')
    label(262, 171, 'LOWER EDGE OF THE SECTOR')
    label(869, 171, 'MEAN')
    for i in range(10):
        center(288+55*i, 200, f'{i/10:.1f}', 15, grey, 500)
    for j, ((k,bins,mean), name) in enumerate(zip(data,names)):
        y = 234+57*j+(12 if j==3 else 0)
        if j==3: line(40,y-35,960,y-35,rule,1.3)
        text(43, y+5, name, 17, ink, 600)
        right(228, y+5, f'{k:,}', 17, navy, 600)
        for i,v in enumerate(bins):
            x = 288+55*i
            col,bg = (teal,mint) if 10*v>k else (blue,pale) if 10*v<k else (ink,rule)
            rect(x-26, y-23, 52, 45, bg, 4)
            center(x, y+4, str(v), 15, col, 600)
            # Width of the accent is a fraction of the common 30% bar.
            require(10*v <= 3*k)
            rect(x-22, y+13, round(44*10*v/(3*k),3), 3, col, 1)
        right(955, y+6, mean, 18, navy, 600)
    for x,col,v in [(47,teal,'Above 10%'), (188,blue,'Below 10%')]:
        dot(x,470,5,col)
        text(x+12,475,v,15,col,600)
    text(336,475,'A full bar represents 30% of its row. The displayed means are rounded.',15,grey)
    finish('The pooled row counts each power once. Just 236 of the 78,734 observations have exponent at least two.')


def critical_bins():
    # For B_j = [j/8,(j+1)/8), the preimage under u -> {1/u} is the
    # union over k >= 1 of (8/(8k+j+1),8/(8k+j)]. The remainder after N
    # is below (1/8)*sum_{k>N} k^(-2) < 1/(8N) in each bin.
    N, scale = 25_000, 10**14
    intervals = []
    basis_points = []
    for j in range(8):
        units = sum(8*scale//((8*k+j)*(8*k+j+1)) for k in range(1,N+1))
        lo = F(units,scale)
        hi = F(units+N,scale) + F(1,8*N)
        require(hi-lo < F(1,10**5))
        require(round(10_000*lo) == round(10_000*hi))
        intervals.append((lo,hi))
        basis_points.append(round(10_000*lo))
    require(sum(lo for lo,hi in intervals) < 1 < sum(hi for lo,hi in intervals))
    require(basis_points == [1887,1610,1401,1238,1108,1002,914,839])
    return basis_points


def regimes():
    critical = critical_bins()
    head(6, 'Three limits for the first prime digit',
         'Take all primes q up to n raised to the power α. Each sector spans an eighth of a turn. A full bar means 100%.',
         'For q up to n raised to the power α, the fractional parts of n divided by q have three limiting '
         'histograms. With 0 < α < 1 every bin receives one eighth. At α = 1 the limiting percentages are '
         + ', '.join(f'{v/100:.2f}' for v in critical) +
         '. For α > 1 all limiting mass is at zero. The critical values use 25,000 terms, with tail under '
         'one part in 200,000 per bin. Both ends of each certified interval round to the same percentage.')
    label(44, 169, 'SECTOR', grey)
    for j in range(8):
        y = 216+36*j
        center(83, y+5, f'[{j}/8, {(j+1)}/8)', 15, ink, 500)
    for col,(condition,law,values,c,bg) in enumerate((
            ('0 < α < 1', 'Uniform', [1250]*8, teal, mint),
            ('α = 1', 'Reciprocal', critical, blue, pale),
            ('α > 1', 'Mass at zero', [10_000]+[0]*7, violet, lilac))):
        x = 145 + col*282
        text(x, 170, condition, 20, c, 700)
        right(x+249, 170, law, 16, c, 600)
        line(x, 185, x+249, 185, c, 1.5)
        for j,v in enumerate(values):
            y = 216+36*j
            width = 186
            rect(x, y-10, width, 20, bg, 3)
            if v: rect(x, y-10, width*v/10_000, 20, c, 3)
            value = f'{v/100:.2f}%' if v % 100 else f'{v//100}%'
            right(x+249, y+5, value, 15, c, 600)
    finish('At α = 1 the limiting angle is the fractional part of 1/u for u uniform on (0, 1]. Percentages are rounded.')


if __name__ == '__main__':
    for plate in (overshoot, endpoint, empirical, prefixes, powers, regimes):
        plate()
    require(len(files) == 6)
    for name,val in files.items():
        path = ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:
            path.write_text(val, encoding='utf-8')
        require(path.read_text(encoding='utf-8') == val)
    print('PASS | 6 Chapter 5 plates from exact rows, prefixes, prime powers and certified limiting bins')
