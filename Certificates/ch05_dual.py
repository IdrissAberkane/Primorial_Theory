#!/usr/bin/env python3
"""CH05. Run python3 -B Certificates/ch05_dual.py from the project directory.

The saddle substitution, derivative recurrence and power budget are tested
over integers and rational numbers. The final diagnostic evaluates two
oscillatory sums in floating point. Its maximum ratios are sample data.
There is no use of floating point in the proof of the asymptotic rate.
"""
from cmath import exp
from fractions import Fraction as Q
from math import ceil, floor, fsum, isfinite, isqrt, log, sqrt, tau


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


def saddles():
    """Take z=√x, b=√a and c=νa², with positive rational z and b."""
    cases = on_saddle = 0
    for v in (1, 2, 7, 11, 43):
        for i in range(1, 20):
            b = Q(i, 2)
            a = b*b
            c = v*a*a
            for j in range(1, 20):
                z = Q(j, 2)
                x = z*z
                u = (x-a)/z
                w = 2*x*z/(x+a)
                # The derivative du/dx is (x+a)/(2x√x).
                require(w*(x+a)/(2*x*z) == 1, 'Jacobian', v, i, j)
                require(c/x+v*x == 2*v*a+v*u*u, 'phase', v, i, j)
                require(v-c/(x*x) == v*(x-a)*(x+a)/(x*x), 'gap', v, i, j)
                t = z/b
                quotient = t*(2*t*t+t+1)/((t*t+1)*(t+1))
                require(w-b == u*quotient, 'amplitude', v, i, j)
                if z == b:
                    require(quotient == 1 and w == b, 'saddle', v, i)
                    on_saddle += 1
                cases += 1
    print(f'EXACT | {cases} phase and amplitude substitutions, {on_saddle} at the saddle')


def derivative_orders():
    """Derive both exponents by repeating the differencing step."""
    best = []
    b, g = Q(1, 2), Q(1)
    for d in range(2, 21):
        # The normalized derivative bound has terms λ^b and W^(−g)λ^(−b).
        require((b, g) == (Q(1, 2**d-2), Q(1, 2**(d-2))), 'recurrence', d)
        # Dual derivative scale M/W^(d−1), common prefactor √(MW).
        m1, w1 = Q(1, 2)+b, Q(1, 2)-(d-1)*b
        m2, w2 = Q(1, 2)-b, Q(1, 2)-g+(d-1)*b
        if d == 5:
            require((m1, w1, m2, w2) ==
                    (Q(8, 15), Q(11, 30), Q(7, 15), Q(61, 120)), 'fifth powers')
        # At Y=X, M=K=X^(1/2), the first term alone restricts δ.
        ceiling = (1-m1)/(4*(1+w1))
        require(ceiling == Q(2**(d-1)-2, 6*2**d-4*d-8), 'ceiling', d)
        best.append((ceiling, d))
        shift = b/(1+b)
        require(shift == (1-shift)*b, 'balanced shifts', d)
        b, g = shift/2, g/2
    require(max(best) == (Q(7, 82), 5) and
            sum(c == Q(7, 82) for c, d in best) == 1, 'peak')
    require(Q(7, 164)-Q(1, 24) == Q(1, 984), 'rate slack')
    print(f'EXACT | {len(best)} derivative orders, maximum leading-term ceiling 7/82 at d=5')


