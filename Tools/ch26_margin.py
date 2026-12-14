"""Recompute the illustrations for CH26 VIII–IX. Pass --write to publish the SVGs."""
from collections import Counter
from functools import lru_cache
from math import exp, fsum, gcd, isqrt, log, log1p, pi, prod, sqrt

from ch04_geometry import (paper, teal, grey, navy, mint, blue, pale, gold, sand,
                           rule, violet, lilac, rect, text, line, dot, center,
                           right, require, polygon)
from ch26_layers import head, finish, fog, gamma
from ch26_window import xy, curve
from ch26_optimum import primes_to, profiles, key


def scale(p):
    return sqrt(p)*log(p)


def h(t):
    return log(log(t))


@lru_cache(None)
def charges(p):
    primes = primes_to(p)
    require(primes[-1] == p)
    theta = log(prod(primes))
    E = -fsum(log1p(-1/q) for q in primes)-gamma-h(theta)
    n, t, b, exps = profiles(p)[1][0]
    C = t+b
    R = prod(sum(q**j for j in range(a+1)) for q, a in exps.items())/n
    require(abs((C-E)-(gamma-log(R)+h(log(n)))) < 1.e-13)
    return C, E


def initial():
    head(39, 'Five supports below the sixth prime',
         'Count the nonincreasing exponent profiles by largest prime p, for 10,080 ≤ n < 3,000,000.',
         'The five groups contain 8, 53, 92, 78 and 41 candidates. From three million onwards, '
         'the increasing Robin threshold exceeds the product of the five infinite Euler factors.')
    primes = primes_to(11)
    ceiling = 3000000

    def visit(i, n, highest):
        if i and n >= 10080:
            yield primes[i-1]
        if i < len(primes):
            for a in range(1, highest+1):
                n *= primes[i]
                if n >= ceiling:
                    break
                yield from visit(i+1, n, a)

    counts = Counter(visit(0, 1, ceiling.bit_length()))
    require([counts[p] for p in primes] == [8, 53, 92, 78, 41])
    cap = prod(primes)/prod(q-1 for q in primes)
    threshold = exp(gamma)*log(log(ceiling))
    require(cap == 77/16 and cap < threshold)
    text(54, 170, 'p', 19, grey, 650)
    text(116, 170, f'{sum(counts.values())} profiles in all', 19, navy, 650)
    for i, p in enumerate(primes):
        y = 213+i*57
        v = counts[p]
        center(60, y+7, p, 20, navy, 700)
        rect(116, y-14, 4*v, 28, teal)
        text(130+4*v, y+7, v, 19, teal, 700)
    line(565, 155, 565, 469)
    center(762, 178, 'At n = 3,000,000', 19, navy, 700)
    for i, (label, formula, col, bg) in enumerate((
            ('Robin threshold', f'{threshold:.7f}…', teal, mint),
            ('Upper bound for σ(n)/n', '77/16 = 4.8125000', blue, pale))):
        y = 199+114*i
        rect(598, y, 332, 99, bg, 6)
        center(764, y+32, label, 18, col, 600)
        center(764, y+76, formula, 24, col, 700)
    center(764, 458, f'Difference  +{threshold-cap:.7f}', 19, navy, 650)
    finish(39, 'The threshold continues to increase. The upper bound applies to every n with prime factors at most 11.')


