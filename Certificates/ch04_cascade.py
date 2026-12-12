#!/usr/bin/env python3
"""CH04. Run python3 -B Certificates/ch04_cascade.py.

Integer checks use cyclic polynomials, counts, distances and residue signs.
Floating checks compare independent Fourier sums with the claimed formulas.
The infinite series check uses a proved truncation bound plus a separate
numerical tolerance. It is not interval arithmetic or a proof by approximation.
"""
from cmath import exp
from collections import Counter
from fractions import Fraction
from math import fsum, gcd, pi, sin


TOL = 2e-12
CUTOFF = 1024


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


def close(x, y, *case):
    require(abs(x - y) <= TOL, *case, x, y)


def center(f, N):
    """Representative in (-N/2,N/2], including the positive half-turn."""
    f %= N
    return f if 2*f <= N else f-N


def powers(L, f, N):
    """Coefficients of |sum_{a<L} z^(fa)|² in Z[z]/(z^N-1), conjugating by z -> z^-1."""
    coeff = Counter()
    for j in range(1-L, L):
        coeff[(j*f) % N] += L-abs(j)
    return coeff


def exact_kernels():
    quotients = chains = chords = 0
    for R in range(2, 12):
        for j in range(R+1):
            # Averaging over extensions retains exactly the pairs with R | a-b+j.
            pairs = Counter(a-b+j for a in range(R) for b in range(R)
                            if (a-b+j) % R == 0)
            require(pairs[0] == R-j and pairs[R] == j and sum(pairs.values()) == R,
                    'chord multiplicities', R, j)
            chords += 1
        for D in range(1, 13):
            N = D*R
            for f in range(N):
                p = powers(R, f, N)
                if f == 0:
                    require(p == {0: R*R}, 'removable pole', D, R)
                else:
                    # (2-z^f-z^-f)|sum z^(fa)|² = 2-z^(Rf)-z^(-Rf).
                    # At a primitive Nth root the left multiplier is nonzero.
                    lhs = Counter()
                    for j, count in p.items():
                        lhs[j] += 2*count
                        lhs[(j+f) % N] -= count
                        lhs[(j-f) % N] -= count
                    rhs = Counter({0: 2})
                    rhs[(R*f) % N] -= 1
                    rhs[(-R*f) % N] -= 1
                    require(all(lhs[j] == rhs[j] for j in lhs.keys() | rhs.keys()),
                            'sine quotient', D, R, f)
                quotients += 1
    for D in range(1, 10):
        for R in range(2, 7):
            for S in range(2, 7):
                N = D*R*S
                for f in range(N):
                    # f = k+D(n+Rm). The first-stage root is z^S.
                    prod = Counter()
                    left, right = powers(R, S*f, N), powers(S, f, N)
                    for a, u in left.items():
                        for b, v in right.items():
                            prod[(a+b) % N] += u*v
                    require(prod == powers(R*S, f, N), 'chain polynomial', D, R, S, f)
                    chains += 1
    print(f'EXACT | {quotients} sine quotients, {chains} chain products, '
          f'{chords} chord counts')


def fourier_energy(L, f, N):
    """Squared modulus of the average on [0,L), from the defining sum."""
    return abs(sum(exp(2j*pi*((a*f) % N)/N) for a in range(L))/L)**2


def weight(D, k, R, n):
    """W_R(k/D,n), testing divisibility before floating evaluation."""
    f = center(k+D*n, D*R)
    if f == 0:
        return 1.0
    if k % D == 0:
        return 0.0
    return (sin(pi*center(k, D)/D)/(R*sin(pi*f/(D*R))))**2


