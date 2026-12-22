"""Finite integer and rational checks for weighted observations and prime injection."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def rise(w, cycle):
    last = w[-1] if cycle else 0
    total = 0
    for v in w:
        total += max(0, v - last)
        last = v
    return total


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def profile(scores, placements, cap):
    best = [0] * (len(scores) * cap + 1)
    for w, cost in placements:
        best[cost] = max(best[cost], dot(w, scores))
    for j in range(1, len(best)):
        best[j] = max(best[j], best[j - 1])
    return best


def check_run_curves():
    cases = 0
    for size in range(1, 7):
        for cyclic in (False, True):
            indicators = [(w, rise(w, cyclic)) for w in product(range(2), repeat=size)]
            placements = [(w, rise(w, cyclic)) for w in product(range(3), repeat=size)]
            for f in product((-2, 1, 3), repeat=size):
                a = profile(f, indicators, 1)
                b = profile(f, placements, 2)
                assert all(2*y >= x+z for x, y, z in zip(a, a[1:], a[2:]))
                assert all(v == a[j//2] + a[(j+1)//2] for j, v in enumerate(b))
                cases += 1
            for forbidden, _ in indicators:
                if not any(forbidden):
                    continue
                gap = [0] * (size + 1)
                possible = [set() for _ in range(2 * size + 1)]
                for w, j in indicators:
                    if not dot(w, forbidden):
                        gap[j] = max(gap[j], sum(w))
                for j in range(1, size + 1):
                    gap[j] = max(gap[j-1], gap[j])
                for w, j in placements:
                    if not dot(w, forbidden):
                        possible[j].add(sum(w))
                achieved = set()
                for j, masses in enumerate(possible):
                    achieved.update(masses)
                    assert achieved == set(range(1 + gap[j//2] + gap[(j+1)//2]))
    f = [1-3*(gcd(i, 12) == 1) for i in range(12)]
    bits = [(w, rise(w, True)) for w in product(range(2), repeat=12)]
    assert profile(f, bits, 1)[:5] == [0, 3, 6, 7, 8]
    return cases


def check_lifts():
    cases = 0
    for q in range(1, 7):
        # Any multiset of interval vectors can be separated by whole turns.
        arcs = set()
        for start in range(q):
            a = [0] * q
            for i in range(2 * q):
                a[(start + i) % q] += 1
                arcs.add(tuple(a))
        by_size = {u: [] for u in range(1, 2 * q + 1)}
        for w in arcs:
            by_size[sum(w)].append(w)
        price = {(0,) * q: 0}
        for u in sorted(product(range(3), repeat=q), key=sum):
            if not any(u):
                continue
            cost = 1 + min(price[tuple(x-y for x, y in zip(u, arc))]
                           for t in range(1, sum(u) + 1) for arc in by_size[t]
                           if all(x >= y for x, y in zip(u, arc)))
            assert cost == max(1, rise(u, True))
            price[u] = cost
            cases += 1
    return cases


def variance(lst):
    return F(sum(x*x for x in lst), len(lst)) - F(sum(lst), len(lst)) ** 2


def check_injection():
    weights = (1, 1, 0, 0, 0)
    pairs = [weights[i]+weights[j] for i, j in combinations(range(5), 2)]
    assert variance(pairs) == F(9, 25)
    for d, v in [(1, 14), (2, 4)]:
        assert variance([x + weights[(i+d) % 5] for i, x in enumerate(weights)]) == F(v, 25)
    for q in (2, 3, 5, 7):
        for b in product(range(3), repeat=q):
            for u in range(q+1):
                losses = [sum(b[i] for i in s) for s in combinations(range(q), u)]
                assert variance(losses) == F(u*(q-u), q*(q-1)) * (
                    sum(x*x for x in b) - F(sum(b)**2, q))
    # Direct physical census, independent of the inclusion-exclusion proof.
    P = 510510
    left = sum(gcd(n, P) == 1 for n in range(1, P//2, 19))
    right = sum(gcd(n, P) == 1 for n in range(P//2 + (1-P//2) % 19, P, 19))
    assert (left, right) == (2427, 2422)
    assert sum(gcd(n, P) == 1 for n in range(P//2)) == 46080
    w = [0, 1, 0, 1, 2, 1]
    ok = [((1+6*t) % 12 != 7 and (1+6*t) % 18 != 7) for t in range(6)]
    assert dot(w, ok) == 0 and sum(ok) == 2 and sum(w) == 5
    assert (sum(w[1::2]), sum(w[1::3]), sum(w[1::6])) == (3, 3, 1)
    for shift, desired in [(0, F(1, 4)), (1, F(3, 4))]:
        freq = []
        for z in range(4):
            keep = [(3*z+j) % 12 for j in range(4) if (3*z+j) % 3 == shift]
            freq.append(F(keep.count(shift), len(keep)) - F(1, 4))
        assert max(freq) == desired


def check_mixture():
    primes = (2, 3, 5)
    cases = 0
    for caps in product(*(range(q) for q in primes)):
        rho = prod(F(q-u, q) for q, u in zip(primes, caps))
        menus = list(product(*(list(combinations(range(q), u)) for q, u in zip(primes, caps))))
        draws = []
        for bits in product(range(2), repeat=3):
            d = prod(q for q, bit in zip(primes, bits) if bit)
            prob = prod(F(u if bit else q-1-u, q-1)
                        for q, u, bit in zip(primes, caps, bits))
            draws.append((d, prob))
        for w in [(1,), (1,)*37, (1,0,2,2,0,2,1), (2,3,1,1,-1,0,0,-2)]:
            samples = [sum(x for i, x in enumerate(w)
                           if all(i % q not in b for q, b in zip(primes, menu))) for menu in menus]
            assert F(sum(samples), len(samples)) == rho * sum(w)
            induced = sum(prob * (sum(sum(w[r::d])**2 for r in range(d))-F(sum(w)**2, d))
                          for d, prob in draws)
            assert variance(samples) == rho * induced
            if min(w) >= 0:
                assert induced <= sum(w) * rise(w, False)
            cases += 1
    return cases


def check_maximal():
    # One period suffices when comparing the maximal prefix average to a threshold.
    for n in range(1, 8):
        for w in product(range(3), repeat=n):
            twice = w+w
            maxes = [max(F(sum(twice[a:a+i]), i) for i in range(1, n+1)) for a in range(n)]
            for threshold in (F(1, 2), F(1), F(3, 2)):
                assert threshold * sum(y > threshold for y in maxes) <= sum(w)
    # Check the elementary Fourier-envelope estimate on both sides of D=H.
    for d in range(1, 61):
        for h in range(1, 31):
            assert sum(min(h, F(d, 2*min(i, d-i)))**2 for i in range(1, d)) <= 2*d*h


def check_spectral():
    """Conductor incidence, grid masses and conditional square means."""
    from math import lcm
    # Tuple counts and uniform marginals after enlargement to complete grids.
    patterns = 0
    for ds in product((1, 2, 3, 5, 6, 10, 15, 30), repeat=4):
        if tuple(sorted(ds)) != ds:
            continue
        if any(sum(d % q == 0 for d in ds) == 1 for q in (2, 3, 5)):
            continue
        period = lcm(*ds)
        count = prod(ds)//period
        marginals = [[0]*d for d in ds]
        for triple in product(*(range(d) for d in ds[:3])):
            need = -sum(i*(period//d) for i, d in zip(triple, ds)) % period
            if need % (period//ds[3]):
                continue
            for row, i in zip(marginals, triple+(need//(period//ds[3]),)):
                row[i] += 1
        assert all(row == [count//d]*d for d, row in zip(ds, marginals))
        patterns += 1

    # Conditional mean after fixing the shape at 5. For each new subset
    # at 7 use all rotations. Compare the random-divisor law on the old axis.
    tests = 0
    for old in combinations(range(5), 2):
        for u in range(1, 7):
            choices = list(combinations(range(7), u))
            rho = F(3*(7-u), 35)
            for length in (1, 2, 5, 7, 11, 24, 35, 38):
                samples = [sum(t % 5 not in old and t % 7 not in fresh
                               for t in range(a, a+length))
                           for fresh in choices for a in range(35)]
                predicted = F(0)
                for d, probability in [(1, 1-F(u, 6)), (7, F(u, 6))]:
                    projected = sum(sum(t % 5 not in old for t in range(a+r, a+length, d))**2
                                    for a in range(5) for r in range(d))
                    predicted += probability * F(projected, 3)
                assert variance(samples)/rho == predicted-rho*length**2
                tests += 1
    print('Spectral checks', patterns, 'incidence patterns and', tests, 'conditional squares')


if __name__ == "__main__":
    check_spectral()
    check_injection()
    check_maximal()
    print("weights:", check_run_curves(), "curves,", check_lifts(), "lifts,",
          check_mixture(), "mixtures, all injection and maximal checks passed")
