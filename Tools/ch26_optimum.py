"""Reproduce the fourteen illustrations for CH26 VI–VII. Pass --write to publish the SVGs."""
from math import exp, fsum, isqrt, log, log1p, prod, sqrt
from functools import lru_cache

from ch04_geometry import (paper, teal, grey, navy, mint, blue, pale, gold, sand,
                           rule, violet, lilac, rect, text, line, dot, center,
                           right, require, polygon)
from ch26_layers import head, finish, fog, gain
from ch26_window import xy, curve


def primes_to(m):
    sieve = bytearray([1]) * (m+1)
    for d in range(2, isqrt(m)+1):
        if sieve[d]:
            sieve[d*d::d] = bytes((m-d*d)//d+1)
    return [q for q in range(2, m+1) if sieve[q]]


def rate(q, j):
    return gain(q, j)/log(q)


def price(s):
    return 1/(s*log(s))


def costs(exps):
    t = -fsum(log1p(-1/q**(a+1)) for q, a in exps.items())
    s = fsum(a*log(q) for q, a in exps.items())
    theta = fsum(log(q) for q in exps)
    return t, log(log(s)/log(theta))


@lru_cache(None)
def profiles(p):
    """Numerical illustration of the rate screen. See the separate rational certificate."""
    qs = primes_to(p)
    n = prod(qs)
    exps = {q: 1 for q in qs}
    cap = log(n)**exp(costs(exps)[0])
    digits = []
    for q in qs:
        j = 2
        while rate(q, j) > price(cap):
            digits.append((rate(q, j), q, j))
            j += 1
    digits.sort(reverse=True)
    require(all(left[0] > right_[0] for left, right_ in zip(digits, digits[1:])))
    rows, eligible = [], []
    prev = 1
    for v, q, j in digits+[(0, 1, 1)]:
        s = log(n)
        if s > cap:
            break
        t, b = costs(exps)
        rows.append((n, t, b, exps.copy()))
        if v < price(s) < prev:
            eligible.append(rows[-1])
        prev = v
        n *= q
        exps[q] = j
    eligible.sort(key=lambda row: row[1]+row[2])
    return rows, eligible, digits


def key(x, y, colour, msg, width=28, size=17):
    line(x, y-6, x+width, y-6, colour, 4)
    text(x+width+10, y, msg, size, colour, 650)


def budget():
    head(25, 'A lower truncation cost for a larger integer',
         'With primes through 13 fixed, add one digit at a time in decreasing order of gain per unit of log size.',
         'Six stacked bars show truncation and size costs. Their total falls from 0.481140 at '
         '30,030 to 0.254166 at 720,720 and rises to 0.257243 at 1,441,440.')
    rows, candidates, _ = profiles(13)
    ns = [n for n, t, b, a in rows[:6]]
    require(ns == [30030, 60060, 120120, 360360, 720720, 1441440])
    require(len(candidates) == 1 and candidates[0][0] == 720720)
    text(55, 169, 'Integer', 18, navy, 650)
    key(212, 169, teal, 'Truncation  T')
    key(463, 169, blue, 'Size  B')
    right(941, 169, 'T + B', 18, navy, 650)
    for i, (n, t, b, _) in enumerate(rows[:6]):
        y = 206+49*i
        c = teal if i == 4 else navy
        if i == 4:
            rect(38, y-21, 924, 42, mint, 4)
        right(161, y+7, f'{n:,}', 19, c, 700 if i == 4 else 500)
        h = xy(1215*t)
        rect(212, y-13, h, 26, teal)
        rect(xy(212+h), y-13, xy(1215*b), 26, blue)
        right(941, y+7, f'{t+b:.6f}', 20, c, 700 if i == 4 else 500)
    finish(25, 'For the fifth additional digit, the increase in B exceeds the saving in T. All bars start at zero.')


def tangent():
    head(26, 'The tangent touches at one log size',
         'For f(s) = log log s, the tangent at the minimizing profile lies strictly above f at every other s > 1.',
         'A straight line touches the concave graph once at the logarithm of 720720. The '
         'price per unit of added log size is the slope of that line, approximately 0.028496.')
    s0 = log(profiles(13)[1][0][0])
    f = lambda s: log(log(s))
    aff = lambda s: f(s0)+price(s0)*(s-s0)
    x = lambda s: xy(110+50*(s-10))
    y = lambda v: xy(437-420*(v-.8))
    pts = [10+i/10 for i in range(161)]
    require(all(f(s) < aff(s) for s in pts) and f(s0) == aff(s0))
    key(118, 166, teal, 'f(s)')
    key(258, 166, gold, 'Tangent')
    right(944, 166, 'Slope  '+f'{price(s0):.6f}', 18, navy, 650)
    for v in (.8, .9, 1, 1.1, 1.2, 1.3):
        line(110, y(v), 910, y(v))
        right(92, y(v)+6, f'{v:.1f}', 17, grey)
    for s in range(10, 27, 4):
        center(x(s), 469, s, 17, grey, 600)
    right(959, 469, 's', 18, navy, 650)
    polygon([(x(s), y(aff(s))) for s in pts]+[(x(s), y(f(s))) for s in reversed(pts)],
            sand, sand, 0)
    line(x(s0), y(f(s0)), x(s0), 437, grey, 1.5, '4 4')
    curve([(x(s), y(aff(s))) for s in pts], gold)
    curve([(x(s), y(f(s))) for s in pts], teal)
    dot(x(s0), y(f(s0)), 7, navy)
    text(x(s0)+17, 417, 's* = log 720,720', 18, navy, 650)
    finish(26, 'The shaded difference is the extra charge for replacing the original cost by its tangent.')


def prefix():
    head(27, 'Four extra digits clear the price',
         'At p = 13, each pair (q, j) specifies digit j in base q. The vertical scale for the rate is logarithmic.',
         'Of the ten marginal rates above the finite screening floor, four exceed the tangent '
         'price at 720720. The fifth and sixth rates are nearly equal.')
    rows, winners, digits = profiles(13)
    threshold = price(log(winners[0][0]))
    require(len(digits) == 10 and digits[3][0] > threshold > digits[4][0])
    x = lambda i: 147+84*i
    y = lambda v: xy(429-72*log(v/.006))
    for v in (.01, .02, .05, .1, .2):
        line(101, y(v), 954, y(v))
        right(88, y(v)+6, f'{v:.2f}', 17, grey)
    line(101, y(threshold), 954, y(threshold), gold, 2, '6 4')
    for i, (rate_, q, j) in enumerate(digits):
        c = teal if i < 4 else blue
        dot(x(i), y(rate_), 8, c)
        center(x(i), 468, f'({q}, {j})', 18, c, 650)
    line(101, 437, 954, 437)
    rect(526, 181, 422, 95, paper, 5)
    for x0, c, msg in ((557,teal,'Purchased'), (753,blue,'Omitted')):
        dot(x0, 207, 7, c)
        text(x0+17, 213, msg, 18, c, 650)
    line(550, 251, 582, 251, gold, 2, '6 4')
    text(598, 257, f'Tangent price  {threshold:.6f}', 18, gold, 650)
    finish(27, 'The four purchased digits multiply 13# by 2 × 2 × 3 × 2 = 24. The next rate is 0.023084.')


def two():
    head(28, 'Two profiles pass their own tangent test',
         'At p = 29 the second digit at 7 separates the candidates. Its gain per unit of log size is 0.00909578.',
         'The smaller candidate has a price above the marginal rate and declines the second '
         'digit at seven. The larger one pays a lower price and accepts it. The smaller total cost wins.')
    _, winners, _ = profiles(29)
    require(len(winners) == 2 and winners[1][0] == winners[0][0]*7 == 65214507758400)
    require(price(log(winners[0][0])) > rate(7, 2) > price(log(winners[1][0])))
    text(53, 169, 'Candidate', 18, grey, 650)
    center(462, 169, 'Keep one 7', 19, teal, 700)
    center(798, 169, 'Buy a second 7', 19, blue, 700)
    for i, label in enumerate(('Integer', 'Tangent price', 'Rate comparison', 'Truncation  T', 'Size  B', 'Total cost')):
        y = 212+i*47
        if i == 5:
            rect(42, y-28, 916, 44, mint)
        else:
            line(42, y-28, 958, y-28)
        text(53, y+1, label, 18, navy, 650 if i == 5 else 500)
        for k, (n, t, b, _) in enumerate(winners):
            value = (f'{n:,}', f'{price(log(n)):.8f}',
                     ('Rate < price', 'Rate > price')[k], f'{t:.8f}', f'{b:.8f}', f'{t+b:.8f}')[i]
            center((462,798)[k], y+1, value, 19, (teal,blue)[k] if i in (2,5) else navy, 700 if i in (2,5) else 500)
    gap = (winners[1][1]+winners[1][2])-(winners[0][1]+winners[0][2])
    finish(28, f'The smaller profile wins by {gap:.8f}. Passing the tangent test alone cannot decide the winner.')


def nested():
    head(29, 'The layers grow with the prime support',
         'Row j gives the last prime receiving digit j in the optimal profile. A blank means the layer is empty.',
         'A grid of all twenty supports from 13 to 97. Reading each row from left to right, '
         'the endpoint can stay fixed or increase. The second layer reaches 13 at support 97.')
    ps = primes_to(97)[5:]
    profiles_ = [profiles(p)[1][0][3] for p in ps]
    require(len(ps) == 20 and all(all(a[q] <= b[q] for q in a) for a,b in zip(profiles_,profiles_[1:])))
    require(max(profiles_[-1].values()) == 8)
    x = lambda i: 116+43*i
    for j in range(8, 1, -1):
        y = 159+(8-j)*39
        center(61, y+10, j, 19, navy, 650)
        last = 1
        for i, prof in enumerate(profiles_):
            q = max((q for q, a in prof.items() if a >= j), default=1)
            require(q >= last)
            c, bg = ((grey,fog) if q == 1 else (paper,teal) if q > last else (navy,mint))
            rect(x(i)-20, y-14, 40, 35, bg, 3)
            if q > 1:
                center(x(i), y+10, q, 18, c, 700 if q > last else 500)
            last = q
    center(61, 465, 'p', 19, grey, 700)
    for i, p in enumerate(ps):
        center(x(i), 465, p, 17, navy, 650)
    finish(29, 'Dark cells mark the first entry or an increase in that row. The mandatory first layer ends at p.')


def prime_tail():
    head(30, 'The primes beyond the second layer',
         'Multiply the sum of 1/q² over primes q > u by u log u. The asymptotic reference is one.',
         'The finite sums up to one million are shown as dots. Vertical segments cover the '
         'uncomputed tails by summing over all integers beyond the cutoff.')
    m = 10**6
    primes = primes_to(m)
    require(len(primes) == 78498 and primes[-1] == 999983)
    xs = (10, 20, 50, 100, 200, 500, 1000, 2000, 5000)
    x = lambda i: 139+96*i
    y = lambda v: xy(436-552*(v-.55))
    for v in (.6, .7, .8, .9, 1):
        right(88, y(v)+6, f'{v:.1f}', 17, grey)
        line(98, y(v), 959, y(v), navy if v == 1 else rule, 1.6 if v == 1 else 1)
    dot(145, 158, 7, teal)
    text(161, 164, 'Sum through 1,000,000', 17, teal, 650)
    line(523, 158, 554, 158, gold, 3)
    text(566, 164, 'Upper allowance for the tail', 17, gold, 650)
    for i, u in enumerate(xs):
        a = u*log(u)*fsum(1/q**2 for q in primes if q > u)
        b = a+u*log(u)/m
        require(.6 < a < b < 1)
        line(x(i), y(a), x(i), y(b), gold, 3)
        line(x(i)-7, y(b), x(i)+7, y(b), gold, 2)
        dot(x(i), y(a), 6, teal)
        center(x(i), y(a)+31, f'{a:.4f}', 16, teal, 650)
        center(x(i), 468, f'{u:,}', 17, navy, 600)
    right(86, 468, 'u', 18, grey, 700)
    finish(30, 'The allowance is u log u divided by 1,000,000. At smaller cutoffs it is thinner than a dot.')


def trial():
    p = 101
    head(31, 'An explicit trial profile at p = 101',
         'The first two primes receive every power through 101. Four more primes receive a second digit.',
         'One column per prime. The layers have lengths 26, 6, 2, 2, 1 and 1. The last '
         'prime with an extra digit is 13, directly below the square root of 202.')
    exps = {q: 1 for q in primes_to(p)}
    for q in exps:
        if q**3 <= p:
            while q**(exps[q]+1) <= p:
                exps[q] += 1
        elif q*q <= 2*p:
            exps[q] = 2
    require(list(exps.values()) == [6,4,2,2,2,2]+[1]*20)
    t, b = costs(exps)
    x = lambda i: 90+34*i
    for j in range(1,7):
        y = 402-43*(j-1)
        center(50, y+6, j, 17, grey, 600)
        for i, (q, a) in enumerate(exps.items()):
            if j <= a:
                colour = navy if j == 1 else teal if q**3 <= p else blue
                rect(x(i)-15, y-18, 30, 36, colour, 3)
            if j == 1:
                center(x(i), 461, q, 16, navy, 650)
    center(50, 461, 'q', 17, grey, 600)
    for i, label in enumerate(('T', 'B', 'T + B')):
        xx = 390+212*i
        center(xx, 209, label, 18, grey, 650)
        center(xx, 246, f'{(t,b,t+b)[i]:.6f}', 23, navy, 700)
    key(292, 306, teal, 'Extra powers at 2 and 3')
    key(605, 306, blue, 'Second digit at 5 through 13')
    finish(31, 'The second-layer endpoint is 13. This construction gives an upper bound on the minimum cost.')


def balance():
    head(32, 'The balance occurs at the square root of two',
         'Write t = x/√p. The leading size charge is at least t. The leading truncation charge is at least 2/t.',
         'The increasing line t and the decreasing curve 2/t contribute equally at the minimum '
         'of their sum. That minimum is twice the square root of two.')
    x = lambda t: xy(103+237*(t-.4))
    y = lambda v: xy(445-46*v)
    ts = sorted([.4+i/100 for i in range(351)]+[sqrt(2)])
    for v in range(6):
        right(87, y(v)+6, v, 17, grey)
        line(103, y(v), x(3.9), y(v))
    for t in (.5, 1, sqrt(2), 2, 2.5, 3, 3.5):
        center(x(t), 476, '√2' if t == sqrt(2) else f'{t:g}', 17, navy, 650)
    right(950, 476, 't', 18, grey, 650)
    for col, pos, label in ((teal,140,'t'), (blue,280,'2/t'), (navy,455,'t + 2/t')):
        key(pos, 166, col, label)
    right(942, 166, 'Minimum  2√2', 18, gold, 700)
    line(x(sqrt(2)), y(2*sqrt(2)), x(sqrt(2)), 445, gold, 1.8, '4 4')
    curve([(x(t), y(t)) for t in ts], teal)
    curve([(x(t), y(2/t)) for t in ts], blue)
    curve([(x(t), y(t+2/t)) for t in ts], navy, 4)
    for h in (sqrt(2),2*sqrt(2)):
        dot(x(sqrt(2)), y(h), 7, gold)
    finish(32, 'The minimum follows from t + 2/t − 2√2 = (t − √2)²/t for every positive t.')


def stability():
    head(33, 'The room left for deeper layers',
         'The shaded region allows a leading excess of at most 0.10 above 2√2. Depth uses part of that allowance.',
         'For t near the square root of two the maximum allowed depth reaches one tenth. '
         'At either end of the allowable interval for t the depth must vanish.')
    epsilon = 0.1
    v = 2*sqrt(2)+epsilon
    lo = (v-sqrt(v*v-8))/2
    hi = v-lo
    ceiling = lambda t: epsilon-(t-sqrt(2))**2/t
    require(abs(ceiling(lo))+abs(ceiling(hi)) < 1.e-12)
    ts = [lo+(hi-lo)*i/240 for i in range(241)]
    x = lambda t: xy(139+796*(t-.99))
    y = lambda h: xy(436-2150*h)
    text(54, 166, 'Depth  (L − θ(x))/√p', 18, teal, 650)
    right(935, 166, 't = x/√p', 18, navy, 650)
    for h in (0,.025,.05,.075,.1):
        line(124, y(h), 935, y(h))
        right(105, y(h)+6, f'{h:.3f}', 17, grey)
    points = [(x(t),y(ceiling(t))) for t in ts]
    polygon(points+[(x(hi),y(0)),(x(lo),y(0))], mint, mint, 0)
    curve(points, teal)
    line(x(sqrt(2)), y(0), x(sqrt(2)), y(.1), teal, 1.5, '5 4')
    for t, txt in ((lo,f'{lo:.4f}'),(sqrt(2),'√2'),(hi,f'{hi:.4f}')):
        dot(x(t), y(ceiling(t)), 6, teal)
        center(x(t), 469, txt, 18, navy, 650)
    center(x(sqrt(2)), 201, '0.10', 17, teal, 700)
    finish(33, 'This limiting bound is necessary. It does not assert that every point in the region is attainable.')


@lru_cache(None)
def log_radius(lam, j):
    """Solve w+log w=λ+log λ+log j by bisection, where w=j log r."""
    target = lam+log(lam)+log(j)
    a, b = lam, lam+log(j)
    for _ in range(60):
        w = (a+b)/2
        if w+log(w) > target:
            b = w
        else:
            a = w
    w = (a+b)/2
    require(abs(w+log(w)-target) < 1.e-12)
    return w/j


def radii():
    head(34, 'Each layer has its own radius',
         'Solve r to the power j times log r = p log p. Compare r with the jth root of jp.',
         'Table of the ratios of the smooth radius to its leading approximation. The ratios '
         'for layers 2, 3, 4 and 8 all approach one as log p increases.')
    lams = (3, 6, 12, 24, 48, 96)
    center(88, 178, 'j', 18, grey, 700)
    for i, lam in enumerate(lams):
        x = 214+134*i
        center(x, 178, f'λ = {lam}', 18, navy, 650)
    for k,j in enumerate((2,3,4,8)):
        y = 228+68*k
        center(88, y+7, j, 22, navy, 700)
        prev = 0
        for i, lam in enumerate(lams):
            x = 214+134*i
            ratio = exp(log_radius(lam,j)-(lam+log(j))/j)
            require(prev < ratio < 1)
            prev = ratio
            rect(x-63, y-27, 126, 54, fog if ratio < .975 else mint, 3)
            center(x, y+7, f'{ratio:.5f}', 20, navy if ratio < .975 else teal, 650)
    finish(34, 'Here λ = log p is a continuous parameter. Green cells lie within 2.5% of the leading approximation.')


@lru_cache(None)
def model(lam):
    """Numerical quadrature after v=log(u/r). The discarded integral is ≤ exp(-40)."""
    mu = log_radius(lam,2)
    t = exp(mu-lam/2)
    require(abs(t*t*mu-lam) < 1.e-10)

    def integral(n):
        h = 40/n
        return h/3*fsum((1 if j in (0,n) else 4 if j%2 else 2)*
                        exp(-j*h)/(1+j*h/mu) for j in range(n+1))

    val = integral(4000)
    require(abs(val-integral(2000)) < 1.e-7)
    a = log(2)
    first = sqrt(2)*(2-(2+a)/lam)
    second = first+sqrt(2)*(8+4*a+.75*a*a)/lam**2
    return t, t*val, first, second


def model_grid(yticks, y):
    x = lambda v: xy(103+836*log(v/5)/log(16))
    for h in yticks:
        right(84, y(h)+6, '√2' if h == sqrt(2) else '2√2' if h == 2*sqrt(2) else f'{h:.1f}', 17, grey)
        line(103, y(h), 939, y(h), grey if h == yticks[-1] else rule, 1)
    for h in (5,10,20,40,80):
        center(x(h), 472, h, 17, navy, 650)
    pts = [5*16**(i/128) for i in range(129)]
    return x, pts


def stationary():
    head(35, 'The two smooth costs approach equal shares',
         'At the stationary radius r, the scaled size term is r/√p. The scaled prime tail uses the continuous integral.',
         'Both model costs rise towards the square root of two. At log p equal to ten, '
         'the size term is about 1.37 and the truncation term about 1.18.')
    y = lambda v: xy(442-610*(v-1.0))
    x, pts = model_grid((1,1.1,1.2,1.3,sqrt(2)), y)
    key(114, 166, teal, 'Size')
    key(263, 166, blue, 'Truncation')
    right(946, 166, 'λ = log p', 18, navy, 650)
    for i,c in enumerate((teal,blue)):
        series = [model(u)[i] for u in pts]
        require(all(a < b for a,b in zip(series,series[1:])) and series[-1] < sqrt(2))
        curve([(x(u),y(v)) for u,v in zip(pts, series)],c,3.8)
        for u in (5,10,20,40,80):
            dot(x(u),y(model(u)[i]),5,c)
    finish(35, 'The horizontal axis doubles at each tick. The curves show the smooth model, before rounding to primes.')


def expansion():
    head(36, 'Two corrections to the leading cost',
         'Compare the smooth sum with the approximations through the first and second inverse powers of λ.',
         'The leading constant is twice the square root of two. The two-term and three-term '
         'approximations approach the smooth sum as the parameter lambda increases.')
    y = lambda v: xy(444-307*(v-2))
    x, pts = model_grid((2,2.2,2.4,2.6,2*sqrt(2)), y)
    key(112, 166, navy, 'Smooth sum')
    key(340, 166, blue, 'Through 1/λ')
    key(559, 166, gold, 'Through 1/λ²')
    right(950, 166, 'λ = log p', 18, navy, 650)
    for k,c in ((2,blue),(3,gold),(0,navy)):
        series = []
        for u in pts:
            row = model(u)
            series.append((x(u),y(row[k] if k else row[0]+row[1])))
        curve(series,c,3.1)
    finish(36, 'At λ = 10 the smooth sum is 2.54956. The approximations give 2.44756 and 2.60500, respectively.')


def layers():
    head(37, 'What each extra layer costs at a fixed price',
         'For p = 101 the price is 1/(θ log θ). Each digit contributes the smaller of its size and truncation charges.',
         'For each layer, the green bar measures the charge for purchased digits, the blue bar '
         'the truncation cost of omitted ones. No digit at layer nine or higher is purchased.')
    qs = primes_to(101)
    unit = price(log(prod(qs)))
    parts = []
    for j in range(2,9):
        yes = [q for q in qs if rate(q,j) > unit]
        no = [q for q in qs if rate(q,j) <= unit]
        parts.append((str(j), max(yes), unit*fsum(log(q) for q in yes), fsum(gain(q,j) for q in no)))
    require([p for j,p,a,b in parts] == [11,5,3,2,2,2,2] and rate(2,9) < unit)
    parts.append(('≥9', '–', 0., -fsum(log1p(-1/q**9) for q in qs)))
    center(76, 169, 'Layer', 17, grey, 650)
    center(211, 169, 'Last prime', 17, grey, 650)
    key(318, 169, teal, 'Purchased')
    key(556, 169, blue, 'Omitted')
    right(943, 169, 'Layer cost', 17, grey, 650)
    for i,(j,p,a,b) in enumerate(parts):
        y = 199+37*i
        center(76, y+7, j, 18, navy, 650)
        center(211, y+7, p, 18, navy, 600)
        w = xy(a*12300)
        rect(318, y-10, w, 20, teal)
        rect(xy(318+w), y-10, xy(b*12300), 20, blue)
        right(943, y+7, f'{a+b:.7f}', 18, navy, 650)
    finish(37, 'The last row sums every layer above eight. Its cost follows from the entire omitted geometric tail.')


def inverse_cut(j, d):
    a, b = 1, 101
    for _ in range(64):
        t = (a+b)/2
        if 1/rate(t, j) < d:
            a = t
        else:
            b = t
    require(abs(1/rate(a, j)-d) < 1.e-10)
    return a


def corridor():
    head(38, 'Which primes change sides at p = 101?',
         'The endpoints give the real cutoffs at the original and the optimal price. All lengths use the same scale.',
         'The second-layer cutoff rises from 12.09269 to 13.42295, adding 13. The fifth-layer '
         'cutoff rises from 2.99520 to 3.13167, adding 3. No other prime enters.')
    n, t, b, exps = profiles(101)[1][0]
    d0 = 1/price(log(prod(exps)))
    ds = 1/price(log(n))
    changes = []
    for x,label in ((67,'Layer'),(190,'Initial'),(327,'Optimal'),(640,'Length of interval'),(904,'Prime')):
        center(x, 164, label, 17, grey, 650)
    for i,j in enumerate(range(2,9)):
        y = 196+43*i
        a, b = inverse_cut(j,d0), inverse_cut(j,ds)
        qs = [q for q in exps if a < q <= b]
        require(len(qs) <= 1)
        changes.extend((q,j) for q in qs)
        c = teal if qs else grey
        if qs:
            rect(38, y-19, 920, 38, mint, 4)
        center(67, y+6, j, 19, c, 700)
        right(236, y+6, f'{a:.5f}', 18, navy, 600)
        right(372, y+6, f'{b:.5f}', 18, navy, 600)
        w = xy(249*(b-a))
        rect(432, y-9, w, 18, c)
        text(xy(444+w), y+6, f'{b-a:.4f}', 17, c, 600)
        center(904, y+6, qs[0] if qs else '–', 19, c, 700)
    require(changes == [(13,2),(3,5)] and inverse_cut(9,ds)<2)
    finish(38, 'Only the second digit at 13 and the fifth at 3 enter. These two additions multiply the integer by 39.')


if __name__ == '__main__':
    budget()
    tangent()
    prefix()
    two()
    nested()
    prime_tail()
    trial()
    balance()
    stability()
    radii()
    stationary()
    expansion()
    layers()
    corridor()
    print('CH26 VI–VII | Fourteen figures verified for optimal layers, tangent cuts and scaled costs.')