def numeric_kernels():
    branches = chains = chords = 0
    for D in range(1, 14):
        for k in range(-D, D+1):
            for R in range(2, 10):
                N = D*R
                w = [fourier_energy(R, k+D*n, N) for n in range(R)]
                close(fsum(w), 1, 'normalization', D, k, R)
                close(fsum(x*x for x in w), 1 - (2/3)*(1-R**-2)*sin(pi*k/D)**2,
                      'collision', D, k, R)
                for j in range(R+1):
                    actual = sum(x*exp(2j*pi*j*(k+D*n)/N) for n, x in enumerate(w))
                    close(actual, (R-j+j*exp(2j*pi*k/D))/R, 'chord', D, k, R, j)
                    chords += 1
                distances = [abs(center(k+D*n, N)) for n in range(R)]
                best = {n for n, d in enumerate(distances) if d == min(distances)}
                require(best == {n for n, x in enumerate(w) if max(w)-x < TOL}
                        and max(w) >= 4/pi**2-TOL, 'maximum', D, k, R)
                for n, x in enumerate(w):
                    close(x, weight(D, k, R, n), 'weight', D, k, R, n)
                    branches += 1
                    for S in (2, 3, 5):
                        for m in range(S):
                            close(weight(D, k, R*S, n+R*m),
                                  x*weight(D*R, k+D*n, S, m),
                                  'chain', D, k, R, S, n, m)
                            chains += 1
    print(f'FLOAT | {branches} branches with maxima, {chains} chain products, '
          f'{chords} chord values, absolute tolerance {TOL:g}')


