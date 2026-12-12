#!/usr/bin/env python3
"""CH04. Run python3 -B Certificates/ch04_spectra.py.

All energies include the constant mode when present and are multiplied by W².
An array c denotes sum c[t] zeta_N^t. To test its vanishing, for each prime
p|N apply pI minus the sum of the p shifts by multiples of N/p. On the finite
Fourier transform this kills indices divisible by p and multiplies the rest
by p. The final zero vector therefore certifies vanishing at every primitive
root, including zeta_N. Integer coefficients ensure these values are conjugate.
There are no floating point comparisons.
"""
from collections import Counter
from functools import lru_cache
from math import gcd


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


@lru_cache(None)
def prime_factors(n):
    factors = []
    p = 2
    while n > 1:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return factors


def same(a, b):
    if a == b:
        return True
    require(len(a) == len(b), 'root orders')
    diff = [u-v for u, v in zip(a, b)]
    n = len(diff)
    for p in prime_factors(n):
        step = n//p
        sums = [sum(diff[i::step]) for i in range(step)]
        diff = [p*x - sums[i % step] for i, x in enumerate(diff)]
    return not any(diff)


def scalar(n, x):
    return [x] + [0]*(n-1)


def add(vectors):
    return list(map(sum, zip(*vectors)))


def times(c, v):
    return [c*x for x in v]


def product(a, b):
    n = len(a)
    out = [0]*n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[(i+j) % n] += x*y
    return out


def masses(data, n):
    counts = Counter()
    for x, w in data:
        counts[x % n] += w
    return counts


def energy(data, n, k):
    """Direct Fourier sum times its conjugate, with phases collected first."""
    terms = masses(((k*x, w) for x, w in data), n)
    result = [0]*n
    for i, a in terms.items():
        for j, b in terms.items():
            result[(i-j) % n] += a*b
    return result


@lru_cache(4096)
def packet(n, k, length):
    """|sum_{0<=i<length} zeta_N^(k*i)|² by triangular lag counts."""
    out = scalar(n, length)
    for d in range(1, length):
        out[(k*d) % n] += length-d
        out[(-k*d) % n] += length-d
    return out


def census(data, n):
    return n*sum(w*w for w in masses(data, n).values())


def fibre_row(data, D, r, h):
    """Raw row from the r fibres, and the sharp upper-bound witness."""
    n = D*r
    fibres = [[] for _ in range(r)]
    for x, w in data:
        if w:
            fibres[x % r].append((x, w))
    row, bound, aligned = [0]*n, 0, True
    for fibre in fibres:
        bound += r*sum(w for _, w in fibre)**2
        for x, a in fibre:
            for y, b in fibre:
                k = r*h*(x-y) % n
                row[k] += r*a*b
                aligned &= k == 0
    # The gap is sum_{k>0} row[k]*(1-cos(2*pi*k/n)). Every term is
    # nonnegative and strictly positive when its coefficient is positive.
    require(min(row) >= 0 and sum(row) == bound, D, r, h, 'gap')
    require(same(row, scalar(n, bound)) == aligned, D, r, h, 'equality')
    return row


def verify(data, D, r, progression=None):
    """Verify all CRT rows, the original marginal and the full refinement."""
    n, W = D*r, sum(w for _, w in data)
    require(gcd(D, r) == 1 and W > 0 and all(w >= 0 for _, w in data), D, r)
    modes = [energy(data, n, k) for k in range(n)]
    old, full = census(data, D), census(data, n)
    require(modes[0] == scalar(n, W*W), 'constant')
    require(same(add(modes[::r]), scalar(n, old)), 'old total', D, r)
    require(same(add(modes), scalar(n, full)), 'full total', D, r)
    new = add(modes[k] for k in range(n) if k % r)
    require(same(new, scalar(n, full-old)), 'increment', D, r)
    rows, seen = [], set()
    for h in range(D):
        indices = [(r*h+D*ell) % n for ell in range(r)]
        seen.update(indices)
        row = add(modes[k] for k in indices)
        rows.append(row)
        require(same(row, fibre_row(data, D, r, h)), 'fibre', D, r, h)
        if progression is None:
            continue
        d, L = progression
        t = r//gcd(d, r)
        M, j = divmod(L, t)
        k = r*h*d*t
        prediction = add((times(r*(t-j), packet(n, k, M)),
                          times(r*j, packet(n, k, M+1))))
        require(same(row, prediction), 'incomplete', D, r, h, d, L)
        cap = r*((t-j)*M*M + j*(M+1)**2)
        require(t*cap == r*(L*L+j*(t-j)), 'sharp correction')
        require(4*j*(t-j) <= t*t, 'uniform correction')
        require(same(row, scalar(n, cap)) == (L <= t or h*d*t % D == 0),
                'sharpness', D, r, h, d, L)
        if t == r and j == 0:
            inherited = packet(n, r*h*d*r, M)
            require(same(row, times(r*r, inherited)), 'scaled')
            for k0 in indices:
                require(same(modes[k0], product(inherited, packet(n, k0*d, r))),
                        'branch factorization', D, r, h, k0, d, L)
    require(len(seen) == n and same(add(rows), scalar(n, full)), D, r, 'cover')
    return rows, modes


