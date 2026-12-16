"""Chapter 23 P, session 060. Finite checks using rational and integer arithmetic.

CH23.THM037, CH23.THM039, CH23.THM040, CH23.THM041, CH23.PROP019,
CH23.THM042, CH23.THM044 and CH23.THM045. No limit or rate is inferred.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import gcd, prod


def first_pegs():
    count = 0
    for D, m in product(range(1, 10), repeat=2):
        period = m // gcd(D, m)
        for offset in range(D):
            for width in (1, D, 3 * D, D * m + 2):
                start = -13
                first = start + offset
                hits = list(range(first, start + width, D))
                possible = {(first + i*D) % m for i in range(m)}
                realized = {x % m for x in hits}
                assert len(possible) == period
                assert len(realized) == min(len(hits), period)
                assert realized <= possible
                count += 1
    return count


def toggle_weights():
    free = (5, 7, 11)
    fixed = 13
    P = fixed * prod(free)
    count = 0
    for a in range(1, 6):
        outcomes = {}
        for flags in product((0, 1), repeat=3):
            used = [fixed] + [q for q, f in zip(free, flags) if f]
            W = prod(2**q - 1 for q in used)
            z = (pow(2, P-a, W) - 1) % W
            if a == 1:
                assert 2*z == W-1
            outcomes[flags] = 1 if 2*z > W else -1
        if a == 1:
            continue
        for beta in product((Q(0), Q(1, 3), Q(1, 2), Q(1)), repeat=3):
            mean = sum(sign * prod(b if f else 1-b for b, f in zip(beta, flags))
                       for flags, sign in outcomes.items())
            assert mean == outcomes[0, 0, 0]*prod(1-2*b for b in beta)
            count += 1
    return count


def interval_discrepancy(row):
    # The oscillation of empirical CDF minus angle includes both sides of ties.
    n = len(row)
    deviations = [Q(0)]
    for i, t in enumerate(sorted(row)):
        deviations.extend((Q(i, n)-t, Q(i+1, n)-t))
    return max(deviations) - min(deviations)


def raw_and_sectors():
    count = 0
    for n in range(4, 201):
        primes = [q for q in (2, 3, 5, 7, 11, 13) if q*q <= n]
        raw = [Q(2**(n % q)-1, 2**q-1) for q in primes]
        assert (1-interval_discrepancy(raw))**2 <= 4*sum(raw)/len(raw)
        for band in (primes, primes[1:], primes[-2:]):
            # A non-monotone positive sequence demonstrates endpoint cancellation.
            def U(j):
                return 0 if j == 0 else j + (j % 2)*11
            def integrated(s):
                total = Q(0)
                for q in band:
                    mark = (s.numerator*q - 1) // s.denominator
                    top = U(q)
                    value = 0
                    for t in range(q*q, n):
                        r = t % q
                        value += top*(r == mark) - (U(r+1)-U(r))
                    total += Q(value, top)
                return total
            for s, t in ((Q(1, 3), Q(2, 3)), (Q(1, 2), Q(1))):
                assert integrated(s) - integrated(t) == sum(
                    s <= Q(n % q, q) < t for q in band)
                count += 1
    return count


def retained_centre():
    count = 0
    for n in range(1, 7):
        for row in combinations_with_replacement([Q(j, 5) for j in range(5)], n):
            delta = interval_discrepancy(row)
            for k in range(1, n+1):
                assert Q(k, 2*n)-delta <= sum(row[:k])/k
                assert sum(row[-k:])/k <= 1-Q(k, 2*n)+delta
                count += 1
    return count


def rotated_words():
    count = 0
    for m in (1, 2, 3, 4):
        indices = (2, 3, 5, 7)[:m]
        P = prod(indices)
        W = prod(2**q-1 for q in indices)
        binary = format((2**P-1)//W, '0'+str(P)+'b')
        y = [(pow(2, x, W)-1) % W for x in range(P)]
        D = interval_discrepancy([Q(z, W) for z in y])
        for r in range(1, 10):
            cyclic = binary*(1+r//P+1)
            words = Counter(int(cyclic[i:i+r], 2) for i in range(P))
            assert words == Counter((2**r*(z+1))//W for z in y)
            assert all(abs(Q(words[j], P)-Q(1, 2**r)) <= D for j in range(2**r))
            count += 1
    return count


def polynomial_remainder(a, b):
    # Coefficients in increasing order and monic divisor.
    a = a[:]
    while len(a) >= len(b):
        top = a[-1]
        for j, v in enumerate(reversed(b), 1):
            a[-j] -= top*v
        assert a.pop() == 0
    return a


def cyclotomic(n):
    # Phi_n(x) = Phi_(n/p)(x^p), divided by Phi_(n/p)(x) if p does not divide n/p.
    if n == 1:
        return [-1, 1]
    p = next(p for p in range(2, n+1) if n % p == 0)
    b = cyclotomic(n//p)
    a = [0]*(p*(len(b)-1)+1)
    a[::p] = b
    if (n//p) % p == 0:
        return a
    quotient = [0]*(len(a)-len(b)+1)
    for j in reversed(range(len(quotient))):
        top = a[j+len(b)-1]
        quotient[j] = top
        for i, v in enumerate(b):
            a[i+j] -= top*v
    assert not any(a)
    return quotient


def legal_resonances():
    count = shifted = 0
    for L, multiplier in ((4, 5), (8, 5), (16, 5), (16, 9), (24, 13),
                          (27, 4), (32, 5), (36, 13), (40, 21), (48, 13)):
        polynomial = cyclotomic(L)
        for kappa in (1, L-1):
            y = [0]
            for _ in range(L):
                y.append((multiplier*y[-1]+kappa) % L)
            assert y.pop() == 0 and len(set(y)) == L
            for k in range(L):
                m = gcd(k*(multiplier-1), L)
                correction = m//2 if (L//m) % 2 == 0 else 0
                for h in range(L):
                    sample = Counter((h*t+k*z) % L for t, z in enumerate(y))
                    square = [0]*L
                    for a, A in sample.items():
                        for b, B in sample.items():
                            square[(a-b) % L] += A*B
                    if (h+k*kappa+correction) % m == 0:
                        square[0] -= m*L
                        shifted += int(correction != 0)
                    assert not any(polynomial_remainder(square, polynomial))
                    count += 1
    assert shifted > 0
    return count, shifted


def restored_conditionals():
    # Use exact covariance for the actual two-by-two table in (194a).
    z = [(pow(2, x, 651)-1) % 651 for x in range(30)]
    bins = Counter((x >= 15, 2*y >= 651) for x, y in enumerate(z))
    U = [Q(bins[i, j], 30) for i, j in product(range(2), repeat=2)]
    def margins(c):
        return [c[0]+c[1], c[2]+c[3]], [c[0]+c[2], c[1]+c[3]]
    a, b = margins(U)
    E = max(abs(U[i*2+j]-a[i]*b[j]) for i, j in product(range(2), repeat=2))
    assert E == Q(1, 12)
    factor = 1+(E/min(a))**2*sum(1/v for v in b)
    count = 0
    for n in product(range(4), repeat=4):
        N = sum(n)
        if not N:
            continue
        def price(masses, reference):
            # Two to the power N times the divergence in bits.
            return prod((Q(t, N)/r)**t for t, r in zip(masses, reference) if t)
        p, q = margins(n)
        assert price(q, b)*price(p, a)**2 <= price(n, U)**2*factor**N
        count += 1
    return count


if __name__ == '__main__':
    for check in (first_pegs, toggle_weights, raw_and_sectors, retained_centre,
                  rotated_words, legal_resonances, restored_conditionals):
        print(check.__name__, check())
