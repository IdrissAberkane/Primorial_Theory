#!/usr/bin/env python3
"""CH04. Run python3 -B Certificates/ch04_products.py from the project directory.

The exact tests group sine factors by reduced denominator and compare their
signs and squared products with the orientation and valuation formulas.
Separate numerical tests start with the actual Fourier sums on [0,L).
Only these numerical comparisons use a tolerance. No external dependencies.
"""
from cmath import exp
from collections import Counter, defaultdict
from functools import lru_cache
from math import fsum, gcd, pi, prod, sqrt


TOL = 2e-9


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


@lru_cache(None)
def factors(d):
    """Prime factors with multiplicity."""
    for q in range(2, d+1):
        if d % q == 0:
            return (q,) + factors(d//q)
    return ()


def orientation(t, D):
    """Jacobi sign from square residues at the prime factors, including zero."""
    if gcd(t, D) > 1:
        return 0
    return prod(1 if t % q in {a*a % q for a in range(1, q)} else -1
                for q in factors(D))


def half(D, primitive):
    return tuple(h for h in range(1, (D+1)//2) if not primitive or gcd(h, D) == 1)


@lru_cache(None)
def shell_square(d):
    """Product of (2 sin(pi a/d))² over positive primitive a < d/2.

    The full positive half gives d by evaluating (z^d-1)/(z-1) at 1.
    Remove every proper nontrivial denominator before considering d.
    """
    divisors = (b for b in range(3, d, 2) if d % b == 0)
    result, rem = divmod(d, prod(shell_square(b) for b in divisors))
    require(not rem and result > 0, 'denominator recurrence', d)
    return result


@lru_cache(None)
def sine_product(D, primitive, t):
    """Return sign and exact square of Q(t) = product of 2 sin(pi t h/D)."""
    sign = 1
    shells = defaultdict(Counter)
    for h in half(D, primitive):
        turns, a = divmod(t*h, D)
        if not a:
            return 0, 0
        if turns % 2:
            sign *= -1
        g = gcd(a, D)
        shells[D//g][min(a, D-a)//g] += 1
    square = 1
    for d, counts in shells.items():
        # Verify the full multiset, including every individual multiplicity.
        multiplicity = counts[1]
        require(multiplicity > 0 and
                dict(counts) == {a: multiplicity for a in half(d, True)},
                'uneven primitive shell', D, primitive, t, d)
        square *= shell_square(d)**multiplicity
    return sign, square


def observed_product(D, R, M, complete, primitive):
    """Multiply the exact one-mode sine formulas, retaining zero cases.

    S_h uses squared Fourier averages without dividing by the total branch mass.
    For m labels, normalize the product by (2 L²/R)^m if complete and
    (L²/R)^m otherwise. Use Rh directly, as the integer phase shifts cancel.
    """
    def Q(t):
        return sine_product(D, primitive, t % (2*D))

    s, u = Q(R)
    t, v = Q(R*M)
    require(u > 0, 'nonunit step', R, D)
    if complete:
        # Q(2R) (Q(RM)/Q(R))²
        j, w = Q(2*R)
        sign, num, den = j*t*t, w*v*v, u*u
    else:
        # Q(RM) Q(R(M+1))/Q(R)
        j, w = Q(R*(M+1))
        sign, num, den = s*t*j, v*w, u
    square, rem = divmod(num, den)
    require(not rem and (square == 0) == (sign == 0), 'exact quotient', D, R, M)
    return sign, square


def strip_q(n, q):
    """Return the q-part and its coprime complement for a positive input."""
    require(n > 0, 'positive valuation input', n)
    power = 1
    while n % q == 0:
        power *= q
        n //= q
    return power, n


def predicted_product(D, R, M, complete, primitive):
    """Sign and square from the theorem, independent of the sine enumeration."""
    if not primitive:
        if complete:
            sign = orientation(R, D) if gcd(M, D) == 1 else 0
        else:
            sign = orientation(2*R*M*(M+1), D)
        return (sign, D) if sign else (0, 0)

    q, = set(factors(D))
    if M % D == 0 or (not complete and (M+1) % D == 0):
        return 0, 0
    A, b = strip_q(M, q)
    if complete:
        return orientation(R, q), q**(2*A-1)
    B, c = strip_q(M+1, q)
    # A=q^i and B=q^j. At most one of i,j is positive.
    i_plus_j = len(factors(A)) + len(factors(B))
    return orientation(2*R*b*c*(-1)**i_plus_j, q), q**(A+B-1)


def direct_moments(D, R, lengths):
    """Evaluate every extension by its finite sum, without geometric quotients."""
    N = D*R
    roots = [exp(2j*pi*j/N) for j in range(N)]
    frequencies = {h: [(R*h+D*n) % N for n in range(R)] for h in half(D, False)}
    accum = [0j]*N
    for L in range(1, max(lengths)+1):
        for row in frequencies.values():
            for f in row:
                accum[f] += roots[((L-1)*f) % N]
        if L in lengths:
            yield L, {h: fsum(abs(accum[f]/L)**2 * roots[f].imag for f in row)
                      for h, row in frequencies.items()}


def cases():
    tests = defaultdict(set)
    for D in range(3, 30, 2):
        for R in range(2, 10):
            if gcd(D, R) == 1:
                tests[D, R].update(range(1, 5*R))
    for D in (3, 5, 7, 9, 11, 13, 25, 27, 49, 81):
        for R in range(2, 7):
            if gcd(D, R) == 1:
                for M in {*range(min(D, 20)+1), D//3-1, D//3, D-1, D}:
                    tests[D, R].update(L for L in range(M*R, (M+1)*R) if L > 0)
    return tests


def main():
    counts, zeros, shown = Counter(), Counter(), set()
    examples = {(7, 3, 6), (7, 3, 7), (7, 3, 8), (9, 2, 6), (9, 2, 7)}
    worst = 0.0
    for (D, R), lengths in sorted(cases().items()):
        for L, moments in direct_moments(D, R, lengths):
            M, s = divmod(L, R)
            for primitive in (False, True):
                if primitive and len(set(factors(D))) != 1:
                    continue
                label = 'primitive' if primitive else 'full'
                kind = label, 'incomplete' if s else 'complete'
                counts[kind] += 1
                data = D, R, M, s == 0, primitive
                expected = predicted_product(*data)
                exact = observed_product(*data)
                require(expected == exact, 'signed square', D, R, L, label, expected, exact)
                sign, square = expected
                zeros[kind] += int(sign == 0)
                scale = (1 if s else 2)*L*L/R
                measured = prod(scale*moments[h] for h in half(D, primitive))
                # Absolute error for zero, relative error for nonzero results.
                error = abs(measured - sign*sqrt(square))/max(1.0, sqrt(square))
                require(error <= TOL, 'numeric product', D, R, L, label, measured, expected)
                worst = max(worst, error)
                if (D, R, L) in examples:
                    shown.add((D, R, L, label))
                    print(f'D={D} R={R} M={M} L={L} {label} | normalized '
                          f'sign={sign:+d} square={square} measured={measured:+.10f}')
    require(len(shown) == 2*len(examples), 'missing example', shown)
    for key in sorted(counts):
        print(f'EXACT | {key[0]} {key[1]}: {counts[key]} signed squares, {zeros[key]} zero')
    print(f'FLOAT | {sum(counts.values())} normalized products, '
          f'max scaled error {worst:.3g}, tolerance {TOL:g}')
    print('PASS | CH04 signed products')


if __name__ == '__main__':
    main()
