"""Recompute the thirteen Chapter 26 IV–V illustrations. Use --write to publish the SVGs."""
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, log, prod

import ch04_geometry as g
from ch04_geometry import (paper, teal, grey, navy, mint, blue, pale, gold, sand,
                           rule, violet, lilac, rect, text, line, dot, center,
                           right, require, polygon)
from ch26_layers import (head, finish, fog, gamma, ratio, primes, exponent)

f0 = exp(-gamma)


def xy(z):
    return round(float(z), 3)


def curve(points, col, width=3):
    data = ' '.join(f'{xy(x)},{xy(y)}' for x, y in points)
    g.s.append(f'<polyline points="{data}" fill="none" stroke="{col}" stroke-width="{width}"/>')


def harmonic(k):
    return sum((F(1, d) for d in range(1, k+1)), F(0))


def records():
    """Enumerate all ordered profiles through the 39th record, including 1."""
    limit = 21621600
    qs = primes+(17, 19, 23)
    require(prod(qs) > limit)

    def visit(n, k, previous):
        yield n
        for a in range(1, previous+1):
            n *= qs[k]
            if n > limit:
                return
            yield from visit(n, k+1, a)

    profiles = sorted(visit(1, 0, limit.bit_length()))
    require(len(profiles) == len(set(profiles)) == 582)
    top = 0
    out = []
    for n in profiles:
        r = ratio(n)
        if r > top:
            out.append(n)
            top = r
    require(len(out) == 39 and out[18:21] == [5040, 10080, 15120] and out[-1] == limit)
    return list(enumerate(out[19:], 20))


