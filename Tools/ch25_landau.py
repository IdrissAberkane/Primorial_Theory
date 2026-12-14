"""Recompute the nine Chapter 25 III figures. Use --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from math import exp, gcd, isqrt, prod

from ch04_geometry import (paper, navy, teal, mint, blue, pale, gold, sand,
                           grey, rule, rect, text, line, dot, center, right, require)
from ch25_window import head, finish, counts
from ch25_pairs import prime


def intervals():
    head(13, 'Two windows at the same sieve depth',
         'At depth 7 the primes 2, 3, 5 and 7 strike every composite in both windows. Teal cells survive.',
         'The interval from 8 to 49 contains eleven primes. The next open square gap starts at 50. '
         'Its primes are 53, 59 and 61, at offsets 3, 9 and 11 from the start.')
    primes = [n for n in range(8, 64) if gcd(n, 210) == 1]
    require(primes == [n for n in range(8, 64) if prime(n)])
    require(len(primes) == 14 and primes[11:] == [53, 59, 61])
    text(40, 166, 'I(7)    /    7 < n ≤ 49', 18, navy, 700)
    right(960, 166, '42 sites     ·     11 primes', 17, teal, 650)
    line(40, 338, 960, 338)
    text(40, 369, 'SQUARE GAP    /    49 < n < 64', 17, navy, 700)
    right(960, 369, '14 sites     ·     3 primes', 17, teal, 650)
    for i, y in enumerate((201, 249, 297, 408)):
        for j in range(14):
            n, x = 8+14*i+j, 71+66*j
            if n in primes:
                bg, fg = teal, paper
            elif n == 50:
                bg, fg = sand, gold
            else:
                bg, fg = '#E8EEEE', grey
            rect(x-30, y-20, 60, 40, bg, 5)
            center(x, y+7, n, 20, fg, 700 if n in primes or n == 50 else 500)
            if i == 3 and (n == 50 or n in primes):
                line(x, 431, x, 443, gold if j == 0 else teal, 2)
                center(x, 464, 'start' if j == 0 else f'+{j}', 17, gold if j == 0 else teal, 650)
    finish(13, 'The square 49 closes the first window. Taking 50 as offset zero puts the three primes at 3, 9 and 11.')


def cumulative():
    head(14, 'Primes between squares, counted from the first gap',
         'Each gap contributes its prime count and a reference mass of 2m times the surviving share at depth m.',
         'Cumulative counts at depths 10, 30, 100 and 300 are 30, 162, 1252 and 8769. '
         'Their ratios to cumulative reference mass are 0.99747, 0.94590, 0.91991 and 0.90418.')
    survival, mass, total = F(1), F(0), 0
    rows = []
    for m in range(1, 301):
        if prime(m):
            survival *= F(m-1, m)
        mass += 2*m*survival
        total += sum(prime(n) for n in range(m*m+1, (m+1)**2))
        if m in (10, 30, 100, 300):
            rows.append((m, total, mass, float(total/mass)))
    require([n for _, n, _, _ in rows] == [30, 162, 1252, 8769])
    require([round(q, 6) for _, _, _, q in rows] == [0.997467, 0.945903, 0.919911, 0.904182])
    center(77, 168, 'M', 16, navy, 700)
    for x, title in ((230, 'PRIMES'), (402, 'SUMMED MASS'), (536, 'RATIO')):
        right(x, 168, title, 15, grey, 700)
    x = lambda q: 604 + 2800*(q-0.88)
    limit = exp(0.57721566490153286)/2
    for tick in (0.88, 0.92, 0.96, 1.00):
        center(x(tick), 168, f'{tick:.2f}', 15, grey, 600)
        line(x(tick), 183, x(tick), 412, rule, 1.2)
    line(x(limit), 183, x(limit), 412, gold, 2, '6 4')
    for j, (m, n, mass, q) in enumerate(rows):
        y = 211 + j*58
        center(77, y+7, m, 21, navy, 700)
        right(230, y+7, f'{n:,}', 21, navy, 600)
        right(402, y+7, f'{float(mass):,.3f}', 20, blue, 600)
        right(536, y+7, f'{q:.5f}', 20, teal, 700)
        line(x(0.88), y, x(1), y, rule)
        line(x(limit), y, x(q), y, teal, 3)
        dot(x(q), y, 7, teal)
    rect(40, 434, 920, 43, sand, 5)
    center(500, 462, f'The dashed line marks the limiting ratio exp(γ) / 2 ≈ {limit:.6f}.', 19, gold, 650)
    finish(14, 'The ratio divides the two running totals. A cumulative estimate allows individual gaps to be empty.')


def quadratic(n):
    return n*n+1


def roots(p):
    return [r for r in range(p) if quadratic(r) % p == 0]


def run_of_ten(f, z):
    """Show the ten inputs, their images and the first prime that strikes each image."""
    values = [f(n) for n in range(10, 20)]
    require(min(values) > z and max(values) < (z+1)**2)
    factors = [next((p for p in range(2, z+1) if v % p == 0), 0) for v in values]
    require(all((d == 0) == prime(v) for v, d in zip(values, factors)))
    for y, label in ((174, 'Input n'), (217, 'Value'), (260, 'First hit')):
        text(40, y, label, 17, grey, 650)
    for j, (v, d) in enumerate(zip(values, factors)):
        x = 171+83*j
        rect(x-39, 149, 78, 128, '#E8EEEE' if d else mint, 6)
        center(x, 174, j+10, 17, grey, 600)
        center(x, 217, v, 19, navy if d else teal, 700)
        center(x, 260, d or 'prime', 17, gold if d else teal, 650)
    return [(j+10, v) for j, (v, d) in enumerate(zip(values, factors)) if not d]


def square_plus_one():
    head(15, 'A run of ten inputs for n² + 1',
         'For 10 ≤ n < 20 the sieve through 20 leaves three primes. Each composite shows its least prime factor.',
         'Inputs 10, 14 and 16 give primes 101, 197 and 257. Among 2210 translated runs of length ten, '
         'the counts with zero, one, two or three survivors are 4, 246, 1176 and 784.')
    require(run_of_ten(quadratic, 20) == [(10, 101), (14, 197), (16, 257)])
    P = prod(p for p in range(2, 21) if prime(p) and roots(p))
    good = [gcd(quadratic(n), P) == 1 for n in range(P)]
    S = [sum(good[(a+j) % P] for j in range(10)) for a in range(P)]
    hist = Counter(S)
    require(P == 2210 and hist == {0: 4, 1: 246, 2: 1176, 3: 784})
    require(F(sum(S), P) == F(495, 221))
    text(40, 320, 'ALL TRANSLATIONS    /    active period 2 × 5 × 13 × 17 = 2,210', 17, navy, 700)
    right(960, 320, 'Mean count = 495/221', 17, blue, 650)
    for s in range(4):
        x = 40+234*s
        color = teal if s == S[10] else blue
        center(x+109, 361, f'{s} survivor' + ('' if s == 1 else 's'), 17, grey, 650)
        rect(x, 378, 218, 16, '#E8EEEE', 3)
        rect(x, 378, 218*hist[s]/max(hist.values()), 16, color)
        center(x+109, 431, f'{hist[s]:,}', 25, color, 700)
        center(x+109, 458, 'starts', 16, grey)
    finish(15, 'Translation shifts the ten inputs together. The polynomial and the sieve depth stay fixed.')


def root_spectra():
    head(16, 'Where does n² + 1 lose a residue class?',
         'Each row shows one complete period. A filled red point marks an input r with r² + 1 divisible by p.',
         'Modulo 2 the root is 1. Modulo 5 the roots are 2 and 3, modulo 13 they are 5 and 8, '
         'and modulo 17 they are 4 and 13. There are no roots modulo 3, 7, 11 or 19.')
    x = lambda r: 126 + 32*r
    center(64, 164, 'p', 18, navy, 700)
    for r in range(19):
        center(x(r), 164, r, 15, grey, 600)
    center(792, 164, 'ROOTS', 14, grey, 700)
    center(909, 164, 'SHARE KEPT', 14, grey, 700)
    data = {p: roots(p) for p in range(2, 21) if prime(p)}
    require(data == {2: [1], 3: [], 5: [2, 3], 7: [], 11: [], 13: [5, 8], 17: [4, 13], 19: []})
    for j, (p, bad) in enumerate(data.items()):
        y = 193+38*j
        center(64, y+6, p, 18, navy, 700)
        rect(110, y-14, 32*p, 28, '#E8EEEE', 6)
        for r in range(p):
            dot(x(r), y, 8 if r in bad else 3.5, gold if r in bad else grey)
        center(792, y+6, len(bad), 18, gold if bad else grey, 700)
        center(909, y+6, F(p-len(bad), p), 18, teal if bad else grey, 650)
    finish(16, 'Only four primes change the count. Their surviving shares multiply to (1/2)(3/5)(11/13)(15/17).')


def fixed_divisor():
    head(17, 'A fixed divisor and a single composite value',
         'For a quadratic with integer coefficients, the gcd of three consecutive values gives the fixed divisor.',
         'The first quadratic gives 2, 4 and 8, all even. The second gives 41, 43 and 47 with gcd 1. '
         'At input 40 the second polynomial gives 1681, the square of 41.')
    text(55, 174, 'POLYNOMIAL', 15, grey, 700)
    for j, title in enumerate(('n = 0', 'n = 1', 'n = 2', 'gcd')):
        center(395+155*j, 174, title, 17, navy, 650)
    for j, c in enumerate((2, 41)):
        y = 219+71*j
        values = [n*n+n+c for n in range(3)]
        require(values == ([2, 4, 8] if c == 2 else [41, 43, 47]))
        d = gcd(*values)
        require(d == (2 if c == 2 else 1))
        color = gold if d > 1 else teal
        rect(40, y-29, 920, 58, sand if d > 1 else mint, 5)
        text(55, y+7, f'n² + n + {c}', 21, color, 700)
        for k, v in enumerate(values):
            center(395+155*k, y+7, v, 21, navy, 600)
        center(860, y+7, d, 23, color, 700)
    require(40*40 + 40 + 41 == 41**2 == 1681)
    text(40, 364, 'EVERY INPUT', 15, gold, 700, sp=1)
    text(40, 397, 'n(n + 1) + 2 is always even.', 21, navy, 650)
    text(40, 432, 'The value 2 at n = 0 is itself prime.', 17, grey)
    line(490, 347, 490, 462, rule, 1.5)
    text(524, 364, 'ONE INPUT', 15, teal, 700, sp=1)
    text(524, 397, '40² + 40 + 41 = 41² = 1,681', 21, navy, 650)
    text(524, 432, 'The factor 41 misses the value 43 at n = 1.', 17, grey)
    finish(17, 'A fixed divisor of one rules out a common prime factor. Individual values can still be composite.')


def cubic():
    head(18, 'How far must the sieve reach for 2n³ + 3?',
         'On 10 ≤ n < 20 the values increase from 2,003 to 13,721. A single depth of 118 covers the whole run.',
         'Four prime values occur at inputs 10, 13, 17 and 19. The largest value lies between the '
         'squares of 117 and 118. All ten values exceed 118.')
    f = lambda n: 2*n**3+3
    z = isqrt(f(19)-1)+1
    require(z == 118 and 117**2 < f(19) < 118**2)
    require(run_of_ten(f, z) == [(10, 2003), (13, 4397), (17, 9829), (19, 13721)])
    text(40, 318, 'THE LARGEST VALUE', 15, grey, 700, sp=1)
    right(960, 318, 'The first square strictly above it is 118².', 17, navy, 600)
    x = lambda v: 127 + 746*(v-117**2)/(118**2-117**2)
    line(127, 393, 873, 393, navy, 2)
    for n in (117, 118):
        xx = x(n*n)
        line(xx, 382, xx, 405, navy, 2)
        center(xx, 437, f'{n}² = {n*n:,}', 19, navy, 650)
    xx = x(f(19))
    line(xx, 367, xx, 393, teal, 2)
    dot(xx, 393, 7, teal)
    center(xx, 358, 'f(19) = 13,721', 19, teal, 700)
    finish(18, 'Every composite value has a prime divisor below 118. Every prime value in this run exceeds 118.')


def clipped():
    head(19, 'The loss from shifting a truncated weight',
         'Take t = 1 and a = 1/3. The vertical difference between the two curves is the loss shown on the right.',
         'The weight h decreases from one to zero, reaching zero at x = 1. Its translate vanishes at '
         'x = 2/3. The loss is one third up to 2/3, then falls to zero at 1 and stays there.')
    h = lambda x: max(1-x, F(0))
    a = F(1, 3)
    shifted = lambda x: h(x+a)
    loss = lambda x: h(x)-shifted(x)
    xs = [F(i, 6) for i in range(9)]
    require(all(loss(x) == min(a, h(x)) for x in xs))
    require([loss(x) for x in xs[4:7]] == [a, F(1, 6), 0])
    Y = lambda v: 421-int(216*v)
    for left, curves in ((92, [(h, teal), (shifted, blue)]), (590, [(loss, gold)])):
        X = lambda x: left+int(270*x)
        for v in (0, a, 2*a, 1):
            right(left-13, Y(v)+5, v, 15, grey, 600)
            line(left, Y(v), X(4*a), Y(v), rule, 1.2)
        for v in (0, a, 2*a, 1, 4*a):
            center(X(v), 449, v, 15, grey, 600)
            line(X(v), 205, X(v), 421, rule)
        for fn, color in curves:
            for u, v in zip(xs, xs[1:]):
                line(X(u), Y(fn(u)), X(v), Y(fn(v)), color, 4)
        center(left+180, 479, 'x', 17, navy, 600)
        if left == 92:
            for v in (a, F(5, 6)):
                line(X(v), Y(h(v)), X(v), Y(shifted(v)), gold, 2.5, '5 3')
                dot(X(v), Y(h(v)), 5, teal)
                dot(X(v), Y(shifted(v)), 5, blue)
        else:
            for v in (a, 2*a, F(5, 6), 1):
                dot(X(v), Y(loss(v)), 5, gold)
            center(X(a), 328, '1/3', 17, gold, 650)
            text(X(F(5, 6))+8, 377, '1/6', 17, gold, 650)
    text(92, 173, 'h(x) = max(1 − x, 0)', 18, teal, 700)
    right(452, 173, 'h(x + 1/3)', 18, blue, 700)
    center(770, 173, 'h(x) − h(x + 1/3) = min(1/3, h(x))', 18, gold, 700)
    finish(19, 'The shift costs the full 1/3 until x = 2/3. From there it removes exactly the weight still available.')


def start_laws():
    head(20, 'The same fourteen sites under two laws of starts',
         'Count sites coprime to 210 in each run. Give equal weight to all 210 inputs in each experiment.',
         'Uniform starts have frequencies 36, 104, 62 and 8 for two through five survivors. '
         'Square plus one starts have frequencies 62, 80, 52 and 16. The means are 16/5 and 326/105.')
    uniform = counts(14, 210, twin=False)
    squares = [uniform[quadratic(n) % 210] for n in range(210)]
    hist = [Counter(law) for law in (uniform, squares)]
    means = [F(sum(law), 210) for law in (uniform, squares)]
    require(hist == [{2: 36, 3: 104, 4: 62, 5: 8}, {2: 62, 3: 80, 4: 52, 5: 16}])
    require(means == [F(16, 5), F(326, 105)])
    for j, (color, bg, label) in enumerate(((blue, pale, 'Start at n'), (teal, mint, 'Start at n² + 1'))):
        x = 40+469*j
        rect(x, 149, 451, 44, bg, 6)
        rect(x+15, 162, 18, 18, color, 3)
        text(x+46, 178, label, 18, color, 700)
        right(x+434, 178, f'Mean = {means[j]}', 18, color, 700)
    for tick in range(0, 101, 25):
        y = 425-1.8*tick
        right(83, y+6, tick, 15, grey, 600)
        line(95, y, 960, y, rule)
    for j, s in enumerate(range(2, 6)):
        x = 204+216*j
        for k, color in enumerate((blue, teal)):
            xx, n = x-36+72*k, hist[k][s]
            y = 425-1.8*n
            rect(xx-33, y, 66, 425-y, color, 3)
            center(xx, y-8, n, 18, color, 700)
        center(x, 458, f'{s} survivors', 17, navy, 650)
    finish(20, 'Repeated outputs of n² + 1 keep their multiplicities. Five survivors occur twice as often under this law.')


def square_phases():
    head(21, 'Three phases at sieve depth 43',
         'Each row tests x + j for j from 1 to 86. Large points mark values coprime to P = 13,082,761,331,670,030.',
         'The arbitrary phase 5646521354328799 has no survivors. The square of 1114142713427317 '
         'has two survivors at offsets 54 and 58. The square of 43 has twelve survivors.')
    P = prod(p for p in range(2, 44) if prime(p))
    n = 1114142713427317
    require(P == 13082761331670030 and n*n % P == 11168971669367659)
    phases = [(5646521354328799, 'Arbitrary phase', 'x = 5,646,521,354,328,799', gold, []),
              (n*n, 'Square phase', 'x = n²   with   n = 1,114,142,713,427,317', blue, [54, 58]),
              (43**2, 'Actual gap', 'x = 43² = 1,849', teal, [12, 18, 22, 24, 28, 30, 40, 52, 58, 64, 82, 84])]
    for i, (x, label, phase, color, expected) in enumerate(phases):
        good = [j for j in range(1, 87) if gcd(x+j, P) == 1]
        require(good == expected)
        y = 198+116*i
        text(40, y-28, label, 19, color, 700)
        text(247, y-28, phase, 18, navy, 600)
        right(960, y-28, f'{len(good)} survivors', 18, color, 700)
        for j in range(1, 87):
            dot(75+10*(j-1), y, 4.7 if j in good else 2.2, color if j in good else rule)
        right(59, y+5, 1, 15, grey, 600)
        text(937, y+5, 86, 15, grey, 600)
        text(40, y+32, 'Surviving offsets', 16, grey, 600)
        text(192, y+32, ',  '.join(map(str, good)) or 'none', 17, color, 650)
        if i < 2:
            line(40, y+50, 960, y+50)
    finish(21, 'The same primes test all three runs. Only the last row starts immediately after the square of the sieve depth.')


if __name__ == '__main__':
    intervals()
    cumulative()
    square_plus_one()
    root_spectra()
    fixed_divisor()
    cubic()
    clipped()
    start_laws()
    square_phases()
    print('CH25 III | Nine figures verified for square gaps, polynomial values, clipped weights and start laws.')
