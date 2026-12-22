"""Exact finite checks for the signed pair expansion in Thinning.md.

A bit identifies one label. Single-clock patterns run through all equality
partitions at the given prime. Several clocks use direct shift enumeration.
All comparisons use integers. The limiting error estimates require the proof.
"""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial, gcd, prod


def partitions(n, q, code=()):
    if len(code) == n:
        yield code
        return
    for v in range(min(q, 2+max(code, default=-1))):
        yield from partitions(n, q, code+(v,))


def discrepancy(pattern, q):
    """N² times the normalized mean-square discrepancy."""
    return q*sum(v*v for v in Counter(pattern).values())-len(pattern)**2


def project(pattern, q, pair):
    """Project the signed quadratic term onto every size and two-row count."""
    n = len(pattern)
    masks = range(1 << n)
    # All pair coefficients here have been multiplied by q².
    signed = [sum(c for (i, j), c in pair.items() if s & i and s & j) for s in masks]
    sigma = discrepancy(pattern, q)
    assert sigma >= 0 and 2*signed[-1] == sigma-n*(q-1)
    incident = [sum(c for e, c in pair.items() if (1 << i) in e) for i in range(n)]
    # Bound by N sqrt(sigma) + sigma + N(q-1), avoiding square roots.
    assert max(0, sum(map(abs, incident))-sigma-n*(q-1))**2 <= n*n*sigma
    sizes = Counter()
    for s, weight in enumerate(signed):
        sizes[s.bit_count()] += weight
    for k in range(2, n+1):
        assert sizes[k] == signed[-1]*comb(n-2, k-2)

    for nl in range(1, n):
        nr = n-nl
        left = (1 << nl)-1
        right = (1 << n)-1-left
        cross = signed[-1]-signed[left]-signed[right]
        assert cross**2 <= discrepancy(pattern[:nl], q)*discrepancy(pattern[nl:], q)
        joint = Counter()
        for s, weight in enumerate(signed):
            joint[(s & left).bit_count(), (s & right).bit_count()] += weight
        for (u, v), weight in joint.items():
            # Count completions of a specified pair in each row pair.
            a = comb(nl-2, u-2)*comb(nr, v) if u >= 2 else 0
            b = comb(nl, u)*comb(nr-2, v-2) if v >= 2 else 0
            c = comb(nl-1, u-1)*comb(nr-1, v-1) if u and v else 0
            assert weight == a*signed[left]+b*signed[right]+c*cross


def verify(pattern, q):
    n = len(pattern)
    masks = range(1 << n)
    size = int.bit_count
    # True strike sets versus independent strikes, units of 1/q^n.
    raw = Counter(sum(1 << i for i, v in enumerate(pattern) if v == t) for t in range(q))
    left = [raw[s]*q**(n-1) for s in masks]
    right = [(q-1)**(n-size(s)) for s in masks]
    assert sum(left) == sum(right) == q**n
    pair = {(1 << i, 1 << j): q*(pattern[i] == pattern[j])-1
            for i, j in combinations(range(n), 2)}
    v = [0]*len(masks)
    for (i, j), c in pair.items():
        w = c*q**(n-2)
        v[0] += w
        v[i] -= w
        v[j] -= w
        v[i+j] += w
    remainder = [left[s]-right[s]-v[s] for s in masks]
    assert sum(remainder) == 0
    for i in range(n):
        assert sum(remainder[s] for s in masks if s >> i & 1) == 0
    for i, j in pair:
        assert sum(remainder[s] for s in masks if s & i and s & j) == 0
    reconstructed = [0]*len(masks)
    for s in masks:
        m = size(s)
        if m < 3:
            continue
        z = remainder[s]
        reconstructed[s] += z
        reconstructed[0] -= comb(m-1, 2)*z
        for i in range(n):
            if s >> i & 1:
                reconstructed[1 << i] += (m-2)*z
        for i, j in pair:
            if s & i and s & j:
                reconstructed[i+j] -= z
    assert reconstructed == remainder
    bound = sum(2*(size(s)-1)**2*(left[s]+right[s]) for s in masks if size(s) >= 3)
    assert sum(map(abs, remainder)) <= bound
    third = sum(6*comb(size(s), 3)*(left[s]+right[s]) for s in masks)
    assert 3*bound <= 4*third
    if n >= 3:
        actual = sum(6*comb(m, 3) for m in Counter(pattern).values())
        assert third == actual*q**(n-1)+6*comb(n, 3)*q**(n-3)

    # Average the pair operator over an independent available set.
    # Check all atoms before dividing by the independent mass.
    for a, b in [(1, 2), (2, 5)]:
        expected = [0]*len(masks)
        for t in masks:
            mass = a**size(t)*(b-a)**(n-size(t))
            for (i, j), c in pair.items():
                if t & i and t & j:
                    expected[t] += mass*c
                    expected[t-i] -= mass*c
                    expected[t-j] -= mass*c
                    expected[t-i-j] += mass*c
        for t in masks:
            mass = a**size(t)*(b-a)**(n-size(t))
            z = sum(c*(b*bool(t & i)-a)*(b*bool(t & j)-a) for (i, j), c in pair.items())
            assert expected[t]*(b-a)**2 == z*mass
        assert sum(expected) == 0

    project(pattern, q, pair)
    return 1


