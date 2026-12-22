#!/usr/bin/env python3
"""Independent finite tests for the CH14 sharpenings, Python standard library only.

Integer and rational checks certify the listed finite instances. Spectral and
normal comparisons marked numerical are floating-point diagnostics. No finite
enumeration tests the limits or establishes full ACV reach.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import cos, erf, gcd, isclose, pi, prod, sin, sqrt


def spin(n, q):
    a = n % q
    return (a != 0) - 2 * (2 * a > q)


def runs():
    cases = 0
    for q in range(3, 32, 2):
        for length in range(2 * q + 1):
            d = min(length % q, -length % q)
            values = [sum(spin(start + i, q) for i in range(length)) for start in range(q)]
            adjacent = [s - values[(start + length) % q] for start, s in enumerate(values)]
            assert (min(values), max(values)) == (-d, d)
            assert max(map(abs, adjacent)) == 2 * d == adjacent[((q + 1) // 2 - length) % q]
            cases += 1
        for h in range(q):
            g = gcd(h, q)
            period = q // g
            optimal = True
            for u in range(q):
                cycle = [spin(u + i * h, q) for i in range(period)]
                assert sum(cycle) == spin(u, g)
                total = 0
                for length in range(1, 2 * period + 1):
                    total += cycle[(length - 1) % period]
                    d = min(length % period, -length % period)
                    assert abs(period * total - length * spin(u, g)) <= (period + 1) * d
                    optimal &= abs(total) <= 1
                    cases += 1
            assert optimal == ((2 * h) % q in (1, q - 1))
    print("Spin maxima, adjacent contrasts, gcd clocks and optimal strides:", cases)


def binary():
    cases = 0
    for m in range(1, 11):
        groups = {a: [] for a in range(m + 1)}
        for w in product((0, 1), repeat=m):
            groups[sum(w)].append(w)
        for a, blocks in groups.items():
            for r in range(m):
                counts = {sum(w[:r]) for w in blocks}
                assert counts == set(range(max(0, r + a - m), min(r, a) + 1))
                contrast = max(abs(sum(w[:r]) - sum((w + w)[r:2*r])) for w in blocks)
                assert contrast == min(a, m - a, r, m - r)
                cases += 1
    print("Binary menu cardinality and length pairs:", cases)


def median():
    cases = 0
    for q in (3, 5, 7):
        feasible = [f for f in product((-1, 0, 1), repeat=q) if sum(f) == 0]
        for w in product((-1, 0, 2), repeat=q):
            ordered = sorted(w)
            c = ordered[q // 2]
            price = sum(abs(x - c) for x in w)
            assert price == max(sum(x * y for x, y in zip(f, w)) for f in feasible)
            cases += 1
    assert max(abs(spin(i, 5) + spin(i + 2, 5)) for i in range(5)) == 1
    print("Signed median masks, all feasible integral columns:", cases)


def angular_gap():
    # Use common tick denominators P. Every calculated error is multiplied by P.
    primes = (3, 5, 7)
    period = prod(primes)
    choices = []
    for q in primes:
        options = []
        for weights in product((0, 1), repeat=q):
            mass = sum(weights)
            if not mass:
                continue
            centered = [period * x - (period // q) * mass for x in weights]
            prefix = [0]
            for a in centered:
                prefix.append(prefix[-1] + a)
            b = max(prefix) - min(prefix)
            ticks = [(a * (period // q), value) for a, value in enumerate(weights) if value]
            options.append((mass, b + (period // q) * mass, b - centered[0], ticks))
        choices.append(options)
    cases = 0
    for combo in product(*choices):
        masses, suprema, zero_losses, ticks = zip(*combo)
        total = sum(masses)
        merged = Counter()
        for row in ticks:
            for a, value in row:
                merged[a] += value
        cum = low = high = 0
        for a in sorted(merged):
            low = min(low, period * cum - total * a)
            cum += merged[a]
            high = max(high, period * cum - total * a)
        observed = high - low
        gamma = min(min(masses[i], masses[j]) * (period // (q * p))
                    for i, q in enumerate(primes) for j, p in enumerate(primes) if i < j)
        loss = sum(suprema) - observed
        assert loss >= min(gamma, sum(zero_losses))
        assert (loss == 0) == (sum(zero_losses) == 0)
        if loss < gamma:
            assert observed == period * merged[0]
        cases += 1
    print("Shared-zero angular gaps on three active clocks:", cases)


def energy():
    # Compare the direct discrete Fourier transform of spin to the cycle inverse.
    cases = 0
    for q in (3, 5, 7, 11, 13, 17, 19, 23, 31, 47, 53):
        frequencies = []
        for t in range(1, q):
            coefficient = sum(spin(u, q) * sin(2 * pi * u * t / q) for u in range(q)) / q
            formula = (cos(pi * t / q) - (-1)**t) / (q * sin(pi * t / q))
            assert isclose(abs(coefficient), abs(formula), abs_tol=2e-13)
            frequencies.append((coefficient**2, 4 * sin(pi * t / q)**2))
        for r in range(2, 20):
            for l in range(1, r):
                lam = 4 * sin(pi * l / r)**2
                direct = sum(weight * x / (lam + x) for weight, x in frequencies)
                root = sqrt(lam * (lam + 4))
                xi = 2 / (2 + lam + root)
                def green(d):
                    return (xi**d + xi**(q - d)) / ((1 - xi**q) * root)
                predicted = (6 * green(0) + 2 * green(1) - 8 * green((q - 1) // 2)) / q
                assert isclose(direct, predicted, abs_tol=3e-13)
                cases += 1
    print("Numerical cycle inverse versus spin Fourier sum:", cases)


def gaussian():
    counts = Counter({0: 1})
    variance = F()
    primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
    for q in primes:
        updated = Counter()
        for s, n in counts.items():
            for i in range(q):
                updated[s + spin(i, q)] += n
        counts = updated
        variance += F(q - 1, q)
        assert sum(t * t * n for t, n in counts.items()) == variance * sum(counts.values())
        delta = 1 / sqrt(variance)
        gap = erf(delta / sqrt(2)) / 2
        at_zero = sum(n for t, n in counts.items() if t <= 0) / sum(counts.values())
        assert max(abs(at_zero - .5), abs(at_zero - .5 - gap)) >= gap / 2 - 1e-15
    print("Exact interval convolutions with numerical normal lattice gap:", len(primes))


def corner_price(p, q):
    h = (q - 1) // 2
    kernel = [F(q - 1, q)] + [F(-1, q)] * h
    for _ in range(p):
        current = kernel[0] / 2
        drops = [current]
        for k in range(1, h):
            current += kernel[k]
            drops.append(current)
        assert min(drops) > 0
        kernel = [2 * sum((h - k) * c for k, c in enumerate(drops)) / q]
        for c in drops:
            kernel.append(kernel[-1] - c)
        assert kernel[0] + 2 * sum(kernel[1:]) == 0
    return sum(c * min(2*k + 1, q - 2*k - 1) for k, c in enumerate(drops)) / 2


def corner_coefficients():
    # Interpolate q times the exact price separately on both parity classes, then test
    # several further values. This checks finite identities only.
    cases = 0
    previous = F(1, 64)
    for p in range(1, 6):
        leading = []
        for first in (3, 5):
            n = 2 * p + 2
            points = [(q, q * corner_price(p, q)) for q in range(first, first + 4 * n, 4)]
            coeffs = [F()] * n
            for x, value in points:
                term = [value]
                for y, _ in points:
                    if y == x:
                        continue
                    term = [(a - y * b)/(x - y) for a, b in zip([F()] + term, term + [F()])]
                coeffs = [a + b for a, b in zip(coeffs, term)]
            for q in range(first + 4 * n, first + 4 * (n + 10), 4):
                assert sum(c * q**i for i, c in enumerate(coeffs)) == q * corner_price(p, q)
                cases += 1
            assert coeffs[-2] == 0
            if p >= 2:
                assert coeffs[-3] == F(8 * p - 5, 96) * previous
            leading.append(coeffs[-1])
        assert leading[0] == leading[1]
        if p == 1:
            assert leading[0] == previous
        previous = leading[0]
        beta = sum((-1)**j / (2 * j + 1)**(2 * p + 1) for j in range(20000))
        assert isclose(float(previous), 2 * beta / (pi * (2 * pi)**(2*p)), rel_tol=2e-13)
    print("Exact corner interpolation holdouts, numerical leading-series check:", cases)


def rail_energy():
    cases = 0
    for q in (3, 9, 27):
        for rho in (.125, .25, .6):
            def energy_of(law):
                coarse = q // 3
                return q * sum(a*a for a in law) - coarse * sum(
                    sum(law[i::coarse])**2 for i in range(coarse))

            def ratio_at(h):
                return (1 - rho)**2 / (1 + rho**2 - 2 * rho * cos(2 * pi * h / q))

            low, high = ratio_at(q // 2), ratio_at(1)
            for h in range(1, q):
                if h % 3 == 0:
                    continue
                law = [(1 + cos(2 * pi * h * j / q)) / q for j in range(q)]
                tail = [(1 - rho) / (1 - rho**q) * sum(
                    rho**m * law[(j - m) % q] for m in range(q)) for j in range(q)]
                observed = energy_of(tail) / energy_of(law)
                assert low - 2e-13 <= observed <= high + 2e-13
                assert isclose(observed, ratio_at(h), abs_tol=2e-13)
                cases += 1
    print("Numerical conductor energies from completed tick masses:", cases)


def parent(u):
    if not u % 2:
        return 3 * u // 2, 'A', F(3, 2)
    if u % 4 == 1:
        return (3 * u + 1) // 4, 'C', F(3, 4)
    return (u + 1) // 4, 'V', F(1, 4)


def missed(u, depth):
    while u != 1 and depth >= 0:
        u, letter, _ = parent(u)
        depth -= letter != 'V'
    return depth < 0


def sparse_recovery():
    # Compute each increment by counting true incoming minus outgoing edges.
    cases = 0
    for k in range(8):
        def increment(window):
            incoming = outgoing = 0
            for u in window:
                if u != 1:
                    incoming += missed(u, k)
                outgoing += missed(4 * u - 1, k)
                if u % 3 == 0:
                    outgoing += missed(2 * u // 3, k + 1)
                if u % 3 == 1 and u != 1:
                    outgoing += missed((4 * u - 1) // 3, k + 1)
            return outgoing - incoming

        for n in range(1, 100):
            initial = range(1, n + 1)
            thin = range(7, 4 * n, 12)
            total = sum(missed(u, k) for u in initial)
            assert increment(initial) + increment(thin) == total
            cases += 1
    print("Two exact cuts versus direct misses:", cases)


def mesh():
    cases = 0
    words = 0
    for j in range(2, 11):
        length = 2**j
        m = j // 2
        paths = []
        for u in range(length + 1, 2 * length + 1):
            path = []
            for _ in range(m):
                u, symbol, factor = parent(u)
                path.append((u, symbol, factor))
            paths.append(path)
        for h in (F(2), F(9, 4), F(5, 2), F(3), F(15, 4), F(4), F(5), F(6)):
            exact = sum(any(u > h * length for u, _, _ in path) for path in paths)
            continuous = F()
            actual = 0
            for i in range(1, m + 1):
                prefixes = Counter()
                counts = Counter()
                for path in paths:
                    word = tuple(step[1] for step in path[:i])
                    prefixes[word] += 1
                    if (path[i-1][0] > length * h and
                            all(step[0] <= length * h for step in path[:i-1])):
                        counts[word] += 1
                assert len(prefixes) == 3**i
                expensive = 0
                for word, frequency in prefixes.items():
                    ratio = F(1)
                    denominator = 1
                    top = F(2)
                    for letter in word[:-1]:
                        a = {'A': F(3, 2), 'C': F(3, 4), 'V': F(1, 4)}[letter]
                        denominator *= a.denominator
                        ratio *= a
                        top = min(top, h / ratio)
                    a = {'A': F(3, 2), 'C': F(3, 4), 'V': F(1, 4)}[word[-1]]
                    denominator *= a.denominator
                    ratio *= a
                    assert frequency * denominator == length
                    predicted = max(F(), top - max(F(1), h / ratio)) * frequency
                    assert abs(predicted - counts[word]) <= 2
                    if word[-1] == 'A' and ratio > h / 2:
                        expensive += 1
                    else:
                        assert counts[word] == predicted == 0
                    continuous += predicted
                    actual += counts[word]
                    words += 1
                assert expensive * h <= 3 * F(5, 2)**(i-1)
            assert actual == exact
            assert h * abs(actual - continuous) <= 4 * F(5, 2)**m
            assert h * actual <= 2 * length and h * continuous <= F(3, 2) * length
            cases += 1
    print("First crossing probabilities:", cases, "bands and thresholds,", words, "prefixes")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions for these checks.")
    for check in (runs, binary, median, angular_gap, energy, gaussian, corner_coefficients,
                  rail_energy, sparse_recovery, mesh):
        check()
