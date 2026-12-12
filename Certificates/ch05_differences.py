"""Exact finite shifts, moving product windows and inverse-power curvatures.

No floating-point evaluation. Rational turns are formal additive labels. The
Gaussian integer arrays test the real and imaginary component inequalities
separately from these labels. Python 3 standard library only.
"""
from collections import Counter
from fractions import Fraction
from itertools import product


def require(test, *args):
    if not test:
        raise ArithmeticError(args)


def pair_sum(z):
    return sum(a for a, _ in z), sum(b for _, b in z)


def dot(z, w):
    return z[0]*w[0] + z[1]*w[1]


def sq(z):
    return dot(z, z)


def one_row(z, R):
    """Compare two direct sums and reconstruct the exact Cauchy slack."""
    K = len(z)
    p = [(0, 0)] * (R-1) + list(z) + [(0, 0)] * (R-1)
    slides = [pair_sum(p[i:i+R]) for i in range(K+R-1)]
    c = [sum(dot(x, y) for x, y in zip(z, z[d:])) for d in range(R)]
    tri = R*c[0] + 2*sum((R-d)*c[d] for d in range(1, R))
    x, y = pair_sum(z)
    require(pair_sum(slides) == (R*x, R*y) and sum(map(sq, slides)) == tri, z, R)
    loss = sum((a-u)**2 + (b-v)**2 for i, (a, b) in enumerate(slides)
               for u, v in slides[:i])
    require((K+R-1)*tri - R*R*(x*x+y*y) == loss >= 0, 'slack', z, R)
    return c, loss


def exhaustive():
    atoms = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]
    count, equality = 0, 0
    for K in range(6):
        for z in product(atoms, repeat=K):
            for R in range(1, K+3):
                _, loss = one_row(z, R)
                count += 1
                equality += loss == 0
    return count, equality


def clean(table):
    return {k: v for k, v in table.items() if v}


def window(M, K, L, U, R, a, counts):
    """Outer (M,2M], inner (K,2K], product (L,U]. Compare exact phase labels."""
    ms, ls = range(M+1, 2*M+1), range(K+1, 2*K+1)
    h = (M*K+1)**(a+1) + 1
    weights = {m: (9*m+7*K) % 13 - 6 for m in ms}
    b = {l: (l*l+M) % 11 - 5 for l in ls}
    direct, swapped = Counter(), Counter()
    x, y, norm, energy, loss = 0, 0, 0, 0, 0
    for m in ms:
        z = [(b[l]*(m-l), b[l]*(m+l)) if L < m*l <= U else (0, 0) for l in ls]
        corr, slack = one_row(z, R)
        u, v = pair_sum(z)
        x += weights[m]*u
        y += weights[m]*v
        norm += weights[m]**2
        loss += slack
        energy += R*corr[0] + 2*sum((R-d)*corr[d] for d in range(1, R))
        selected = [(l, Fraction(h, (m*l)**a)) for l in ls if L < m*l <= U]
        for l, turn in selected:
            for j, other in selected:
                if l <= j < l+R:
                    direct[j-l, (other-turn) % 1] += b[l]*b[j]
    lhs = R*R*(x*x+y*y)
    rhs = norm*((K+R-1)*energy-loss)
    require(lhs <= rhs <= norm*(K+R-1)*energy, 'bilinear', M, K, L, U, R)
    for d in range(R):
        for l in range(K+1, 2*K+1-d):
            j = l+d
            low, high = max(M, L//l), min(2*M, U//j)
            span = range(low+1, high+1)
            exact = [m for m in ms if L < m*l <= U and L < m*j <= U]
            require(list(span) == exact, 'endpoints', m, l, d, L, U)
            counts['intersections'] += 1
            counts['empty'] += not exact
            if exact and d and len(exact) < M:
                counts['shortened'] += 1
            for m in span:
                phase = Fraction(-h*(j**a-l**a), (m*l*j)**a)
                swapped[d, phase % 1] += b[l]*b[j]
                if not d:
                    continue
                require(a*d*l**(a-1) <= j**a-l**a <= a*d*j**(a-1), 'power gap')
                for t in (2, 3, 4):
                    # Absolute derivative of order t. The rising factorial is
                    # common to the actual derivative and to its comparison.
                    exact_der = abs(phase) / m**t
                    scale = Fraction(a*h*d, M**(a+t)*K**(a+1))
                    require(scale / 2**(3*a+t) <= exact_der <= 2**(a-1)*scale,
                            'derivative', m, l, d, a, t)
                    counts['derivatives'] += 1
    require(clean(direct) == clean(swapped), 'turn collection', M, K, L, U, R, a)
    counts['windows'] += 1


def main():
    rows, tight = exhaustive()
    print(f'PASS | {rows} Gaussian integer shift inequalities, {tight} equalities')
    counts = Counter()
    for M, K in ((1, 1), (3, 2), (5, 5), (11, 6), (19, 9), (24, 13)):
        Y = M*K
        for L, U in ((Y, 2*Y), (Y, 4*Y), (Y+1, Y+1), (2*Y, 2*Y+1),
                     (Y+K, 3*Y-K), (3*Y-1, 4*Y-1)):
            for R in sorted({1, 2, K//2+1, K}):
                for a in range(1, 5):
                    window(M, K, L, U, R, a, counts)
    print('PASS | exact bilinear, rational labels and derivative scales', dict(counts))


if __name__ == '__main__':
    main()
