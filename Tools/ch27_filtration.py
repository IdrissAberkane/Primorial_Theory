"""Reproduce the thirteen plates for Chapter 27 X–XIII. Use --write to publish the SVGs."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod

from ch04_geometry import (paper, teal, grey, navy, mint, blue, pale, gold, sand,
                           rule, rect, text, line, dot, center, right, require)
from ch26_window import curve, xy
from ch27_costs import head, finish, fog
from ch27_readings import M, V, qs


def passed(n):
    return not n % 3 or not n % 5


def cell(x, m):
    return [n for n in range(15) if (n-x) % m == 0]


def score(x, m):
    row = cell(x, m)
    return F(sum(map(passed, row)), len(row))


def address():
    head(32, 'The same integer seen three times',
         'Keep the address 5 fixed. Which of the compatible integers are divisible by 3 or by 5?',
         'All fifteen residues are possible at first. Reading residue 2 modulo 3 leaves 2, 5, 8, 11 and 14. '
         'Reading residue zero modulo 5 then leaves 5 alone. The shares are 7/15, 1/5 and 1.')
    for x, label, colour in ((50, 'Accept', teal), (212, 'Reject', fog), (365, 'Ruled out', paper)):
        if colour != paper:
            rect(x, 158, 19, 19, colour, 3)
        else:
            line(x, 168, x+19, 168, rule, 3)
        text(x+30, 174, label, 18, navy, 600)
    right(941, 174, 'Accepted share', 18, navy, 700)
    for i, (m, label) in enumerate(((1, 'No reading'), (3, '2 mod 3'), (15, 'Then 0 mod 5'))):
        y = 233+96*i
        row = cell(5, m)
        require(score(5, m) == [F(7, 15), F(1, 5), F(1)][i])
        text(48, y+7, label, 19, navy, 650)
        for n in range(15):
            x = 225+41*n
            if n not in row:
                line(x-10, y, x+10, y, rule, 3)
                continue
            if n == 5:
                rect(x-20, y-28, 40, 56, gold, 6)
                rect(x-17, y-25, 34, 50, paper, 5)
            wide = 15 if n == 5 else 18
            rect(x-wide, y-22, wide*2, 44, teal if passed(n) else fog, 4)
            center(x, y+6, n, 17, paper if passed(n) else grey, 650)
        right(931, y+8, score(5, m), 26, teal, 700)
    finish(32, 'The outline follows 5. Its row of possible companions shrinks from fifteen entries to five, then to one.')


def cancellation():
    head(33, 'When opposite differences cancel',
         'A tests divisibility by 3. B tests divisibility by 5. Six of the fifteen answers differ.',
         'The four A-only addresses are 3, 6, 9 and 12. The two B-only addresses are 5 and 10. '
         'Before the first reading the excess is 2. Splitting by residue modulo three leaves absolute excesses 4, 1 and 1.')
    center(290, 173, 'Residues grouped modulo 3', 20, navy, 700)
    right(604, 173, 'A only', 18, teal, 700)
    right(753, 173, 'B only', 18, blue, 700)
    right(940, 173, 'Absolute gap', 18, navy, 700)
    pairs = []
    for i in range(3):
        y = 225+64*i
        text(48, y+7, f'{i} mod 3', 18, grey, 600)
        a = b = 0
        for j, n in enumerate(cell(i, 3)):
            one, two = n % 3 == 0, n % 5 == 0
            a += one and not two
            b += two and not one
            colour = fog if one == two else teal if one else blue
            x = 183+61*j
            rect(x-26, y-23, 52, 46, colour, 5)
            center(x, y+7, n, 20, grey if one == two else paper, 600)
        pairs.append((a, b))
        for x, v, c in ((604, a, teal), (753, b, blue), (940, abs(a-b), navy)):
            right(x, y+8, v, 22, c, 700)
    require(pairs == [(4, 0), (0, 1), (0, 1)])
    require(sum(abs(a-b) for a, b in pairs) == 6 and abs(sum(a-b for a, b in pairs)) == 2)
    line(45, 396, 952, 396)
    text(47, 447, 'Before', 18, grey, 650)
    text(140, 448, '|4 − 2| / 15 = 2/15', 22, navy, 700)
    text(501, 447, 'After', 18, grey, 650)
    text(589, 448, '(4 + 1 + 1) / 15 = 6/15', 22, navy, 700)
    finish(33, 'Taking absolute values within the three cells recovers the full disagreement in this example.')


def averaging():
    head(34, 'Three equal branches preserve the mean',
         'Translation by 3 cycles through the five members of each row. Each row has probability 1/3.',
         'The unconditional 7/15 splits into three child scores 1, 1/5 and 1/5. Each row groups one residue modulo 3. '
         'The seven accepted addresses are the multiples of 3 or 5.')
    center(127, 174, 'Before', 18, grey, 700)
    center(412, 174, 'Reading', 18, grey, 700)
    center(640, 174, 'Translation orbits', 18, grey, 700)
    center(896, 174, 'Score', 18, grey, 700)
    children = []
    for j in range(3):
        y = 226+83*j
        line(192, 309, 333, y, rule, 2.5)
        center(411, y+6, f'{j} mod 3', 19, navy, 650)
        row = [(j+3*i) % 15 for i in range(5)]
        require(row == cell(j, 3) and (row[-1]+3) % 15 == j)
        line(521, y, 761, y, rule, 2.5)
        for i, n in enumerate(row):
            x = 520+60*i
            dot(x, y, 22, teal if passed(n) else fog)
            center(x, y+7, n, 19, paper if passed(n) else grey, 650)
        children.append(score(j, 3))
        center(896, y+8, children[-1], 23, teal, 700)
    dot(129, 309, 64, navy)
    center(129, 318, score(0, 1), 29, paper, 700)
    require(sum(children)/3 == score(0, 1) == F(7, 15))
    center(546, 467, '(1 + 1/5 + 1/5) / 3  =  7/15', 23, navy, 700)
    finish(34, 'One score rises and two fall. The mean is unchanged because each child carries the same mass.')


def disagreement():
    head(35, 'The first prime determines the first drop',
         'Vertical scale in units of 1/225. Compare two independent continuations given the same readings.',
         'Before any reading the expected disagreement is 112/225. With 3 read first it falls to 48/225. '
         'With 5 first it falls to 80/225. After both readings it is zero.')
    def table(m):
        return [score(n, m) for n in range(15)]
    def value(m):
        return sum(2*t*(1-t) for t in table(m))/15
    def drop(m, d):
        return 2*sum((a-b)**2 for a, b in zip(table(m), table(d)))/15
    require([225*value(m) for m in (1, 3, 5, 15)] == [112, 48, 80, 0])
    x, y = [123, 357, 591], lambda t: 433-2*t
    for v in range(0, 121, 30):
        line(91, y(v), 623, y(v), grey if not v else rule)
        right(75, y(v)+6, v, 17, grey)
    for i, label in enumerate(('Neither', 'One prime', 'Both')):
        center(x[i], 468, label, 18, navy, 600)
    for m, colour in ((3, teal), (5, blue)):
        vs = [int(225*value(n)) for n in (1, m, 15)]
        require(drop(1, m) == value(1)-value(m) and drop(m, 15) == value(m))
        curve(((u, y(v)) for u, v in zip(x, vs)), colour, 3)
        dot(x[1], y(vs[1]), 7, colour)
        center(x[1], y(vs[1])+(33 if m == 3 else -17), vs[1], 21, colour, 700)
    for i, v in ((0, 112), (2, 0)):
        dot(x[i], y(v), 7, navy)
        center(x[i], y(v)-18, v, 20, navy, 700)
    line(654, 157, 654, 474)
    text(692, 188, 'First drop', 22, navy, 700)
    for i, (m, col) in enumerate(((3, teal), (5, blue))):
        h = 235+118*i
        dot(699, h-6, 6, col)
        text(717, h, f'Read {m} first', 20, col, 700)
        text(693, h+42, f'{int(225*drop(1,m))}/225', 26, col, 700)
    finish(35, 'Reading 3 first reduces mean disagreement twice as much as reading 5 first. Both orders finish at zero.')


def parity():
    head(36, 'One cell carries all the unresolved mass',
         'Is the first nonzero index even? A prefix of zeros is the only one that leaves both answers possible.',
         'The unresolved cell has mass 1/3, 1/15, 1/105 and 1/1155 at the first four stages. '
         'On a block of size 1155 the corresponding counts are 385, 77, 11 and 1.')
    groups = []
    for n in range(M[4]):
        groups.append(next((i for i, q in enumerate(qs[:4], 1) if n % q), 5))
    text(48, 175, 'Primes read', 19, navy, 700)
    text(296, 175, 'Unresolved among 1,155 addresses', 19, navy, 700)
    right(940, 175, 'Mass', 19, navy, 700)
    line(298, 200, 298, 438, rule)
    for j, k in enumerate(range(1, 5)):
        y = 223+64*j
        count = sum(p > k for p in groups)
        require(count*M[k] == M[4] and count == [385, 77, 11, 1][j])
        text(48, y+6, ', '.join(map(str, qs[:k])), 19, grey, 650)
        rect(298, y-14, count*1.1, 28, blue, .5)
        text(xy(313+count*1.1), y+7, count, 19, blue, 700)
        right(940, y+7, F(count, M[4]), 21, blue, 700)
    center(500, 475, 'All residues outside the zero class modulo the current product have a fixed answer.', 18, navy, 600)
    finish(36, 'With the first four primes read, only residue 0 modulo 1,155 can still give either answer.')


def certificates():
    head(37, 'Which answers survive every further reading?',
         'Test divisibility by 3 or 5. Count each of the fifteen residues by what the observations already certify.',
         'At first all fifteen residues are unresolved. Reading modulo 3 certifies yes on five residues. '
         'Reading modulo 5 as well certifies seven yes answers and eight no answers.')
    for j, (name, col) in enumerate((('Certified yes', teal), ('Unresolved', sand), ('Certified no', blue))):
        x = 225+235*j
        rect(x, 160, 20, 20, col, 2)
        text(x+32, 176, name, 18, navy, 600)
    addresses = sorted(range(15), key=lambda x: (x % 3 != 0, not passed(x), x))
    for j, (m, label) in enumerate(((1, 'No reading'), (3, 'Read 3'), (15, 'Then read 5'))):
        y = 232+j*88
        text(46, y+7, label, 19, navy, 650)
        states = []
        for i, a in enumerate(addresses):
            votes = [passed(b) for b in cell(a, m)]
            state = 0 if all(votes) else 1 if any(votes) else 2
            states.append(state)
            x = 214+49*i
            rect(x-22, y-24, 44, 48, (teal, sand, blue)[state], 3)
            center(x, y+7, a, 19, gold if state == 1 else paper, 700)
        require(tuple(states.count(s) for s in range(3)) == ((0, 15, 0), (5, 10, 0), (7, 0, 8))[j])
    center(555, 472, '5 early yes answers   +   2 later yes answers   +   8 no answers', 19, navy, 600)
    finish(37, 'Every column keeps its residue. Once a cell certifies an answer, no smaller cell can reverse it.')


def exceptions():
    head(38, 'Exceptions can occur in every cell',
         'The embedded integers have mass zero. Every finite residue specification still contains integers.',
         'The integers 5 plus 15 times n lie in the same class modulo 15. Modulo 105 the class splits '
         'into seven classes, containing the integers 5, 20, 35, 50, 65, 80 and 95 respectively. '
         'Each child still contains both integers and noninteger addresses.')
    row = list(range(5, 105, 15))
    require(len(row) == len({a % 7 for a in row}) == 7)
    for i, a in enumerate(row):
        require((a-5) % 15 == 0 and a == 5+15*i)
        line(498, 216, 112+i*129, 290, rule, 2)
    rect(361, 156, 274, 66, pale, 6)
    center(498, 182, '5 modulo 15', 21, blue, 700)
    center(498, 208, '5 + 15n', 18, blue, 550)
    for i, a in enumerate(row):
        x = 112+i*129
        rect(x-56, 284, 112, 82, mint, 5)
        center(x, 316, a, 23, teal, 700)
        center(x, 349, 'mod 105', 17, teal, 550)
    center(500, 416, 'Each child contains an entire progression.', 20, navy, 650)
    center(500, 458, 'Each also contains uncountably many other addresses.', 19, grey, 500)
    finish(38, 'Excluding every embedded integer leaves conditional mass one in every cell, yet no cell certifies yes.')


def waiting():
    head(39, 'Equal probability, different waiting times',
         'Read the odd primes in order. Each point gives the probability of still having no witness after k readings.',
         'The chance of still seeking a zero is the fraction of units. The chance of still seeking a nonzero '
         'is one divided by the product of the primes read. Their expected waits are infinite and less than 3/2.')
    x = lambda i: 98+i*64
    y = lambda p: xy(420-234*p)
    for i in range(5):
        h = F(i, 4)
        line(83, y(h), 624, y(h), grey if not i else rule)
        right(71, y(h)+5, h, 17, grey)
    for i in range(9):
        require(V[i] >= F(2, i+2) and M[i] >= 3**i)
        center(x(i), 449, i, 17, grey, 500)
    require(qs[1] > 3 and M[2] == 15)
    for seq, col in ((V, teal), ([F(1, m) for m in M], blue)):
        curve(((x(i), y(seq[i])) for i in range(9)), col, 2.5)
        for i in range(9):
            dot(x(i), y(seq[i]), 5, col)
    dot(x(0), y(1), 6, navy)
    center(343, 480, 'Number of primes read', 18, navy, 600)
    line(646, 155, 646, 474)
    for j, (label, col, tail, wait) in enumerate((('First zero', teal, V[3], 'Infinite mean wait'),
                                                ('First nonzero', blue, F(1, M[3]), 'Mean wait below 3/2'))):
        t = 199+153*j
        dot(682, t-7, 6, col)
        text(699, t, label, 21, col, 700)
        text(674, t+42, f'After three primes     {tail}', 18, grey, 500)
        text(674, t+84, wait, 21, col, 650)
    finish(39, 'Both tests have a witness almost surely. Adding the probabilities of still waiting gives the mean wait.')


def two_queries():
    head(40, 'Which two primes should we inspect?',
         'Choose two distinct primes from 3, 5 and 7. A shorter bar means a lower chance of missing the witness.',
         'In the search for zero, 3 and 5 give the smallest miss probability of 8/15. '
         'In the search for a nonzero, 5 and 7 give the smallest miss probability of 1/35.')
    pairs = list(combinations(qs[:3], 2))
    misses = [[], []]
    for a, b in pairs:
        m = a*b
        misses[0].append(F(sum(gcd(n, m) == 1 for n in range(m)), m))
        misses[1].append(F(sum(n % a == n % b == 0 for n in range(m)), m))
    require(misses[0] == [F(8, 15), F(4, 7), F(24, 35)])
    require(misses[1] == [F(1, 15), F(1, 21), F(1, 35)])
    center(100, 177, 'Pair', 19, navy, 700)
    for i, pair in enumerate(pairs):
        center(100, 239+74*i, f'{pair[0]} and {pair[1]}', 18, navy, 650)
    for j, (x, label, col, limit) in enumerate(((200, 'Seek a zero', teal, F(3, 4)),
                                                   (609, 'Seek a nonzero', blue, F(3, 40)))):
        center(x+158, 177, label, 21, col, 700)
        for i, p in enumerate(misses[j]):
            y = 232+74*i
            rect(x, y-16, 236, 32, fog, 2)
            rect(x, y-16, xy(236*p/limit), 32, col if p == min(misses[j]) else rule, 2)
            right(x+329, y+7, p, 20, col if p == min(misses[j]) else navy, 700)
        line(x, 415, x+236, 415, rule, 2)
        for t in (F(0), limit):
            u = x if not t else x+236
            line(u, 411, u, 421, grey)
            center(u, 448, t, 17, grey)
    line(566, 159, 566, 469)
    finish(40, 'The scales differ by a factor of ten. Both minima hold even if the second choice depends on the first reading.')


def prices():
    head(41, 'A certificate can consist of one residue',
         'Find the least prime that witnesses each answer. The cost of retaining its exact residue is log₂ of that prime.',
         'Integer 15 has first zero at 3 and first nonzero at 7. Integer 10 has first zero at 5 and first '
         'nonzero at 3. Their respective certificate prices are the base two logarithms of these primes.')
    center(94, 184, 'Integer', 18, navy, 650)
    for i, q in enumerate(qs[:3]):
        center(213+112*i, 184, f'mod {q}', 18, grey, 650)
    for x, label, col in ((651, 'For a zero', teal), (854, 'For a nonzero', blue)):
        center(x, 184, label, 19, col, 700)
    line(535, 155, 535, 470)
    for j, n in enumerate((15, 10)):
        y = 257+101*j
        row = [n % q for q in qs[:3]]
        first = [next(i for i, d in enumerate(row) if bool(d) == b) for b in (False, True)]
        prices = [qs[i] for i in first]
        require(prices == [[3, 7], [5, 3]][j])
        center(94, y+8, n, 25, navy, 700)
        for i, a in enumerate(row):
            x = 213+112*i
            col = teal if i == first[0] else blue if i == first[1] else grey
            dot(x, y, 29, mint if col == teal else pale if col == blue else fog)
            center(x, y+8, a, 24, col, 700)
        for x, col, q in zip((651, 854), (teal, blue), prices):
            center(x, y+7, f'log₂ {q}', 23, col, 700)
    center(280, 454, 'Colour marks the least witness of each kind.', 17, navy, 550)
    center(745, 454, 'Exact residue prices in bits', 17, grey, 550)
    finish(41, 'At 15 the residue 1 modulo 7 alone proves that some residue is nonzero. The earlier readings can be dropped.')


def budget():
    head(42, 'The best use of a fixed bit budget',
         'Each exact reading costs log₂ of its prime. With log₂ 30 bits, the product of the primes can be at most 30.',
         'The points show all feasible odd squarefree products d and the probability of finding no witness. '
         'For a zero the best product is 15, with miss probability 8/15. For a nonzero the best is 29, giving 1/29.')
    def allowed(n):
        return n % 2 == 1 and all(n % (q*q) for q in qs if q*q <= n)
    ds = [n for n in range(1, 31) if allowed(n)]
    sets = {prod(s) for i in range(4) for s in combinations(qs, i) if prod(s) <= 30}
    require(prod(qs[:3]) > 30 and sets == set(ds))
    units = [F(sum(gcd(a, d) == 1 for a in range(d)), d) for d in ds]
    singletons = [F(1, d) for d in ds]
    require([(d, u) for d, u in zip(ds, units) if u == min(units)] == [(15, F(8, 15))])
    require([(d, u) for d, u in zip(ds, singletons) if u == min(singletons)] == [(29, F(1, 29))])
    text(89, 169, 'Probability of missing the witness', 17, grey, 650)
    x = lambda d: 83+18*d
    y = lambda p: xy(421-225*p)
    for i in range(5):
        h = F(i, 4)
        line(83, y(h), x(30), y(h), grey if not i else rule)
        right(70, y(h)+5, h, 17, grey)
    for d in ds:
        center(x(d), 447, d, 16, navy, 600)
    center(351, 478, 'Product of primes inspected', 17, navy, 600)
    line(655, 155, 655, 472)
    for i, (values, col, bg, label, best) in enumerate(((units, teal, mint, 'Seek a zero', '3 × 5 = 15'),
                                                        (singletons, blue, pale, 'Seek a nonzero', '29 alone'))):
        t = 185+161*i
        dot(688, t-6, 6, col)
        text(707, t, label, 21, col, 700)
        text(681, t+42, best, 19, navy, 600)
        text(681, t+85, f'Minimum   {min(values)}', 22, col, 700)
        for d, value in zip(ds[1:], values[1:]):
            if value == min(values):
                dot(x(d), y(value), 13, bg)
                dot(x(d), y(value), 9, col)
                dot(x(d), y(value), 4, paper)
            else:
                dot(x(d), y(value), 4, col)
    dot(x(1), y(1), 5, navy)
    finish(42, 'Rings mark the two minima. The product 1 denotes an empty search, which always misses.')


def boundary_mass():
    head(43, 'A score of one can leave half the mass undecided',
         'Each strip groups the finer cells by their parent. Orange cells contain at least one integer exception.',
         'The four levels have 1, 3, 15 and 105 cells. The first 1, 2, 8 and 53 cells contain exceptions. '
         'Their total mass tends to one half, although every cell has conditional acceptance probability one.')
    text(46, 172, 'Cells', 18, navy, 700)
    center(458, 172, 'Limit  1/2', 18, navy, 700)
    right(944, 172, 'Unresolved mass', 18, navy, 700)
    labels = [0]
    exceptions = {0}
    for i, m in enumerate(M[:4]):
        n = (m+1)//2
        if i:
            old = labels
            labels = [a+t*M[i-1] for a in old for t in range(qs[i-1])]
            require({a % M[i-1] for a in labels[:n]} == exceptions)
            require(exceptions <= set(labels[:n]))
            exceptions = set(labels[:n])
        require(sorted(labels) == list(range(m)) and len(exceptions) == n == (1, 2, 8, 53)[i])
        require(F(n, m)-F(1, 2) == F(1, 2*m))
        y = 217+67*i
        w = 630//m
        right(99, y+7, m, 20, navy, 600)
        rect(143, y-18, n*w, 36, gold)
        if n < m:
            rect(143+n*w, y-18, (m-n)*w, 36, fog)
        for t in range(1, m):
            line(143+t*w, y-18, 143+t*w, y+18, paper, 1)
        right(944, y+7, f'{n}/{m}', 21, gold, 700)
    line(458, 182, 458, 450, navy, 2, '6 4')
    center(502, 475, 'The last orange cell always straddles the halfway mark.', 18, navy, 600)
    finish(43, 'Each parent lists its unchanged lift first. Every orange cell retains an integer through all later readings.')


def closing():
    from math import tau, cos, sin
    head(44, 'One fraction, four readings',
         'Read through prime 7. The long rays mark the units among 105 residues, with 0 at the top.',
         'There are 48 units modulo 105. The unit density, variation at radius 1/105, probability of still '
         'seeking a zero after three readings and probability that the cheapest exact zero certificate costs '
         'more than log base two of 7 bits are all 16/35.')
    m = M[3]
    units = sum(gcd(n, m) == 1 for n in range(m))
    require(m == 105 and units == 48 and F(units, m) == V[3] == F(16, 35))
    require(V[1] == F(2, 3) and V[2] == F(8, 15))
    require(F(2*156, 175)/V[3] == F(sum(i for i in range(1, 10081) if 10080 % i == 0), 10080) == F(39, 10))
    for n in range(m):
        angle = tau*n/m
        def spoke(r):
            return xy(213+r*sin(angle)), xy(309-r*cos(angle))
        good = gcd(n, m) == 1
        require(good == all(n % q != 0 for q in qs[:3]))
        line(*spoke(99), *spoke(153 if good else 123), teal if good else rule, 3)
    center(213, 286, units, 36, teal, 700)
    line(164, 306, 262, 306, navy, 2)
    center(213, 350, m, 36, navy, 700)
    line(407, 156, 407, 470)
    for i, label in enumerate(('Unit density modulo 105', 'Maximum variation at radius 1/105',
                                'Still seeking a zero after 3 readings', 'Zero certificate costs over log₂ 7 bits')):
        t = 183+59*i
        text(441, t, label, 19, navy, 550)
        right(947, t, V[3], 21, teal, 700)
        line(441, t+20, 947, t+20)
    text(440, 427, 'Prime 3 alone', 17, grey, 600)
    text(440, 461, 'Primes 3 and 5', 17, grey, 600)
    right(947, 427, V[1], 19, grey, 650)
    right(947, 461, V[2], 19, grey, 650)
    finish(44, 'For 10080, the divisor sum divided by the integer is 2 × (156/175) / (16/35) = 39/10.')


if __name__ == '__main__':
    address()
    cancellation()
    averaging()
    disagreement()
    parity()
    certificates()
    exceptions()
    waiting()
    two_queries()
    prices()
    budget()
    boundary_mass()
    closing()
    print('CH27 X–XIII | Thirteen figures verified for conditional support, certainty and the cost of a witness.')