def signed():
    head(40, 'The distance from the error to the cost',
         'Each vertical segment joins two values for the same prime. Both are multiplied by K = √p log p.',
         'For every prime from 13 to 101 the scaled layer cost exceeds the scaled unit error. '
         'The positive distance between them rises unevenly from 0.25269 to 0.77604.')
    primes = primes_to(101)[5:]
    x = lambda i: 112+41*i
    y = lambda v: xy(436-207*(v-2))
    for pos, col, name in ((110, teal, 'K × layer cost'), (382, blue, 'K × unit error')):
        dot(pos, 162, 7, col)
        text(pos+17, 169, name, 18, col, 650)
    key(662, 168, grey, 'K × signed margin', size=18)
    for v in (2, 2.2, 2.4, 2.6, 2.8, 3, 3.2):
        right(76, y(v)+6, f'{v:.1f}', 17, grey)
        line(87, y(v), 959, y(v))
    right(70, 472, 'p', 18, grey, 700)
    gaps = []
    for i, p in enumerate(primes):
        c, e = (scale(p)*v for v in charges(p))
        require(2 < e < c < 3.2)
        gaps.append(c-e)
        line(x(i), y(c), x(i), y(e), grey, 3)
        dot(x(i), y(c), 7, teal)
        dot(x(i), y(e), 7, blue)
        center(x(i), 472, p, 17, navy, 650)
    require(len(gaps) == 21 and min(gaps) == gaps[0] and max(gaps) == gaps[-1])
    finish(40, f'The scaled margin ranges from {min(gaps):.5f} at 13 to {max(gaps):.5f} at 101. The primes are equally spaced by rank.')


def survivors():
    head(42, 'Eleven survivors in the interval (7, 49]',
         'Delete multiples of 2, 3, 5 and 7. Each surviving prime q contributes log q to the total weight.',
         'Bars show the log weights of the eleven primes between eleven and forty-seven. '
         'Seven is outside the interval. Forty-nine is inside the interval and is removed by seven.')
    t = 49
    r = isqrt(t)
    modulus = prod(primes_to(r))
    qs = [q for q in range(r+1, t+1) if gcd(q, modulus) == 1]
    require(qs == primes_to(t)[4:] and len(qs) == 11)
    value = fsum(log(q) for q in qs)
    length = t-r
    x = lambda q: 103+20*(q-r)
    y = lambda v: xy(376-51*v)
    text(44, 155, 'log q', 17, grey, 650)
    for v in range(5):
        line(85, y(v), 960, y(v), grey if not v else rule)
        right(70, y(v)+6, v, 17, grey)
    for q in range(r+1, t+1):
        if q in qs:
            rect(x(q)-7, y(log(q)), 14, xy(y(0)-y(log(q))), teal)
            center(x(q), 406, q, 17, teal, 700)
        elif q == t:
            rect(x(q)-6, y(0)-6, 12, 12, gold)
            center(x(q), 406, q, 17, gold, 700)
        else:
            dot(x(q), y(0), 3, grey)
    dot(x(r), y(0), 7, navy)
    dot(x(r), y(0), 4, paper)
    center(x(r), 406, r, 17, navy, 650)
    for pos, col, title in ((204, navy, f'Length  {length}'),
                            (500, teal, f'Weight  {value:.5f}'),
                            (800, gold, f'Deficit  {length-value:.5f}')):
        center(pos, 464, title, 21, col, 700)
    finish(42, 'The open endpoint excludes 7. The square 49 belongs to the interval and fails the divisibility test at 7.')


def coverage():
    head(41, 'The half-window fits inside the covered interval',
         'At the winning integer n, let m be the first nondivisor. Coverage reaches H(m − 1) / log log n.',
         'The four rows show the last covered point, ranging from about 1.11 to 1.30. '
         'In each case the complete half-window lies within the first segment of constant density.')
    ps = 13, 29, 97, 101
    x = lambda t: xy(240+462*t)
    for pos, msg in ((65, 'p'), (159, 'm')):
        center(pos, 166, msg, 18, grey, 700)
    for pos, col, msg in ((240, teal, 'Half-window'), (480, blue, 'Additional coverage')):
        key(pos, 166, col, msg, size=18)
    right(941, 166, 'Endpoint', 18, grey, 650)
    for i, p in enumerate(ps):
        n = profiles(p)[1][0][0]
        m = next(j for j in range(2, 2*p) if n % j)
        end = fsum(1/d for d in range(1, m))/log(log(n))
        require(m == (17, 31, 101, 103)[i] and 1 < end < 1.3)
        y = 217+i*59
        center(65, y+7, p, 20, navy, 700)
        center(159, y+7, m, 19, navy)
        rect(x(0), y-14, x(.5)-x(0), 28, teal)
        rect(x(.5), y-14, xy(x(end)-x(.5)), 28, pale)
        line(x(end), y-14, x(end), y+14, blue, 4)
        right(941, y+7, f'{end:.5f}', 19, blue, 650)
    for t in (0, .25, .5, .75, 1, 1.25):
        line(x(t), 432, x(t), 441, grey)
        center(x(t), 469, '1/2' if t == .5 else f'{t:g}', 17, teal if t == .5 else grey, 650)
    line(x(.5), 188, x(.5), 442, teal, 2, '5 3')
    line(x(0), 432, x(1.3), 432)
    finish(41, 'A covered cell means its label divides n. At p = 13, the first sixteen labels all divide 720,720.')