def budgets():
    """All letters in this function are logarithmic exponents in base X."""
    delta = Q(7, 82)
    target = 2-2*delta
    boxes = 0
    capped = 0
    max_short = max_first = max_second = Q(0)
    for s in (1, 2, 4):
        for i in range(7*s+1):
            r = -Q(i, 82*s)
            y = 1+r
            u = 2*delta+r
            short = 2*u+(2+delta-y)/2
            require(short == Q(145, 164)+3*r/2, 'short divisor', r)
            require(y-(2-y)/2 <= Q(1, 2) and u >= delta, 'short lower', r)
            max_short = max(max_short, short)
            # K ranges from U to √Y on a common rational grid.
            for j in range(54*s+i+1):
                k = u+Q(j, 164*s)
                t = k-y/2
                m = y-k
                p = min(k, u-t)
                w = 2+p-2*y
                require(u <= p <= k <= m and w <= 2*delta-r-t, 'cell size', s, i, j)
                capped += int(p == k)
                diag = 2*y-p
                require(diag == target + max(r+u-k, r+t) <= target, 'diagonal', s, i, j)
                # Insert the two fifth derivative terms before simplifying.
                scale = m-4*w
                base = 2*y-m+(m+w)/2
                first = base+scale/30
                second = base-w/8-scale/30
                require(first <= target+7*r/5+t/10 <= target, 'first power', s, i, j)
                require(second <= target-Q(3, 328)+49*r/40+t/40 <= target,
                        'second power', s, i, j)
                max_first = max(first, max_first)
                max_second = max(second, max_second)
                boxes += 1
    require((1-delta-max_short, target-max_first, target-max_second) ==
            (Q(5, 164), 0, Q(3, 328)), 'attained margins')
    print(f'EXACT | {boxes} scaled boxes, {capped} with P=K, '
          'maximum-power margins 5/164, 0, 3/328')


def unit(t):
    return exp(1j*tau*t)


def dual_turn(c, v):
    """Fractional part of 2√(cν), with cancellation at integers avoided."""
    a, b = 4*c.numerator*v, c.denominator
    z = isqrt(a//b)
    return ((a-b*z*z)/b)/(sqrt(a/b)+z)


def complex_sum(seq):
    seq = list(seq)
    return complex(fsum(t.real for t in seq), fsum(t.imag for t in seq))


def diagnostic():
    """Compare the sums with the full stationary term, including exact endpoint saddles.

    A and B have half-integer coordinates. We include both endpoints in
    the dual interval and retain the resulting endpoint error in the ratio.
    """
    maximum = bound_ratio = 0.0
    samples = endpoints = empty = 0
    for M in (8, 32, 128, 512, 2048):
        for lo, hi in ((M, 2*M), (M+M//4, 2*M-M//8), (M+1, M+2)):
            A, B = Q(2*lo-1, 2), Q(2*hi-1, 2)
            for d in (1, 2, 3, 5, 16, 41):
                for c in (Q(d*M*M), d*A*A, d*B*B):
                    W = float(c)/(M*M)
                    v0, v1 = ceil(c/B**2), floor(c/A**2)
                    left = complex_sum(unit(float((c/m) % 1)) for m in range(lo, hi))
                    # The Fresnel integral of exp(2πi u²) is (1+i)/2.
                    right = (0.5+0.5j)*float(c)**0.25*complex_sum(
                        v**(-0.75)*unit(dual_turn(c, v)) for v in range(v0, v1+1))
                    ratio = abs(left-right)/(sqrt(M/W)+log(2+W))
                    size = M**(8/15)*W**(11/30) + M**(7/15)*W**(61/120)
                    require(isfinite(ratio) and isfinite(size), 'finite sample', M, lo, hi, c)
                    maximum = max(maximum, ratio)
                    bound_ratio = max(bound_ratio, abs(left)/size)
                    samples += 1
                    empty += int(v1 < v0)
                    endpoints += int(c % (A*A) == 0 or c % (B*B) == 0)
    # Fixed finite regression thresholds only. Neither threshold is used in the theorem.
    require(maximum < 3 and bound_ratio < 2, 'dual regression', maximum, bound_ratio)
    print(f'FLOAT | {samples} direct and dual sums, {endpoints} endpoint cases, '
          f'{empty} empty dual intervals')
    print(f'FLOAT | sample maxima for residual/scale and sum/scale '
          f'{maximum:.6f}, {bound_ratio:.6f} (regression thresholds 3 and 2)')


if __name__ == '__main__':
    saddles()
    derivative_orders()
    budgets()
    diagnostic()
    print('PASS | CH05 reciprocal phase and power budget')
