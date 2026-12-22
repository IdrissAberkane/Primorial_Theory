"""Exact finite checks for Thinning.md. A mask uses one bit per named site.

Each clock is a list of equally likely strike masks. Repetition implements
rational probabilities, including dependence between sites at one clock.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, isqrt, lcm, perm, prod


def primes(z):
    return [q for q in range(2, z+1) if all(q % j for j in range(2, isqrt(q)+1))]


def clock(q, menus):
    return tuple(sum(1 << i for i, t in enumerate(menus) if u in t) for u in range(q))


def labels(n, S):
    return [i for i in range(n) if S >> i & 1]


def restrict(n, S, strikes):
    """Compress the remaining labels in increasing order."""
    live = labels(n, S)
    return tuple(sum(((m >> j) & 1) << i for i, j in enumerate(live)) for m in strikes)


def next_law(weights, strikes):
    result = [0]*len(weights)
    for S, mass in enumerate(weights):
        if mass:
            for T in strikes:
                result[S & ~T] += mass
    return result


def inclusion(n, clocks):
    """Count all completions admitting A, then invert on the subset lattice."""
    W = [prod(sum(not (T & A) for T in strikes) for strikes in clocks)
         for A in range(1 << n)]
    exact = W.copy()
    for i in range(n):
        bit = 1 << i
        for A in range(1 << n):
            if not (A & bit):
                exact[A] -= exact[A | bit]
    return W, exact


def action(order):
    return [sum(1 << order[i] for i in labels(len(order), A))
            for A in range(1 << len(order))]


@lru_cache(None)
def actions(n):
    return [action(p) for p in permutations(range(n))]


def moved(weights, image):
    return F(sum(abs(weights[A]-weights[B]) for A, B in enumerate(image)), 2*sum(weights))


def distance(n, weights):
    """Exact minimum TV to an exchangeable law by maximizing common mass.

    Raise each shell's constant weight from one breakpoint to the next.
    The gain per unit of budget is the fraction still above the old level.
    These slopes decrease in each shell, so taking the largest first is optimal.
    """
    chunks = []
    for k in range(n+1):
        row = sorted(w for A, w in enumerate(weights) if A.bit_count() == k)
        prev = 0
        for i, end in enumerate(row):
            if end > prev:
                chunks.append((F(len(row)-i, len(row)), len(row)*(end-prev)))
                prev = end
    total = left = sum(weights)
    overlap = F(0)
    for slope, cost in sorted(chunks, reverse=True):
        take = min(left, cost)
        overlap += take*slope
        left -= take
    assert left == 0
    return 1-overlap/total


def group(n, W, weights):
    defects = []
    for image in actions(n):
        defect = moved(weights, image)
        assert (defect == 0) == all(W[A] == W[B] for A, B in enumerate(image))
        defects.append(defect)
    by_size = all(len({w for A, w in enumerate(W) if A.bit_count() == k}) == 1
                  for k in range(n+1))
    D = distance(n, weights)
    assert (D == 0) == by_size
    assert D <= max(defects) <= 2*D
    return defects.count(0), max(defects), D


def pairs(S):
    k = S.bit_count()
    return k*(k-1)


def audit(n, clocks, symmetries=False):
    """Compare direct successive removals, inversion, pair charges and variance."""
    W, weights = inclusion(n, clocks)
    total = prod(map(len, clocks))
    assert sum(weights) == W[0] == total and min(weights) >= 0
    if symmetries:
        group(n, W, weights)
    if n == 0:
        assert weights == [total]
        return weights

    rates = []
    for strikes in clocks:
        counts = {sum((T >> i) & 1 for T in strikes) for i in range(n)}
        assert len(counts) == 1
        a = F(counts.pop(), len(strikes))
        assert a < 1
        rates.append(a)

    d = prod((1-a for a in rates), start=F(1))
    suffix = d
    B = correction = F(0)
    prefix = [0]*((1 << n)-1) + [1]
    for strikes, a in zip(clocks, rates):
        suffix /= 1-a
        joint = sum(m*pairs(S & T) for S, m in enumerate(prefix) if m for T in strikes)
        actual = F(joint, sum(prefix)*len(strikes))
        second = F(sum(m*pairs(S) for S, m in enumerate(prefix)), sum(prefix))
        B += suffix**2*(actual+a*a*second)
        correction += 2*(a*suffix)**2*second
        prefix = next_law(prefix, strikes)
    assert prefix == weights and suffix == 1

    counts = [0]*(n+1)
    for S, mass in enumerate(weights):
        counts[S.bit_count()] += mass
    mean = F(sum(k*m for k, m in enumerate(counts)), total)
    variance = F(sum(k*k*m for k, m in enumerate(counts)), total)-mean**2
    excess = variance-n*d*(1-d)
    factorial2 = F(sum(k*(k-1)*m for k, m in enumerate(counts)), total)
    assert mean == n*d and all(W[1 << i] == d*total for i in range(n))
    assert excess + correction == B
    assert variance == factorial2 + mean - mean**2

    independent = [d**k*(1-d)**(n-k) for k in range(n+1)]
    tv = sum(abs(F(m, total)-independent[S.bit_count()]) for S, m in enumerate(weights))/2
    pair_error = 2*sum(abs(F(W[A], total)-d*d) for A in range(1 << n) if A.bit_count() == 2)
    assert max(tv, pair_error) <= B
    if all(2*a < 1 for a in rates):
        c = prod((1-(a/(1-a))**2 for a in rates), start=F(1))
        assert 0 < c <= 1
        assert B <= excess + 2*(1/c-1)*factorial2
    return weights


def general():
    # The first three pass bits have even parity. The fourth is a fair bit.
    # Every pair is independent, but the full labelled law is not exchangeable.
    parity = tuple(15 ^ S for S in range(16) if (S & 7).bit_count() % 2 == 0)
    W, law = inclusion(4, [parity])
    assert W[7] == 0 and W[11] == 1
    assert all(W[A] == 2 for A in range(16) if A.bit_count() == 2)
    assert group(4, W, law)[:2] == (6, F(1, 2))
    assert audit(4, [parity]) == law
    audit(4, [[0, 0, 0, 15], [0, 0, 3, 12], [0, 1, 2, 4, 8]], True)
    audit(4, [], True)
    audit(0, [[0, 0]], True)

    # Unequal one-site rates are allowed in the inversion and stabilizer.
    W, law = inclusion(3, [[0, 1, 3, 3, 7], [0, 2, 4]])
    assert group(3, W, law)[0] == 1

    for q in primes(113):
        p = audit(2, [clock(q, [{0}, {1}])])
        assert p == [0, 1, 1, q-2]
        assert sum(abs(q*v-w) for v, w in zip(p, (1, q-1, q-1, (q-1)**2))) == 4

    # Singleton strikes at three, singleton or double strikes at five.
    # Fix a representative first menu under translation of each clock.
    systems = 0
    for i, j in product(range(3), repeat=2):
        A = clock(3, [{0}, {i}, {j}])
        for first in ((0,), (0, 1), (0, 2)):
            for u, v in product(combinations(range(5), len(first)), repeat=2):
                B = clock(5, [first, u, v])
                assert audit(3, [A, B], True) == audit(3, [B, A])
                systems += 1
    assert systems == 2025
    return systems


def shifted(values, q, twin=False):
    signs = (-1, 1) if twin else (0,)
    return clock(q, [{(a-v) % q for a in signs} for v in values])


def direct(values, modulus, step=1, start=0, twin=False):
    """Enumerate actual displacements on one cyclic wheel."""
    hist = [0]*(1 << len(values))
    for u in range(start, modulus, step):
        bitset = 0
        for i, v in enumerate(values):
            t = v+u
            if gcd(t*t-1 if twin else t, modulus) == 1:
                bitset |= 1 << i
        hist[bitset] += 1
    return hist


def residuals(n, clocks):
    """Every prefix, retaining the actual survivors. Equal live sets share a law."""
    count = 0
    base = [0]*((1 << n)-1)+[1]
    full = inclusion(n, clocks)[1]
    for k in range(len(clocks)+1):
        reconstruction = [0]*(1 << n)
        for live, mult in enumerate(base):
            if not mult:
                continue
            rest = [restrict(n, live, strikes) for strikes in clocks[k:]]
            law = audit(live.bit_count(), rest)
            for S, mass in enumerate(law):
                original = sum(1 << i for j, i in enumerate(labels(n, live)) if S >> j & 1)
                reconstruction[original] += mult*mass
            count += 1
        assert reconstruction == full
        if k < len(clocks):
            base = next_law(base, clocks[k])
    return count


def twins():
    tests = 0
    for centres in (range(6), [0, 6, 12, 18, 30, 42], [72, 78, 84, 90, 96]):
        for primeset in ((2, 3, 5, 7), (5, 7, 11)):
            clocks = [shifted(centres, q, True) for q in primeset]
            expected = direct(centres, prod(primeset), twin=True)
            for order in permutations(clocks):
                assert audit(len(centres), order) == expected
                tests += 1
            residuals(len(centres), clocks)
    return tests


def four():
    values = (9, 25, 7, 23)
    assert direct(values, 30, step=30)[12] == 1
    even = direct(values, 30, step=2)
    clocks = [shifted(values, q) for q in (3, 5)]
    assert audit(4, clocks) == even
    assert group(4, *inclusion(4, clocks)) == (4, F(7, 15), F(3, 10))
    assert Counter(moved(even, image) for image in actions(4)) == {
        F(0): 4, F(2, 5): 16, F(7, 15): 4}
    assert moved(even, action((2, 3, 0, 1))) == F(7, 15)
    assert moved(direct(values, 30), action((2, 3, 0, 1))) == F(7, 30)
    assert moved(even, action((3, 2, 1, 0))) == 0
    for u in range(30):
        assert all(gcd(v+u, 30) == gcd(w-32-u, 30) for v, w in zip(values, values[::-1]))
    for u, actual in ((0, (25, 7, 23)), (2, (9, 23)), (4, (9, 25, 7))):
        assert tuple(v for v in values if gcd(v+u, 6) == 1) == actual
        assert len({v % 5 for v in actual}) == len(actual)
        W, p = inclusion(len(actual), [shifted(actual, 5)])
        assert group(len(actual), W, p)[0] == factorial(len(actual))
        assert p[-1] == 5-len(actual)
        assert all(p[-1-(1 << j)] == 1 for j in range(len(actual)))
        assert direct(actual, 30, step=6, start=u) == p


def rows(z, base, offsets):
    result = []
    for a in offsets:
        row = []
        n = 1
        while n*base**n+a <= z*z:
            if z < n*base**n+a:
                row.append(n*base**n+a)
            n += 1
        result.append(row)
    return result


def joint(law, W, l, r):
    hist = Counter()
    split = (1 << l)-1
    for A, mass in enumerate(law):
        hist[(A & split).bit_count(), (A >> l).bit_count()] += mass
    for i, j in product(range(l+1), range(r+1)):
        actual = sum(v*perm(a, i)*perm(b, j) for (a, b), v in hist.items())
        target = factorial(i)*factorial(j)*sum(w for A, w in enumerate(W)
            if (A & split).bit_count() == i and (A >> l).bit_count() == j)
        assert actual == target
    return hist


def signs():
    voids = {5: F(0), 7: F(3, 35), 11: F(4, 55), 13: F(19, 1001), 17: F(8291, 255255)}
    tests = completions = 0
    for z in range(5, 18):
        plus, minus = rows(z, 2, (1, -1))
        values = plus+minus
        qs = primes(z)
        modulus = prod(qs)
        clocks = [shifted(values, q) for q in qs]
        W, law = inclusion(len(values), clocks[1:])
        even = direct(values, modulus, step=2)
        odd = direct(values, modulus, step=2, start=1)
        assert even == law and odd[0] == modulus//2
        assert audit(len(values), clocks) == [a+b for a, b in zip(even, odd)]
        hist = joint(even, W, len(plus), len(minus))
        if z in voids:
            assert F(hist[0, 0], modulus//2) == voids[z]
        if z == 5:
            assert hist == Counter({(1, 1): 7, (2, 1): 2, (1, 2): 2, (0, 2): 1,
                                    (2, 0): 1, (1, 0): 1, (0, 1): 1})
        completions += modulus
        tests += residuals(len(values), clocks)
    return tests, completions


def activation():
    for b in (2, 3, 6, 10, 12):
        primes_b = [q for q in primes(b) if b % q == 0]
        M = prod(primes_b)
        for a, c in combinations(range(-5, 6), 2):
            common = sum(gcd((u+a)*(u+c), M) == 1 for u in range(M))
            assert common == prod(q-len({a % q, c % q}) for q in primes_b)
    for base, offsets in ((2, (0, 1)), (3, (-1, 0, 1)), (6, (0, 1, 2, 3))):
        z = 11
        values = sum(rows(z, base, offsets), [])
        qs = primes(z)
        law = audit(len(values), [shifted(values, q) for q in qs])
        assert law == direct(values, prod(qs))
        for q in qs:
            if base % q == 0:
                for a, row in zip(offsets, rows(z, base, offsets)):
                    assert all(v % q == a % q for v in row)


def periods():
    # Bound the tail of 3 sum_{s>=5} 1/s! by a geometric series after s=10.
    assert 3*(sum(F(1, factorial(j)) for j in range(5, 11))
              + F(12, 11*factorial(11))) < F(3, 100)
    assert 4*5+10 < 40
    tests = 0
    for b in range(2, 11):
        qs = [q for q in primes(11) if b % q]
        for k in range(1, 4):
            for selected in combinations(qs, k):
                m = prod(selected)
                P = lcm(*(q*(q-1) for q in selected))
                assert P % m == 0 and P <= m*m
                hist = Counter((n*pow(b, n, m)+3) % m for n in range(P))
                assert len(hist) == m and set(hist.values()) == {P//m}
                tests += 1
    return tests


def retained_pairs(available, match, p):
    """Probability that independent thinning of these labels gives one matched pair."""
    k = available.bit_count()
    if k < 2:
        return F(0)
    return sum(available & A == A for A in match)*p*p*(1-p)**(k-2)


def replacements(n, clocks, match, t):
    """Telescope the detector against independent strikes, resolving |J|=2."""
    change = F(0)
    prefix = [0]*((1 << n)-1)+[1]
    d = prod((F(len(c)-1, len(c)) for c in clocks), start=F(1))
    independent = retained_pairs((1 << n)-1, match, d*t)
    for strikes in clocks:
        q = len(strikes)
        d /= F(q-1, q)
        p = d*t
        for S, mass in enumerate(prefix):
            if not mass:
                continue
            N = S.bit_count()
            second = F(sum(pairs(T & S) for T in strikes), q) + F(pairs(S), q*q)
            two = many = F(0)
            for J in range(1 << n):
                k = J.bit_count()
                if k < 2 or J & S != J:
                    continue
                chance = p**k*(1-p)**(N-k)
                true = F(sum((J & ~T) in match for T in strikes), q)
                delta = true-retained_pairs(J, match, F(q-1, q))
                if k == 2:
                    shared = any((T & J) == J for T in strikes)
                    predicted = F(q-1 if shared else -1, q*q) if J in match else F(0)
                    assert predicted == delta
                    two += chance*delta
                else:
                    many += chance*delta
            assert abs(many) <= second*p*p*N*p
            change += F(mass, sum(prefix))*(two+many)
        prefix = next_law(prefix, strikes)
    return independent + change

def detector(values, y, z, u):
    """Only the live labels matter. Score all possible final subsets directly."""
    prefix = prod(primes(y))
    live = [v for v in values if gcd(v+u, prefix) == 1]
    n = len(live)
    qs = [q for q in primes(z) if q > y]
    clocks = [shifted(live, q) for q in qs]
    law = audit(n, clocks)
    assert law == direct(live, prod(primes(z)), step=prefix, start=u)
    match = [(1 << i) | (1 << j) for i, j in combinations(range(n), 2)
             if any((live[i]-live[j]) % q == 0 for q in qs if q <= 2*y)]
    pi = F(len(match), comb(n, 2))
    D = distance(n, law)
    for t in (F(1, 5), F(1, 2), F(1)):
        # Given K, any specified pair is the retained set with probability
        # t^2 (1-t)^(K-2) if both labels were present.
        matched = exactly_two = F(0)
        for A, mass in enumerate(law):
            k = A.bit_count()
            if k >= 2:
                p = F(mass, sum(law))*t*t*(1-t)**(k-2)
                matched += p*sum(A & m == m for m in match)
                exactly_two += p*comb(k, 2)
        assert matched == replacements(n, clocks, match, t)
        score = matched-pi*exactly_two
        assert abs(score) <= D
    return match, matched, exactly_two, score


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions for the finite checks.')
    four()
    assert detector((9, 25, 7, 23), 2, 5, 0) == ([6], F(2, 15), F(3, 5), F(1, 30))
    assert detector((25, 65, 23, 63), 3, 11, 0) == ([3], F(12, 77), F(117, 385), F(3, 55))
    # Two distinct primes in the matching band, then an extra late prime.
    assert len(detector((1, 23, 41, 53, 67), 7, 17, 0)[0]) == 5
    print('PASS | Four labels, both swap laws, three early histories, three detection scores.')
    activation()
    print('PASS |', general(), 'two-clock systems in both orders,', twins(), 'twin orders,',
          periods(), 'complete periods.')
    histories, shifts = signs()
    print('PASS |', histories, 'residual laws and', shifts, 'shifts over 13 cutoffs, both parities.')