def slope(t):
    return 1/(t*log(t))


def curvature(y, z):
    return slope(y)*(z-y)-h(z)+h(y)


def tangent():
    head(43, 'The correction from the tangent at 13',
         'At z = θ(13) = log 30,030, the tangent to h(u) = log log u lies above the curve by J(13, z).',
         'The upper line and the logarithmic curve touch at 13. At z about 10.31 the vertical '
         'distance is about 0.01406. This positive correction enters the unit error.')
    p = 13
    z = log(prod(primes_to(p)))
    J = curvature(p, z)
    require(.01406194 < J < .01406195)
    aff = lambda u: h(p)+slope(p)*(u-p)
    x = lambda u: xy(110+129*(u-9))
    y = lambda v: xy(436-1170*(v-.78))
    us = [9+i/50 for i in range(321)]
    for v in (.8, .85, .9, .95, 1):
        right(90, y(v)+6, f'{v:.2f}', 17, grey)
        line(110, y(v), x(15.4), y(v))
    key(122, 171, teal, 'h(u)')
    key(264, 171, blue, 'Tangent')
    for u in (9, 11, 12, 13, 14, 15):
        center(x(u), 472, u, 18, navy, 650)
    right(951, 472, 'u', 18, grey, 650)
    band = [(x(u), y(aff(u))) for u in us if u <= p]
    polygon(band+[(x(u), y(h(u))) for u in reversed(us) if u <= p], pale, pale, 0)
    curve([(x(u), y(aff(u))) for u in us], blue)
    curve([(x(u), y(h(u))) for u in us], teal)
    for u, col in ((z, gold), (p, navy)):
        line(x(u), y(h(u)), x(u), y(.78), col, 1.6, '4 4')
        dot(x(u), y(h(u)), 5, col)
    line(x(z), y(h(z)), x(z), y(aff(z)), gold, 3.5)
    dot(x(z), y(aff(z)), 5, gold)
    center(x(z), 472, 'z', 18, gold, 700)
    rect(505, 329, 357, 91, sand, 5)
    text(525, 365, f'z = {z:.5f}', 20, navy, 600)
    text(525, 402, f'J(13, z) ≈ {J:.8f}', 22, gold, 700)
    finish(43, 'Concavity makes the correction nonnegative, even when the point z is to the right of the tangent point.')


