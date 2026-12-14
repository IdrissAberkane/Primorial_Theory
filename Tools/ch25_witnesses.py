"""Recompute the ten Chapter 25 VI illustrations. Pass --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, gcd, isqrt, log, log2, prod, sqrt

from ch04_geometry import (paper, navy, teal, mint, blue, pale, gold, sand,
                           grey, rule, rect, text, line, dot, center, right, require)
from ch25_window import head, finish
from ch25_pairs import prime


fog = '#E8EEEE'


def fib(p):
    a, b = 0, 1
    for _ in range(p):
        a, b = b, a+b
    return a


def trials(p, fibonacci):
    n = fib(p) if fibonacci else 2**p-1
    signs = (-1, 1) if fibonacci else (1,)
    qs = [2*p*k+s for s in signs for k in range(1, (isqrt(n)-s)//(2*p)+1)
          if prime(2*p*k+s)]
    require(len(qs) == len(set(qs)) and all(q*q <= n and gcd(2*p, q) == 1 for q in qs))
    return n, sorted(qs)


def overshoot():
    head(41, 'Which cofactor reaches the window?',
         'For trial a, find the least b ≥ a with b = 1 modulo 2p and ab = N modulo 21. Here N is the Mersenne number.',
         'The cofactor 89 fits the interval from 23 to 89. The cofactors 443 and 235 exceed '
         'the respective ceilings 154 and 103. Two other trials, 45 and 27, are multiples of 3.')
    x = lambda b: 245+1.54*b
    center(62, 169, 'p', 17, grey, 700)
    center(143, 169, 'Trial a', 17, grey, 700)
    rect(288, 155, 25, 16, pale, 3)
    text(327, 169, 'Allowed size of b', 17, navy, 600)
    for col, cx, label in ((teal, 556, 'Fits'), (gold, 715, 'Overshoots')):
        dot(cx, 164, 7, col)
        text(cx+16, 169, label, 17, navy, 600)
    rows, skipped = [], []
    for p in (11, 13):
        n = 2**p-1
        for a in range(2*p+1, isqrt(n)+1, 2*p):
            if gcd(a, 21) > 1:
                require(a % 3 == 0 and n % 3 != 0)
                skipped.append(a)
                continue
            b = next(b for b in range(a, a+21*2*p, 2*p) if (a*b-n) % 21 == 0)
            rows.append((p, a, n//a, b))
            require((a*b <= n) == (a*b == n))
    require(rows == [(11, 23, 89, 89), (13, 53, 154, 443), (13, 79, 103, 235)])
    require(skipped == [45, 27])
    for j, (p, a, limit, b) in enumerate(rows):
        y = 233+85*j
        col = teal if b <= limit else gold
        center(62, y+7, p, 20, navy, 650)
        center(143, y+7, a, 21, blue, 700)
        line(x(0), y, x(450), y, rule)
        rect(x(a), y-12, x(limit)-x(a), 24, pale, 2)
        for t in (a, limit):
            line(x(t), y-12, x(t), y+12, blue, 1.5)
            center(x(t), y+33, t, 16, blue, 650)
        if b > limit:
            line(x(limit)+3, y, x(b), y, gold, 1.6, '5 4')
        dot(x(b), y, 8, col)
        center(x(b), y-21, b, 20, col, 700)
    center(500, 477, 'The interval runs from a to the integer part of N/a. The first pair gives 23 × 89 = 2047.', 18, navy, 600)
    finish(41, 'The other trials, 45 and 27, already fail modulo 3. No cofactor can work for either one.')


def two_signs():
    head(42, 'Both signs occur among Fibonacci factors',
         'Each coloured entry is a prime factor at most the square root of the Fibonacci number at index p.',
         'At indices 19 and 31, the prime factors 37 and 557 occur in the minus progression. '
         'At index 37 the minus progression supplies 73 and the plus progression supplies 149 and 2221.')
    for x, label in ((68, 'p'), (196, 'Fibonacci number'), (361, 'Trial ceiling'),
                     (569, '2pk − 1'), (832, '2pk + 1')):
        center(x, 169, label, 17, grey if x < 500 else (blue if x == 569 else teal), 700)
    rows = []
    for i, p in enumerate((19, 31, 37)):
        n, qs = trials(p, True)
        hits = [q for q in qs if n % q == 0]
        rows.append((n, isqrt(n), hits))
        y = 218+86*i
        center(68, y+7, p, 21, navy, 700)
        right(261, y+7, f'{n:,}', 20, navy, 600)
        right(392, y+7, f'{isqrt(n):,}', 19, grey, 600)
        for s, cx, col, bg in ((-1, 569, blue, pale), (1, 832, teal, mint)):
            group = [q for q in hits if (q-s) % (2*p) == 0]
            rect(cx-127, y-38, 254, 76, bg if group else fog, 6)
            if not group:
                center(cx, y+7, 'None', 18, grey, 550)
            for j, q in enumerate(group):
                off = int((j-(len(group)-1)/2)*33)
                k, sign = (q-s)//(2*p), '+' if s > 0 else '−'
                center(cx, y+off+6, f'{2*p} × {k} {sign} 1 = {q}', 19, col, 700)
    require(rows == [(4181, 64, [37]), (1346269, 1160, [557]), (24157817, 4915, [73, 149, 2221])])
    require(prod(rows[-1][2]) == rows[-1][0])
    line(40, 260, 415, 260)
    line(40, 346, 415, 346)
    center(500, 471, 'At p = 37 the three small primes give the entire product    73 × 149 × 2221 = 24,157,817.', 18, navy, 600)
    finish(42, 'Keeping only the plus sign would miss every small prime factor at p = 19 and p = 31.')


def phi(n):
    answer, d = n, 2
    while d*d <= n:
        if n % d == 0:
            answer -= answer//d
            while n % d == 0:
                n //= d
        d += 1
    return answer if n == 1 else answer-answer//n


def two_measures():
    head(43, 'The same decision under two different laws',
         'The bars show the cost in bits of at least one hit. Each label on the right gives its Haar probability.',
         'For p equal to 11 and 13, the target experiment has hit probabilities 1/22680 and 1/10977120. '
         'The corresponding probabilities of a prime trial dividing the translated number are 1/23 and 131/4187.')
    center(67, 166, 'p', 17, grey, 700)
    text(117, 166, 'Sample', 17, grey, 700)
    center(506, 166, 'Price in bits', 17, grey, 700)
    right(955, 166, 'Hit probability', 17, grey, 700)
    x = lambda b: 254+20*b
    for b in range(0, 25, 4):
        line(x(b), 181, x(b), 431)
        center(x(b), 460, b, 16, grey, 600)
    for j, p in enumerate((11, 13)):
        n, qs = trials(p, False)
        h = 2*p
        W = prod(2**q-1 for q in range(2, p) if prime(q))
        L = h*W//gcd(h, W)
        require(n**3 < L*L)
        A = [a for a in range(h+1, isqrt(n)+1, h) if gcd(a, L) == 1]
        C = [b for b in range(h+1, n//(h+1)+1, h) if b*b >= n and gcd(b, L) == 1]
        targets = {a*b % L for a, b in product(A, C)}
        require(len(targets) == len(A)*len(C) and (n in targets) == any(n % q == 0 for q in qs))
        u = F(len(targets)*phi(h), phi(L))
        v = 1-prod(F(q-1, q) for q in qs)
        require((u, v) == [(F(1, 22680), F(1, 23)), (F(1, 10977120), F(131, 4187))][j])
        center(67, 252+132*j, p, 23, navy, 700)
        for i, (law, z, col) in enumerate((('Target', u, blue), ('Trial shift', v, teal))):
            y = 216+132*j+56*i
            b = -log2(float(z))
            text(117, y+6, law, 18, col, 650)
            rect(x(0), y-15, round(x(b)-x(0), 3), 30, col, 3)
            right(round(x(b)-10, 3), y+6, f'{b:.2f}', 17, paper, 700)
            right(955, y+6, f'{z.numerator}/{z.denominator:,}', 19, navy, 650)
    line(40, 309, 960, 309)
    finish(43, 'All candidate products are distinct at a given index. Here the target mean equals the hit probability.')


def sums():
    head(44, 'Haar means and actual prime divisors',
         'Bar height gives the sum of reciprocal trial primes. The numbers below count actual prime divisors at t = 0.',
         'At indices from 7 to 41 the displayed means are all below 0.05. At 29 the Mersenne number has '
         'three prime divisors within the search, as does the Fibonacci number at 37.')
    for j, (label, col) in enumerate((('Mersenne', teal), ('Fibonacci', blue))):
        x = 542+214*j
        rect(x, 150, 17, 17, col, 3)
        text(x+28, 165, label, 18, navy, 650)
    text(40, 165, 'HAAR MEAN', 15, grey, 700, sp=1)
    for v in range(6):
        y = 358-33*v
        line(155, y, 960, y)
        right(128, y+5, f'{v/100:.2f}', 16, grey, 600)
    text(40, 389, 'Index p', 16, grey, 600)
    ps = [p for p in range(7, 42) if prime(p)]
    data = []
    for j, (label, col, bg) in enumerate((('Mersenne', teal, mint), ('Fibonacci', blue, pale))):
        y = 427+36*j
        text(40, y+6, label, 17, col, 700)
        hits = []
        for i, p in enumerate(ps):
            cx = 195+80*i
            if j == 0:
                center(cx, 389, p, 18, navy, 700)
            n, qs = trials(p, j == 1)
            mean = fsum(1/q for q in qs)
            require(0 <= mean < 0.05)
            bar = round(3300*mean, 3)
            if bar:
                rect(cx-25+27*j, 358-bar, 23, bar, col, 2)
            else:
                line(cx-25+27*j, 358, cx-2+27*j, 358, col, 3)
            count = sum(n % q == 0 for q in qs)
            hits.append(count)
            if count:
                rect(cx-28, y-16, 56, 32, bg, 4)
            center(cx, y+6, count, 18, col if count else grey, 700 if count else 500)
        data.append(hits)
    require(data == [[0, 1, 0, 0, 0, 1, 3, 0, 1, 1], [0, 0, 0, 0, 1, 0, 0, 1, 3, 1]])
    finish(44, 'These are the full progressions up to the square root, before imposing any extra residue filters.')


def fib_phases():
    """Residues of the common shift on the three selected prime coordinates."""
    mods = (59, 173, 257)
    rows = (29, 43)
    options = {29: (59, 173), 43: (173, 257)}
    phase = {(p, q): -fib(p)*pow(2*p, -1, q) % q for p in rows for q in mods}
    require([phase[p, q] for p in rows for q in mods] == [44, 127, 160, 8, 66, 168])
    for p in rows:
        require(tuple(q for q in mods if q in trials(p, True)[1]) == options[p])
        for q in mods:
            require((fib(p)+2*p*phase[p, q]) % q == 0)
    period = prod(mods)
    hits = {(p, q): set(range(phase[p, q], period, q)) for p in rows for q in options[p]}
    assignments = {(u, v): hits[29, u] & hits[43, v] for u, v in product(*options.values())}
    require(not assignments.pop((173, 173)))
    removed = set(range(phase[29, 257], period, 257)) | set(range(phase[43, 59], period, 59))
    return phase, period, assignments, removed


def shared_prime():
    head(45, 'One prime appears in both Fibonacci lists',
         'Each edge gives the residue of t modulo its prime that makes the prime divide the term shifted by 2pt.',
         'Index 29 needs residue 44 modulo 59 or 127 modulo 173. Index 43 needs 66 modulo 173 or 168 modulo 257. '
         'Of 2623199 phases, 487 give distinct prime witnesses. Two phases each realize two assignments.')
    phase, period, assignments, _ = fib_phases()
    count = Counter(t for ts in assignments.values() for t in ts)
    require([len(ts) for ts in assignments.values()] == [257, 173, 59])
    require(period == 2623199 and Counter(count.values()) == {1: 485, 2: 2})
    center(93, 171, 'Index p', 16, grey, 700)
    center(251, 171, 'Residue of t', 16, grey, 700)
    center(405, 171, 'Prime', 16, grey, 700)
    left = {29: (262, teal), 43: (401, blue)}
    targets = {59: 217, 173: 332, 257: 447}
    for p, q in phase:
        if (p, q) in ((29, 257), (43, 59)):
            continue
        y, col = left[p]
        z = targets[q]
        line(93, y, 405, z, col, 2.5)
        cy = (y+z)/2
        rect(216, cy-16, 66, 32, paper, 5)
        center(249, cy+7, phase[p, q], 20, col, 700)
    for p, (y, col) in left.items():
        dot(93, y, 31, col)
        center(93, y+7, p, 22, paper, 700)
    for q, y in targets.items():
        dot(405, y, 30, gold if q == 173 else navy)
        center(405, y+7, q, 21, paper, 700)
    line(490, 158, 490, 474)
    for x, label in ((612, 'For 29'), (745, 'For 43'), (893, 'Phases')):
        center(x, 171, label, 16, grey, 700)
    for i, ((q, r), ts) in enumerate(assignments.items()):
        y = 216+48*i
        rect(536, y-20, 424, 40, fog, 4)
        center(612, y+7, q, 20, teal, 700)
        center(745, y+7, r, 20, blue, 700)
        center(893, y+7, len(ts), 20, navy, 700)
    center(748, 377, 'Two phases are counted twice.', 18, grey, 600)
    center(748, 420, '257 + 173 + 59 − 2 = 487', 22, navy, 700)
    center(748, 465, '487 of 2,623,199 phases', 21, teal, 700)
    finish(45, 'The two residues at 173 disagree. A single phase cannot use that prime on both rows.')


def collision():
    head(46, 'A shared divisor can hide a missing witness',
         'Test 25 + t for divisibility by 3 or 5 and 49 + t by 3 or 7. Count each phase modulo 105 once.',
         'Of the 35 phases per residue modulo 3, 24 avoid both 5 and 7, six hit only 5, four hit only 7 and '
         'one hits both. The shared prime 3 supplies both rows at residue 2. Only 13 phases allow a distinct pair.')
    counts, matches = Counter(), Counter()
    for t in range(105):
        u, v = 25+t, 49+t
        qs = [q for q in (3, 5) if u % q == 0]
        rs = [r for r in (3, 7) if v % r == 0]
        col = int(5 in qs)+2*int(7 in rs)
        kind = 'match' if any(a != b for a, b in product(qs, rs)) else 'shared' if qs and rs else 'miss'
        counts[t % 3, col, kind] += 1
        matches[kind] += 1
    require(matches == {'match': 13, 'shared': 24, 'miss': 68})
    for j, (label, col) in enumerate((('A row misses', grey), ('Only 3 hits both', gold), ('Distinct pair', teal))):
        x = 132+286*j
        dot(x, 165, 7, col)
        text(x+17, 171, label, 17, col, 650)
    center(114, 222, 't mod 3', 17, grey, 650)
    for c, label in enumerate(('Neither 5 nor 7', '5 only', '7 only', 'Both 5 and 7')):
        x = 301+185*c
        center(x, 222, label, 17, navy, 650)
        for r in range(3):
            y = 265+60*r
            if c == 0:
                center(114, y+7, r, 21, grey if r != 2 else gold, 700)
            kind = 'match' if c == 3 or (r == 2 and c) else 'shared' if r == 2 else 'miss'
            count = counts[r, c, kind]
            require(count == (24, 6, 4, 1)[c])
            fg, bg = {'match': (teal, mint), 'shared': (gold, sand), 'miss': (grey, fog)}[kind]
            rect(x-89, y-26, 178, 52, bg, 6)
            center(x, y+8, count, 23, fg, 700)
    center(277, 466, 'Both rows hit     37 / 105', 21, navy, 700)
    center(736, 466, 'Distinct witnesses     13 / 105', 21, teal, 700)
    finish(46, 'At t = 2 both translated numbers are multiples of 3. Neither row has a second witness on its list.')


def conditioned():
    head(47, 'Two exclusions change the Fibonacci experiment',
         'Remove hits by 59 on the row at 43 and by 257 on the row at 29. Both exclusions keep t = 0.',
         'Discard residue 8 modulo 59 and 160 modulo 257. The 173 coordinate stays untouched. '
         'The two matching fractions before and after conditioning are 487/2623199 and 485/2568704.')
    phase, period, assignments, removed = fib_phases()
    require(0 not in removed)
    free = [len(ts-removed) for ts in assignments.values()]
    require(free == [256, 173, 58])
    union = set.union(*assignments.values())
    require(len(union-removed) == 485 and period-len(removed) == 58*173*256 == 2568704)
    for x, label in ((91, 'Prime'), (251, 'Discarded t'), (482, 'Witness residues'),
                     (717, 'Old size'), (877, 'New size')):
        center(x, 170, label, 17, grey, 700)
    for j, (q, p) in enumerate(((59, 43), (173, None), (257, 29))):
        y = 214+55*j
        rect(40, y-23, 920, 46, fog, 5)
        center(91, y+7, q, 20, navy, 700)
        center(251, y+7, phase[p, q] if p else 'None', 19, gold if p else grey, 650)
        vals = [phase[k, q] for k in (29, 43) if k != p]
        require(not p or phase[p, q] not in vals)
        center(482, y+7, ' and '.join(map(str, vals)), 19, teal, 700)
        center(717, y+7, q, 19, grey, 650)
        center(877, y+7, q-int(p is not None), 19, blue, 700)
    line(500, 377, 500, 476)
    for j, (label, num, den, col) in enumerate((('ORIGINAL', len(union), period, navy),
                                                ('CONDITIONED', len(union-removed), period-len(removed), blue))):
        x = 263+474*j
        center(x, 390, label, 15, col, 700)
        center(x, 433, f'{num:,} / {den:,}', 25, col, 700)
        center(x, 471, f'{1e6*num/den:.2f} matches per million phases', 18, grey, 600)
    finish(47, 'Both the number of matching phases and the sample size fall. The proportion of matches increases.')


def squares():
    head(48, 'A compulsory hit at every prime index',
         'Compare the two strong divisibility sequences n and n². At p² use the single trial p and the shift p² + t.',
         'For indices 2, 3, 5, 7, 11 and 13, all square terms are composite. Each additional hit '
         'requires the corresponding prime to divide t. The joint probability through 13 equals one in 30030.')
    for x, label in ((66, 'p'), (157, 'n'), (241, 'n²'), (389, 'Joint mass')):
        center(x, 169, label, 17, grey, 700)
    rect(557, 154, 23, 17, pale, 3)
    text(590, 169, 'Prior bits', 17, blue, 650)
    rect(728, 154, 23, 17, teal, 3)
    text(761, 169, 'Added bits', 17, teal, 650)
    P = 1
    for i, p in enumerate((2, 3, 5, 7, 11, 13)):
        y = 208+44*i
        require(prime(p) and not prime(p*p) and gcd(p, P) == 1)
        previous = P
        P *= p
        bits = log2(P)
        require(abs(bits-log2(previous)-log2(p)) < 1e-12)
        center(66, y+7, p, 20, navy, 700)
        center(157, y+7, p, 20, blue, 650)
        center(241, y+7, p*p, 20, teal, 650)
        right(441, y+7, f'1/{P:,}', 19, navy, 650)
        old, w = round(26*log2(previous), 3), round(26*bits, 3)
        if old:
            rect(497, y-11, old, 22, pale, 3)
        rect(497+old, y-11, round(w-old, 3), 22, teal, 3)
        right(960, y+6, f'{bits:.2f}', 17, navy, 650)
    require(P == 30030)
    for u, v in product(range(1, 21), repeat=2):
        require(gcd(u*u, v*v) == gcd(u, v)**2)
    require([t for t in range(P) if all((p*p+t) % p == 0 for p in (2, 3, 5, 7, 11, 13))] == [0])
    line(496, 459, 886, 459)
    for b in range(0, 16, 3):
        center(496+26*b, 480, b, 15, grey, 600)
    finish(48, 'Through 13, exactly one of the 30,030 phases hits every square term. The ordinary origin is that phase.')


def poisson():
    head(49, 'How often does an entire block miss?',
         'A miss means no trial prime divides a shifted term. Take one common shift over all prime indices X < p ≤ 2X.',
         'The limiting probabilities that no row has a hit are one half for the basic Mersenne trials, '
         'one quarter for basic Fibonacci trials and one over the square root of two for both filtered lists.')
    units8 = [u for u in range(8) if gcd(u, 8) == 1]
    units20 = [u for u in range(20) if gcd(u, 20) == 1]
    mersenne = F(sum(u in (1, 7) for u in units8), len(units8))
    fibonacci = sum(F(sum(u % 4 == 1 and u % 5 in vals for u in units20), len(units20))
                    for vals in ((1, 4), (2, 3)))
    require(mersenne == fibonacci == F(1, 2))
    table = [('Mersenne', 'Basic', F(1), '1/2', teal), ('Fibonacci', 'Basic', F(2), '1/4', blue),
             ('Mersenne', 'Filtered', mersenne, '1/√2', teal), ('Fibonacci', 'Filtered', fibonacci, '1/√2', blue)]
    for x, v in ((105, 'Sequence'), (247, 'Trials'), (352, 'd'), (639, 'Limiting probability of zero hits')):
        center(x, 169, v, 17, grey, 700)
    for i, (seq, label, d, z, col) in enumerate(table):
        y = 211+61*i
        mu = float(d)*log(2)
        p0 = exp(-mu)
        require(abs(p0-[0.5, 0.25, 1/sqrt(2), 1/sqrt(2)][i]) < 1e-14)
        text(45, y+7, seq, 19, col, 700)
        center(247, y+7, label, 18, navy, 600)
        center(352, y+7, d, 19, navy, 700)
        rect(421, y-15, 428, 30, fog, 4)
        rect(421, y-15, round(p0*428, 3), 30, col, 3)
        center(905, y+7, z, 21, col, 700)
    for j in range(5):
        cx = 421+107*j
        center(cx, 441, f'{25*j}%', 16, grey, 600)
    line(40, 302, 960, 302)
    center(500, 478, 'The limiting Poisson mean is d times the natural logarithm of 2.', 18, navy, 600)
    finish(49, 'The filters preserve the divisibility test at t = 0. They change how often other translations pass it.')


def divisors():
    head(50, 'A shared divisor selects the common factor',
         'Assign a power of a different prime to each index d ≥ 2. Multiply the entries with d dividing n to obtain V(n).',
         'At d equal to 3, 5, 7, 15 and 21 use 73 squared, 41, 113 squared, 11 and 13. '
         'The indices 15 and 21 have just one common divisor above one. The gcd of the products is 73 squared.')
    cells = {3: (73, 2), 5: (41, 1), 7: (113, 2), 15: (11, 1), 21: (13, 1)}
    require(len({b for b, j in cells.values()}) == len(cells))
    require(all(prime(b) and j > 0 for b, j in cells.values()))
    ds = (5, 15, 3, 7, 21)
    values = []
    center(109, 178, 'Index d', 17, grey, 700)
    center(843, 178, 'Product', 17, grey, 700)
    rect(385, 147, 106, 259, mint, 7)
    for i, d in enumerate(ds):
        center(208+115*i, 178, d, 19, teal if d == 3 else grey, 700)
    for i, n in enumerate((15, 21, 3)):
        y = 232+71*i
        label = f'V({n})'
        center(109, y+8, label, 21, navy, 700)
        divs = {d for d in range(2, n+1) if n % d == 0}
        require(divs <= set(ds))
        value = prod(cells[d][0]**cells[d][1] for d in divs)
        values.append(value)
        for j, d in enumerate(ds):
            x = 208+115*j
            if d in divs:
                q, e = cells[d]
                col = teal if d == 3 else (blue if i == 0 else gold)
                rect(x-43, y-23, 86, 46, col, 6)
                center(x, y+7, str(q)+('²' if e == 2 else ''), 21, paper, 700)
            else:
                line(x-8, y, x+8, y, rule, 2)
        right(947, y+8, f'{value:,}', 22, teal if n == 3 else navy, 700)
    require(values == [2403379, 884598013, 5329] and gcd(*values[:2]) == values[2])
    line(40, 339, 960, 339)
    center(500, 463, 'gcd(15, 21) = 3                  gcd(V(15), V(21)) = V(3) = 73²', 21, teal, 700)
    finish(50, 'At prime indices a single entry survives. Here V(5) is prime and V(7) is a square.')


if __name__ == '__main__':
    overshoot()
    two_signs()
    two_measures()
    sums()
    shared_prime()
    collision()
    conditioned()
    squares()
    poisson()
    divisors()
    print('CH25 VI | Ten figures verified for prime trials, matching, Poisson limits and divisor products.')
