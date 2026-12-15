"""Finite exact checks for the Book II CCT review.

Probe all one-sided sector limits on all prime bands around prime squares.
Compare the two weightings of an interval, then use exponent chains whose
vertices can themselves be prime squares. Check the logarithms in (20)
symbolically. No sampled constant is used to infer an asymptotic estimate.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt, lcm, prod


def check(ok, *case):
    if not ok:
        raise ArithmeticError(case)


def primes(bound):
    return [p for p in range(2, bound + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def row(n, inclusive):
    return [Q(n % p, p) for p in primes(isqrt(n - int(not inclusive)))]


def span(xs):
    """Unnormalized range of the two empirical traces, with multiplicity."""
    k = len(xs)
    trace = [i - k*x for i, x in enumerate(sorted(xs))]
    return max(trace) + 1 - min(trace) if xs else Q(0)


def bands(n, inclusive, counts):
    """An alternate evaluation from actual membership in four sector types.

    For fixed endpoints the bits describe the full prime list. Intersecting
    with a consecutive bit mask gives actual counts even for ties. Between
    observations the error is affine, so the one-sided limits suffice.
    """
    xs = row(n, inclusive)
    k = len(xs)
    grid = lcm(2, *(x.denominator for x in xs))
    ticks = [int(x*grid) for x in xs]
    cuts = sorted({0, grid // 2, grid, *ticks})
    tests = []
    for i, a in enumerate(cuts):
        for b in cuts[i:]:
            for left, right in product((False, True), repeat=2):
                mask = sum(1 << j for j, x in enumerate(ticks)
                           if (a < x or (left and a == x))
                           and (x < b or (right and b == x)))
                tests.append((b-a, mask))
    prefixes = [span(xs[:i]) for i in range(k + 1)]
    maximum = Q(0)
    for i in range(k + 1):
        for j in range(i, k + 1):
            size = j-i
            band = ((1 << size)-1) << i
            width = max(abs(grid*(band & mask).bit_count() - size*length)
                        for length, mask in tests)
            exact = Q(width, grid)
            check(exact == span(xs[i:j]) <= prefixes[j] + prefixes[i],
                  'sector and prefix bounds', n, inclusive, i, j)
            if size:
                centre = sum(xs[i:j])/size
                check(abs(centre - Q(1, 2)) <= exact/size <= 1,
                      'band centre', n, i, j)
            else:
                check(exact == 0, 'empty band')
            maximum = max(maximum, exact)
            counts['bands'] += 1
            counts['sector tests'] += len(tests)
    if k:
        # A singleton has normalized discrepancy 1. In count units its
        # contribution to the error divided by the full row size is 1/k.
        check(1 <= maximum <= k and span(xs[-1:]) == 1, 'singleton', n)
        counts['nonempty rows'] += 1
    return xs


def mixture(rows, weights):
    """Exact mean and discrepancy for a probability mixture of nonempty rows."""
    check(sum(weights) == 1 and all(w >= 0 for w in weights), 'weights')
    mass = Counter()
    for xs, w in zip(rows, weights):
        for x in xs:
            mass[x] += w/len(xs)
    trace, total = [Q(0)], Q(0)
    for x, w in sorted(mass.items()):
        trace.extend((total-x, total+w-x))
        total += w
    check(total == 1, 'total mass')
    centre = sum(x*w for x, w in mass.items())
    defect = max(trace) - min(trace)
    check(centre == sum(w*sum(xs)/len(xs) for xs, w in zip(rows, weights)),
          'mean by rows and by atoms')
    check(abs(centre - Q(1, 2)) <= defect <=
          sum(w*span(xs)/len(xs) for xs, w in zip(rows, weights)),
          'integrated bound')
    return centre, defect


def squares(counts):
    for p in primes(31):
        n = p*p
        samples = []
        for m in (n-1, n, n+1):
            strict, closed = (bands(m, mode, counts) for mode in (False, True))
            check(closed == strict + ([0] if n == m else []), 'prime cutoff', p, m)
            if m == n and strict:
                a, b = span(strict)/len(strict), span(closed)/len(closed)
                check(abs(a-b)*len(closed) <= 1, 'normalized square update', p)
                if p == 7:
                    check((a, b) == (Q(8, 15), Q(1, 3)), '49 discrepancy')
            samples.append((strict, closed))
        counts['square triples'] += 1
        if p == 2:
            check(not samples[0][1] and not samples[1][0], 'empty rows')
            continue
        for mode, rows in enumerate(zip(*samples)):
            k = sum(map(len, rows))
            equal, _ = mixture(rows, [Q(1, 3)]*3)
            pooled, defect = mixture(rows, [Q(len(xs), k) for xs in rows])
            flat = sum(rows, [])
            check(pooled == sum(flat)/k and defect == span(flat)/k, 'pooled', p)
            mixture(rows, [Q(0), Q(2, 7), Q(5, 7)])
            counts['weighted mixtures'] += 3
            if p == 7:
                expected = [(Q(1193, 3780), Q(213, 700), Q(2, 5)),
                            (Q(227, 840), Q(213, 770), Q(5, 11))]
                check((equal, pooled, defect) == expected[mode], '48–50', mode)


def chains(counts):
    """CH06 (33) at t=24 and t=48, with exact integer-power envelopes."""
    axes = (2, 3, 5)
    choices = tuple(product(range(3), repeat=len(axes)))
    laws = ((1, 2, 1), (3, 0, 1), (0, 1, 3), (0, 4, 0))
    for base, inclusive in product((1, 5, 11, 121), (False, True)):
        values = {}
        for exps in choices:
            d = base*prod(q**e for q, e in zip(axes, exps))
            xs = row(d, inclusive)
            disc = span(xs)/len(xs) if xs else Q(1)
            check(1 <= d*disc**2, 'pointwise lower bound', d)
            values[exps] = d, disc
            counts['chain vertices'] += 1
        # Local maximum only. This avoids presuming a universal numerical C.
        cap = max(d*disc**24 for d, disc in values.values())
        for weights in product(laws, repeat=len(axes)):
            prob = {es: prod(Q(w[e], 4) for w, e in zip(weights, es))
                    for es in choices}
            check(sum(prob.values()) == 1, 'chain probability')
            for power in (1, 2):
                bound = prod(sum(Q(w[e], 4*q**(e*power)) for e in range(3))
                             for w, q in zip(weights, axes))/base**power
                direct = sum(prob[es]/d**power for es, (d, _) in values.items())
                actual = sum(prob[es]*disc**(24*power)
                             for es, (_, disc) in values.items())
                check(bound == direct and actual <= cap**power*bound,
                      'factorized moments', base, weights, power)
                counts['chain moments'] += 1


def logarithms():
    """Track powers of X, r, t and log(2X) in the two dual terms of (20)."""
    delta, gamma = Q(7, 82), Q(30, 41)
    outer = (2*delta, 2, 0, 0)
    m = (Q(1, 2), Q(1, 2), -1, 0)
    w = (2*delta, -1, -1, gamma)

    def exponents(a, b):
        return tuple(x+a*y+b*z for x, y, z in zip(outer, m, w))

    first = exponents(-Q(7, 15), Q(11, 30))
    second = exponents(-Q(8, 15), Q(61, 120))
    check(first == (0, Q(7, 5), Q(1, 10), 1-gamma), 'diagonal balance')
    check(second == (-Q(3, 328), Q(49, 40), Q(1, 40), Q(61, 164)),
          'second dual margin')
    # One base logarithm, half the balancing allowance, partial summation,
    # division by the prime count, and a sum over frequency scales.
    check(1 + first[-1]/2 - 1 + 1 + 1 == Q(175, 82), 'final logarithm')


if __name__ == '__main__':
    totals = Counter()
    logarithms()
    squares(totals)
    chains(totals)
    print('PASS | Book II angular sectors, cutoffs, mixtures and moments', dict(totals))