def pair_charges(common, primes):
    """Signed and unsigned descending charges on one pair in units of 1/M²."""
    earlier = 1
    later = prod(q-1 for q in primes)
    signed = unsigned = correction = 0
    for q in primes:
        later //= q-1
        # M²/q² times true earlier survival and independent later survival.
        weight = earlier*later**2
        signed += weight*(q*(q in common)-1)
        unsigned += weight*(q*(q in common)+1)
        correction += 2*weight
        earlier *= q*(q-2+(q in common))
    return signed, unsigned, correction


def degree(bits, edges):
    return max(sum(bool(i & e) for e in edges) for i in bits)


def check_cycles(n, images):
    """Given incidence with a uniform k-cycle, tally all images of each edge."""
    for k in range(2, n+1):
        cycles = comb(n, k)*factorial(k-1)
        incident = comb(n, 2)-comb(n-k, 2)
        for e, counts in images[k].items():
            total = sum(counts.values())
            assert total*comb(n, 2) == cycles*incident
            if k == 2:
                assert counts[e]*(2*n-3) == total
            else:
                assert counts[e] == 0
            for shared in (0, 1):
                group = {counts[f] for f in images[k] if (e & f).bit_count() == shared}
                assert len(group) <= 1


def several(values, primes, cutoff):
    """Enumerate the true P, the pair table, and every relabelling.

    The survival probability d is a/M. Use denominator M^(n+2) for P and
    pair probabilities, M^n for independent weights and M² for h, U and W.
    """
    n = len(values)
    bits = tuple(1 << i for i in range(n))
    masks = range(1 << n)
    M = prod(primes)
    a = prod(q-1 for q in primes)
    true = [0]*len(masks)
    for u in range(M):
        x = sum(i for i, v in zip(bits, values) if gcd(v+u, M) == 1)
        true[x] += M**(n+1)
    independent = [a**x.bit_count()*(M-a)**(n-x.bit_count()) for x in masks]
    assert sum(true) == sum(independent)*M*M == M**(n+2)
    assert all(sum(true[x] for x in masks if x & i) == a*M**(n+1) for i in bits)
    pair_mass = a*a*M**(n-2)
    joint, h = {}, {}
    charge = correction = 0
    for i, j in combinations(range(n), 2):
        e = bits[i] | bits[j]
        common = [q for q in primes if (values[i]-values[j]) % q == 0]
        h[e] = sum(M*M//q for q in common if q <= cutoff)
        joint[e] = sum(true[x] for x in masks if x & e == e)
        signed, unsigned, extra = pair_charges(common, primes)
        assert joint[e]-pair_mass*M*M == signed*M**n
        charge += 2*unsigned*M**n
        correction += 2*extra*M**n
    excess = sum((true[x]-M*M*independent[x])*x.bit_count()**2 for x in masks)
    assert excess+correction == charge
    assert 2*sum(abs(v-pair_mass*M*M) for v in joint.values()) <= charge

    W = sum((M//q)**2 for q in primes if q <= cutoff)
    U = [sum(w for e, w in h.items() if x & e == e) for x in masks]
    assert sum(U[x]*independent[x] for x in masks) == pair_mass*sum(h.values())
    law_error = sum(abs(true[x]-independent[x]*(M*M+U[x]-comb(x.bit_count(), 2)*W))
                    for x in masks)
    pair_error = sum(abs(joint[e]-pair_mass*(M*M+w-W)) for e, w in h.items())
    support = {e for e, w in h.items() if w}
    delta = degree(bits, support)
    distances, cycles = [], Counter()
    images = {k: {e: Counter() for e in h} for k in range(2, n+1)}
    for perm in permutations(bits):
        image = [sum(j for i, j in zip(bits, perm) if x & i) for x in masks]
        moved = sum(i for i, j in zip(bits, perm) if i != j)
        # Keep the factor two on both sides of each TV comparison.
        full = sum(abs(true[x]-true[image[x]]) for x in masks)
        pairs = sum(abs(joint[e]-joint[image[e]]) for e in joint)
        quadratic = sum(independent[x]*abs(U[x]-U[image[x]]) for x in masks)
        graph = {e for e in h if h[e] != h[image[e]]}
        difference = sum(abs(h[e]-h[image[e]]) for e in graph)
        predicted = pair_mass*difference
        assert abs(full-quadratic) <= 2*law_error
        assert abs(pairs-predicted) <= 2*pair_error

        # Cancellation needs two distinct retained edges in the difference
        # graph. A second edge needs one more vertex or two disjoint ones.
        gap = predicted-quadratic
        bound = 2*degree(bits, graph)*a*M+len(graph)*a*a
        assert 0 <= gap*M*M <= predicted*bound
        assert abs(full-pairs) <= 2*(law_error+pair_error)+gap
        assert difference % 2 == 0
        distances.append((moved, difference//2))
        if moved:
            # There is only one nontrivial cycle iff it covers the support.
            i = moved & -moved
            orbit = 0
            while not orbit & i:
                orbit |= i
                i = image[i]
            if orbit == moved:
                k = moved.bit_count()
                cycles[k, full, pairs] += 1
                for e in h:
                    if e & moved:
                        images[k][e][image[e]] += 1

    check_cycles(n, images)
    assert sum(cycles.values()) == sum(comb(n, k)*factorial(k-1) for k in range(2, n+1))
    if values == (9, 25, 7, 23):
        # In fifteenths, (cycle length, actual TV, half the pair difference).
        unit = 2*M**(n+1)
        assert cycles == {(2, 0, 0): 2, (2, 6*unit, 3*unit): 4,
                          (3, 6*unit, 3*unit): 8, (4, 6*unit, 3*unit): 4,
                          (4, 7*unit, 3*unit): 2}

    # Average the overlap over permutations supported on each possible T.
    for T in masks:
        t = T.bit_count()
        incident = sum(w for e, w in h.items() if T & e)
        overlap = [incident-v for moved, v in distances if not moved & ~T]
        assert len(overlap) == factorial(t) and min(overlap) >= 0
        if t >= 2:
            assert (t-1)*sum(overlap) <= delta*incident*len(overlap)
    return len(distances), len(masks), sum(cycles.values())


def check():
    total = sum(verify(pattern, q) for q in (2, 3, 5, 7, 11)
                for n in range(2, 7) for pattern in partitions(n, q))
    assert total == 1076
    print('PASS |', total, 'residue partitions, signed remainder, third moment bound,',
          'two thinning densities, all sizes and two-row splits.')
    cases = (
        ((9, 25, 7, 23), (3, 5), 3),
        ((25, 65, 23, 63), (5, 7, 11), 7),
        ((1, 23, 41, 53, 67), (11, 13, 17), 13),
        # Repeated coincidences at two primes and a triple strike.
        ((1, 16, 31, 47, 22, 38), (3, 5, 7, 11), 7),
    )
    results = [several(*case) for case in cases]
    moves, supports, cycles = map(sum, zip(*results))
    print('PASS |', len(cases), 'shift laws, signed and unsigned pair charges,',
          moves, 'permutations,', supports, 'supports and', cycles, 'single cycles.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    check()
