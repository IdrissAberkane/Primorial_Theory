#!/usr/bin/env python3
"""Additional exact checks for Chapter 2. Run python3 -B Certificates/ch02_structure.py.

Enumerate simultaneous residue constraints, compute signed-affine matrix ranks
over the rationals, compare weighted histograms, and run the actual AC grammar.
Only integer and rational operations are used.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod


def require(test, *case):
    if not test:
        raise ArithmeticError(case)


def shared_digits():
    systems = cells = 0
    for q, r in product(range(1, 13), repeat=2):
        g, h = gcd(q, r), lcm(q, r)
        if g == 1:
            continue
        addresses = defaultdict(list)
        for y in range(q*r):
            addresses[y % q, y % r].append(y)
        for c in range(q):
            image = {}
            for x in range(h):
                hits = addresses[(c-x) % q, x % r]
                require(bool(hits) == ((c-2*x) % g == 0), 'compatibility', q, r, c, x)
                if hits:
                    image[x] = hits[0]
                    require(hits == [hits[0]+j*h for j in range(g)], 'lifts', q, r, c, x)
            b = gcd(2, g)
            expected = 0 if c % b else h//(g//b)
            require(len(image) == expected and all(image[y] == x for x, y in image.items()),
                    'partial involution', q, r, c)
            require((len(image) == h) == (2 % g == c % g == 0), 'totality', q, r, c)
            systems += 1
            cells += h
    return systems, cells


def rational_rank(rows):
    """Integer elimination on flattened permutation matrices, without division."""
    basis = {}
    for row in rows:
        while row:
            key = min(row)
            if key not in basis:
                basis[key] = row
                break
            ref = basis[key]
            a, b = ref[key], row[key]
            row = {j: t for j in row.keys() | ref.keys()
                   if (t := a*row.get(j, 0) - b*ref.get(j, 0))}
    return len(basis)


def frequency_blocks():
    total = ranks = 0
    for axes in ((), (2,), (4,), (8,), (9,), (2, 3), (3, 5), (4, 5), (2, 3, 5), (4, 9)):
        n = prod(axes)
        slopes = [u for u in range(n) if all(u % q in (1, q-1) for q in axes)]
        orbits = {frozenset(j*u % n for u in slopes) for j in range(n)}
        require(sum(map(len, orbits)) == n, 'partition', axes)
        for orbit in orbits:
            require(len({n//gcd(n, j) for j in orbit}) == 1, 'conductor', n, orbit)
        if n == 30:
            require(frozenset((1, 11, 19, 29)) in orbits, 'primitive orbit at 30')
        # The rational rank is also the complex rank of these integer matrices.
        rank = rational_rank({n*x+(u*x+t) % n: 1 for x in range(n)}
                             for u in slopes for t in range(n))
        require(rank == sum(len(orbit)**2 for orbit in orbits), 'block dimension', n, rank)
        total += len(orbits)
        ranks += rank
    return total, ranks


def tv(left, right):
    a, b = sum(left), sum(right)
    return Fraction(sum(abs(b*x-a*y) for x, y in zip(left, right)), 2*a*b)


def charges(f, q, r, c):
    address = {(x % q, x % r): x for x in range(q*r)}
    return [f[address[(c-x) % q, x % r]]-v for x, v in enumerate(f)]


def defect(f, q, r, c):
    return Fraction(sum(map(abs, charges(f, q, r, c))), 2*sum(f))


def weighted():
    laws = lifts = partial = 0
    for q, r in ((2, 9), (3, 10), (4, 9), (5, 12), (7, 8), (9, 10)):
        n = q*r
        for c in range(n):
            # Zero out an entire reflected row pair in some samples.
            raw = [(x*x+7*x+1) % 13 if c % 2 or x % q not in (0, c % q) else 0
                   for x in range(n)]
            symmetric = [v+raw[(c-x) % n] for x, v in enumerate(raw)]
            if not sum(symmetric):
                continue
            # A row-dependent rotation keeps the first marginal unchanged.
            rotated = [symmetric[(x + q*(x % q)**2) % n] for x in range(n)]
            for f in (symmetric, rotated):
                rows = [[0]*r for _ in range(q)]
                for x, w in enumerate(f):
                    rows[x % q][x % r] = w
                conditional = 0
                for a, row in enumerate(rows):
                    partner = rows[(c-a) % q]
                    require(sum(row) == sum(partner), 'marginal', q, r, c)
                    if sum(row):
                        conditional += Fraction(sum(row), sum(f))*tv(row, partner)
                delta = defect(f, q, r, c)
                require(delta == conditional, 'conditional defect', q, r, c)
                if all(f[x] == f[(c-x) % n] for x in range(n)):
                    free = sum(w for x, w in enumerate(f) if (2*x-c) % q and (2*x-c) % r)
                    require(delta == defect(f, r, q, c) and delta <= Fraction(free, sum(f)),
                            'complement and support', q, r, c)
                else:
                    partial += 1
                fine = charges(f, q, r, c)
                for d in range(1, r):
                    if r % d:
                        continue
                    m = q*d
                    coarse = [sum(f[x::m]) for x in range(m)]
                    gain = sum(min(sum(max(v, 0) for v in fine[x::m]),
                                   sum(max(-v, 0) for v in fine[x::m])) for x in range(m))
                    require(delta-defect(coarse, q, d, c) == Fraction(gain, sum(f)),
                            'held refinement', q, d, r, c)
                    lifts += 1
                laws += 1
    return laws, partial, lifts


def boxes():
    cases = strict = 0
    for q, r in ((2, 3), (3, 2), (3, 10), (4, 9), (5, 6)):
        for lengths in ((3, 2), (5, 4), (2, 3, 4)):
            for steps in product((-3, 0, 1, 2, 5), repeat=len(lengths)):
                c = -14 + sum(d*(h-1) for d, h in zip(steps, lengths))
                f, g = [0]*(q*r), [0]*(q*r)
                for t in product(*(range(h) for h in lengths)):
                    x = (-7 + sum(d*i for d, i in zip(steps, t))) % (q*r)
                    f[x] += 1
                    g[x] += 1 + (2*t[0]+sum(t)) % 5
                bound = 0
                for d, h in zip(steps, lengths):
                    u, v = q//gcd(q, d), r//gcd(r, d)
                    counts = [0]*(u*v)
                    for i in range(h):
                        counts[i % (u*v)] += 1
                    bound += defect(counts, u, v, h-1)
                delta = defect(f, q, r, c)
                require(delta == defect(f, r, q, c) and delta <= min(1, bound),
                        'box', q, r, steps, lengths)
                require(abs(delta-defect(g, q, r, c)) <= 2*tv(f, g),
                        'weight change', q, r, steps, lengths)
                strict += delta < min(1, bound)
                cases += 1
    return cases, strict


def launch_columns():
    """Depths zero through five. Use 27 consecutive output rows per word."""
    rows = 27
    columns = pairs = edges = 0
    for d in range(6):
        modulus = 3**d * rows
        launches = defaultdict(list)
        prefixes = defaultdict(int)
        u = 1
        for t in range(modulus):
            v, w = u, ''
            prefixes[w] += 1
            for _ in range(d):
                if v % 3 == 2:
                    break
                if v % 3 == 0:
                    w, v = w+'A', 2*v//3
                else:
                    w, v = w+'C', (4*v-1)//3
                prefixes[w] += 1
            else:
                launches[w].append((t, (2*v-1) % rows))
            u = (4*u-1) % modulus
        require(u == 1 and len(launches) == 2**d, 'full clock', d)
        for k in range(d+1):
            for prefix in map(''.join, product('AC', repeat=k)):
                require(prefixes[prefix] == 3**(d-k)*rows, 'prefix count', d, prefix)
                face = [w for w in launches if w.startswith(prefix)]
                signs = sum((-1)**w.count('A') for w in face)
                require(len(face) == 2**(d-k) and (d == k or signs == 0), 'face', d, prefix)
        values = {}
        for w, hits in launches.items():
            times, ys = zip(*hits)
            require(times == tuple(range(times[0], modulus, 3**d))
                    and sorted(ys) == list(range(rows)), 'column', w)
            values[w] = ys
            for step in (1, 3, 9):
                jump = step*(-1)**w.count('A')
                require(all((ys[(i+step) % rows]-y-jump) % (3*step) == 0
                            for i, y in enumerate(ys)), 'orientation', w, step)
            columns += 1
        for a, b in combinations(values, 2):
            distance = sum(x != y for x, y in zip(a, b))
            if distance % 2:
                diff = [x-y for x, y in zip(values[a], values[b])]
                require(all(gcd(diff[i]-diff[j], rows) == gcd(i-j, rows)
                            for i, j in combinations(range(rows), 2)), 'isometry', a, b)
                pairs += 1
                edges += distance == 1
    return columns, pairs, edges


if __name__ == '__main__':
    systems, cells = shared_digits()
    blocks, rank = frequency_blocks()
    laws, partial, lifts = weighted()
    cases, strict = boxes()
    columns, pairs, edges = launch_columns()
    print(f'PASS | {systems} overlapping systems, {cells} input cells | '
          f'{blocks} frequency orbits, total matrix rank {rank}')
    print(f'PASS | {laws} weighted laws, {partial} lacking full symmetry, {lifts} held lifts | '
          f'{cases} boxes and weight changes, {strict} strict box bounds')
    print(f'PASS | {columns} AC columns, {pairs} opposite-sign pairs including {edges} edges')