def examples():
    # z = zeta_5 + zeta_5^-1, with z²+z=1 and z>0, so 2z+1=sqrt(5).
    z = [0]*15
    z[3] = z[12] = 1
    root5 = add((scalar(15, 1), times(2, z)))
    require(same(product(root5, root5), scalar(15, 5)), 'sqrt(5)')
    for L, R0, old, full in ((6, 36, 40, 90), (8, 66, 70, 120)):
        data = [(x, 1) for x in range(L)]
        rows, modes = verify(data, 5, 3, (1, L))
        require(same(rows[0], scalar(15, R0)), 'constant row', L)
        for h in (1, 2, 3, 4):
            sign = -1 if h in (1, 4) else 1
            require(same(times(2, rows[h]), add((scalar(15, 27), times(9*sign, root5)))),
                    'nonconstant row', L, h)
        require(same(add(modes[::3]), scalar(15, old)), 'old', L)
        require(same(add(modes), scalar(15, full)), 'full', L)
        print(f'5→15 | L={L} denominator={L*L} row0={R0} old={old} full={full} new={full-old}')
    rows, _ = verify([(3*x, 1) for x in range(6)], 5, 3, (3, 6))
    require(same(rows[0], scalar(15, 108)), 'step 3 gives row sum 3 after normalization')
    # A noncoprime refinement. Each purported CRT row visits the even modes.
    data = [(x, 1) for x in range(3)]
    modes = [energy(data, 4, k) for k in range(4)]
    require(all(same(v, scalar(4, c)) for v, c in zip(modes, (9, 1, 1, 1))), '2→4')
    duplicated = add(modes[(2*h + 2*ell) % 4] for h in range(2) for ell in range(2))
    require(same(duplicated, scalar(4, 20)) and census(data, 4) == 12, 'duplicated rows')


def cascade(data, D, r, s):
    """Direct rs extension versus r then s, and versus s then r."""
    require(gcd(r, s) == 1 and gcd(D, r*s) == 1, 'pairwise CRT')
    n = D*r*s
    direct, modes = verify(data, D, r*s)
    for a, b in ((r, s), (s, r)):
        for h in range(D):
            staged, labels = [], set()
            for u in range(a):
                q = (a*h + D*u) % (D*a)
                children = []
                for v in range(b):
                    label = (b*u + a*v) % (a*b)
                    labels.add(label)
                    k = (b*q + D*a*v) % n
                    require(k == (a*b*h + D*label) % n, 'CRT labels')
                    children.append(modes[k])
                merged = fibre_row(data, D*a, b, q)
                require(same(add(children), merged), 'second split', a, b, h, u)
                staged.append(merged)
            require(len(labels) == a*b and same(add(staged), direct[h]), 'cascade', h)


def main():
    examples()
    counts = Counter()
    for D, r in ((1, 3), (2, 3), (3, 2), (3, 4), (4, 3), (5, 3),
                 (5, 4), (6, 5), (7, 3), (8, 3), (9, 2), (5, 6)):
        for L in range(1, 2*D*r+2):
            for d in sorted({-2, 0, 1, 2, r, D}):
                data = [(-7 + d*i, 1) for i in range(L)]
                verify(data, D, r, (d, L))
                counts['rows'] += D
                if d == 1:
                    counts['incomplete' if L % r else 'scaled'] += 1
                else:
                    counts['progressions'] += 1
                    counts['nonunit'] += int(gcd(d, r) > 1)
        for i in range(16):
            data = [((i+1)*j*j - 9, (i+3*j) % 7) for j in range(-5, 6)]
            verify(data, D, r)
            counts['weighted'] += 1
            counts['rows'] += D
    for D, r, s in ((5, 2, 3), (7, 3, 2), (4, 3, 5), (3, 4, 5)):
        for L in (1, r*s-1, r*s, r*s+1, 2*r*s, D*r*s+1):
            cascade([(i-5, 1) for i in range(L)], D, r, s)
            counts['cascades'] += 1
        cascade([(j*j-11, j % 4) for j in range(18)], D, r, s)
        counts['cascades'] += 1
    print('PASS | exact spectral checks', dict(counts))


if __name__ == '__main__':
    main()
