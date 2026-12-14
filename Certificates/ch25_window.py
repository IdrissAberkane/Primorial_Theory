"""CH25 I. Exact finite checks on translated windows, independent of the figures.

The start is the first integer in the window. All positions share one shift.
The finite checks do not certify an asymptotic estimate or the twin-prime conjecture.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH25 translated-window check failed")


def twin_menu(primes):
    return {q: {0, -2 % q} for q in primes}


def census(menu, H, step=1):
    """All start counts with multiplicity, including wraps and repeated periods."""
    P = prod(menu)
    check(gcd(step, P) == 1)
    good = [all(n % q not in T for q, T in menu.items()) for n in range(P)]
    check(sum(good) == prod(q-len(T) for q, T in menu.items()))
    full, tail = divmod(H, P)
    prefix = [0]
    for i in range(P+tail):
        prefix.append(prefix[-1] + good[i*step % P])
    S = [0]*P
    for i in range(P):
        S[i*step % P] = full*prefix[P] + prefix[i+tail] - prefix[i]
    return S


def variance(menu, H, step):
    """Project onto each divisor, then subtract all smaller conductor energies."""
    S = census(menu, H, step)
    P = len(S)
    mu = H*prod(F(q-len(T), q) for q, T in menu.items())
    check(mu > 0 and sum(S) == P*mu)
    R = F(sum(s*s for s in S), P)/mu**2 - 1
    check(F(S.count(0), P) <= R/(1+R))
    energies, kernels = {}, {}
    total = F()
    for D in range(2, P+1):
        if P % D:
            continue
        # Conditional second moment divided by the square of the mean.
        total_sq = sum(sum(S[a::D])**2 for a in range(D))
        projected = F(D*total_sq, P*P)/mu**2 - 1
        r = H % D
        check(r*(D-r) <= H*D)
        lower = [d for d in energies if D % d == 0]
        energies[D] = projected - sum(energies[d] for d in lower)
        kernels[D] = r*(D-r) - sum(kernels[d] for d in lower)
        coeff = prod(F(len(T), q-len(T))**2 for q, T in menu.items() if D % q == 0)
        check(0 <= energies[D]*H**2 <= kernels[D]*coeff <= r*(D-r)*coeff)
        total += D*coeff
    euler = prod(1 + q*F(len(T), q-len(T))**2 for q, T in menu.items()) - 1
    check(sum(energies.values()) == R and R*H <= total == euler)
    if all(len(T) == 1 for T in menu.values()):
        check(R*mu <= 1)
    return len(energies)


def spectral_tests():
    cases = terms = 0
    for ps in [(2, 3), (2, 3, 5), (2, 3, 5, 7), (2, 3, 5, 7, 11), (5, 7), (5, 7, 11)]:
        P = prod(ps)
        for menu in ({q: {0} for q in ps}, twin_menu(ps),
                     {q: {x for x in range(q) if (x*x+1) % q == 0} for q in ps},
                     {q: {0} if q == 2 else {0, -pow(2, -1, q) % q} for q in ps}):
            for step in (1, 13 if 2 in ps else 6):
                for H in sorted({1, 2, 6, 12, 18, 40, P-1, P, P+1, 2*P+3}):
                    terms += variance(menu, H, step)
                    cases += 1
    return cases, terms


def worked_windows():
    for p, ps, starts, law, mean, var in (
        (5, (2, 3, 5), [11, 17], [6, 24], F(9, 5), F(4, 25)),
        (7, (2, 3, 5, 7), [11, 17, 29, 41], [4, 82, 68, 52, 4], F(20, 7), F(566, 735))
    ):
        H = p*p-p-2
        menu = twin_menu(ps)
        P = prod(ps)
        S = census(menu, H)
        check(S[p+1] == len(starts) and Counter(S) == dict(enumerate(law, 1)))
        check(F(sum(S), P) == mean and F(sum(s*s for s in S), P) - mean**2 == var)
        check([n for n in range(p+1, p*p-1) if gcd(n*(n+2), P) == 1] == starts)
        V = prod(F(q-1, q) for q in ps)
        check(mean/H == 2*V**2*prod(1-F(1, (q-1)**2) for q in ps if q > 2))
        one = census({q: {0} for q in ps}, 6)
        two = census(menu, 6)
        check(Counter(one) == ({1: 12, 2: 18} if p == 5 else {0: 12, 1: 108, 2: 90}))
        check(Counter(two) == ({0: 12, 1: 18} if p == 5 else {0: 120, 1: 90}))
        check(F(two.count(0), P) != F(census(menu, 1).count(0), P)**6)

    menu = twin_menu((2, 3, 5, 7))
    check([n for n, good in enumerate(census(menu, 1)) if good] ==
          [11, 17, 29, 41, 59, 71, 101, 107, 137, 149, 167, 179, 191, 197, 209])
    void = {H: {a for a, s in enumerate(census(menu, H)) if s == 0}
            for H in (1, 6, 12, 18, 40)}
    check([len(E) for E in void.values()] == [195, 120, 48, 24, 0])
    check(void[40] < void[18] < void[12] < void[6] < void[1])
    check(F(len(void[12] & void[6]), len(void[6])) == F(2, 5))
    check(F(len(void[18] & void[12]), len(void[12])) == F(1, 2))
    check(F(13, 14)*F(120, 195)*F(2, 5)*F(1, 2) == F(len(void[18]), 210))

    def prime(n):
        return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

    trials = 0
    for z in range(3, 61):
        P = prod(q for q in range(2, z+1) if prime(q))
        for n in range(z+1, z*z-1):
            check((gcd(n*(n+2), P) == 1) == (prime(n) and prime(n+2)))
            trials += 1
    return trials


def square_tests():
    """Rational substitutes for log(q)/log(7), with and without truncation."""
    ps = (2, 3, 5, 7)
    weights = dict(zip(ps, (F(1, 3), F(1, 2), F(3, 4), F(1))))
    P = prod(ps)
    menu = twin_menu(ps)
    p = {q: F(len(menu[q]), q) for q in ps}
    factors = {d: [q for q in ps if d % q == 0] for d in range(1, P+1) if P % d == 0}
    theta = {d: prod(p[q]/(1-p[q]) for q in qs) for d, qs in factors.items()}
    for t in (F(10, 3), F(2)):
        h = {d: max(F(0), t-sum(weights[q] for q in qs)) for d, qs in factors.items()}
        Xgood = sum(h[d]*theta[d] for d in factors)
        squares, marked = F(), {q: F() for q in ps}
        strict = 0
        for n in range(P):
            J = {q: int(n % q in menu[q]) for q in ps}
            Y = {q: (p[q]-J[q])/(1-p[q]) for q in ps}
            X = sum(h[d]*prod(Y[q] for q in qs) for d, qs in factors.items())
            lhs = (1-sum(J.values()))*X**2
            rhs = int(gcd(n*(n+2), P) == 1)*Xgood**2
            check(lhs <= rhs)
            strict += lhs < rhs
            squares += X**2/P
            for q in ps:
                marked[q] += J[q]*X**2/P
        check(squares == sum(theta[d]*h[d]**2 for d in factors))
        for q in ps:
            check(marked[q] == p[q]*sum(theta[d]*(h[d]-h[q*d])**2
                                        for d in factors if d % q))
        lower = (squares-sum(marked.values()))/Xgood**2
        if t == F(10, 3):
            check(Xgood == F(472, 15) and squares == F(2759, 36))
            check(list(marked.values()) == [F(7, 18), F(7, 9), F(189, 100), F(20, 7)])
            check(strict == 0 and lower == F(1, 14))
        else:
            check(Xgood == F(199, 15) and squares == F(87, 5))
            check(strict > 0 and lower == F(156265, 2217656) < F(1, 14))
    return 2*P


def exp_bounds(x):
    # On [0,1] each term after the ninth is at most half its predecessor.
    check(0 <= x <= 1)
    term = total = F(1)
    for j in range(1, 9):
        term *= x/j
        total += term
    return total, total + 2*term*x/9


def deletion_tests():
    """Verify the chord step using rational Taylor enclosures for exp(s*loss)."""
    cases = 0
    e_lower, _ = exp_bounds(F(1))
    for H in (6, 12, 18, 40, 120):
        b = 2*((H+29)//30)
        for P, q in ((6, 5), (30, 7)):
            for a in range(P):
                kept = [i for i in range(H) if gcd((a+i)*(a+i+2), P) == 1]
                check(all((a+i) % 6 == 5 for i in kept))
                losses = []
                # All q independent new phases above one prior start a mod P.
                for t in range(q):
                    r = (a+t*P) % q
                    parts = [sum((r+i+h) % q == 0 for i in kept) for h in (0, 2)]
                    check(max(parts) <= (H+6*q-1)//(6*q))
                    losses.append(sum(parts))
                check(max(losses) <= b and sum(losses) == 2*len(kept))
                for s in (F(1, b), F(1, 2*b)):
                    # The chord is exact at 1. Cancel the common e terms
                    # before comparing rational lower and upper enclosures.
                    args = [s*L for L in losses]
                    endpoints = args.count(1)
                    upper = sum(exp_bounds(x)[1] for x in args if x < 1)
                    slope_weight = s*2*len(kept)-endpoints
                    check(upper <= q-endpoints+(e_lower-1)*slope_weight)
                    cases += 1
    return cases


if __name__ == '__main__':
    rows, terms = spectral_tests()
    trials = worked_windows()
    squares = square_tests()
    steps = deletion_tests()
    print(f'PASS CH25 I | {rows} window laws, {terms} conductor terms, {trials} twin tests, '
          f'{squares} square tests, {steps} exponential moment checks, '
          'nested void counts 195/120/48/24/0')
