#!/usr/bin/env python3
"""Independent exact checks for the first three chapters of Book I.

Run python3 -B Certificates/book1_contrasts.py from the project directory.
The tests use only integers. They compare conditional tables with the two
zero criteria, solve the two mirror congruences by enumeration, and project
onto a conductor using its Ramanujan sum. The final test reads the two
printed Chapter 3 tables directly, then follows the path starting at 31.
These finite cases supplement the general proofs in the chapters.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODULI = (2, 4, 8, 18, 20, 24, 28, 40, 45, 56, 63, 70, 75, 84, 108, 120, 126)
BLOCKS = 1024


def require(condition, *details):
    if not condition:
        raise ArithmeticError(details)


def independence():
    """CH01.THM003. Conditional independence is an integer cross-product test."""
    checks = 0
    for q in (1, 2, 4, 5, 6, 9, 12):
        # The new factors are coprime to one another. Each may overlap q.
        for r, s in ((4, 9), (3, 8), (2, 7), (5, 6), (3, 2), (5, 7), (4, 5)):
            n = q*r*s
            levels = (q, q*r, q*s, n)
            counts = [Counter() for _ in levels]
            squares = [0]*4
            parent, rows, columns, joint = counts
            for length in range(1, 2*n+1):
                x = 4*q - 1 - (n+1)*length
                for i, d in enumerate(levels):
                    cell = x % d
                    squares[i] += 2*counts[i][cell] + 1
                    counts[i][cell] += 1
                # Multiplication by length squared clears the denominator.
                mixed = (n*squares[3] - q*s*squares[2] - q*r*squares[1] + q*squares[0])
                independent = all(
                    joint[y]*parent[y % q] == rows[y % (q*r)]*columns[y % (q*s)]
                    for y in range(n)
                )
                case = (q, r, s, length)
                require(mixed >= 0 and (mixed == 0) == (length % n == 0), 'energy', case)
                require(independent == (length <= q or length % n == 0), 'information', case)
                checks += 1
    return checks


def address_map(q, r):
    """List the compatible pairs without using CRT coefficients."""
    return {(y % q, y % r): y for y in range(lcm(q, r))}


def shared_digits():
    """CH02.LEM002. Include both incompatible and everywhere-defined maps."""
    checks = 0
    for q, r in product(range(1, 20), repeat=2):
        g = gcd(q, r)
        period = lcm(q, r)
        index = address_map(q, r)
        require(len(index) == period, 'address count', q, r)
        for c in range(-5, 7):
            complete = True
            for x in range(period):
                y = index.get(((c-x) % q, x % r))
                require((y is not None) == ((c-2*x) % g == 0), 'compatibility', q, r, c, x)
                if y is None:
                    complete = False
                else:
                    require(index[((c-y) % q, y % r)] == x, 'involution', q, r, c, x)
                    require(len(range(y, q*r, period)) == g, 'lift count', q, r, c, x)
                checks += 1
            require(complete == (2 % g == 0 and c % g == 0), 'full domain', q, r, c)
    return checks


def defect(v, mirror):
    """Twice the lost mass for any histogram v."""
    return sum(abs(x - v[mirror[j]]) for j, x in enumerate(v))


def changed_weights():
    """CH02.LEM003 and CH02.PROP001. Clear both masses before comparison."""
    checks = sharp = 0
    for q, r in ((2, 3), (3, 2), (3, 4), (2, 5), (5, 2), (4, 3), (5, 6), (7, 4)):
        n = q*r
        index = address_map(q, r)
        for c in range(n):
            left = [index[((c-x) % q, x % r)] for x in range(n)]
            right = [index[(x % q, (c-x) % r)] for x in range(n)]
            for i in range(n):
                weights = [(x*i + x*x + c) % 7 for x in range(n)]
                a = [v+1 for v in weights]
                b = a.copy()
                b[i] += sum(weights)
                # Full midpoint symmetry forces equality of the two partial losses.
                sym = [v + a[(c-j) % n] for j, v in enumerate(a)]
                movable = sum(v for j, v in enumerate(sym) if j != left[j] and j != right[j])
                require(defect(sym, left) == defect(sym, right), 'complements', q, r, c, i)
                require(defect(sym, left) <= 2*movable, 'fixed cells', q, r, c, i)
                wa, wb = sum(a), sum(b)
                u = [x*wb for x in a]
                v = [x*wa for x in b]
                distance = sum(abs(x-y) for x, y in zip(u, v))
                require(abs(defect(u, left)-defect(v, left)) <= 2*distance,
                        'changed weights', q, r, c, i)
                checks += 1
                if i != left[i]:
                    # A uniform pair and a point mass attain the constant two.
                    pair, point = [0]*n, [0]*n
                    pair[i] = pair[left[i]] = 1
                    point[i] = 2
                    distance = sum(abs(x-y) for x, y in zip(pair, point))
                    require(defect(point, left)-defect(pair, left) == 2*distance > 0,
                            'sharp pair', q, r, c, i)
                    sharp += 1
    return checks, sharp


@lru_cache(None)
def divisors(n):
    return tuple(d for d in range(1, n+1) if n % d == 0)


@lru_cache(None)
def primes(n):
    return tuple(p for p in divisors(n) if len(divisors(p)) == 2)


def mobius(n):
    return (-1)**len(primes(n)) if prod(primes(n)) == n else 0


def jordan(n):
    return (n // prod(primes(n)))**2 * prod(p*p-1 for p in primes(n))


def ramanujan(d, t):
    """Sum the primitive characters at t by inclusion and exclusion over periods."""
    return sum(k*mobius(d//k) for k in divisors(gcd(d, t)))


def diamond(q, r, h):
    """Count lattice points directly, including an empty diamond when h = 0."""
    return sum(
        q*abs(i) + r*abs(j) < h and (q*i + r*j-h+1) % 2 == 0
        for i in range(-(h//q), h//q+1) for j in range(-(h//r), h//r+1)
    )


def one_period(n):
    """CH02.THM002–005. Vary origins and signed unit steps with length.

    N times the exact-conductor d projection at y is the sum of c_d(y-x)
    over visits x. This evaluates the projection directly without recovering
    a conductor from the period sums in the chapter. The signed sum over the
    mirror group adds a further factor equal to the number of subsets.
    """
    axes = primes(n)
    subsets = tuple(product((0, 1), repeat=len(axes)))
    # The first divisor m removing every p from n/m is the complete p-power.
    factors = [next(m for m in divisors(n) if (n//m) % p) for p in axes]
    require(prod(factors) == n, 'prime powers', n)
    selected = [prod(f for f, bit in zip(factors, s) if bit) for s in subsets]
    indices = {q: address_map(q, n//q) for q in selected}
    units = [u for u in range(1, n) if gcd(u, n) == 1]
    signs = {a: [(-1)**sum(i*j for i, j in zip(a, s)) for s in subsets] for a in subsets}
    kernels = {d: [ramanujan(d, k) for k in range(d)] for d in divisors(n) if d > 1}
    energy, losses = Counter(), Counter()
    for length in range(1, n+1):
        start = 37*length - 2*length**2 - 1
        step = (-1)**length * units[length % len(units)]
        c = 2*start + step*(length-1)
        visits = [(start + step*t) % n for t in range(length)]
        occupied = set(visits)
        require(len(occupied) == length, 'unit progression', n, length)
        images = [[indices[q][((c-x) % q, x % (n//q))] for x in range(n)] for q in selected]
        h = min(length, n-length)
        for q, mirror in zip(selected, images):
            r = n//q
            loss = sum(mirror[x] not in occupied for x in visits)
            losses[q] += loss
            odd = min(m for m in (q, r) if m % 2)
            vanishes = h <= 1 or min(q, r) == 1 or (min(q, r) == 2 and length % 2 == 1)
            case = (q, r, length)
            require((loss == 0) == vanishes, 'zero loss', case)
            require((loss == h) == (h % 2 == 0 and h <= odd), 'maximal loss', case)
            require((loss == length) == (length % 2 == 0 and length <= odd), 'disjoint', case)
            require(loss % 2 == 0 and loss == h-diamond(q, r, h), 'diamond', case)
        for d, kernel in kernels.items():
            projected = [sum(kernel[(y-x) % d] for x in visits) for y in range(d)]
            reflected = [[projected[x % d] for x in m] for m in images]
            columns = list(zip(*reflected))
            for a, sigma in signs.items():
                values = (sum(s*w for s, w in zip(sigma, col)) for col in columns)
                energy[d, a] += sum(x*x for x in values)
    for q in selected:
        require(6*losses[q] == (q*q-1)*((n//q)**2-1), 'total loss', n, q)
    for d in kernels:
        for a in subsets:
            allowed = sum(a) % 2 == 0 and all(d % p == 0 for p, bit in zip(axes, a) if bit)
            expected = jordan(d)*(n*len(subsets))**2 if allowed else 0
            require(energy[d, a]*3*2**len(primes(d)) == expected, 'parity', n, d, a)
    return len(kernels)*len(subsets)


def printed_tables():
    """Read the actual H values and exponent choices from CH03.LEM004."""
    chapter = (ROOT/'Chapters/CH03.md').read_text(encoding='utf-8')
    section = chapter.split('### CH03.LEM004 ·', 1)[1].split('\n### ', 1)[0]
    rows = []
    for line in section.splitlines():
        if line.startswith('| ') and line.split('|')[1].strip().isdigit():
            rows.append([value.strip() for value in line.strip('|').split('|')])
    require(len(rows) == 18, 'table lengths')
    for j, row in enumerate(rows):
        require(int(row[0]) == 9*(j % 9), 'row index', j)
        require(len(row) == (10 if j < 9 else 4), 'column count', j)
    h = [None if cell == '–' else int(cell) for row in rows[:9] for cell in row[1:]]
    require(all(v is None if i % 3 == 0 else v is not None and v >= 0
                for i, v in enumerate(h)), 'potential domains')
    words = [row[j] for j in range(1, 4) for row in rows[9:]]
    require(all(len(w) == 9 for w in words), 'choice lengths')
    return h, ''.join(words)


def growth():
    """CH03.LEM004 and CH03.THM004. Test the policy and the strict growth bound."""
    h, table = printed_tables()
    choices = {}
    for r, symbol in enumerate(table):
        if r % 3 == 0:
            require(symbol == '.', 'unused residue', r)
            continue
        options = []
        for b in range(1, 7):
            y, remainder = divmod((r << b)-1, 3)
            if remainder == 0 and y % 3 and 2*b + h[y % 81] <= 5 + h[r % 81]:
                options.append(b)
        require(options and min(options) == int(symbol), 'least exponent', r)
        choices[r] = min(options)
    counts = Counter(choices.values())
    require([counts[i] for i in range(1, 7)] == [47, 47, 27, 27, 7, 7], 'policy counts')
    x = 31
    for j in range(1, BLOCKS+1):
        b = choices[x % 243]
        x, remainder = divmod((x << b)-1, 3)
        require(remainder == 0 and x % 3 and x % 2 and x > 1, 'legal block', j)
        # Square x < 2^8 (2^(5/2)/3)^j to avoid logarithms and floating point.
        require(x*x * 9**j < 2**(16 + 5*j), 'growth', j)
        if j == 12:
            require(x == 3851, 'worked example', x)
    return len(choices)


def main():
    info = independence()
    cells = shared_digits()
    pairs, sharp = changed_weights()
    components = sum(one_period(n) for n in MODULI)
    choices = growth()
    require((info, cells, pairs, sharp, components, choices) ==
            (12870, 330144, 2244, 1768, 612, 162), 'test inventory')
    print(f'PASS Book I | {info} energy and independence tests, {cells} shared-axis cells, '
          f'{pairs} weight pairs, {sharp} sharp pairs, {components} conductor/parity totals '
          f'at {len(MODULI)} moduli, {choices} least choices, {BLOCKS} blocks from 31')


if __name__ == '__main__':
    main()
