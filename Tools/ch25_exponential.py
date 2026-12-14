"""Recompute the nine Chapter 25 IV figures. Use --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from math import exp, gcd, lcm, prod

from ch04_geometry import (paper, navy, teal, mint, blue, pale, gold, sand,
                           grey, rule, rect, text, line, dot, center, right, require)
from ch25_window import head, finish
from ch25_pairs import prime


def order(base, q):
    return next(m for m in range(1, q) if pow(base, m, q) == 1)


def cover():
    head(22, 'Six primes cover every exponent',
         'At k = 271,129 a dot marks each exponent class where q divides k × 2ⁿ + 1. Read n modulo 24.',
         'The six primes 3, 5, 7, 13, 17 and 241 cover all 24 classes. Sixteen classes are covered '
         'once and eight twice. The prime 241 is the only one of the six covering class ten.')
    k = 271129
    qs = [3, 5, 7, 13, 17, 241]
    require(prime(k) and all(prime(q) and 2*k+1 > q for q in qs))
    require(2*prod(qs) == 11184810 and gcd(k, 2*prod(qs)) == 1)
    periods = [order(2, q) for q in qs]
    hits = [[n for n in range(24) if (k*2**n+1) % q == 0] for q in qs]
    require(lcm(*periods) == 24 and periods == [2, 4, 3, 12, 8, 24])
    require(hits == [list(range(r, 24, m)) for r, m in zip((1, 0, 2, 6, 6, 10), periods)])
    counts = [sum(n in row for row in hits) for n in range(24)]
    require(Counter(counts) == {1: 16, 2: 8} and counts[10] == 1)
    center(68, 165, 'q', 17, navy, 700)
    center(149, 165, 'Period', 16, grey, 650)
    x = lambda n: 211+32*n
    for n in range(24):
        center(x(n), 165, n, 15, navy, 600)
    for i, (q, m, row) in enumerate(zip(qs, periods, hits)):
        y = 196+39*i
        rect(195, y-15, 768, 30, '#E8EEEE', 4)
        center(68, y+6, q, 19, navy, 700)
        center(149, y+6, m, 18, grey, 600)
        for n in row:
            dot(x(n), y, 9, teal if counts[n] == 1 else blue)
    line(40, 421, 960, 421)
    text(40, 460, 'Divisors per class', 16, navy, 650)
    for n, c in enumerate(counts):
        center(x(n), 460, c, 18, teal if c == 1 else blue, 700)
    finish(22, 'Sixteen classes have one divisor and eight have two. Each marked prime is below the first term at n = 1.')


def proth():
    head(23, 'The first four Proth rows',
         'Use odd k below 2ⁿ. Each cell gives k × 2ⁿ + 1. A composite also shows its least prime divisor.',
         'The first four rows have 1, 2, 1 and 3 prime values. For n equal to four the primes '
         'are 17, 113 and 241. The corresponding mean over odd-prime phases is 3072/1001.')
    for x, label in ((62, 'n'), (129, '2ⁿ'), (797, 'Primes'), (901, 'Mean')):
        center(x, 168, label, 17, grey, 700)
    for j in range(8):
        center(219+70*j, 168, f'k = {2*j+1}', 15, navy, 650)
    for n in range(1, 5):
        z, y = 2**n, 212+73*(n-1)
        qs = [q for q in range(3, z+1) if prime(q)]
        values = [k*z+1 for k in range(1, z, 2)]
        mean = len(values)*prod((F(q-1, q) for q in qs), start=F(1))
        require(mean == [1, F(4, 3), F(64, 35), F(3072, 1001)][n-1])
        center(62, y+7, n, 20, navy, 700)
        center(129, y+7, z, 20, navy, 650)
        primes = []
        for j, v in enumerate(values):
            x = 219+70*j
            d = next((q for q in qs if v % q == 0), 0)
            require(z < v < z*z and (d == 0) == prime(v))
            rect(x-32, y-30, 64, 60, sand if d else mint, 5)
            if d:
                center(x, y-2, v, 19, navy, 650)
                center(x, y+20, f'by {d}', 15, gold, 600)
            else:
                center(x, y+7, v, 20, teal, 700)
                primes.append(v)
        require(primes == [[3], [5, 13], [41], [17, 113, 241]][n-1])
        center(797, y+7, len(primes), 21, teal, 700)
        center(901, y+6, mean, 17, blue, 650)
    finish(23, 'Every value is odd. At each odd prime up to 2ⁿ exactly one residue of the index j in k = 2j + 1 fails.')


def lattice(X):
    lim = (X*X).bit_length()
    return [(a, b, 2**a*3**b) for b in range(1, lim) for a in range(1, lim)
            if X < 2**a*3**b < X*X]


def pierpont():
    head(24, 'The Pierpont lattice at X = 30',
         'Keep 30 < 2ᵃ × 3ᵇ < 900 with positive exponents. Each cell displays the value after adding one.',
         'Nineteen sites lie in the region. Ten values are prime. Only the site with both exponents '
         'equal to three has a common odd divisor above one. Its value is 217, or 7 times 31.')
    sites = lattice(30)
    P = prod(q for q in range(2, 31) if prime(q))
    require(len(sites) == 19 and sum(prime(v+1) for a, b, v in sites) == 10)
    odd = [(a, b) for a, b, v in sites if any(gcd(a, b) % d == 0 for d in range(3, min(a, b)+1, 2))]
    require(odd == [(3, 3)] and 6**3+1 == 7*31)
    X = lambda a: 104+76*(a-1)
    Y = lambda b: 423-59*(b-1)
    center(51, 166, 'b', 18, navy, 700)
    for b in range(1, 6):
        center(51, Y(b)+6, b, 17, grey, 650)
        for a in range(1, 9):
            dot(X(a), Y(b), 2.5, rule)
    for a in range(1, 9):
        center(X(a), 475, a, 17, grey, 650)
    center(690, 475, 'a', 18, navy, 700)
    for a, b, v in sites:
        require(a <= 8 and b <= 5 and (gcd(v+1, P) == 1) == prime(v+1))
        if (a, b) in odd:
            bg, fg = gold, paper
        elif prime(v+1):
            bg, fg = mint, teal
        else:
            bg, fg = '#E8EEEE', grey
        rect(X(a)-35, Y(b)-26, 70, 52, bg, 5)
        center(X(a), Y(b)+7, v+1, 20, fg, 700)
    line(708, 162, 708, 469)
    text(736, 178, '19 SITES', 16, navy, 700, sp=1)
    for j, (bg, name) in enumerate(((mint, '10 primes'), ('#E8EEEE', '8 other composites'), (gold, '1 forced by gcd'))):
        y = 214+38*j
        rect(736, y-9, 18, 18, bg, 3)
        text(766, y+6, name, 17, navy, 600)
    line(736, 324, 959, 324)
    text(736, 359, 'AT (3, 3)', 16, gold, 700, sp=1)
    text(736, 399, '6³ + 1 = 217', 21, navy, 700)
    text(736, 434, '217 = 7 × 31', 21, navy, 700)
    finish(24, 'An odd common divisor above one forces a factor. A common divisor of two still allows a prime, such as 37.')


def shifts():
    head(25, 'Two ways to shift the Pierpont window',
         'At X = 10 the same eight sites face 5 and 7. Both experiments preserve the tests at 2 and 3.',
         'Counts of three through eight survivors occur 1, 3, 16, 9, 5 and 1 times in 35 additive shifts. '
         'Over 144 exponent shifts the frequencies are 6, 18, 90, 30, 0 and 0. Means are 192/35 and 5.')
    sites = lattice(10)
    require(len(sites) == 8 and sum(prime(v+1) for a, b, v in sites) == 5)
    periods = [lcm(order(c, 5), order(c, 7)) for c in (2, 3)]
    require(periods == [12, 12])
    additive = [sum(gcd(v+1+6*u, 35) == 1 for a, b, v in sites) for u in range(35)]
    exponent = [sum(gcd(v*2**i*3**j+1, 35) == 1 for a, b, v in sites)
                for i in range(12) for j in range(12)]
    require(additive[0] == exponent[0] == 5)
    center(69, 173, 'Count', 16, grey, 700)
    for k, (data, name, c, bg) in enumerate(((additive, 'Shift the outputs', blue, pale),
                                            (exponent, 'Shift both exponents', teal, mint))):
        x = 119+432*k
        hist = Counter(data)
        require([hist[j] for j in range(3, 9)] == [[1, 3, 16, 9, 5, 1], [6, 18, 90, 30, 0, 0]][k])
        mean = F(sum(data), len(data))
        require(mean == [F(192, 35), 5][k])
        require(F(sum(j*j for j in data), len(data)) == [F(218, 7), F(51, 2)][k])
        text(x, 173, name, 18, c, 700)
        right(x+404, 173, f'Mean {mean}', 17, c, 650)
        for s in range(3, 9):
            y = 212+45*(s-3)
            if k == 0:
                center(69, y+6, s, 18, navy, 700)
            rect(x, y-12, 298, 24, bg, 4)
            if hist[s]:
                rect(x, y-12, 298*hist[s]/len(data), 24, c, 3)
            right(x+404, y+6, f'{hist[s]} / {len(data)}', 17, navy, 650)
    finish(25, 'Bars show shares of all shifts. An output shift can save all eight sites. Exponent shifts save at most six.')


def pair_collisions():
    head(26, 'When two sites share a forbidden shift',
         'For X = 10 the labels are the eight products before adding one. Cells count joint successes in 35 shifts.',
         'Of 28 unordered pairs, 21 have different residues at both primes and survive 15 shifts. Four pairs '
         'coincide at 5 and survive 20 shifts. Three pairs coincide at 7 and survive 18 shifts.')
    values = sorted(v for a, b, v in lattice(10))
    require(values == [12, 18, 24, 36, 48, 54, 72, 96])
    cases = {1: (15, grey, '#E8EEEE'), 5: (20, teal, mint), 7: (18, blue, pale)}
    counts = Counter()
    total = 0
    for i, v in enumerate(values):
        x, y = 114+56*i, 195+38*i
        center(x, 164, v, 16, navy, 650)
        right(71, y+6, v, 16, navy, 650)
        for j in range(i+1, len(values)):
            w = values[j]
            d = gcd(w-v, 35)
            n = sum(gcd((v+1+6*u)*(w+1+6*u), 35) == 1 for u in range(35))
            require(cases[d][0] == n)
            counts[d] += 1
            total += n
            xx = 114+56*j
            rect(xx-25, y-15, 50, 30, cases[d][2], 4)
            center(xx, y+6, n, 17, cases[d][1], 700)
        dot(x, y, 3, rule)
    require(counts == {1: 21, 5: 4, 7: 3} and total == 449)
    require(F(8*24+2*total, 35) == F(218, 7))
    text(574, 164, 'AGREE AT', 14, grey, 700)
    right(811, 164, 'PAIRS', 14, grey, 700)
    right(943, 164, 'SHIFTS', 14, grey, 700)
    for i, (d, (n, c, bg)) in enumerate(cases.items()):
        y = 203+47*i
        rect(560, y-19, 400, 38, bg, 4)
        text(574, y+6, 'neither prime' if d == 1 else f'prime {d}', 17, c, 650)
        right(811, y+6, counts[d], 18, c, 700)
        right(943, y+6, f'{n} / 35', 18, c, 700)
    text(574, 361, 'PAIR TOTAL', 15, grey, 700, sp=1)
    text(574, 395, '21 × 15 + 4 × 20 + 3 × 18 = 449', 20, navy, 650)
    text(574, 446, 'Second moment = 218/7', 19, teal, 650)
    finish(26, 'The square of a count includes each site once and each pair twice. Its mean is (8 × 24 + 2 × 449) / 35.')


def free_cube():
    head(27, 'Independent coordinates multiply the ratio',
         'Divide the count of ordered prime tuples by the reference count. Each coordinate ranges over z < n ≤ z².',
         'At z equal to thirteen one coordinate has ratio 847/768. Its sixth power is about 1.7994. '
         'The limiting single ratio is about 0.8905 and its sixth power is about 0.4988.')
    z = 13
    P = prod(q for q in range(2, z+1) if prime(q))
    H = z*z-z
    count = sum(prime(n) for n in range(z+1, z*z+1))
    mean = F(H*sum(gcd(n, P) == 1 for n in range(P)), P)
    require((H, count, mean) == (156, 33, F(2304, 77)))
    ratio, limit = count/mean, exp(0.57721566490153286)/2
    require(ratio == F(847, 768))
    center(71, 168, 'k', 17, navy, 700)
    right(223, 168, 'Limit', 17, teal, 700)
    right(365, 168, 'At z = 13', 17, blue, 700)
    x = lambda v: 436+257*v
    for v in (0, 0.5, 1, 1.5, 2):
        center(x(v), 168, f'{v:g}', 16, navy if v == 1 else grey, 650)
        line(x(v), 183, x(v), 471, navy if v == 1 else rule, 1.4)
    for k in range(1, 7):
        y = 206+49*(k-1)
        a, b = limit**k, float(ratio**k)
        center(71, y+7, k, 19, navy, 700)
        right(223, y+7, f'{a:.4f}', 19, teal, 700)
        right(365, y+7, f'{b:.4f}', 19, blue, 700)
        line(x(a), y, x(b), y, rule, 3)
        dot(x(a), y, 7, teal)
        rect(x(b)-6, y-6, 12, 12, blue, 1)
    finish(27, 'At z = 13 the single ratio is 847/768. For fixed k the limiting ratio is the kth power of exp(γ) / 2.')


TRIPLE = (0, 2, 6)
PRIMES = (2, 3, 5, 7, 11, 13)


def menus():
    head(28, 'Three offsets through six primes',
         'For n, n + 2 and n + 6 each local row marks the forbidden residues of n. A repeated residue counts once.',
         'There is one forbidden residue at two, two at three and three at each larger prime. '
         'Across the growing periods the counts of survivors are 1, 1, 2, 8, 64 and 640.')
    x = lambda r: 126+39*r
    center(64, 162, 'q', 17, navy, 700)
    for r in range(13):
        center(x(r), 162, r, 15, grey, 600)
    center(694, 162, 'BANNED', 14, grey, 700)
    right(838, 162, 'PERIOD', 14, grey, 700)
    right(956, 162, 'KEPT', 14, grey, 700)
    period = kept = 1
    for i, q in enumerate(PRIMES):
        bad = sorted({-h % q for h in TRIPLE})
        require(bad == [[0], [0, 1], [0, 3, 4], [0, 1, 5], [0, 5, 9], [0, 7, 11]][i])
        period *= q
        kept *= q-len(bad)
        require(kept == sum(gcd(n*(n+2)*(n+6), period) == 1 for n in range(period)))
        y = 197+49*i
        center(64, y+6, q, 19, navy, 700)
        rect(107, y-17, 39*q, 34, '#E8EEEE', 5)
        for r in range(q):
            dot(x(r), y, 8.5 if r in bad else 3.5, gold if r in bad else grey)
        center(694, y+6, len(bad), 18, gold, 700)
        right(838, y+6, f'{period:,}', 18, navy, 600)
        right(956, y+6, f'{kept:,}', 19, teal, 700)
    require((kept, period) == (640, 30030))
    finish(28, 'Of 30,030 starts in a full period, 640 pass all six tests. The resulting share is 64/3,003.')


def consecutive():
    head(29, 'Four triples of consecutive primes',
         'Test all 150 starts with 13 < n ≤ 163. Keep n when n, n + 2 and n + 6 all pass the sieve through 13.',
         'The four starts are 17, 41, 101 and 107. Each row has primes at offsets zero, two and six. '
         'Offsets one, three and five are even. The entry at offset four is divisible by three.')
    starts = [n for n in range(14, 164) if all(prime(n+h) for h in TRIPLE)]
    P = prod(PRIMES)
    require(starts == [17, 41, 101, 107])
    require(starts == [n for n in range(14, 164) if gcd(n*(n+2)*(n+6), P) == 1])
    require(F(150*640, P) == F(3200, 1001))
    x = lambda j: 104+132*j
    for j in range(7):
        center(x(j), 166, 'n' if not j else f'n + {j}', 18, teal if j in TRIPLE else grey, 650)
    for i, n in enumerate(starts):
        y = 207+57*i
        for j in range(7):
            v = n+j
            require(prime(v) == (j in TRIPLE))
            rect(x(j)-60, y-24, 120, 48, mint if prime(v) else sand if j == 4 else '#E8EEEE', 5)
            center(x(j), y+7, v, 21, teal if prime(v) else gold if j == 4 else grey, 700)
            if j not in TRIPLE:
                require(v % (3 if j == 4 else 2) == 0)
    for j in range(7):
        label = 'prime' if j in TRIPLE else 'multiple of 3' if j == 4 else 'even'
        center(x(j), 433, label, 16, teal if j in TRIPLE else gold if j == 4 else grey, 650)
    center(500, 475, 'Observed count   4             Reference count   150 × 640 / 30,030 = 3,200 / 1,001', 18, navy, 650)
    finish(29, 'Every surviving start is 2 modulo 3. That forces a factor of three at offset four and closes the last interior site.')


def all_offsets():
    head(30, 'All offsets recover the free cube',
         'Work modulo 30. For every ordered pair (h, k), count starts n with n, n + h and n + k all units.',
         'Of 900 offset pairs, 725 give no units in common. The other pairs yield 512 successful triples '
         'in total. This equals eight cubed, the number of ordered triples of units modulo 30.')
    P = 30
    units = [n for n in range(P) if gcd(n, P) == 1]
    hist = Counter(sum(gcd((n+h)*(n+k), P) == 1 for n in units)
                   for h in range(P) for k in range(P))
    require(hist == {0: 725, 2: 72, 3: 72, 4: 18, 6: 12, 8: 1})
    require(sum(s*freq for s, freq in hist.items()) == len(units)**3 == 512)
    center(101, 167, 'Starts per pair', 16, navy, 650)
    right(337, 167, 'Offset pairs', 16, navy, 650)
    right(492, 167, 'Triples', 16, navy, 650)
    for i, (s, freq) in enumerate(sorted(hist.items())):
        y = 201+42*i
        if i % 2 == 0:
            rect(40, y-18, 470, 36, '#E8EEEE', 4)
        center(101, y+6, s, 18, navy, 650)
        right(337, y+6, freq, 18, blue, 650)
        right(492, y+6, s*freq, 18, teal, 700)
    line(40, 440, 510, 440)
    center(101, 470, 'Total', 18, navy, 700)
    right(337, 470, sum(hist.values()), 19, blue, 700)
    right(492, 470, 512, 19, teal, 700)
    rect(548, 153, 412, 325, mint, 7)
    center(754, 195, 'ONE TRIPLE OF UNITS', 15, teal, 700)
    center(754, 237, '(n, n + h, n + k) = (7, 11, 29)', 21, navy, 650)
    center(754, 281, 'h = 4         k = 22', 19, teal, 700)
    line(584, 314, 924, 314, rule, 1.5)
    center(754, 354, 'THREE FREE CHOICES', 15, teal, 700)
    center(754, 401, '8 × 8 × 8 = 512', 27, navy, 700)
    center(754, 446, 'Exactly one offset pair per triple.', 17, teal, 650)
    finish(30, 'Allowing zero and repeated offsets gives 30³ trials. The total success rate is 512 / 30³ = (8 / 30)³.')


if __name__ == '__main__':
    cover()
    proth()
    pierpont()
    shifts()
    pair_collisions()
    free_cube()
    menus()
    consecutive()
    all_offsets()
    print('CH25 IV | Nine figures verified for Sierpiński, Proth, Pierpont and prime tuples.')