def envelope():
    head(44, 'The highest branch changes at each prime',
         'Subtract the branch at 17 from every branch and multiply by 1,000. The upper envelope is drawn in bold.',
         'The branches indexed by 13, 17, 19 and 23 attain the maximum in order. '
         'The branches at each change coincide exactly at 17, 19 and 23.')
    ps = 13, 17, 19, 23
    colors = teal, navy, blue, gold

    def diff(y, p):
        # The common infinite tail cancels on subtraction.
        return 1000*fsum((int(q <= p)-int(q <= 17))*(1/q-slope(y)*log(q))
                         for q in ps)

    x = lambda y: xy(109+(y-13)*64)
    v = lambda d: xy(328-4.9*d)
    for d in (-20, -10, 0, 10, 20):
        line(x(13), v(d), x(26), v(d))
        right(87, v(d)+6, str(d).replace('-', '−'), 17, grey)
    for p, col, pos in zip(ps, colors, (120, 326, 530, 735)):
        key(pos, 166, col, f'p = {p}', size=18)
    for y in (13, 15, 17, 19, 21, 23, 26):
        center(x(y), 472, y, 18, navy, 650)
    right(979, 472, 'y', 18, grey, 650)
    ys = [13+i/100 for i in range(1301)]
    for y in ys:
        index = max(q for q in ps if q <= y)
        require(max(diff(y, q) for q in ps)-diff(y, index) < 1.e-10)
    for j, p in enumerate(ps):
        # Omit inactive portions that leave the plotting frame below −22.
        coords = [(x(y), v(diff(y, p))) for y in ys[::4] if diff(y, p) >= -22]
        curve(coords, colors[j], 1.5)
    for j, p in enumerate(ps):
        end = (ps+(26,))[j+1]
        top = [(x(y), v(diff(y, p))) for y in ys[::4] if p <= y <= end]
        curve(top, colors[j], 5)
        if j:
            require(abs(diff(p, ps[j-1])-diff(p, p)) < 1.e-10)
            line(x(p), v(diff(p, p)), x(p), 439, grey, 1.5, '5 4')
            dot(x(p), v(diff(p, p)), 6, navy)
    finish(44, 'Each switch occurs where 1/q − log q / (y log y) changes sign, at y = q. The common tail cancels.')


def locations():
    head(45, 'Why the first prime counts for more',
         'Each prime q in (49, 64] contributes (log q) × [a(q) − a(64)], with a(t) = 1/(t log t).',
         'Three horizontal strips run from each of 53, 59 and 61 to 64. Their respective '
         'contributions to the integral over this block are 0.00395147, 0.00162977 and 0.00094881.')
    qs = [q for q in primes_to(64) if q > 49]
    weights = [log(q)*(slope(q)-slope(64)) for q in qs]
    require(qs == [53, 59, 61] and weights[0] > weights[1]+weights[2] > weights[2] > 0)
    x = lambda q: 100+36*(q-49)
    text(55, 169, 'q', 18, grey, 700)
    center(360, 169, 'From q to the end of the block', 18, grey, 650)
    right(765, 169, 'log q', 18, grey, 650)
    right(945, 169, 'Contribution', 18, grey, 650)
    for i, (q, w) in enumerate(zip(qs, weights)):
        y = 225+72*i
        c = (teal, blue, violet)[i]
        center(60, y+7, q, 20, c, 700)
        line(x(49), y, x(64), y)
        rect(x(q), y-12, x(64)-x(q), 24, (mint, pale, lilac)[i])
        line(x(q), y, x(64), y, c, 3)
        dot(x(q), y, 7, c)
        line(x(64), y-11, x(64), y+11, c, 3)
        line(x(q), y+11, x(q), 413, c, 1.2, '4 4')
        right(765, y+7, f'{log(q):.5f}', 19, navy)
        right(945, y+7, f'{w:.8f}', 20, c, 700)
    for q in range(49, 65):
        line(x(q), 413, x(q), 424, grey)
        if q in qs+[49, 64]:
            center(x(q), 450, q, 18, navy, 650)
    line(x(49), 413, x(64), 413, grey)
    rect(672, 411, 287, 51, fog, 5)
    text(690, 444, 'Sum', 19, navy, 650)
    right(945, 444, f'{fsum(weights):.8f}', 21, navy, 700)
    finish(45, 'The prime 53 enters first. Its contribution exceeds the contributions from 59 and 61 combined.')


