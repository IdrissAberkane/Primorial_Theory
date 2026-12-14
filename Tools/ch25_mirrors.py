"""Recompute the nine Chapter 25 V plates. Pass --write to publish the SVGs."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, log2, prod

from ch04_geometry import (paper, navy, teal, mint, blue, pale, gold, sand,
                           grey, rule, rect, text, line, dot, center, right, require)
from ch25_window import head, finish
from ch25_pairs import prime


def row(a, n, x):
    require(n < a*x <= 3*n)
    rem = F(a, n)-F(1, x)
    A, B = rem.numerator, rem.denominator
    ds = [d for d in range(1, B+1) if B % d == 0]
    bins = {r: [d for d in ds if d % A == r] for r in range(A)}
    counts = [len(bins[r]) for r in range(A)]
    tv = F(sum(abs(u-counts[-r]) for r, u in enumerate(counts)), 2*len(ds))
    cost = sum(u/len(ds)*log2(2*u/(u+counts[-r])) for r, u in enumerate(counts) if u)
    return A, B, bins, tv, cost


def numbers(values):
    return ', '.join(map(str, values))


def mirrors():
    head(31, 'One step changes the divisor pairs for 4/73',
         'Subtract 1/x. Group the divisors of the reduced denominator by residue modulo the new numerator.',
         'At x equal to 19 all four divisors fall in class 1 modulo 3 and class 2 is empty. '
         'At 20 every unit class modulo 7 contains two divisors. Divisors 2 and 5 give 292 and 730.')
    a, b, failed, tv, cost = row(4, 73, 19)
    require((a, b, tv, cost) == (3, 1387, 1, 1))
    require(failed == {0: [], 1: [1, 19, 73, 1387], 2: []})
    a, b, hit, tv, cost = row(4, 73, 20)
    require((a, b, tv, cost) == (7, 1460, 0, 0))
    require([len(hit[r]) for r in range(a)] == [0, 2, 2, 2, 2, 2, 2])
    require(2 in hit[2] and 5 in hit[5] and 2+5 == a)
    require((b//5, b//2) == (292, 730) and F(1, 20)+F(1, 292)+F(1, 730) == F(4, 73))
    line(381, 158, 381, 472)
    text(40, 175, 'x = 19', 22, gold, 700)
    right(351, 175, 'Remainder   3/1387', 18, navy, 600)
    text(412, 175, 'x = 20', 22, teal, 700)
    right(960, 175, 'Remainder   7/1460', 18, navy, 600)
    center(195, 220, 'PAIR MODULO 3', 15, grey, 700)
    center(686, 220, 'THREE PAIRS MODULO 7', 15, grey, 700)
    for i, r in enumerate((1, 2)):
        y = 266+72*i
        rect(40, y-27, 311, 54, sand if i == 0 else '#E8EEEE', 5)
        dot(71, y, 17, gold if i == 0 else grey)
        center(71, y+6, r, 18, paper, 700)
        center(214, y+6, numbers(failed[r]) or 'No divisor', 18, navy if i == 0 else grey, 600)
    for i, r in enumerate((1, 2, 3)):
        y = 259+53*i
        bg, fg = (mint, teal) if r == 2 else ('#E8EEEE', grey)
        rect(412, y-22, 548, 44, bg, 6)
        center(520, y+6, numbers(hit[r]), 19, navy, 600)
        center(852, y+6, numbers(hit[-r % a]), 19, navy, 600)
        line(646, y, 726, y, fg, 2)
        for cx, v in ((646, r), (726, -r % a)):
            dot(cx, y, 16, fg)
            center(cx, y+6, v, 18, paper, 700)
    center(195, 432, 'No opposite divisors', 19, gold, 650)
    center(195, 465, 'Orientation cost    1 bit', 17, grey, 600)
    center(686, 432, '2 + 5 = 7', 21, teal, 700)
    center(686, 465, '4/73 = 1/20 + 1/292 + 1/730', 20, navy, 650)
    finish(31, 'Each circle names a residue. At x = 20 the divisors 2 and 5 occupy opposite classes.')


def frequencies():
    head(32, 'An uneven mirror still solves 5/61',
         'At x = 14 the remainder is 9/854. Each square represents one divisor of 854 in a unit class modulo 9.',
         'The opposite residue pairs 1 and 8, 2 and 7, 4 and 5 have counts 1 and 1, 1 and 2, 1 and 2. '
         'The total variation between these counts normalized and reflected is one quarter.')
    a, b, failed, tv, cost = row(5, 61, 13)
    require((a, b, tv, cost) == (4, 793, 1, 1) and failed[1] == [1, 13, 61, 793])
    a, b, hit, tv, cost = row(5, 61, 14)
    require((a, b, tv) == (9, 854, F(1, 4)) and abs(cost-0.0612781244591) < 1e-12)
    require([len(hit[r]) for r in range(a)] == [0, 1, 1, 0, 1, 2, 0, 2, 1])
    require(2 in hit[2] and 7 in hit[7] and 2+7 == a)
    require((b//7, b//2) == (122, 427) and F(1, 14)+F(1, 122)+F(1, 427) == F(5, 61))
    center(182, 170, 'DIVISORS', 15, teal, 700)
    center(301, 170, 'r', 18, navy, 700)
    center(372, 170, '−r', 18, navy, 700)
    center(497, 170, 'DIVISORS', 15, blue, 700)
    line(337, 185, 337, 416, rule, 2)
    for i, r in enumerate((1, 2, 4)):
        y = 222+79*i
        for sign, x, col, bg in ((1, 301, teal, mint), (-1, 372, blue, pale)):
            rr = (sign*r) % a
            center(x, y+7, rr, 22, col, 700)
            for j, d in enumerate(hit[rr]):
                cx = x-sign*(76+70*j)
                rect(cx-30, y-30, 60, 60, col if d in (2, 7) else bg, 6)
                center(cx, y+7, d, 20, paper if d in (2, 7) else navy, 650)
    line(609, 158, 609, 418)
    for j, (label, v, col) in enumerate((('TOTAL VARIATION', '1/4', navy),
                                         ('ORIENTATION COST', f'{cost:.4f} bits', teal))):
        y = 186+113*j
        text(649, y, label, 15, grey, 700, sp=0.8)
        text(649, y+48, v, 32, col, 700)
    rect(40, 432, 920, 48, mint, 6)
    center(500, 463, '2 + 7 = 9                  5/61 = 1/14 + 1/122 + 1/427', 20, teal, 700)
    finish(32, 'At x = 13 all four divisors of 793 are 1 modulo 4. That row costs one full bit and has no solution.')


def reflected_copies():
    head(33, 'Three failed rows give eight disjoint copies',
         'For 4/73, multiply a residue triple by one CRT unit. Its three signs specify the reflections.',
         'The rows at 19, 23 and 24 have supports of 1, 4 and 9 classes modulo 3, 19 and 23. '
         'The full product has 36 sites. The eight signed copies occupy 288 distinct sites modulo 1311.')
    xs = (19, 23, 24)
    rows = [row(4, 73, x) for x in xs]
    mods = tuple(r[0] for r in rows)
    sites = [[u for u, ds in bins.items() if ds] for _, _, bins, _, _ in rows]
    require(mods == (3, 19, 23) and list(map(len, sites)) == [1, 4, 9])
    require(all(tv == cost == 1 for _, _, _, tv, cost in rows))
    require(row(4, 73, 20)[3] == 0)
    P = prod(mods)
    first = {u for u in range(P) if all(u % m in ss for m, ss in zip(mods, sites))}
    require(P == 1311 and len(first) == 36)
    center(71, 171, 'x', 17, navy, 700)
    right(225, 171, 'Modulus', 16, grey, 650)
    right(412, 171, 'Occupied classes', 16, grey, 650)
    for i, (x, m, ss) in enumerate(zip(xs, mods, sites)):
        y = 209+44*i
        rect(40, y-18, 386, 36, '#E8EEEE', 4)
        center(71, y+6, x, 19, navy, 700)
        right(225, y+6, m, 19, blue, 700)
        right(412, y+6, len(ss), 19, navy, 650)
    line(40, 338, 426, 338)
    center(233, 375, '1 × 4 × 9 = 36 sites per copy', 19, navy, 650)
    center(233, 418, '8 × 36 = 288 sites', 21, teal, 700)
    center(233, 462, 'Joint orientation cost    3 bits', 18, gold, 650)
    line(458, 158, 458, 475)
    text(501, 171, 'SIGNS AT 3, 19, 23', 15, grey, 700, sp=1)
    right(949, 171, 'UNIT MOD 1311', 15, grey, 700)
    seen = set()
    for i, signs in enumerate(product((1, -1), repeat=3)):
        units = [u for u in range(P) if all((u-sign) % m == 0 for m, sign in zip(mods, signs))]
        require(len(units) == 1 and gcd(units[0], P) == 1)
        image = {u*units[0] % P for u in first}
        require(not (image & seen) and len(image) == 36)
        seen |= image
        y = 204+37*i
        if i % 2 == 0:
            rect(493, y-16, 467, 32, '#E8EEEE', 4)
        for j, sign in enumerate(signs):
            x = 524+50*j
            col = teal if sign == 1 else blue
            dot(x, y, 13, col)
            center(x, y+6, '+' if sign == 1 else '−', 18, paper, 700)
        line(680, y, 826, y, rule)
        right(949, y+6, units[0], 18, navy, 650)
    require(len(seen) == 288)
    finish(33, 'These three rows fail together. The same input succeeds at x = 20, where the modulus is 7.')


def input_menus():
    head(34, 'Forbidden input residues through 29',
         'Assume p > 29 and p = 1 modulo a. At each prime q not dividing a, condition on p being a unit.',
         'For each numerator and tested prime the entries are the forbidden residues of p modulo q. '
         'The fractions still allowed at 29 are 1053/2048 for numerator 4 and 425/1536 for numerator 5.')
    qs = [q for q in range(2, 30) if prime(q)]
    require(len(qs) == 10)
    for panel, a in enumerate((4, 5)):
        left = 40+475*panel
        col, bg = (teal, mint) if a == 4 else (blue, pale)
        rect(left, 151, 445, 35, bg, 4)
        center(left+36, 174, 'q', 17, col, 700)
        center(left+165, 174, 'a = '+str(a)+'     /     b', 16, col, 700)
        center(left+334, 174, 'Forbidden p', 16, col, 700)
        fraction = F(1)
        for i, q in enumerate(qs):
            y = 205+24*i
            center(left+36, y+6, q, 16, navy, 700)
            if a % q == 0:
                center(left+248, y+6, 'Fixed by p = 1 modulo '+str(a), 15, grey, 500)
                continue
            bs = [d for d in range(1, q+2) if (q+1) % d == 0 and (d+1) % a == 0]
            rs = [-d % q for d in bs]
            require(len(set(rs)) == len(bs) and 0 not in rs)
            fraction *= 1-F(len(rs), q-1)
            if bs:
                rect(left+76, y-11, 365, 22, bg, 3)
            center(left+165, y+6, numbers(bs) or '—', 16, grey, 600)
            center(left+334, y+6, numbers(rs) or '—', 16, col, 700)
        require(fraction == [F(1053, 2048), F(425, 1536)][panel])
        line(left, 442, left+445, 442)
        text(left, 473, 'Passing fraction', 17, grey, 650)
        right(left+443, 473, fraction, 21, col, 700)
    finish(34, 'Keep divisors b of q + 1 with b + 1 divisible by a. Each such b rules out p = −b modulo q.')


def signed_classes():
    head(35, 'Nine residue classes for a sum of three cubes',
         'Count ordered triples of residues modulo 9. Blue marks targets that are three times an integer.',
         'The outcomes minus three through three occur 27, 81, 162, 189, 162, 81 and 27 times. '
         'Minus four and four never occur. Only minus three, zero and three can equal three times a barycentre.')
    hist = Counter((x**3+y**3+z**3+4) % 9-4 for x, y, z in product(range(9), repeat=3))
    require([hist[i] for i in range(-4, 5)] == [0, 27, 81, 162, 189, 162, 81, 27, 0])
    require(Counter((x**3+4) % 9-4 for x in range(9)) == {-1: 3, 0: 3, 1: 3})
    for j, (label, col) in enumerate((('3 times a barycentre', blue), ('Other attainable targets', teal),
                                      ('Excluded targets', gold))):
        x = 68+311*j
        rect(x, 158, 18, 18, col, 3)
        text(x+30, 173, label, 17, navy, 600)
    line(48, 421, 952, 421)
    for r in range(-4, 5):
        x, y = 500+101*r, 421-hist[r]
        col = blue if r % 3 == 0 else teal if hist[r] else gold
        if hist[r]:
            rect(x-32, y, 64, hist[r], col, 3)
        else:
            line(x-32, y, x+32, y, gold, 3)
        center(x, y-14, hist[r], 19, col, 700)
        center(x, 458, str(r).replace('-', '−'), 20, col, 700)
    finish(35, 'Each single cube takes the values −1, 0 and 1 three times apiece. The nine bars count all 729 triples.')


def shell_count(B, m, r=1):
    """Count three coordinates congruent to r modulo m in the dyadic shell."""
    def side(h):
        return (h-r)//m-(-h-1-r)//m
    return side(B)**3-side(B//2)**3


def shell():
    head(36, 'Seven sites in one residue class at height eight',
         'Take N = 3 and 4 < max(|x|, |y|, |z|) ≤ 8. Each coordinate is 1 modulo 9, so it is −8 or 1.',
         'The two slices show all eight possible triples with each coordinate minus eight or one. '
         'Only the triple with all three entries equal to one has cube sum 3. It lies below this shell.')
    B = 8
    coords = [n for n in range(-B, B+1) if n % 9 == 1]
    require(coords == [-8, 1])
    legal = [t for t in product(range(-B, B+1), repeat=3)
             if max(map(abs, t)) > B//2 and (sum(n**3 for n in t)-3) % 9 == 0]
    require(len(legal) == shell_count(B, 3) == 189 and shell_count(B, 9) == 7)
    count = 0
    for side, z in enumerate(coords):
        left = 40+475*side
        rect(left, 151, 445, 38, pale if side else mint, 4)
        center(left+222, 177, 'z = '+str(z).replace('-', '−'), 19, blue if side else teal, 700)
        for i, x in enumerate(coords):
            cx = left+149+193*i
            center(cx, 219, 'x = '+str(x).replace('-', '−'), 16, grey, 650)
            for j, y in enumerate(coords):
                cy = 275+95*j
                if i == 0:
                    right(left+48, cy+5, 'y = '+str(y).replace('-', '−'), 15, grey, 650)
                value = x**3+y**3+z**3
                kept = (x, y, z) in legal
                require(kept == (value != 3))
                count += int(kept)
                rect(cx-91, cy-40, 182, 80, ('#E8EEEE' if kept else sand), 6)
                center(cx, cy-1, str(value).replace('-', '−'), 24, navy if kept else gold, 700)
                center(cx, cy+24, 'in shell' if kept else 'height 1', 16, grey if kept else gold, 600)
    require(count == 7)
    center(500, 459, 'Each cell gives x³ + y³ + z³. All eight sums are 3 modulo 9.', 19, navy, 650)
    finish(36, 'Across all 27 admissible residue triples for N = 3 the shell contains 189 sites.')


def surface(q):
    return [(x, y, z) for x, y, z in product(range(q), repeat=3)
            if (x**3+y**3+z**3-3) % q == 0]


def surface_counts():
    head(37, 'The cubic surface over eight prime fields',
         'For N = 3 count triples solving x³ + y³ + z³ = 3 modulo q. The bars measure the signed difference from q².',
         'For 5, 11, 17 and 23 the counts are exactly q squared. For 7, 13, 19 and 31 '
         'the counts are respectively 22, 34, 64 and 97 below q squared.')
    qs = [5, 7, 11, 13, 17, 19, 23, 31]
    sizes = [len(surface(q)) for q in qs]
    require(sizes == [25, 27, 121, 135, 289, 297, 529, 864])
    for cx, label in ((71, 'q'), (177, 'q mod 3'), (307, 'Count'), (416, 'q²')):
        center(cx, 168, label, 16, grey, 700)
    center(709, 168, 'Count minus q²', 16, grey, 700)
    for i, (q, n) in enumerate(zip(qs, sizes)):
        y = 203+37*i
        gap = n-q*q
        require(prime(q) and (gap == 0) == (q % 3 == 2))
        col = teal if gap == 0 else blue
        if i % 2 == 0:
            rect(40, y-16, 431, 32, '#E8EEEE', 4)
        center(71, y+6, q, 18, navy, 700)
        center(177, y+6, q % 3, 17, col, 700)
        right(333, y+6, n, 18, navy, 650)
        right(437, y+6, q*q, 18, grey, 600)
        if gap:
            rect(896+3.8*gap, y-9, -3.8*gap, 18, col, 4)
            right(885+3.8*gap, y+6, f'−{-gap}', 17, col, 650)
        else:
            dot(896, y, 6, teal)
            text(919, y+6, 0, 17, teal, 650)
    line(896, 183, 896, 481, grey, 1)
    finish(37, 'When q = 2 modulo 3, cubing permutes the field. For each pair (x, y) exactly one z works.')


def translated_pairs():
    head(38, 'How many points can two translates share?',
         'For q = 13 and N = 3 compare the surface with each of its 2,196 nonzero translations.',
         'There are 135 surface points. The numbers of displacements with 3, 6, 7, 9, 12, 15 or 27 shared '
         'points are 54, 432, 810, 486, 378, 18 and 18. The maximum is 27.')
    q = 13
    points = surface(q)
    differences = Counter(tuple((v-u) % q for u, v in zip(a, b))
                          for a in points for b in points if a != b)
    hist = Counter(differences[h] for h in product(range(q), repeat=3) if any(h))
    require(hist == {3: 54, 6: 432, 7: 810, 9: 486, 12: 378, 15: 18, 27: 18})
    require(sum(hist.values()) == q**3-1 == 2196 and max(hist) < 12*q)
    require(sum(n*f for n, f in hist.items()) == 135*134 and differences[0, 0, 2] == 27)
    center(111, 170, 'Points shared', 16, grey, 650)
    center(410, 170, 'Number of translations', 16, grey, 650)
    for i, (n, freq) in enumerate(sorted(hist.items())):
        y = 207+41*i
        col = teal if n == 7 else blue
        center(111, y+6, n, 19, navy, 700)
        rect(205, y-11, 325, 22, '#E8EEEE', 4)
        rect(205, y-11, 325*freq/810, 22, col, 3)
        right(590, y+6, freq, 18, col, 650)
    line(623, 157, 623, 472)
    center(797, 187, 'LARGEST OVERLAP', 15, grey, 700)
    center(797, 235, '27 points', 26, blue, 700)
    center(797, 271, 'One shift is (0, 0, 2).', 18, navy, 600)
    line(658, 308, 940, 308)
    center(797, 350, 'TOTAL OVERLAP', 15, grey, 700)
    center(797, 400, '135 × 134', 24, navy, 700)
    center(797, 442, '18,090 ordered pairs', 18, teal, 650)
    finish(38, 'The unshifted surface has 135 points. Every ordered pair of distinct points gives one nonzero translation.')


def scales():
    head(39, 'One prime at each height',
         'For B = 1, 2, 4, … choose the first prime above 4B³. Each dot lies inside its own band from 4B³ to 8B³.',
         'On a base-two logarithmic scale the allowed bands have width one and their left endpoints '
         'are three units apart. The selected primes run from 5 through 8388617.')
    center(66, 166, 'B', 16, grey, 700)
    right(223, 166, 'Prime', 16, grey, 700)
    center(561, 166, 'Selected prime on a base-two log scale', 16, grey, 700)
    right(956, 166, 'Sites', 16, grey, 700)
    x = lambda v: 258+23.5*v
    prev = 0
    for i in range(8):
        B = 1 << i
        lo, hi = 4*B**3, 8*B**3
        q = next(a for a in range(lo+1, hi) if prime(a))
        sites = shell_count(B, 9)
        require(q == [5, 37, 257, 2053, 16411, 131101, 1048583, 8388617][i])
        require(sites == [1, 0, 0, 7, 19, 316, 3032, 21014][i])
        require(prev < lo < q < hi)
        prev = hi
        y = 201+34*i
        center(66, y+6, B, 17, navy, 650)
        right(223, y+6, f'{q:,}', 17, navy, 600)
        right(956, y+6, f'{sites:,}', 17, teal if sites else grey, 600)
        line(x(0), y, x(24), y, rule)
        rect(x(log2(lo)), y-10, x(log2(hi))-x(log2(lo)), 20, mint, 3)
        line(x(log2(lo)), y-10, x(log2(lo)), y+10, teal, 1.4)
        line(x(log2(hi)), y-10, x(log2(hi)), y+10, teal, 1.4)
        dot(x(log2(q)), y, 5.3, blue)
    for v in range(0, 25, 3):
        center(x(v), 477, v, 15, grey, 600)
    finish(39, 'Sites count triples in the shell with coordinates 1 modulo 9. Distinct primes give independent Haar coordinates.')


def field_count_one(q):
    """Count triples with sum 1 modulo q by a carry-free convolution."""
    from struct import pack, unpack
    cubes = [0]*q
    for x in range(q):
        cubes[x**3 % q] += 1
    # In the square, each coefficient is at most 3 * sum(cubes) = 3q.
    require(max(cubes) <= 3 and 3*q < 2**32)
    polynomial = int.from_bytes(pack(f'<{q}I', *cubes), 'little')
    coeffs = unpack(f'<{2*q}I', (polynomial**2).to_bytes(8*q, 'little'))
    require(sum(coeffs) == q*q)
    return sum((coeffs[(1-i) % q]+coeffs[(1-i) % q+q])*u for i, u in enumerate(cubes))


def excess():
    head(40, 'Three times the height',
         'For N = 1 use all legal classes modulo 9. At B ≥ 4 each integer t in (B/2, B] gives six orders of (1, t, −t).',
         'At B equal to 4, 8, 16 and 32 these six permutations give 12, 24, 48 and 96 solutions. '
         'At B equal to 16 there are twelve additional solutions. The four additive Haar means are below one.')
    values = (4, 8, 16, 32)
    for x, label in ((67, 'B'), (189, 'Sites'), (345, 'Haar mean'), (499, '3B'), (620, 'Actual')):
        center(x, 169, label, 16, grey, 700)
    for i, B in enumerate(values):
        q = next(q for q in range(4*B**3+1, 8*B**3) if prime(q))
        legal, actual, guaranteed = 0, 0, 0
        for triple in product(range(-B, B+1), repeat=3):
            t = max(map(abs, triple))
            if t <= B//2:
                continue
            n = sum(v**3 for v in triple)
            legal += (n-1) % 9 == 0
            actual += n == 1
            if set(triple) == {1, t, -t}:
                require(n == 1)
                guaranteed += 1
        require(guaranteed == 3*B and legal == [132, 936, 6888, 53064][i])
        require(actual == [12, 24, 60, 96][i])
        count = field_count_one(q)
        require(count == [66049, 4227210, 269419131, 17188258086][i])
        mean = F(legal*count, q**3)
        require(0 < mean < 1)
        y = 216+69*i
        center(67, y+7, B, 20, navy, 700)
        right(221, y+7, f'{legal:,}', 19, navy, 600)
        right(398, y+7, f'{float(mean):.6f}', 19, blue, 650)
        center(499, y+7, guaranteed, 20, teal, 700)
        center(620, y+7, actual, 20, gold if guaranteed < actual else navy, 700)
        rect(692, y-12, 268, 24, '#E8EEEE', 3)
        w = 268/96
        rect(692, y-12, w*guaranteed, 24, teal, 3)
        if actual > guaranteed:
            rect(692+w*guaranteed, y-12, w*(actual-guaranteed), 24, gold, 3)
    rect(693, 155, 16, 16, teal, 3)
    text(718, 169, 'Six orders', 16, navy, 650)
    rect(831, 155, 16, 16, gold, 3)
    text(856, 169, 'Extra hits', 16, navy, 650)
    center(500, 476, 'At B = 16 the 48 guaranteed solutions are joined by 12 others.', 18, navy, 650)
    finish(40, 'The mean uses one additive shift modulo the selected prime, with the residues modulo 9 held fixed.')


if __name__ == '__main__':
    mirrors()
    frequencies()
    reflected_copies()
    input_menus()
    signed_classes()
    shell()
    surface_counts()
    translated_pairs()
    scales()
    excess()
    print('CH25 V | Ten figures verified for divisor mirrors, input residues, signed cubes and height shells.')
