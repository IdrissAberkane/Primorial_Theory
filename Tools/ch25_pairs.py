"""Recompute the six Chapter 25 II plates. Use --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from math import exp, gcd, isqrt, prod

from ch04_geometry import (paper, navy, teal, mint, blue, pale, gold, sand,
                           grey, rule, rect, text, line, dot, center, right, require)
from ch25_window import head, finish, counts


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def goldbach():
    head(6, 'The centre and the edges of a Goldbach window',
         'Count each prime pair once. Its distance d from b gives the endpoints b − d and b + d.',
         'For b = 15 all three pairs are in the core. For b = 4 the core is empty '
         'but 3 + 5 works. For b = 2 the edge pair 2 + 2 is the midpoint.')
    def split(b):
        z = isqrt(2*b-1)+1
        pairs = [(d, b-d, b+d) for d in range(b) if prime(b-d) and prime(b+d)]
        return z, [p for p in pairs if p[1] > z], [p for p in pairs if p[1] <= z]
    z, core, edge = split(15)
    require((z, core, edge) == (6, [(2, 13, 17), (4, 11, 19), (8, 7, 23)], []))
    text(40, 166, 'CORE    /    b = 15,   z = 6', 16, teal, 700)
    right(960, 166, 'Both endpoints exceed 6. The midpoint is composite.', 16, navy, 600)
    x = lambda n: 500 + 50*(n-15)
    line(73, 309, 927, 309, rule, 2)
    for n in range(7, 24):
        dot(x(n), 309, 4, grey)
        center(x(n), 347, n, 17, navy, 600)
    for (d, left, right_n), level in zip(core, (272, 234, 196)):
        for n in (left, right_n):
            line(x(n), level, x(n), 309, teal, 2.4)
            dot(x(n), 309, 9.5, teal)
        line(x(left), level, x(right_n), level, teal, 2.4)
        rect(456, level-14, 88, 28, mint, 5)
        center(500, level+6, f'd = {d}', 17, teal, 700)
    dot(x(15), 309, 9.5, gold)
    for j, b in enumerate((2, 4)):
        z, core, edge = split(b)
        require(not core and edge == [[(0, 2, 2)], [(1, 3, 5)]][j])
        d, a, c = edge[0]
        left = 40+469*j
        rect(left, 373, 451, 103, sand, 6)
        text(left+17, 403, f'EDGE    /    b = {b},   z = {z}', 16, gold, 700)
        text(left+17, 451, f'{a} + {c} = {2*b}', 26, gold, 700)
        right(left+432, 449, f'd = {d}     ·     core count 0', 17, navy, 600)
    finish(6, 'The smaller prime belongs to the edge whenever it is at most z. This includes the repeated pair at 4.')


def collisions():
    head(7, 'When two forbidden offsets coincide',
         'Freeze the cutoff at 6. Let b vary modulo 30 and test d against b and −b at each prime through 6.',
         'The four classes of centres modulo 30 have sizes 16, 8, 4 and 2. '
         'Their passing fractions are 1/10, 1/5, 2/15 and 4/15. The weighted mean is 32/225.')
    text(40, 170, 'DIVISORS OF b', 14, grey, 700, sp=1)
    center(245, 170, 'Centres', 17, navy, 650)
    text(325, 170, 'PASSING OFFSETS OUT OF 30', 14, grey, 700, sp=1)
    center(895, 170, 'Fraction', 17, navy, 650)
    by_type = {}
    for b in range(30):
        valid = sum(gcd((b-d)*(b+d), 30) == 1 for d in range(30))
        require(valid == (3-len({b % 3, -b % 3})) * (5-len({b % 5, -b % 5})))
        by_type.setdefault(gcd(b, 15), []).append(valid)
    for j, (g, label, size, num) in enumerate(((1, 'Neither 3 nor 5', 16, 3),
                                              (3, '3 only', 8, 6), (5, '5 only', 4, 4),
                                              (15, 'Both 3 and 5', 2, 8))):
        require(by_type[g] == [num]*size)
        y = 211 + j*58
        text(40, y+6, label, 18, navy, 650)
        center(245, y+7, size, 20, blue, 650)
        for k in range(8):
            rect(325+54*k, y-14, 50, 28, teal if k < num else '#E2E9E9', 3)
        center(790, y+7, num, 20, teal, 700)
        center(895, y+7, F(num, 30), 20, navy, 650)
    mean = F(sum(map(sum, by_type.values())), 30*30)
    require(mean == F(32, 225))
    rect(40, 430, 920, 48, pale, 6)
    center(500, 461, f'Mean over all centres      (16 × 3 + 8 × 6 + 4 × 4 + 2 × 8) / 900 = {mean}', 19, blue, 650)
    finish(7, 'At 2 the offsets always coincide. At an odd prime q they coincide exactly when q divides b.')


def sophie():
    head(9, 'One density, two different window laws',
         'Read 210 cyclic starts at the primes through 7. Both tests retain 15 of the 210 individual sites.',
         'At length 13 the twin and Sophie tests have 44 and 42 empty starts. At length 17 '
         'the counts are 28 and 18. Their means agree at each length.')
    for j, (col, label) in enumerate(((gold, 'Empty'), (blue, 'One survivor'), (teal, 'Two survivors'))):
        x = 181 + 192*j
        rect(x, 155, 16, 16, col, 2)
        text(x+24, 169, label, 16, col, 650)
    center(892, 169, 'Mean', 17, navy, 650)
    for i, H in enumerate((13, 17)):
        samples = [counts(H), [sum(gcd(n*(2*n+1), 210) == 1 for n in range(a, a+H))
                              for a in range(210)]]
        for j, (name, sample) in enumerate(zip(('Twins', 'Sophie'), samples)):
            law = Counter(sample)
            expected = [[(44, 137, 29), (42, 141, 27)], [(28, 109, 73), (18, 129, 63)]][i][j]
            require(law == dict(enumerate(expected)) and F(sum(sample), 210) == F(H, 14))
            y = 213 + 121*i + 48*j
            if j == 0:
                center(70, y+30, f'H = {H}', 18, navy, 700)
            right(165, y+6, name, 16, navy, 650)
            x = 181
            for k, col in enumerate((gold, blue, teal)):
                w = 3*law[k]
                rect(x, y-17, w-1, 34, col)
                center(x+w/2, y+6, law[k], 18, paper, 700)
                x += w
            center(892, y+7, F(sum(sample), 210), 19, navy, 650)
    line(40, 296, 960, 296)
    rect(40, 430, 920, 48, mint, 5)
    center(500, 461, 'Each bar contains all 210 starts. Its first segment counts the empty windows.', 18, teal, 650)
    finish(9, 'Multiplying the Sophie input by 109 modulo 210 gives the twin test with stride 109.')


def forced():
    head(10, 'Five composite interiors on one progression',
         'Move the left endpoint by 2310 at a time. Every interior position keeps its displayed divisor.',
         'The two rows run from 73 to 79 and from 2383 to 2389. All four endpoints are prime. '
         'The five interior positions are divisible by 2, 3, 2, 7 and 2 respectively.')
    divisors = (2, 3, 2, 7, 2)
    require(all((73+j) % q == 0 and 2310 % q == 0 and 1 < q < 73+j
                for j, q in enumerate(divisors, 1)))
    for j in range(7):
        x = 175+120*j
        center(x, 171, 'n' if not j else f'n + {j}', 17, grey, 650)
        end = j in (0, 6)
        col, bg = (teal, mint) if end else (gold, sand)
        line(x, 222, x, 386, col, 2)
        for t, y in ((0, 222), (1, 386)):
            n = 73 + 2310*t + j
            require(prime(n) == end)
            if j == 0:
                text(40, y+7, f't = {t}', 20, navy, 700)
            rect(x-49, y-25, 98, 50, col, 6)
            center(x, y+8, n, 23, paper, 700)
        rect(x-49, 284, 98, 40, bg, 6)
        center(x, 310, 'Prime' if end else f'By {divisors[j-1]}', 18, col, 700)
    rect(40, 438, 920, 40, pale, 5)
    center(500, 464, 'At both starts the endpoints are prime and every integer strictly between them is composite.', 17, blue, 650)
    finish(10, 'For every t ≥ 0 the interior divisors persist. The endpoints still need a separate primality test.')


def consecutive():
    head(11, 'How many pairs already force a gap of six?',
         'Modulo 2310, retain both endpoints through prime 11. Inspect each of the 270 passing starts in order.',
         'Of 270 admissible starts, 64 also admit n + 2, and 64 admit n + 4. '
         'The other 142 exclude all five interior sites through 11.')
    types = []
    for n in range(2310):
        if gcd(n*(n+6), 2310) != 1:
            continue
        interior = [j for j in range(1, 6) if gcd(n+j, 2310) == 1]
        require(interior in ([], [2], [4]))
        types.append(interior[0] if interior else 0)
    require(Counter(types) == {2: 64, 4: 64, 0: 142})
    text(40, 166, 'ONE MARK PER START    /    27 PER ROW', 14, grey, 700, sp=1)
    for i, k in enumerate(types):
        x, y = 49+19.2*(i % 27), 195+25.8*(i//27)
        if k == 0:
            dot(x, y, 7, teal)
        elif k == 2:
            rect(x-6.5, y-6.5, 13, 13, blue, 1)
        else:
            line(x-6, y-6, x+6, y+6, gold, 3.5)
            line(x-6, y+6, x+6, y-6, gold, 3.5)
    for j, (name, k, fg, bg) in enumerate((('No interior passes', 0, teal, mint),
                                             ('n + 2 passes', 2, blue, pale),
                                             ('n + 4 passes', 4, gold, sand))):
        y = 198+103*j
        rect(600, y-37, 360, 85, bg, 6)
        if k == 0:
            dot(628, y+4, 9, fg)
        elif k == 2:
            rect(620, y-4, 16, 16, fg, 1)
        else:
            line(621, y-3, 635, y+11, fg, 4)
            line(621, y+11, 635, y-3, fg, 4)
        text(650, y+10, name, 18, fg, 650)
        right(940, y+14, types.count(k), 26, fg, 700)
    center(298, 473, 'The three cases are disjoint.', 17, navy, 600)
    finish(11, 'Given the endpoint test, 142/270 = 71/135 of starts have all five interior positions struck by a prime.')


def shift():
    head(12, 'Only the ends change under a shift',
         'For the twin test through 7 the seventeen positions 42 to 58 contain no surviving start.',
         'Shifts by minus three, minus one, zero, one and three sites give 1, 1, 0, 1 and 1 survivors. '
         'Only positions 41 and 59 pass among sites 39 through 61.')
    for label, x, fg, bg in (('Overlap', 161, navy, '#E2E9E9'), ('New site', 330, gold, sand),
                               ('Survivor', 506, teal, mint)):
        rect(x, 152, 20, 20, bg, 3)
        if fg == teal:
            dot(x+10, 162, 6, teal)
        text(x+28, 168, label, 17, fg, 650)
    center(81, 168, 'Shift u', 17, navy, 650)
    center(906, 168, 'Count', 17, navy, 650)
    initial = set(range(42, 59))
    visible = range(39, 62)
    passed = {n for n in visible if gcd(n*(n+2), 210) == 1}
    require(passed == {41, 59})
    x = lambda n: 157+30*(n-39)
    for n in visible:
        center(x(n), 208, n, 15, teal if n in passed else grey, 650)
    for j, u in enumerate((-3, -1, 0, 1, 3)):
        y = 242+44*j
        row = {n+u for n in initial}
        S = len(row & passed)
        require(S == int(u != 0) and S <= len(row-initial) == abs(u))
        center(81, y+6, (f'{u:+d}' if u else '0').replace('-', '−'), 19, navy, 650)
        for n in row:
            bg = mint if n in passed else ('#E2E9E9' if n in initial else sand)
            rect(x(n)-13, y-14, 26, 28, bg, 3)
            if n in passed:
                dot(x(n), y, 7, teal)
        center(906, y+6, S, 20, teal if S else gold, 700)
    for n in (41, 58):
        line(x(n)+15, 219, x(n)+15, 442, grey, 1, '3 3')
    center(485, 473, 'A shift of three replaces three positions. Fourteen remain in both windows.', 18, navy, 600)
    finish(12, 'Every shared position cancels in the count difference. Its absolute value is at most |u|.')


def aggregate():
    head(8, 'Goldbach counts relative to the summed core mean',
         'Sum over centres b from 2 through X. Divide both counts by the same sum of translated core means.',
         'All five observed ratios exceed one for both series. At X = 1000 the 23942 core pairs and '
         '2609 edge pairs give ratios 1.110 and 1.231 for the core and all pairs respectively. '
         'The common asymptotic limit is approximately 0.793.')
    primes = [q for q in range(2, 2001) if prime(q)]
    prime_set = set(primes)
    total = core = 0
    reference = F(0)
    rows = []
    for b in range(2, 1001):
        z = isqrt(2*b-1)+1
        V = prod(F(q-len({b % q, -b % q}), q) for q in primes if q <= z)
        reference += max(0, b-z)*V
        for q in primes:
            if q > b:
                break
            if 2*b-q in prime_set:
                total += 1
                core += int(q > z)
        if b in (50, 100, 200, 500, 1000):
            require(total > core > reference > 0)
            rows.append((b, core, total, float(core/reference), float(total/reference)))
    require((total, core, total-core) == (26551, 23942, 2609))
    require(reference == F(282070353965961295921, 13082761331670030))
    gamma = 0.57721566490153286
    limit = exp(2*gamma)/4
    x = lambda ratio: round(289+520*(ratio-0.7), 3)
    text(40, 170, 'X', 17, navy, 700)
    right(159, 170, 'Core', 17, teal, 650)
    right(257, 170, 'All pairs', 17, blue, 650)
    center(x(limit), 170, f'Limit {limit:.3f}', 15, gold, 650)
    center(x(1), 170, '1.000', 15, navy, 650)
    dot(642, 164, 6, teal)
    text(655, 170, 'Core ratio', 16, teal, 650)
    rect(775, 158, 12, 12, blue, 1)
    text(798, 170, 'All pairs ratio', 16, blue, 650)
    line(40, 185, 960, 185)
    for i, (b, a, n, r, s) in enumerate(rows):
        y = 215+48*i
        text(40, y+6, b, 18, navy, 650)
        right(159, y+6, f'{a:,}', 18, teal, 650)
        right(257, y+6, f'{n:,}', 18, blue, 650)
        line(x(.7), y, x(1.95), y, rule)
        line(x(r), y, x(s), y, grey, 2)
        dot(x(r), y, 7, teal)
        rect(x(s)-7, y-7, 14, 14, blue, 1)
        rect(x(r)-53, y-11, 42, 22, paper)
        rect(x(s)+11, y-11, 45, 22, paper)
        right(x(r)-11, y+6, f'{r:.3f}', 16, teal, 650)
        text(x(s)+11, y+6, f'{s:.3f}', 16, blue, 650)
    line(x(limit), 186, x(limit), 429, gold, 2, '5 4')
    line(x(1), 186, x(1), 429, navy, 1.5)
    rect(40, 438, 920, 40, pale, 6)
    center(500, 464, f'At X = 1000 the summed core mean is {float(reference):,.2f}. The edge adds {total-core:,} pairs.', 18, blue, 650)
    finish(8, 'Both ratios exceed one at these five cutoffs. The asymptotic limit lies below one.')


if __name__ == '__main__':
    goldbach()
    collisions()
    aggregate()
    sophie()
    forced()
    consecutive()
    shift()
    print('CH25 II | Seven figures verified for Goldbach, Sophie Germain, consecutive gaps and finite shifts.')