def orientations():
    # Each tuple lists the prime factors with multiplicity. Include composites.
    cases = flips = labels = 0
    for factors in [(3,), (5,), (7,), (11,), (13,), (3, 3), (3, 5), (3, 7),
                    (5, 5), (3, 3, 3), (5, 7), (7, 7), (3, 3, 3, 3), (5, 5, 5)]:
        D = 1
        for q in factors:
            D *= q
        for R in (2, 3, 4, 5, 7, 11, 13, 19):
            if gcd(D, R) != 1:
                continue
            sign = 1
            for q in factors:
                sign *= 1 if R % q in {a*a % q for a in range(1, q)} else -1
            winners = []
            for h in range(1, (D+1)//2):
                # Enumerate in old-character order, without recentering Rh first.
                freqs = [center(R*h+D*n, D*R) for n in range(R)]
                f = min(freqs, key=abs)
                require(f == center(R*h, D) and freqs.count(f) == 1, 'label', D, R, h)
                energies = {g: fourier_energy(R, g, D*R) for g in freqs}
                require(all(energies[f] > energies[g]+TOL for g in freqs if g != f),
                        'dominant energy', D, R, h)
                winners.append(f)
            count = sum(f < 0 for f in winners)
            require(sorted(map(abs, winners)) == list(range(1, (D+1)//2))
                    and (-1)**count == sign, 'orientation', D, R)
            cases += 1
            labels += len(winners)
            flips += count
    print(f'EXACT | {cases} orientation parities, {flips} negative labels among {labels}')
    print(f'FLOAT | {labels} strict dominant-branch comparisons')


def alias_sum(L, f, N):
    """Partial sum of sinc²(L(f/N+t)) for |t| <= CUTOFF, with centered f."""
    require(2*abs(f) <= N, 'uncentered', f, N)

    def term(t):
        u = pi*L*(f/N+t)
        return (sin(u)/u)**2 if u else 1.0

    return fsum(term(t) for t in range(-CUTOFF, CUTOFF+1))


def periodization():
    # f/N=(theta+n)/R modulo 1. Centering f merely shifts the alias index.
    cases = incomplete = 0
    for D, k in [(1, 0), (2, 1), (3, -1), (5, 2), (7, 3), (8, -3), (9, 3)]:
        for R in (2, 3, 4, 5, 6, 11):
            N = D*R
            for L in sorted({1, R-1, R, R+1, 2*R+1, 7}):
                M, s = divmod(L, R)
                total = sine = 0.0
                # For |t|>K, sinc² <= 1/(pi² L² (|t|-1/2)²).
                # Integrate (u-1/2)^(-2) from K to infinity on both tails.
                # Using pi > 3 gives the following exact rational upper bound.
                bound = Fraction(4, 9*L*L*(2*CUTOFF-1))
                for n in range(R):
                    f = center(k+D*n, N)
                    energy = fourier_energy(L, f, N)
                    total += energy
                    sine += energy*sin(2*pi*f/N)
                    missing = energy - alias_sum(L, f, N)
                    require(-TOL <= missing <= bound+TOL,
                            'alias tail', D, k, R, L, n, missing, bound)
                    cases += 1
                short = M*M*fourier_energy(M, k, D) if M else 0
                long = (M+1)**2*fourier_energy(M+1, k, D)
                close(total, R*((R-s)*short+s*long)/L**2, 'two lengths', D, k, R, L)
                if s:
                    # In the first sine moment only the differences between
                    # the multiplicities at qR-1 and -qR-1 contribute.
                    for q in range(1, M+3):
                        diff = max(0, L-abs(q*R-1)) - max(0, L-abs(-q*R-1))
                        require(diff == (2 if q <= M else 0), 'sine multiplicity', R, L, q)
                    t = pi*k/D
                    expected = 2*R*sin(M*t)*sin((M+1)*t)/(L*L*sin(t)) if k else 0
                    close(sine, expected, 'incomplete orientation', D, k, R, L)
                    incomplete += 1
    print(f'FLOAT | {cases} periodized energies, |t| <= {CUTOFF}, '
          f'analytic tail <= 4/(9 L² {2*CUTOFF-1}), additional tolerance {TOL:g}')
    print(f'FLOAT | {incomplete} incomplete sine moments, with exact multiplicity checks')


def counterexamples():
    D, R, h, L = 7, 3, 1, 7
    k, N = center(R*h, D), D*R
    freqs = [center(k+D*n, N) for n in range(R)]
    require([abs(center(R*f, N)) for f in freqs] == [9, 9, 9]
            and abs(freqs[0]) < min(map(abs, freqs[1:])), 'complete order')
    require([abs(center(6*f, N)) for f in freqs] == [3, 3, 3],
            'the three length-six numerators are equal and nonzero')
    require([abs(center(8*f, N)) for f in freqs] == [3, 4, 10],
            'at length eight, +3 has ratio one, the other ratios are reciprocal')
    # None is zero. At L=7 the numerator vanishes for +3. The other
    # numerators agree in modulus, and the denominator is smaller for -4.
    require(freqs == [3, 10, -4] and [abs(center(L*f, N)) for f in freqs] == [0, 7, 7]
            and abs(freqs[2]) < abs(freqs[1]), 'incomplete order')
    energies = [fourier_energy(L, f, N) for f in freqs]
    require(energies[0] < TOL < energies[1] < energies[2], 'incomplete maximum')
    print('EXACT | D=7 R=3 h=1 maximum +3 at L=3 and 6, -4 at L=7 and 8')
    print('FLOAT | L=7 energies at +3,+10,-4:', *(f'{x:.10f}' for x in energies))

    # At R=3 then 6, pullbacks preserving k and preserving h differ.
    require([center(r*h, D) for r in (3, 6)] == [3, -1]
            and [(k*pow(r, -1, D)) % D for r in (3, 6)] == [1, 4], 'labels')
    for n in range(3):
        folded = sum(weight(D, k, 6, n+3*m) for m in (0, 1))
        close(folded, weight(D, k, 3, n), 'fixed k', n)
    moved = sum(weight(D, -1, 6, 3*m) for m in (0, 1))
    require(abs(moved-weight(D, k, 3, 0)) > 0.1, 'fixed h')
    print('EXACT | R=3,6 labels: fixed k=3 gives h=1,4. Fixed h=1 gives k=3,-1.')
    print(f'FLOAT | n=0 before {weight(D,k,3,0):.10f}, folded at fixed h {moved:.10f}')


if __name__ == '__main__':
    exact_kernels()
    numeric_kernels()
    orientations()
    periodization()
    counterexamples()
    print('PASS | CH04 cascade')
