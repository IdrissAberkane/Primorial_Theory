"""CH06. Every divisor face of 30,030 with rational CCT rows and three sampling rules.

D(empty) = 1 is the envelope convention. Real 24th roots are enclosed by
integer bisection. The calibration 30 is specific to these 64 rows.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt, prod

AXES = (2, 3, 5, 7, 11, 13)
N = prod(AXES)
DEN = 10**12


def check(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def primes_through(top):
    return [q for q in range(2, top + 1) if all(q % t for t in range(2, isqrt(q) + 1))]


def discrepancy(row):
    """Two independent calculations, including one-sided limits at ties."""
    if not row:
        return Q(1)
    k = len(row)
    x = sorted(row)
    cdf = max(Q(j+1, k) - u for j, u in enumerate(x)) - min(
        Q(j, k) - u for j, u in enumerate(x))
    # Largest surplus on a circular sector enclosing consecutive observations.
    # A deficit on an interval is the surplus on the complementary sector.
    y = x + [u + 1 for u in x]
    arc = max(Q(r + 1, k) - (y[i + r] - x[i]) for i in range(k) for r in range(k))
    check(arc == cdf and 0 <= arc <= 1, row, arc, cdf)
    return cdf


@lru_cache(maxsize=None)
def root24(x):
    """Closed rational enclosure of width at most 10^(-12)."""
    check(x > 0)
    lo, hi = 0, DEN
    target = x.numerator * DEN**24
    while hi**24 * x.denominator < target:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**24 * x.denominator < target:
            lo = mid
        else:
            hi = mid
    L, U = Q(lo, DEN), Q(hi, DEN)
    check(L**24 <= x <= U**24)
    return (U if U**24 == x else L), U


def independent(q):
    return Q(1 + q % 3, 4)


def chance(mode, q, d):
    if mode == 'uniform':
        return Q(1, 2)
    if mode == 'independent':
        return independent(q)
    return independent(q) + (1 - independent(q)) * Q((d + q) % 5, 5)


def rule(mode, d0, F):
    """Evaluate every labelled path. Probabilities use the preceding product."""
    out = {}
    for bits in product((0, 1), repeat=len(F)):
        w, d = Q(1), d0
        for bit, q in zip(bits, F):
            p = chance(mode, q, d)
            check(0 <= p <= 1)
            w *= p if bit else 1 - p
            if bit:
                d *= q
        check(d not in out)
        out[d] = w
    check(sum(out.values()) == 1)
    return out


def lower_probability(mode, q):
    return Q(1, 2) if mode == 'uniform' else independent(q)


def product_bound(mode, d0, F, t, side):
    # For moments 24 and 48 all endpoints are rational and exact.
    def power(x):
        return x**(t // 24) if t % 24 == 0 else root24(x)[side]**t
    ans = power(Q(30, d0))
    for q in F:
        p = lower_probability(mode, q)
        ans *= 1 - p + p * power(Q(1, q))
    return ans


def lower_bound(mode, d0, F, t):
    # The size of one empirical jump gives D(d) >= d^(-1/2).
    # Larger inclusion probabilities give a smaller lower envelope.
    def power(x):
        return x**(t // 2) if t % 2 == 0 else root24(x)[0]**12
    ans = power(Q(1, d0))
    for q in F:
        p = lower_probability(mode, q)
        if mode == 'adaptive':
            p += (1 - p) * Q(4,5)
        ans *= 1 - p + p * power(Q(1, q))
    return ans


def main():
    divisors = [d for d in range(1, N+1) if N % d == 0]
    primes = primes_through(isqrt(N))
    D = {}
    for d in divisors:
        # Distinct primes in N imply no vertex equals a prime square.
        strict = [Q(d % q, q) for q in primes if q*q < d]
        inclusive = [Q(d % q, q) for q in primes if q*q <= d]
        check(strict == inclusive)
        D[d] = discrepancy(inclusive)
        check(d * D[d]**2 >= 1)
    check(len(divisors) == 2**len(AXES) and N == 30030)
    check([d for d in divisors if not any(q*q <= d for q in primes)] == [1, 2, 3])
    check(max(d*D[d]**24 for d in divisors) == 30)
    check([d for d in divisors if d*D[d]**24 == 30] == [30])
    check((D[5], D[10], D[15], D[30]) == (1, Q(2,3), Q(1,2), 1))
    check(sum(D[d] for d in (5,10,15,30))/4 == Q(19,24))
    check(sum(D[d] for d in (5,10,15,30,35,70,105,210))/8 == Q(469,624))
    average = sum(D.values()) / len(D)
    check(average == Q(104243637623372814517, 187630883775861926400))
    totals = dict(faces=0, incidences=0, weighted_laws=0, moment_tests=0,
                  tail_tests=0, adaptive_strict=0)
    for choices in product((-1, 0, 1), repeat=len(AXES)):
        d0 = prod(q for q, a in zip(AXES, choices) if a == 1)
        F = tuple(q for q, a in zip(AXES, choices) if a == 0)
        targets = {d for d in divisors if all(
            not a or (d % q == 0) == (a == 1) for q, a in zip(AXES, choices))}
        check(len(targets) == 2**len(F) and min(targets) == d0)
        totals['faces'] += 1
        totals['incidences'] += len(targets)
        for mode in ('uniform', 'independent', 'adaptive'):
            law = rule(mode, d0, F)
            check(law.keys() == targets)
            totals['weighted_laws'] += 1
            for t in (1, 2, 24, 48):
                lo, hi = (product_bound(mode, d0, F, t, side) for side in (0, 1))
                if t % 24 == 0:
                    direct = sum(p * Q(30,d)**(t//24) for d,p in law.items())
                    check(lo == hi and direct <= hi)
                    if mode == 'adaptive':
                        totals['adaptive_strict'] += int(direct < hi)
                    else:
                        check(direct == hi)
                else:
                    L, U = (sum(p * root24(Q(30,d))[side]**t for d,p in law.items())
                            for side in (0, 1))
                    check(L <= hi)
                    if mode != 'adaptive':
                        check(lo <= U)
                observed = sum(w * D[d]**t for d,w in law.items())
                check(lower_bound(mode, d0, F, t) <= observed <= hi, mode, d0, F, t)
                totals['moment_tests'] += 1
                for threshold in (Q(1,2), Q(3,4), Q(1)):
                    exceptional = [d for d in targets if D[d] >= threshold]
                    check(threshold**t * sum(law[d] for d in exceptional) <= observed)
                    check(len(exceptional)*d0*threshold**24 <= 30)
                    totals['tail_tests'] += 1
    check(totals['faces'] == 3**6 and totals['incidences'] == 4**6)
    check(totals['adaptive_strict'] > 0)
    print('EXACT | N=30030, 64 rows, 3 empty, max d D(d)^24 = 30')
    print('EXACT | mean =', average, 'and faces at 5 give 19/24 and 469/624')
    print('PASS | all divisor faces', totals)


if __name__ == '__main__':
    main()