def deposits():
    head(46, 'Moving a block of primes to a single point',
         'Place every prime at u = (k + α)² with weight log u each. At k = 7 the primes are 53, 59 and 61.',
         'The deposit locations for alpha equal to zero, one half and one are 49, 56.25 and 64. '
         'The scaled biases over growing tails tend to minus two, zero and plus two, respectively.')
    x = lambda u: xy(219+30*(u-49))
    center(87, 167, 'α', 18, grey, 700)
    center(443, 167, 'Example block at k = 7', 18, grey, 650)
    center(842, 167, 'Limiting bias', 18, grey, 650)
    line(727, 152, 727, 474)
    for q in (53, 59, 61):
        center(x(q), 204, q, 17, navy, 650)
        line(x(q), 218, x(q), 426, grey, 1.4, '4 4')
    for i, alpha in enumerate((0, .5, 1)):
        y = 252+78*i
        u = (7+alpha)**2
        bias = 4*(alpha-.5)
        require(u == (49, 56.25, 64)[i] and bias == (-2, 0, 2)[i])
        col, bg = ((blue, pale), (teal, mint), (gold, sand))[i]
        center(87, y+7, ('0', '1/2', '1')[i], 22, col, 700)
        line(x(49), y, x(64), y, grey, 1.5)
        for q in (53, 59, 61):
            dot(x(q), y, 5, grey)
        for j in (-1, 0, 1):
            dot(x(u), y+13*j, 6, col)
        if alpha == 1:
            rect(x(u)-58, y-12, 45, 24, paper)
            right(x(u)-24, y+7, f'{u:g}', 19, col, 700)
        else:
            rect(x(u)+12, y-12, 60, 24, paper)
            text(x(u)+21, y+7, f'{u:g}', 19, col, 700)
        rect(772, y-24, 140, 48, bg, 5)
        center(842, y+9, ('−2', '0', '+2')[i], 25, col, 700)
    center(442, 469, 'u gives the same location to all three primes.', 17, grey, 600)
    finish(46, 'The scaled deficit changes by 4(α − 1/2) in the limit over tails from y = m² as m tends to infinity.')


beta = 2+gamma-log(4*pi)
delta = 2*sqrt(2)-2-beta


def threshold():
    head(47, 'The sharp lower margin under RH',
         'Multiply both the cost and the error by √p log p. The cost converges. Under RH the error has a known limsup.',
         'The limiting cost is twice the square root of two. The limsup of the scaled error '
         'under RH is two plus beta. Subtraction gives the liminf of the scaled margin, about 0.78224.')
    x = lambda v: xy(110+266*v)
    cap, cost = 2+beta, 2*sqrt(2)
    require(.78223570 < cost-cap < .78223571)
    for v in (0, .5, 1, 1.5, 2, 2.5, 3):
        center(x(v), 470, f'{v:g}', 17, grey, 600)
        line(x(v), 208, x(v), 439)
    text(110, 178, 'Limiting cost', 19, teal, 700)
    right(x(cost), 178, f'2√2 ≈ {cost:.6f}', 20, teal, 700)
    rect(x(0), 194, xy(x(cost)-x(0)), 42, teal)
    text(110, 295, 'Limsup of the error under RH', 19, blue, 700)
    right(x(cap), 295, f'2 + β ≈ {cap:.6f}', 20, blue, 700)
    rect(x(0), 312, xy(x(cap)-x(0)), 42, blue)
    line(x(cost), 236, x(cost), 418, teal, 1.5, '5 4')
    line(x(cap), 354, x(cap), 418, blue, 1.5, '5 4')
    text(110, 405, 'Liminf of the margin under RH', 19, navy, 700)
    rect(x(cap), 378, xy(x(cost)-x(cap)), 41, mint)
    center(x((cost+cap)/2), 405, f'{delta:.6f}', 22, teal, 700)
    finish(47, 'The largest limiting error determines the smallest limiting margin. The error estimate assumes RH.')


