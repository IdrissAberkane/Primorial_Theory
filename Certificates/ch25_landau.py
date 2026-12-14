"""CH25 III. Exact finite tests for square gaps and polynomial rows.

The unrestricted translation and the square phase have different laws.
No prime conjecture or limiting estimate is inferred from finite counts.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH25 Landau check failed")


def sieve(n):
    flags = bytearray(b'\x01')*(n+1)
    flags[:2] = b'\x00\x00'
    for k in range(2, isqrt(n)+1):
        if flags[k]:
            flags[k*k::k] = bytes((n-k*k)//k+1)
    return flags


def primes(z):
    return [q for q, yes in enumerate(sieve(z)) if yes]


def density(qs):
    return prod(F(q-1, q) for q in qs)


def square_gaps():
    flags = sieve(301**2)
    trials = count = 0
    reference = F(0)
    for m in range(1, 301):
        qs = primes(m)
        P = prod(qs)
        gap = range(m*m+1, (m+1)**2)
        hits = [n for n in gap if gcd(n, P) == 1]
        check(len(gap) == 2*m and hits == [n for n in gap if flags[n]])
        trials += len(gap)
        count += len(hits)
        reference += len(gap)*density(qs)
        check(count == sum(flags[:(m+1)**2]))
        if m == 7:
            broad = range(m+1, m*m+1)
            check(hits == [53, 59, 61] and len(gap)*density(qs) == F(16, 5))
            check(sum(flags[n] for n in broad) ==
                  sum(gcd(n, P) == 1 for n in broad) == 11)
            check(len(broad)*density(qs) == F(48, 5))
        if m == 43:
            check([n-m*m for n in hits] == [12, 18, 22, 24, 28, 30, 40, 52, 58, 64, 82, 84])
    check((count, trials) == (8769, 90300))
    check(F(96982739, 10000) < reference < F(96982740, 10000))
    check(F(90418151, 10**8) < count/reference < F(90418152, 10**8))
    return count, trials


def character(a, q):
    value = pow(a, (q-1)//2, q)
    return -1 if value == q-1 else value


def square_phases():
    """Compare uniform A and A=n². Each scan keeps one phase for all j."""
    for m in range(1, 14):
        qs = primes(m)
        P = prod(qs)
        H = 2*m
        unit = [gcd(a, P) == 1 for a in range(P)]
        counts = [sum(unit[(a+j) % P] for j in range(1, H+1)) for a in range(P)]
        square = [counts[n*n % P] for n in range(P)]
        ratios = [prod(1-F(character(-j, q), q-1) for q in qs if q != 2)
                  for j in range(1, H+1)]
        check(F(sum(counts), P) == H*density(qs))
        check(F(sum(square), sum(counts)) == F(sum(ratios), H))
        for j, ratio in enumerate(ratios, 1):
            check(sum(unit[(n*n+j) % P] for n in range(P)) == P*density(qs)*ratio)
        if m == 7:
            first = [unit[(n*n+1) % P] for n in range(P)]
            same = [s for hit, s in zip(first, square) if hit]
            check(Counter(counts) == {2: 36, 3: 104, 4: 62, 5: 8})
            check(Counter(square) == {2: 62, 3: 80, 4: 52, 5: 16})
            check(Counter(same) == {3: 23, 4: 32, 5: 8})
            check(F(sum(first), P) == F(3, 10) and density(qs) == F(8, 35))
            check(F(sum(square), P) == F(326, 105))
            check(F(sum(square), sum(counts)) == F(163, 168))
            check(F(sum(same), len(same)) == F(79, 21))
            broad = [sum(unit[(a+j) % P] for j in range(1, 43)) for a in range(P)]
            check(Counter(broad) == {8: 6, 9: 88, 10: 100, 11: 16})


def square_minimum():
    """Certify the minimum for n²+j at m=43 without traversing P(43)."""
    qs = primes(43)
    P = prod(qs)
    sites = frozenset(range(1, 87))
    A = 5646521354328799
    n = 1114142713427317
    check(P == 13082761331670030)
    check([(-A) % q for q in qs] == [1, 2, 1, 0, 1, 4, 7, 3, 18, 11, 10, 11, 11, 11])
    check(all(gcd(A+j, P) > 1 for j in sites))
    check({j for j in sites if gcd(n*n+j, P) == 1} == {54, 58})
    # Sitewise counts factor over the local square scans even for this P.
    total = sum(prod(sum((x*x+j) % q != 0 for x in range(q)) for q in qs)
                for j in sites)
    check(F(total, P) == F(9612440453386, 796660658365))
    check(F(total, P)/(86*density(qs)) == F(1879232108636963, 1898225860608000))
    # Each prime chooses one class -x². Retain all branches with a chance
    # to leave fewer than two sites, even allowing overlaps to count twice.
    covers = [[frozenset(j for j in sites if j % q == a)
               for a in sorted({(-x*x) % q for x in range(q)})] for q in qs]
    check(prod(map(len, covers)) == 4586919321600)
    frontier = [sites]
    sizes = []
    for i, choices in enumerate(covers):
        if not frontier:
            break
        sizes.append(len(frontier))
        children = []
        for J in frontier:
            cap = sum(max(len(J & C) for C in row) for row in covers[i:])
            if len(J)-cap < 2:
                children.extend(J-C for C in choices)
        frontier = children
    check(not frontier and sizes == [1, 2, 4, 12, 36, 66, 70, 9, 10])
    return sum(sizes)


def quadratic():
    qs = primes(1000)
    roots = {q: {x for x in range(q) if (x*x+1) % q == 0} for q in qs}
    V = inverse_L = correction = F(1)
    for q in qs:
        chi = 0 if q == 2 else (1 if q % 4 == 1 else -1)
        check(len(roots[q]) == 1+chi)
        V *= F(q-len(roots[q]), q)
        inverse_L *= 1-F(chi, q)
        correction *= 1-F(chi, (q-1)*(q-chi))
        check(V == density(primes(q))*inverse_L*correction)
    flags = sieve(640**2)
    count = trials = 0
    for H, expected in zip((10, 20, 40, 80, 160, 320), (3, 4, 5, 13, 22, 28)):
        active = [q for q in qs if q <= 2*H and roots[q]]
        P = prod(primes(2*H))
        row = range(H, 2*H)
        hits = [n for n in row if all(n % q not in roots[q] for q in active)]
        check(hits == [n for n in row if gcd(n*n+1, P) == 1])
        check(hits == [n for n in row if flags[n*n+1]] and len(hits) == expected)
        trials += H
        count += len(hits)
        if H == 10:
            R = prod(active)
            check((P, R, hits) == (9699690, 2210, [10, 14, 16]))
            V = prod(F(q-len(roots[q]), q) for q in active)
            law = [sum(gcd((a+j)**2+1, R) == 1 for j in range(H)) for a in range(R)]
            check(Counter(law) == {0: 4, 1: 246, 2: 1176, 3: 784})
            check(F(law.count(0), R) == F(2, 1105))
            check(V == F(99, 442) and F(sum(law), R) == H*V == F(495, 221))
    return count, trials, len(qs)


def polynomials():
    """Coefficients in ascending order. Compare values, differences and roots."""
    flags = sieve(14000)
    examples = [
        ((2, 1, 1), 2, 20, []),
        ((41, 1, 1), 1, 21, list(range(10, 20))),
        ((3, 0, 0, 2), 1, 118, [10, 13, 17, 19]),
        ((-1, 0, 1), 1, 19, []),
    ]
    for coeff, expected_gcd, cutoff, expected_hits in examples:
        def f(n):
            return sum(c*n**i for i, c in enumerate(coeff))

        d = len(coeff)-1
        check(gcd(*coeff) == 1)
        row = [f(n) for n in range(d+1)]
        fixed = gcd(*row)
        differences = []
        while row:
            differences.append(row[0])
            row = [v-u for u, v in zip(row, row[1:])]
        check(gcd(*differences) == fixed == expected_gcd)
        check(all(f(n) % fixed == 0 for n in range(-100, 101)))
        block = range(10, 20)
        z = isqrt(max(f(n) for n in block)-1)+1
        check(z == cutoff and min(f(n) for n in block) > z)
        V = F(1)
        for q in primes(z):
            nu = sum(f(n) % q == 0 for n in range(q))
            check((nu == q) == (fixed % q == 0))
            check(nu <= d and (nu != q or q <= d))
            V *= F(q-nu, q)
        P = prod(primes(z))
        check([n for n in block if gcd(f(n), P) == 1] ==
              [n for n in block if flags[f(n)]] == expected_hits)
        if fixed == 2:
            check(V == 0 and f(0) == 2 and flags[f(0)])
        elif coeff[0] == 41:
            check(V == 1)
        elif coeff[0] == -1:
            check(V == F(135, 3458))
        else:
            check(V == F(3240982321561600000, 14768318704745666469))
    return len(examples)


def clipped():
    """CH25.LEM003 with t=1 and explicit rational substitutes for log q/log 13."""
    qs = primes(13)
    alpha = dict(zip(qs, (F(i, 8) for i in (2, 3, 5, 6, 7, 8))))
    subsets = [frozenset(q for i, q in enumerate(qs) if mask & (1 << i))
               for mask in range(1 << len(qs))]
    h = {D: max(1-sum(alpha[q] for q in D), 0) for D in subsets}
    examples = [
        (lambda n: n, F(50831623, 300600300), F(113788151, 601200600)),
        (lambda n: n*n+1, F(1705, 10816), F(3839, 21632)),
    ]
    for f, target, bound in examples:
        p = {q: F(sum(f(x) % q == 0 for x in range(q)), q) for q in qs}
        theta = {q: p[q]/(1-p[q]) for q in qs}
        V = prod(1-p[q] for q in qs)
        mass = {D: prod(p[q] if q in D else 1-p[q] for q in qs) for D in subsets}
        check(sum(mass.values()) == 1)
        check(all(mass[D] == V*prod(theta[q] for q in D) for D in subsets))
        # Direct expansion under the true hit-set law J.
        W = {J: sum(h[D]*prod(-1 if q in J else theta[q] for q in D) for D in subsets)
             for J in subsets}
        plus = sum(mass[D]*h[D] for D in subsets)/V
        check(W[frozenset()] == plus)
        check(all((1-len(J))*W[J]**2 <= int(not J)*plus**2 for J in subsets))
        check(sum(mass[J]*W[J]**2 for J in subsets) ==
              sum(mass[D]*h[D]**2 for D in subsets)/V)
        loss = upper = F(0)
        for q in qs:
            marked = sum(mass[J]*W[J]**2 for J in subsets if q in J)
            debit = sum(mass[D]*p[q]*min(alpha[q], h[D])**2 for D in subsets if q not in D)
            check(debit == V*marked)
            check(debit == sum(mass[D]*p[q]*(h[D]-h[D | {q}])**2
                               for D in subsets if q not in D))
            loss += debit
            upper += sum(mass[D]*p[q]*min(alpha[q], h[D])**2 for D in subsets)
        check(0 < loss < upper < sum(p[q]*alpha[q]**2 for q in qs))
        check((loss, upper) == (target, bound))
    return 2*len(subsets)


if __name__ == '__main__':
    hits, sites = square_gaps()
    square_phases()
    nodes = square_minimum()
    passed, trials, primes_checked = quadratic()
    cases = polynomials()
    states = clipped()
    print(f'PASS CH25 III | {hits}/{sites} square-gap sites, 13 phase laws, '
          f'm=43 minimum 2 in {nodes} nodes, {passed}/{trials} quadratic sites, '
          f'{primes_checked} root counts, {cases} polynomial rows, {states} weight states')