def gap():
    head(12, 'A gap with the width of one fifth',
         'At n = 12 each cell d has width 1/d on the unscaled harmonic axis. Only divisors carry mass.',
         'The first six labels have 12, 6, 4, 3, 0 and 2 points. The empty fifth cell '
         'removes width 1/5. The first six cells account for 27 of the 28 points.')
    counts = [12//d if 12 % d == 0 else 0 for d in range(1, 7)]
    require(counts == [12, 6, 4, 3, 0, 2])
    require(harmonic(6)-F(1, 5) == F(sum(counts), 12) == F(9, 4))
    require(ratio(12) == F(28, 12))
    edges = [59+int(360*harmonic(d)) for d in range(7)]
    require(edges[-1] == 941)
    text(59, 174, 'HARMONIC WIDTH', 15, grey, 700, sp=1)
    right(941, 174, 'Equal height on all occupied cells', 18, teal, 650)
    for d, (x, x1) in enumerate(zip(edges, edges[1:]), 1):
        cx = (x+x1)/2
        c = teal if d % 2 else blue
        center(cx, 217, F(1, d), 18, c if d != 5 else gold, 650)
        rect(x, 233, x1-x, 79, c if d != 5 else sand)
        if d == 5:
            center(cx, 279, 'Gap', 18, gold, 700)
        else:
            center(cx, 280, f'd = {d}', 19, paper, 700)
        center(cx, 370, counts[d-1], 21, c if d != 5 else gold, 700)
    for x in edges:
        line(x, 312, x, 335, grey, 1.2)
    line(59, 312, 941, 312, navy, 1.5)
    line(40, 399, 960, 399)
    text(57, 451, 'Points in cells 1 through 6', 20, navy, 650)
    right(941, 451, '12 + 6 + 4 + 3 + 0 + 2 = 27', 23, teal, 700)
    finish(12, 'The last point belongs to cell 12, beyond this picture. The probability through cell 6 is 27/28.')


def exchange():
    head(13, 'Which power is the first to go missing?',
         'The record 10,080 equals 32 × 9 × 5 × 7. The next prime after 7 is 11.',
         'On a log scale, each row pairs the largest power dividing 10080 with the first that '
         'does not divide it. The earliest gap comes from 11. All current powers are below 132.')
    x = lambda v: xy(156+145*log(v))
    for pos, col, lab in ((3, grey, 'k = 3'), (132, violet, 'Bound 132')):
        line(x(pos), 187, x(pos), 422, col, 1.8, '4 4')
        center(x(pos), 170, lab, 17, col, 700)
    center(73, 170, 'Prime', 17, grey, 650)
    vals = []
    for i, q in enumerate((2, 3, 5, 7, 11)):
        y = 206+i*50
        u = q**exponent(10080, q)
        v = q*u
        vals.append((u, v))
        center(73, y+7, q, 21, navy, 700)
        line(x(u), y, x(v), y, rule, 4)
        dot(x(u), y, 8, teal)
        right(x(u)-15, y+6, u, 19, teal, 700)
        dot(x(v), y, 8, gold)
        text(x(v)+15, y+6, v, 19, gold, 700)
    require(vals == [(32, 64), (9, 27), (5, 25), (7, 49), (1, 11)])
    line(40, 437, 960, 437)
    for x0, c, lab in ((86, teal, 'Largest dividing power'), (441, gold, 'First missing power')):
        dot(x0, 467, 7, c)
        text(x0+17, 473, lab, 18, c, 650)
    right(949, 473, 'Logarithmic scale', 17, grey, 600)
    finish(13, 'Every integer through 10 divides this record. The exchange argument already guarantees 1 through 3.')


def cut():
    head(14, 'How much of the second cell fits?',
         'For n = 10,080 the normalized cut at one half falls at (log log n)/2 on the harmonic axis.',
         'The cut includes the entire first cell and 22.12 percent of the second. Dividing the '
         'included width by the ratio 39/10 gives probability 0.284768 to six decimals.')
    u = log(log(10080))/2
    mass = u/float(ratio(10080))
    require(ratio(10080) == F(39, 10) and round(mass, 6) == .284768)
    require(round((u-1)*200, 2) == 22.12)
    start, seam, last = 62, 646, 938
    xx = xy(start+584*u)
    center((start+seam)/2, 178, 'Cell 1', 21, teal, 700)
    center((seam+last)/2, 178, 'Cell 2', 21, blue, 700)
    rect(start, 204, seam-start, 66, teal)
    rect(seam, 204, xy(xx-seam), 66, blue)
    rect(xx, 204, xy(last-xx), 66, pale)
    center((start+seam)/2, 244, '100% included', 20, paper, 650)
    center((xx+last)/2, 244, '77.88% outside', 19, blue, 650)
    line(xx, 187, xx, 340, gold, 2.4)
    for pos, label in ((start, 0), (seam, 1), (last, '3/2')):
        line(pos, 271, pos, 282, navy, 1.4)
        center(pos, 307, label, 18, navy, 650)
    dot(xx, 340, 5.5, gold)
    center(xx, 373, f'Cut at {u:.6f}', 19, gold, 700)
    text(62, 364, 'Included width', 18, grey, 650)
    text(250, 365, f'1 + {u-1:.6f}', 22, navy, 700)
    line(40, 397, 960, 397)
    for x, name, value, c in ((62, 'Fraction of cell 2', '22.12%', blue),
                               (395, 'Ratio R', '39/10', navy),
                               (708, 'Total probability', f'{mass:.6f}', teal)):
        text(x, 430, name, 17, grey, 650)
        text(x, 470, value, 25, c, 700)
    finish(14, 'The included fraction of cell 2 is twice the width past 1, since that cell has width 1/2.')


def prefix(rows):
    head(15, 'How far does uninterrupted coverage reach?',
         'Each dot ends the initial run of occupied cells on the normalized axis. The first empty cell has label m.',
         'At superabundant records 20 through 39 the first gap has label 11, 13 or 17. '
         'The normalized endpoint exceeds one in this finite sample.')
    x = lambda j: 117+42*(j-20)
    y = lambda t: xy(385-222*(t-.5))
    for z in (.5, .75, 1, 1.25):
        col = gold if z == .5 else navy if z == 1 else rule
        line(91, y(z), 942, y(z), col, 1.6 if z in (.5, 1) else 1, '5 5' if z == .5 else '')
        right(76, y(z)+6, f'{z:g}', 17, grey if col == rule else col, 650)
    for a, b, m, c, bg in ((20, 22, 11, teal, mint), (23, 30, 13, blue, pale), (31, 39, 17, violet, lilac)):
        rect(x(a)-18, 151, x(b)-x(a)+36, 32, bg, 4)
        center((x(a)+x(b))/2, 173, f'm = {m}', 17, c, 700)
        vals = []
        for j, n in rows:
            if a <= j <= b:
                require(next(i for i in range(1, n+1) if n % i) == m)
                z = float(harmonic(m-1))/log(log(n))
                require(1.19 < z < 1.34)
                vals.append((x(j), y(z)))
                center(x(j), 418, j, 16, navy, 600)
        curve(vals, c, 2.3)
        for cx, cy in vals:
            dot(cx, cy, 6, c)
    center(515, 468, 'Record number, counting 1 as the first superabundant integer', 18, grey, 650)
    finish(15, 'The dashed line is the fixed cut at one half. This sample runs from 10,080 to 21,621,600.')


def coupling():
    head(16, 'Two tests on the same uniform draw',
         'Read each strip from 0 to 1. A single uniform number in that strip determines both indicators.',
         'For 2 with exponent 5 the two thresholds are 31/63 and 1. For 3 with exponent 2 they '
         'are 4/13 and 1/2. Only the orange interval separates the two outcomes.')
    for x, name, c in ((49, 'Both positive', teal), (320, 'Only B positive', gold), (656, 'Both zero', grey)):
        rect(x, 158, 23, 15, c, 2)
        text(x+34, 172, name, 18, navy, 600)
    left, span = 216, 704
    for i, (q, a) in enumerate(((2, 5), (3, 2))):
        y = 229+140*i
        alpha = 1-1/ratio(q**a)
        b = F(1, q-1)
        require((alpha, b) == [(F(31, 63), 1), (F(4, 13), F(1, 2))][i])
        text(45, y+13, f'q = {q}', 21, navy, 700)
        text(45, y+43, f'a = {a}', 18, grey, 600)
        x1, x2 = xy(left+span*alpha), xy(left+span*b)
        for u, v, c, weight in ((left, x1, teal, alpha), (x1, x2, gold, b-alpha),
                                (x2, left+span, grey, 1-b)):
            if v > u:
                rect(u, y, xy(v-u), 48, c)
                center((u+v)/2, y+31, weight, 19, paper, 700)
        for x0, label, c in ((left, '0', navy), (x1, f'J cut  {alpha}', teal),
                             (x2, f'B cut  {b}', gold)):
            line(x0, y+49, x0, y+59, c, 1.5)
            if x0 == left+span:
                right(x0+6, y+84, label, 18, c, 700)
            else:
                center(x0, y+84, label, 18, c, 700)
        if x2 != left+span:
            center(left+span, y+84, '1', 18, navy, 700)
    finish(16, 'The fractions inside the strips give widths. A positive J still needs its conditional exponent.')


def switch():
    head(17, 'Change one prime and keep the larger ones',
         'For 55,440, switch the exponent at 5. The exponents at 7 and 11 still follow the divisor law.',
         'Switching in increasing order leaves the larger primes independent. Their product T '
         'has possible labels 1, 7, 11 and 77 with respective weights 77, 11, 7 and 1 over 96.')
    for i, (q, state, c, bg) in enumerate(((2, 'B', blue, pale), (3, 'B', blue, pale),
                                          (5, 'J   →   B', gold, sand), (7, 'J', teal, mint),
                                          (11, 'J', teal, mint))):
        x = 132+184*i
        center(x, 172, f'q = {q}', 18, c, 700)
        rect(x-78, 186, 156, 50, bg, 5)
        center(x, 219, state, 22, c, 700)
    for x, lab, c in ((224, 'Already switched', blue), (500, 'Current switch', gold),
                      (776, 'Residual product T', teal)):
        center(x, 268, lab, 17, c, 650)
    line(40, 293, 960, 293)
    require(55440 == 2**4*3**2*5*7*11 and ratio(77) == F(96, 77))
    text(52, 331, 'T', 19, grey, 650)
    text(52, 381, 'Weight', 18, grey, 650)
    for j, t in enumerate((1, 7, 11, 77)):
        x = 253+194*j
        center(x, 331, t, 21, navy, 700)
        center(x, 382, f'{77//t}/96', 22, teal, 700)
        rect(x-77, 408, 154, 15, fog)
        rect(x-77, 408, 2*(77//t), 15, teal)
        require(F(1, t)/ratio(77) == F(77//t, 96))
    center(500, 469, 'Residual normalization     1 + 1/7 + 1/11 + 1/77 = 96/77', 19, navy, 650)
    finish(17, 'After fixing the smaller primes and the switch at 5, the four residual weights still sum to one.')


def dickman(t):
    """Normalized density and distribution on the first two intervals."""
    require(0 <= t <= 2)
    if t <= 1:
        return f0, f0*t
    return f0*(1-log(t)), f0*(2*t-1-t*log(t))


def cells(n):
    """Occupied and empty cells on [0,2], stopping inside the last cell."""
    tau = log(log(n))
    k, h = 0, F(0)
    while h < 2*tau:
        k += 1
        a = float(h)/tau
        h += F(1, k)
        yield a, min(2, float(h)/tau), n % k == 0


def axes(x, y, labels):
    for t in (0, .5, 1, 1.5, 2):
        line(x(t), 199, x(t), y(0))
        center(x(t), 479, f'{t:g}', 17, grey, 600)
    text(945, 479, 't', 18, navy, 700)
    for h in labels:
        line(x(0), y(h), x(2), y(h))
        right(76, y(h)+6, f'{h:g}', 17, grey, 600)


def complement():
    head(18, 'The same limiting curve in two experiments',
         'Compare the harmonic distribution at 720,720 with one minus the normalized variance at prime 13.',
         'The blue steps at each integer length from 1 through 169 are computed from the exact '
         'Bernoulli law. The harmonic distribution and normalized Dickman distribution start at zero.')
    x = lambda t: 97+411*t
    y = lambda h: 449-242*h
    axes(x, y, (0, .25, .5, .75, 1))
    for pos, col, name in ((98, teal, 'Harmonic distribution'), (392, blue, '1 − normalized variance'),
                           (707, gold, 'Dickman limit')):
        line(pos, 166, pos+37, 166, col, 3.5, '6 4' if col == gold else '')
        text(pos+48, 172, name, 17, col, 700)
    p = max(primes)
    law = {}
    for mask in product((0, 1), repeat=len(primes)):
        d = prod(q**j for j, q in zip(mask, primes))
        mass = prod(F(1 if j else q-2, q-1) for j, q in zip(mask, primes))
        if mass:
            law[d] = mass
    require(p == 13 and len(law) == 32 and sum(law.values()) == 1)
    steps = []
    for length in range(1, p*p+1):
        v = sum(w*F((length % d)*(d-length % d), d*length) for d, w in law.items())
        if length == 1:
            require(v == F(809, 1001))
        if length == p*p:
            require(v == F(1847827, 37477440))
        h = y(float(1-v))
        steps.extend([(x(log(length)/log(p)), h), (x(log(min(length+1, p*p))/log(p)), h)])
    curve(steps, blue, 2.4)
    dot(x(2), xy(steps[-1][1]), 3.4, blue)
    n = 720720
    height = log(log(n))/float(ratio(n))
    path, cdf = [(x(0), y(0))], 0
    for a, b, full in cells(n):
        cdf += full*height*(b-a)
        path.append((x(b), y(cdf)))
    require(.90 < cdf < 1)
    curve(path, teal, 3.8)
    for j in range(0, 200, 4):
        curve([(x(k/100), y(dickman(k/100)[1])) for k in range(j, j+3)], gold, 2.8)
    finish(18, 'The steps use the integer part of 13 raised to t. At t = 0 the blue step already has height 192/1,001.')


def overlap():
    head(19, 'Where the two densities overlap',
         'At 720,720 the harmonic density has constant height on occupied cells. The first empty cell is 17.',
         'Teal shows common density on the interval from zero to two. Orange marks excess '
         'height over the Dickman curve. Blue marks Dickman mass in the uncovered gaps.')
    x = lambda t: 97+411*t
    y = lambda h: 449-388*h
    axes(x, y, (0, .2, .4, .6))
    for pos, col, name in ((98, teal, 'Common density'), (384, gold, 'Harmonic excess'),
                           (690, blue, 'Dickman excess')):
        rect(pos, 157, 26, 17, col, 2)
        text(pos+38, 172, name, 17, navy, 650)
    n = 720720
    c = log(log(n))/float(ratio(n))
    intervals = list(cells(n))
    require(c > f0 and sum(full for a, b, full in intervals) == 50)
    require(next(d for d, (_, _, full) in enumerate(intervals, 1) if not full) == 17)
    # Merge adjacent intervals of equal occupancy to avoid seams in the output.
    merged = []
    for a, b, full in intervals:
        if merged and merged[-1][2] == full:
            merged[-1] = merged[-1][0], b, full
        else:
            merged.append((a, b, full))
    for a, b, full in merged:
        s = [a]+[j/320 for j in range(1, 640) if a < j/320 < b]+[b]
        top = [(xy(x(t)), xy(y(dickman(t)[0]))) for t in s]
        if full:
            polygon(top+[(xy(x(b)), xy(y(c))), (xy(x(a)), xy(y(c)))], gold, 'none', 0)
        polygon(top+[(xy(x(b)), y(0)), (xy(x(a)), y(0))], teal if full else blue, 'none', 0)
    curve([(x(t/320), y(dickman(t/320)[0])) for t in range(641)], navy, 1.5)
    finish(19, 'The dark curve is the normalized Dickman density. The plot stops at 2. Both distributions continue.')


def centers():
    head(20, 'Where does the shifted logarithm land?',
         'Let the prime exponents run without a cap. When Q = d, the dot sits at log d + γ in the harmonic cell.',
         'The six adjacent cells have widths 1 through 1/6 on the raw axis. In each, log d plus '
         'Euler’s constant lies strictly inside. Its relative position runs from 0.5772 to 0.5139.')
    start = 59
    x = lambda t: xy(start+360*t)
    text(59, 172, 'UNSCALED HARMONIC CELLS', 15, grey, 700, sp=1)
    dot(741, 166, 6, navy)
    text(757, 172, 'Shifted logarithm', 17, navy, 650)
    for d in range(1, 7):
        a, b = harmonic(d-1), harmonic(d)
        val = log(d)+gamma
        pos = (val-float(a))*d
        require(a < val < b and b-a == F(1, d))
        c, bg = (teal, mint) if d % 2 else (blue, pale)
        rect(x(a), 192, x(b)-x(a), 68, bg)
        line(x(a), 192, x(a), 270, c, 1.5)
        center(x((a+b)/2), 217, d, 19, c, 700)
        dot(x(val), 241, 7, navy)
        cx = 266+123*(d-1)
        center(cx, 349, d, 19, c, 700)
        center(cx, 396, f'{val:.4f}', 19, navy, 600)
        center(cx, 453, f'{pos:.2%}', 19, c, 700)
    line(941, 192, 941, 270, blue, 1.5)
    line(59, 260, 941, 260, navy, 1.4)
    for t, name in ((0, 0), (1, 1), (1.5, '3/2'), (2.45, '49/20')):
        center(x(t), 291, name, 16, grey, 600)
    line(40, 311, 960, 311)
    line(40, 418, 960, 418)
    for row, name in ((349, 'Cell d'), (396, 'log d + γ'), (453, 'Position in cell')):
        text(57, row, name, 18, grey, 650)
    finish(20, 'Each percentage is measured from the left edge of its own cell. The first six labels occur for p ≥ 5.')


def front():
    head(21, 'The first bend in the Dickman curve',
         'Unrestricted geometric model at p = 13, with the initial slope normalized to c = exp(−γ).',
         'From 1 to the end of the thirteenth harmonic cell, the area between c and the Dickman '
         'density is c times the integral of log t. It equals the cumulative gap, about 0.014993.')
    end = float(harmonic(13))/log(13)
    mass = f0*(end*log(end)-end+1)
    require(1 < end < 2 and round(mass, 6) == .014993)
    require(abs(mass-(f0*end-dickman(end)[1])) < 1e-14)
    grid = [1+i*(end-1)/180 for i in range(181)]
    line(495, 149, 495, 480)
    for j in (0, 1):
        left = (101, 588)[j]
        x = lambda t: xy(left+337*(t-1)/(end-1))
        center(left+168, 173, ('Density', 'Cumulative gap')[j], 19, navy, 700)
        y = (lambda h: xy(403-1260*(h-.42))) if j == 0 else (lambda h: xy(403-12300*h))
        levels = (.44, .48, .52, .56) if j == 0 else (0, .005, .010, .015)
        for h in levels:
            line(left, y(h), x(end), y(h))
            right(left-13, y(h)+5, f'{h:.2f}' if j == 0 else f'{h:.3f}', 16, grey, 600)
        for t in (1, 1.1, 1.2, end):
            line(x(t), 206, x(t), 403, rule, 1)
            center(x(t), 431, 't*' if t == end else f'{t:g}', 16, navy, 650)
        line(left, 403, x(end), 403, grey, 1.5)
        if j == 0:
            arc = [(x(t), y(dickman(t)[0])) for t in grid]
            polygon(arc+[(x(end), y(f0))], sand, 'none', 0)
            curve(arc, teal, 3.2)
            line(left, y(f0), x(end), y(f0), gold, 3.2)
            center(x(1.16), y(.529), 'Area', 17, gold, 700)
            center(x(1.16), y(.509), f'{mass:.6f}', 18, gold, 700)
            center(left+168, 472, 'Constant c above Dickman density', 17, navy, 600)
        else:
            curve([(x(t), y(f0*t-dickman(t)[1])) for t in grid], blue, 3.4)
            dot(x(end), y(mass), 6.5, blue)
            rect(x(end)-111, y(mass)-12, 92, 24, paper)
            right(x(end)-25, y(mass)+5, f'{mass:.6f}', 18, blue, 700)
            center(left+168, 472, 'Gap between c t and H(t)', 17, navy, 600)
    finish(21, f'The endpoint t* is the thirteenth harmonic number divided by log 13, approximately {end:.6f}.')


def transition():
    head(22, 'The first crest is the highest',
         'The transition profile Φ(y) bends upwards between successive cuts at γ + log m.',
         'The first peak occurs at Euler’s constant with height 0.166589. The first subsequent '
         'trough occurs at 1 with height 0.077216. Later peaks fall as the troughs rise.')
    def phi(y, m):
        return y*y/2-fsum(max(0, y-gamma-log(k))/k for k in range(1, m+1))

    # The limiting line is plotted using the midpoint between two late extrema.
    # Both round to the same six places. The chapter proves the bracketing.
    count = 10000
    lower = phi(fsum(1/k for k in range(1, count+1)), count)
    upper = phi(gamma+log(count), count)
    require(lower < upper and round(lower, 6) == round(upper, 6) == .093773)
    limit = (lower+upper)/2
    cuts = [gamma+log(k) for k in range(1, 11)]
    lows = [float(harmonic(k)) for k in range(1, 10)]
    require(all(a < b < c for a, b, c in zip(cuts, lows, cuts[1:])))
    peaks = [phi(u, 10) for u in cuts]
    troughs = [phi(h, 10) for h in lows]
    require(all(a > b > limit for a, b in zip(peaks, peaks[1:])))
    require(all(a < b < limit for a, b in zip(troughs, troughs[1:])))
    require(abs(peaks[0]-gamma**2/2) < 1e-14 and abs(troughs[0]-(gamma-.5)) < 1e-14)
    x = lambda t: xy(92+814*t/cuts[-1])
    y = lambda h: xy(438-1550*h)
    for v in (0, .05, .1, .15):
        line(92, y(v), 906, y(v))
        right(76, y(v)+6, f'{v:.2f}', 17, grey, 600)
    for t, name in ((0, 0), (gamma, 'γ'), (1, 1), (1.5, '1.5'), (2, 2),
                    (2.5, '2.5'), (cuts[-1], '2.88')):
        line(x(t), 432, x(t), 446, grey, 1.3)
        center(x(t), 472, name, 18, navy, 600)
    right(957, 472, 'y', 19, navy, 700)
    line(92, y(limit), 906, y(limit), gold, 2, '6 5')
    line(x(gamma), y(peaks[0]), x(gamma), 438, teal, 1.3, '3 5')
    line(x(1), y(troughs[0]), x(1), 438, blue, 1.3, '3 5')
    grid = sorted([k*cuts[-1]/720 for k in range(720)]+cuts+lows)
    curve([(x(t), y(phi(t, 10))) for t in grid], navy, 3.2)
    for i, size in enumerate((7, 5, 4, 3)):
        dot(x(cuts[i]), y(peaks[i]), size, teal)
        dot(x(lows[i]), y(troughs[i]), size, blue)
    text(x(gamma)+18, y(peaks[0])+4, f'γ²/2 = {peaks[0]:.6f}', 19, teal, 700)
    text(x(1)+16, y(troughs[0])+34, f'γ − 1/2 = {troughs[0]:.6f}', 19, blue, 700)
    rect(679, 164, 244, 44, paper)
    line(688, 185, 729, 185, gold, 2.4, '6 5')
    text(743, 191, f'Limit ≈ {limit:.4f}', 19, gold, 700)
    finish(22, 'Each trough is at a harmonic number. The first ten crests are shown, ending at γ + log 10.')


def tilt():
    head(23, 'Moving four percentage points across the cut',
         'Keep the conditional density on each side unchanged. Vary only the mass assigned to each side.',
         'Tilting the normalized Dickman density raises or lowers the probability through one half by '
         '0.04. Each modified density compensates on the whole interval to the right of one half.')
    x = lambda t: 97+411*t
    y = lambda h: 449-355*h
    axes(x, y, (0, .2, .4, .6))
    a = f0/2
    line(x(.5), 197, x(.5), 449, grey, 1.7, '5 5')
    for pos, shift, col in ((94, .04, teal), (395, 0, navy), (686, -.04, gold)):
        left, right_factor = (a+shift)/a, (1-a-shift)/(1-a)
        require(abs(left*a+right_factor*(1-a)-1) < 1e-14)
        line(pos, 164, pos+32, 164, col, 3.5)
        text(pos+45, 170, f'Left mass {a+shift:.6f}', 17, col, 700)
        curve([(x(0), y(f0*left)), (x(.5), y(f0*left))], col, 3.5)
        curve([(x(j/200), y(right_factor*dickman(j/200)[0])) for j in range(100, 401)], col, 3)
    finish(23, 'The vertical guide marks one half. These are comparison densities. The plots show only the first two units.')


def signs(rows):
    head(24, 'The mass at one half rises and falls',
         'The superabundant ratio increases at each record. Its normalized half-window probability can move either way.',
         'Twenty records, from 10080 through 21621600, lie above the Dickman reference probability '
         '0.280730 to six decimals. The first three rise and the fourth falls.')
    x = lambda j: 117+42*(j-20)
    y = lambda t: xy(436-15100*(t-.28))
    for u in (.285, .29, .295):
        line(104, y(u), 942, y(u))
        right(86, y(u)+6, f'{u:.3f}', 17, grey, 600)
    line(104, y(f0/2), 942, y(f0/2), gold, 2, '6 5')
    right(86, y(f0/2)+6, f'{f0/2:.6f}', 16, gold, 700)
    masses = [log(log(n))/(2*float(ratio(n))) for _, n in rows]
    require(min(masses) > f0/2 and max(masses) < .296)
    require(masses[0] < masses[1] < masses[2] > masses[3])
    require([round(masses[i], 6) for i in (0, 1, 4)] == [.284768, .287595, .285511])
    for (j, _), v in zip(rows, masses):
        line(x(j), y(f0/2)-1, x(j), y(v), rule, 2)
        center(x(j), 457, j, 16, navy, 600)
    curve([(x(j), y(v)) for (j, _), v in zip(rows, masses)], teal, 2.6)
    for (j, _), v in zip(rows, masses):
        dot(x(j), y(v), 6.5, teal)
    for i in (0, 10, 19):
        j, n = rows[i]
        xx, yy = {0:(125,399), 10:(x(j),y(masses[i])-19),
                  19:(909,y(masses[i])-31)}[i]
        if i == 19:
            line(x(j), yy+6, x(j), y(masses[i])-12, teal, 1.4)
        rect(xx-49, yy-15, 98, 18, paper)
        center(xx, yy, f'{n:,}', 16, teal, 700)
    center(514, 485, 'Record number', 16, grey, 650)
    finish(24, 'The dashed line is the Dickman reference. A finite list cannot decide the sign at every later record.')


if __name__ == '__main__':
    data = records()
    gap()
    exchange()
    cut()
    prefix(data)
    coupling()
    switch()
    complement()
    overlap()
    centers()
    front()
    transition()
    tilt()
    signs(data)
    print('CH26 IV–V | Thirteen figures verified for harmonic cells, prime coupling and Dickman comparisons.')
