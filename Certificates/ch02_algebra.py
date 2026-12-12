#!/usr/bin/env python3
"""Finite checks for Chapter 2. Run python3 -B Certificates/ch02_algebra.py.

A bit names a complete prime-power axis. Its position is retained when
reducing to a divisor, even if its modulus becomes 1. This keeps the same
Walsh denominator H = 2^k at every level. All tests are exact.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, lcm, prod


MODULI = (1, 2, 3, 4, 6, 8, 9, 12, 15, 30, 36, 60, 72, 90, 105, 210)


def require(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def factors(n):
    p = 2
    while n > 1:
        power = 0
        while n % p == 0:
            power += 1
            n //= p
        if power:
            yield p, power
        p += 1


def lattice(n, exponents, divisors):
    """Distinguish elementary cubes from arbitrary order intervals."""
    coordinates = {d: dict(factors(d)) for d in divisors}
    intervals = cubes = faces = 0
    for a in divisors:
        # The complementary product n/a need not be a lattice complement.
        b = n // a
        matches = [z for z in divisors if gcd(a, z) == 1 and lcm(a, z) == n]
        require(matches == ([b] if gcd(a, b) == 1 else []), n, a, 'complement')
        pairs = {(x % a, x % b) for x in range(n)}
        require(len(pairs) == lcm(a, b), n, a, 'address count')
        require(all((i-j) % gcd(a, b) == 0 for i, j in pairs), n, a, 'overlap')
        for d in divisors:
            require(n // gcd(a, d) == lcm(n // a, n // d), n, a, d, 'dual meet')
            require(n // lcm(a, d) == gcd(n // a, n // d), n, a, d, 'dual join')
            if d % a:
                continue
            intervals += 1
            window = {x for x in divisors if x % a == 0 and d % x == 0}
            gaps = [coordinates[d].get(p, 0) - coordinates[a].get(p, 0)
                    for p, _ in exponents]
            require(len(window) == prod(g + 1 for g in gaps), n, a, d, 'grid')
            corners = {a*z for z in unitary_divisors(d // a)}
            require(corners <= window and len(corners) == 2**sum(g > 0 for g in gaps),
                    n, a, d, 'corner cube')
            require((corners == window) == all(g <= 1 for g in gaps),
                    n, a, d, 'elementary interval')
            if corners == window:
                cubes += 1
                nested = [(u, v) for u, v in product(window, repeat=2) if v % u == 0]
                require(len(nested) == 3**sum(gaps), n, a, d, 'subfaces')
                faces += len(nested)
    require(intervals == prod((e+1)*(e+2)//2 for p, e in exponents), n, 'intervals')
    require(cubes == prod(2*e+1 for p, e in exponents), n, 'elementary cubes')
    return intervals, cubes, faces


def unitary_divisors(n):
    return [d for d in range(1, n+1) if n % d == 0 and gcd(d, n // d) == 1]


def idempotents(axes):
    n = prod(axes)
    return tuple(((n // a)*pow(n // a, -1, a)) % n for a in axes)


@lru_cache(None)
def mirrors(axes, c):
    n = prod(axes)
    e = idempotents(axes)
    selected = [sum(z for i, z in enumerate(e) if s >> i & 1)
                for s in range(1 << len(e))]
    return tuple(tuple((x + b*(c-2*x)) % n for x in range(n)) for b in selected)


def algebra(axes, c):
    n = prod(axes)
    e = idempotents(axes)
    require(sum(e) % n == 1 % n, n, 'successor')
    for i, z in enumerate(e):
        require(n // gcd(z, n) == axes[i], n, i, 'order')
        for j, w in enumerate(e):
            require(z % axes[j] == int(i == j), n, i, j, 'coordinates')
            require(z*w % n == (z if i == j else 0), n, i, j, 'orthogonality')
    maps = mirrors(axes, c)
    require(len(set(maps)) == 2**sum(a > 2 or c % 2 for a in axes), n, c, 'kernel')
    signed = set()
    for s, r in enumerate(maps):
        q = prod(a for i, a in enumerate(axes) if s >> i & 1)
        for x, y in enumerate(r):
            require((y+x-c) % q == (y-x) % (n // q) == 0, n, s, x, 'mirror')
        slope = (r[1 % n]-r[0]) % n
        # Compose R_s, translation by 1, R_s, and compare with signed translation.
        require(all(r[(r[x]+1) % n] == (x+slope) % n for x in range(n)),
                n, s, c, 'conjugacy')
        for i, a in enumerate(axes):
            require(slope % a == (-1 if s >> i & 1 else 1) % a, n, s, i, 'sign')
        for t, u in enumerate(maps):
            require(tuple(r[y] for y in u) == maps[s ^ t], n, s, t, 'composition')
        signed.update((slope, (r[0]+h) % n) for h in range(n))
    require(len(signed) == n * 2**sum(a > 2 for a in axes), n, c, 'group order')
    return len(maps)**2


def sign(a, s):
    return (-1)**((a & s).bit_count())


def walsh(f, maps):
    # Numerator only. Since each map is an involution, its pullback also
    # computes the pushforward on counts.
    indices = range(len(maps))
    images = [tuple(f[x] for x in r) for r in maps]
    return [tuple(sum(sign(a, s)*v for s, v in enumerate(column))
                  for column in zip(*images)) for a in indices]


def square(f):
    return sum(x*x for x in f)


def projected(f, d):
    return tuple(sum(f[x::d]) for x in range(d))


def conditional_ranks(axes, c, divisors):
    """Use traces on each quotient and subtract all proper divisor ranks."""
    h = 1 << len(axes)
    ranks = {}
    for d in divisors:
        sub = tuple(gcd(x, d) for x in axes)
        fixed = [sum(j == x for j, x in enumerate(r)) for r in mirrors(sub, c)]
        total = 0
        for a in range(h):
            trace = sum(sign(a, s)*count for s, count in enumerate(fixed))
            proper = sum(ranks[b, a] for b in divisors if b < d and d % b == 0)
            rank = 1
            for i, m in enumerate(sub):
                if m <= 2:
                    rank *= int((a >> i & 1) == (c % 2 if m == 2 else 0))
                else:
                    rank *= sum(gcd(k, m) == 1 for k in range(m)) // 2
            require(trace == h*(rank+proper), axes, c, d, a, 'parity rank')
            ranks[d, a] = rank
            total += rank
        require(total == sum(gcd(j, d) == 1 for j in range(d)), d, 'conductor rank')
    return ranks


def decomposition(f, axes, c, divisors, ranks):
    n = len(f)
    # Keep every mixed difference separately, then test the Peano expansion.
    differences = [f]
    for z in idempotents(axes):
        differences += [tuple(v[(x+z) % n]-v[x] for x in range(n)) for v in differences]
    require(tuple(map(sum, zip(*differences))) == f[1:] + f[:1], n, 'Peano expansion')
    maps = mirrors(axes, c)
    h = len(maps)
    parts = walsh(f, maps)
    norms = list(map(square, parts))
    require(tuple(map(sum, zip(*parts))) == tuple(h*x for x in f), n, 'reconstruct')
    require(sum(norms) == h*h*square(f), n, 'Parseval')
    for a, part in enumerate(parts):
        for b in range(a):
            require(sum(x*y for x, y in zip(part, parts[b])) == 0, n, a, b, 'orthogonal')
    defects = []
    for s, r in enumerate(maps):
        defect = square(f[y]-f[x] for x, y in enumerate(r))
        defects.append(defect)
        odd = sum(v for a, v in enumerate(norms) if sign(a, s) == -1)
        require(defect*h*h == 4*odd, n, c, s, 'signed defect')
        for a, part in enumerate(parts):
            parity = sign(a, s)
            require(all(part[y] == parity*part[x] for x, y in enumerate(r)),
                    n, c, a, s, 'eigenvector')
    for a in range(1, h):
        transform = sum(sign(a, s)*v for s, v in enumerate(defects))
        require(-h*transform == 2*norms[a], n, a, 'defect inversion')
    if not defects[-1]:
        require(all(not v for a, v in enumerate(norms) if a.bit_count() % 2),
                n, c, 'odd parity')
        require(defects == defects[::-1], n, c, 'complementary defects')

    # Sums of the original counts over forgotten axes supply an
    # independent computation of the signed components on each quotient.
    components = {}
    for d in divisors:
        sub = tuple(gcd(m, d) for m in axes)
        reduced = walsh(projected(f, d), mirrors(sub, c))
        for a, coarse in enumerate(reduced):
            require(projected(parts[a], d) == coarse, n, d, a, 'pushforward')
            require(d*square(coarse) <= n*norms[a], n, d, a, 'contraction')
            prior = sum(components[b, a] for b in divisors if b < d and d % b == 0)
            mass = d*square(coarse)-prior
            require(mass >= 0 and (ranks[d, a] or mass == 0), n, d, a, 'support')
            components[d, a] = mass
    require(sum(components.values()) == n*h*h*square(f), n, 'joint energy')
    return components


def legendre(f, axes, c, components):
    maps = mirrors(axes, c)
    weights = [prod(m for i, m in enumerate(axes) if a >> i & 1) for a in range(8)]
    tv = {q: Fraction(sum(abs(f[y]-f[x]) for x, y in enumerate(r)), 2*sum(f))
          for q, r in zip(weights, maps)}
    require(tv == {1: 0, 2: Fraction(1, 2), 3: Fraction(3, 10), 5: Fraction(2, 5),
                   6: Fraction(2, 5), 10: Fraction(3, 10), 15: Fraction(1, 2), 30: 0},
            'Legendre mirror TV', tv)
    # Keys (d, q) give the exact conductor and the product of odd axes.
    energy = {(d, weights[a]): Fraction(v, (len(maps)*sum(f))**2)
              for (d, a), v in components.items() if v}
    require(energy == {(1, 1): 1, (3, 1): Fraction(1, 200), (15, 1): Fraction(9, 200),
                       (6, 6): Fraction(3, 200), (30, 6): Fraction(27, 200),
                       (30, 10): Fraction(9, 40), (15, 15): Fraction(3, 40)},
            'Legendre joint energy', energy)
    require(sum(v for (d, q), v in energy.items() if d % 6 == 0) == Fraction(3, 8),
            'CH01 mixed energy')


def equipartition():
    """Direct vector projections, with common denominator N times 2^k.

    The count f is unnormalized. Its exact d-component is obtained by
    lifting the d-marginal as a fibre average, then subtracting all lower
    divisor components. Successive sums and differences on the individual
    axes split this vector into mirror parities for the current midpoint.
    """
    families = lengths = totals = 0
    for n in (2, 4, 9, 12, 15, 30, 45, 60, 72):
        axes = tuple(p**e for p, e in factors(n))
        divisors = [d for d in range(1, n+1) if n % d == 0]
        h = 1 << len(axes)
        e = idempotents(axes)
        for offset, step in ((0, 1), (6, 1), (-5, 7), (17, -11)):
            require(gcd(step, n) == 1, n, step, 'unit step')
            sums = {(d, a): 0 for d in divisors if d > 1 for a in range(h)}
            f = [0]*n
            for length in range(1, n+1):
                last = offset+(length-1)*step
                f[last % n] += 1
                c = offset+last
                flips = [tuple((x+z*(c-2*x)) % n for x in range(n)) for z in e]
                exact = {}
                for d in divisors:
                    cells = projected(f, d)
                    below = [v for b, v in exact.items() if d % b == 0]
                    exact[d] = tuple(d*cells[x % d]-sum(v[x] for v in below)
                                     for x in range(n))
                    if d == 1:
                        continue
                    parts = [exact[d]]
                    for r in flips:
                        parts = [tuple(v[x]+sgn*v[y] for x, y in enumerate(r))
                                 for sgn in (1, -1) for v in parts]
                    for a, v in enumerate(parts):
                        sums[d, a] += square(v)
                lengths += 1
            for (d, a), total in sums.items():
                active = sum(1 << i for i, m in enumerate(axes) if gcd(d, m) > 1)
                jordan = prod((p*p-1)*p**(2*t-2) for p, t in factors(d))
                target = (Fraction(jordan, 3 * 2**active.bit_count())
                          if not (a & ~active) and a.bit_count() % 2 == 0 else 0)
                observed = Fraction(total, (n*h)**2)
                require(observed == target, n, offset, step, d, a,
                        'all lengths', observed, target)
                totals += 1
            families += 1
    print(f'PASS | {families} progression families, {lengths} lengths, '
          f'{totals} exact all-length conductor-parity sums')


def main():
    intervals = cubes = faces = compositions = arrays = sectors = projections = 0
    for n in MODULI:
        divisors = [d for d in range(1, n+1) if n % d == 0]
        exponents = tuple(factors(n))
        axes = tuple(p**e for p, e in exponents)
        counts = lattice(n, exponents, divisors)
        intervals += counts[0]
        cubes += counts[1]
        faces += counts[2]
        for c in (0, 1, 31):
            compositions += algebra(axes, c)
            ranks = conditional_ranks(axes, c, divisors)
            sectors += len(ranks)
            signed = tuple((x*x+7*x+3) % 17-8 for x in range(n))
            samples = [tuple(int(x == 0) for x in range(n)), signed,
                       tuple((x+1)**2 % 23 for x in range(n)),
                       tuple(signed[x]+signed[(c-x) % n]+16 for x in range(n))]
            if (n, c) == (30, 31):
                samples.append(tuple(int(6 <= x <= 25) for x in range(n)))
            for f in samples:
                result = decomposition(f, axes, c, divisors, ranks)
                arrays += 1
                projections += len(result)
            if (n, c) == (30, 31):
                legendre(samples[-1], axes, c, result)
    print(f'PASS | {len(MODULI)} moduli, {intervals} intervals, {cubes} elementary cubes, '
          f'{faces} nested faces, {compositions} mirror compositions')
    print(f'PASS | {arrays} array tests, {sectors} ranks, {projections} projected sectors, '
          'Legendre TV and conductor-parity energies')
    equipartition()


if __name__ == '__main__':
    main()