def local_test():
    head(48, 'Which counts enter the local test?',
         'At m = 7 the two groups run from k = 7 through 13 and from 14 through 27. Earlier counts cancel.',
         'The two groups contain 29 and 93 primes. Below, weights rise from zero at 49 to their peak at 196 '
         'and return to zero at 784. Each weight multiplies the length of a block minus its modeled prime mass.')
    m = 7
    lo, peak, hi = m*m, 4*m*m, 16*m*m
    qs = primes_to(hi)
    counts = [sum(k*k < q <= (k+1)**2 for q in qs) for k in range(m, 4*m)]
    require(sum(counts[:m]) == 29 and sum(counts[m:]) == 93)
    x = lambda i: 118+40*i
    text(101, 161, '29 primes in (49, 196]', 17, teal, 700)
    text(393, 161, '93 primes in (196, 784]', 17, blue, 700)
    right(941, 161, 'Counts', 17, grey, 650)
    for i, count in enumerate(counts):
        c = teal if i < m else blue
        y = 266-9*count
        rect(x(i)-13, y, 26, 9*count, c, 2)
        center(x(i), y-5, count, 16, c, 700)
        center(x(i), 287, m+i, 16, navy, 600)
    right(81, 287, 'k', 17, grey, 700)
    line(98, 266, 938, 266, grey)
    line(378, 148, 378, 288, grey, 1, '4 3')
    line(40, 302, 960, 302)

    def weight(u):
        if u <= peak:
            return (slope(lo)-slope(u))/(slope(lo)-slope(peak))
        return (slope(u)-slope(hi))/(slope(peak)-slope(hi))

    require(weight(lo) == weight(hi) == 0 and weight(peak) == 1)
    x = lambda u: xy(98+840*(u-lo)/(hi-lo))
    y = lambda w: xy(444-115*w)
    line(98, y(0), 938, y(0), grey)
    line(x(peak), y(1), x(peak), y(0), grey, 1.3, '4 4')
    for w in (0, 1):
        right(81, y(w)+6, w, 17, grey, 600)
    for u in (lo, peak, hi):
        center(x(u), 471, u, 17, navy, 650)
    right(80, 471, 't', 17, grey, 700)
    for a, b, c in ((lo, peak, teal), (peak, hi, blue)):
        curve([(x(u), y(weight(u))) for u in range(a, b+1)], c, 2.4)
    for k in range(m, 4*m):
        z = (k+.5)**2
        require(0 < weight(z) < 1)
        dot(x(z), y(weight(z)), 4.5, teal if z < peak else blue)
    text(518, 335, 'Weight divided by its maximum', 18, navy, 650)
    text(518, 363, 'Dots mark t = (k + 1/2)².', 17, grey, 600)
    finish(48, 'At each dot, multiply the weight by the difference between the block length and the prime count times log t.')


def increments():
    head(49, 'Scaling can reverse a decrease',
         'For consecutive primes p and r, subtract the size increase from the gain in −log V to get the change in E.',
         'The raw error decreases in all four cases. Multiplying each error by its own scale '
         'produces gains at 13 to 17 and 19 to 23, and losses at 17 to 19 and 97 to 101.')
    names = ('p to r', 'Gain', 'Size increase', 'Change in E', 'Change in K × E')
    xs = (118, 288, 468, 656, 855)
    for x, name in zip(xs, names):
        center(x, 177, name, 18, grey, 650)
    for i, (p, r) in enumerate(((13, 17), (17, 19), (19, 23), (97, 101))):
        y = 228+68*i
        theta = log(prod(primes_to(p)))
        gain = -log1p(-1/r)
        size = h(theta+log(r))-h(theta)
        E, E_next = charges(p)[1], charges(r)[1]
        change = E_next-E
        scaled = scale(r)*E_next-scale(p)*E
        require(abs(gain-size-change) < 1.e-13 and change < 0 and (scaled > 0) == (i in (0, 2)))
        line(43, y-33, 957, y-33)
        center(xs[0], y+7, f'{p} to {r}', 19, navy, 700)
        for x, val in zip(xs[1:3], (gain, size)):
            center(x, y+7, f'{val:.6f}', 19, navy)
        for x, v in zip(xs[3:], (change, scaled)):
            col, bg = (teal, mint) if v > 0 else (gold, sand)
            rect(x-79, y-23, 158, 46, bg, 5)
            center(x, y+7, f'{v:+.6f}'.replace('-', '−'), 20, col, 700)
    line(43, 466, 957, 466)
    finish(49, 'Each endpoint uses its own factor K. The raw error falls in all four cases, but the scaled error rises twice.')


def oscillation():
    head(50, 'One oscillation enters with opposite signs',
         'Under RH, the leading terms are 2 + W for the scaled deficit and 2√2 − 2 − W for the scaled margin.',
         'The rows show the two leading terms at W equal to zero and at the two limits of its '
         'absolute bound beta. The upper bound on the margin is not asserted to be sharp.')
    for x, name in ((164, 'Value of W'), (482, 'Scaled deficit'), (778, 'Scaled margin')):
        center(x, 175, name, 18, grey, 650)
    for i, (w, name) in enumerate(((-beta, '−β'), (0, '0'), (beta, '+β'))):
        deficit = 2+w
        margin = 2*sqrt(2)-deficit
        require(abs(deficit+margin-2*sqrt(2)) < 1.e-14)
        y = 225+76*i
        line(45, y-36, 955, y-36)
        center(164, y+8, name, 21, navy, 700)
        for k, (x, v) in enumerate(((482, deficit), (778, margin))):
            col, bg = ((blue, pale), (teal, mint))[k]
            rect(x-119, y-25, 238, 50, bg, 4)
            center(x, y+8, f'{v:.6f}', 22, col, 700)
    line(45, 416, 955, 416)
    center(500, 464, 'The middle row gives the logarithmic means under RH.', 19, navy, 650)
    finish(50, 'The bound |W| ≤ β gives the first and last rows. The lower margin is sharp. The upper one is only a bound.')


def cells():
    head(51, 'Unequal intervals on the logarithmic axis',
         'Give p the interval from log p up to, but excluding, log r for the next prime r. Its length is log(r/p).',
         'Eight consecutive intervals start at the logarithms of 13 through 41. The first '
         'interval is the widest and the last is the shortest. Their lengths sum to log of 43 over 13.')
    primes = primes_to(43)[5:]
    x = lambda p: xy(60+880*log(p/13)/log(43/13))
    total = 0
    for i, (p, r) in enumerate(zip(primes, primes[1:])):
        col, bg = ((teal, mint), (blue, pale))[i%2]
        width = log(r/p)
        total += width
        rect(x(p), 190, xy(x(r)-x(p)), 67, col)
        center((x(p)+x(r))/2, 231, p, 20, paper, 700)
        line(x(p), 257, x(p), 278, col, 1.5)
        pos = 115+110*i
        center(pos, 362, f'{p} to {r}', 17, col, 650)
        rect(pos-51, 383, 102, 48, bg, 4)
        center(pos, 414, f'{width:.4f}', 18, col, 650)
    require(len(primes) == 9 and abs(total-log(43/13)) < 1.e-14 and log(17/13) > 5*log(43/41))
    line(x(43), 257, x(43), 278, blue, 1.5)
    text(60, 170, 'Prime p assigned to each interval', 18, navy, 650)
    text(60, 304, 'log 13', 17, grey, 650)
    right(940, 304, 'log 43', 17, grey, 650)
    center(500, 305, f'Combined length   log(43/13) ≈ {total:.6f}', 18, navy, 650)
    finish(51, 'The first interval weighs more than five times as much as the last. The full length is the sum of all weights.')


if __name__ == '__main__':
    initial()
    signed()
    coverage()
    survivors()
    tangent()
    envelope()
    locations()
    deposits()
    threshold()
    local_test()
    increments()
    oscillation()
    cells()
    print('CH26 VIII–IX | Thirteen figures verified for the signed margin and weighted prime windows.')
