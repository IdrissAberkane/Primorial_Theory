"""Chapter 27 VII–IX. Exact finite tests for ordered quantification and recoding.

All bounds use integers or fractions, including the enclosures for enormous
list lengths. A raw zero denotes a still unread name. Its mass is kept until
the specific step at which the finite experiment sends that name to one.
The checks concern finite examples. Logical limits and the conjecture about
intrinsic experiments require separate arguments.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import accumulate, permutations, product
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))


P = [n for n in range(3, 1000, 2) if prime(n)]
M = list(accumulate(P, lambda a, b: a*b, initial=1))
PHI = list(accumulate((p-1 for p in P), lambda a, b: a*b, initial=1))
H = [1-Q(1, m) for m in M]  # D, first nonzero
J = [1-Q(f, m) for f, m in zip(PHI, M, strict=True)]  # Z, first zero


def repetition():
    count = 0
    for r in range(1, 4):
        for m in range(16):
            u = Q(m, 15)
            hits = Counter(sum(x < m for x in xs) for xs in product(range(15), repeat=r))
            exists, every = 1-Q(hits[0], 15**r), Q(hits[r], 15**r)
            assert exists == 1-(1-u)**r and every == u**r
            if (m, r) == (4, 3):
                assert (exists, every) == (Q(2044, 3375), Q(64, 3375))
            count += sum(hits.values())
    print(f"PASS repetition | {count} lists including both endpoints")


def columns():
    total = 0
    histograms = {}
    for k, length in ((1, 4), (2, 2), (2, 3), (2, 4), (3, 2)):
        m, qs = M[k], P[:k]
        arrays, raw, finite = set(), Counter(), Counter()
        for z in range(m**length):
            digits = tuple(tuple(z//q**l % q for q in qs) for l in range(length))
            arrays.add(digits)
            cell = tuple(next((j for j, d in enumerate(col, 1) if d), 0) for col in digits)
            if (k, length, z) == (2, 2, 129):
                assert digits == ((0, 4), (1, 0)) and cell == (2, 1)
            raw[cell] += 1
            finite[tuple(j or 1 for j in cell)] += 1
        assert len(arrays) == m**length
        # Compare with the Cartesian product of ordinary one-address counts.
        names = Counter(next((j for j, q in enumerate(qs, 1) if x%q), 0)
                        for x in range(m))
        assert names[0] == 1 and len(names) == k+1
        assert raw == {cell: prod(names[j] for j in cell)
                       for cell in product(names, repeat=length)}
        names[1] += names.pop(0)
        assert finite == {cell: prod(names[j] for j in cell)
                          for cell in product(names, repeat=length)}
        assert k != 2 or names == {1: 11, 2: 4}
        # Collapsing all larger names to the symbol 0 preserves the sign of
        # every mass difference. Compare total variation with the event of
        # at least one such symbol, including the k=1 degenerate experiment.
        variation = Q(sum(abs(raw[g]-finite[g]) for g in raw), 2*m**length)
        assert variation == Q(sum(v for g, v in raw.items() if 0 in g), m**length)
        assert variation == 1-H[k]**length <= Q(length, m)
        if (k, length) == (2, 2):
            assert variation == Q(29, 225)
        histograms[k, length] = finite
        total += len(arrays)
    print(f"PASS CRT and truncation | {total} digit arrays on {len(histograms)} grids")
    return histograms


def shared_lists():
    # Exhaust all ternary predicates on {1,2} and all eight quantifier
    # strings. Each outer list enters through one of three nonempty subsets.
    # Compare evaluation on a shared last list with exact inner elimination.
    full = (1, 2)
    sets = ((1,), (2,), full)
    laws = []
    for r in (1, 2, 3, 4):
        histogram = Counter(tuple(sorted(set(g))) for g in
                            product([1]*11+[2]*4, repeat=r))
        assert sum(histogram.values()) == 15**r
        laws.append((r, histogram))
    count = 0
    for mask in range(256):
        table = dict(zip(product(full, repeat=3), ((mask >> i) & 1 for i in range(8))))
        for q1, q2, q3 in product((all, any), repeat=3):
            inner = {(x, y, zs): q3(table[x, y, z] for z in zs)
                     for x, y, zs in product(full, full, sets)}
            for xs, ys in product(sets, repeat=2):
                answers = {zs: q1(q2(inner[x, y, zs] for y in ys) for x in xs)
                           for zs in sets}
                wrong = {zs for zs in sets if answers[zs] != answers[full]}
                bad = {zs: any(inner[x, y, zs] != inner[x, y, full]
                               for x, y in product(xs, ys)) for zs in sets}
                misses = [sum(w for z, w in ((1, 11), (2, 4))
                              if inner[x, y, (z,)] != inner[x, y, full])
                          for x, y in product(xs, ys)]
                for r, law in laws:
                    changed = sum(law[zs] for zs in wrong)
                    error = sum(law[zs] for zs in sets if bad[zs])
                    assert changed <= error <= sum(m**r for m in misses)
                    count += 1
    # With untruncated D, the tail beyond 2 can never witness y=1 or y=2.
    names = [1]*10+[2]*4+[0]
    shared = sum(1 in g and 2 in g for g in product(names, repeat=2))
    separate = sum(1 in g[:2] and 2 in g[2:] for g in product(names, repeat=4))
    assert Q(shared, 225) == Q(16, 45) < Q(separate, 15**4) == Q(832, 2025)
    print(f"PASS shared lists | {count} elimination bounds for 256 predicates and 8 prefixes")


def surjections():
    # Names 1, 2, 3 and the entire tail form four cells. Map these to
    # three objects, including every choice of the object with two names.
    weights = (70, 28, 6, 1)
    assert Q(sum(weights[:2]), 105) == Q(14, 15)
    count = 0
    for names in product(range(3), repeat=4):
        if len(set(names)) != 3:
            continue
        physical = [x for x, w in zip(names, weights, strict=True) for _ in range(w)]
        law = Counter(physical)
        for mask in range(8):
            test = [bool(mask & (1 << x)) for x in range(3)]
            u = sum(law[x] for x in range(3) if test[x])
            assert u == sum(test[x] for x in physical)
            assert (u > 0) == any(test) and (u == 105) == all(test)
            count += 1
    print(f"PASS surjections | {count} induced tests with repeated names")


def ordered(histograms):
    cases = 0
    for (k, length), hist in histograms.items():
        m = M[k]
        cumulative = [0]+[int((H[j]+1-H[k])*m) for j in range(1, k+1)]
        for a in range(1, length):
            b = length-a
            win = 0
            for g, n in hist.items():
                xs, ys = g[:a], g[a:]
                first = all(any(y > x for y in ys) for x in xs)
                second = any(all(y > x for x in xs) for y in ys)
                assert first == second == (max(xs) < max(ys))
                win += n*first
            assert win == sum(s**a*(t**b-s**b) for s, t in zip(cumulative, cumulative[1:]))
            if (k, a, b) == (2, 1, 1):
                assert Q(win, m**2) == Q(44, 225)
            cases += sum(hist.values())

    # Infinite D. Truncate the sum over the maximum of Y at j=11.
    sizes = (1, 3, 15, 105)
    rounded = ((24055, 52063, 84483, 97012), (13475, 30967, 65033, 91549),
               (2927, 8238, 29976, 68952), (401, 1191, 5646, 28045))
    levels = list(zip(H[:11], H[1:12]))
    for a, row in zip(sizes, rounded, strict=True):
        for b, value in zip(sizes, row, strict=True):
            low = sum(x**a*(y**b-x**b) for x, y in levels)
            reverse = sum(x**b*(y**a-x**a) for x, y in levels)
            ties = sum((y**a-x**a)*(y**b-x**b) for x, y in levels)
            assert low+reverse+ties == H[11]**(a+b)
            high = low+1-H[11]**b
            assert high <= low+Q(105, M[11])
            assert 2*value-1 < 200000*low < 200000*(low+Q(105, M[11])) < 2*value+1
    print(f"PASS opposing orders | {cases} grid comparisons, 16 entries to five decimals")


def power_bounds(h, r, scale):
    """Enclose h^r by rounding every multiplication outwards at fixed scale."""
    assert (h*scale).denominator == 1 and 0 <= h <= 1
    x = y = int(h*scale)
    a = b = scale
    while r:
        if r%2:
            a = a*x//scale
            b = -(-b*y//scale)
        x = x*x//scale
        y = -(-y*y//scale)
        r //= 2
    return Q(a, scale), Q(b, scale)


def diagonals():
    # Z. The atom of the maximum at j is bounded by the probability
    # of exactly one tail hit, divided by q_j-1.
    for r in range(1, 106):
        prefix_ties = 0
        for j in range(1, 12):
            atom = J[j]**r-J[j-1]**r
            assert 0 < (P[j-1]-1)*atom <= r*(1-J[j])*J[j]**(r-1) <= 1
            prefix_ties += atom**2
            assert J[j]**(2*r) <= j*prefix_ties
            low, high = power_bounds(H[j], r, M[11]*10**12)
            assert low <= H[j]**r <= high
    assert P[127:129] == [727, 733]
    assert J[128]**105 < Q(4, 10**9) < Q(1, 732)
    assert (1-Q(1, 732))/2 > Q("0.4993")

    # D. Enclose finite but very large equal-list examples by summing
    # the maximum formula only from 128 to 132. Earlier or later Y
    # contributes at most F_127 + 1 - F_132 for F_j = H_j^r.
    m = M[128]
    for r, value in ((693147*m//10**6, 2504716994), (7*m, 103165146)):
        bounds = [power_bounds(H[i], r, M[132]*10**30) for i in range(127, 133)]
        lo = 0
        hi = bounds[0][1]+1-bounds[-1][0]
        for (x, y), (a, b) in zip(bounds, bounds[1:]):
            lo += x*max(0, a-y)
            hi += y*(b-x)
        assert value < 10**10*lo < 10**10*hi < value+1
        l, h = bounds[1]
        split_error = h*bounds[0][1]+(1-l)*(1-bounds[2][0])
        assert l*(1-h) <= lo < hi <= h*(1-l)+split_error
    print("PASS equal lengths | 1155 Z atoms and two directed D enclosures at prime 727")


def twins():
    starts = [y for y in range(2, 12) if prime(y) and prime(y+2)]
    assert starts == [3, 5, 11]
    masses = [H[y]-H[y-1] for y in starts]
    assert masses == [Q(2, 35), Q(4, 5005), Q(12, 1236789689135)]
    assert sum(masses[:2]) == Q(58, 1001)
    assert sum(masses[:2])+1-H[5] == Q(67, 1155)
    assert M[11] == 3710369067405 and sum(masses)*M[11] == 214986419526
    assert sum(masses)+1-H[11] < Q(1, 15)
    for x in range(1, 13):
        u = sum((H[y]-H[y-1] for y in starts if y > x), Q(0))
        assert (u == 0) == (x >= 11)
        assert all((1-u)**r == 1 for r in (1, 3, 15, 105)) == (x >= 11)
    print("PASS twin starts | 3, 5, 11 and an unread tail of 1/3710369067405")


def distortion(a, b):
    """Multiplicative price factor for an event. None means singular."""
    return Q(1) if a == b else None if not a*b else Q(max(a, b), min(a, b))


def subsets(weights):
    totals = [0]
    for n in weights:
        totals += [v+n for v in totals]
    return totals


def recoding():
    laws = [r for r in product(range(7), repeat=3) if sum(r) == 6]
    for u, v in product(laws, repeat=2):
        atoms = [distortion(a, b) for a, b in zip(u, v)]
        events = [distortion(a, b) for a, b in zip(subsets(u), subsets(v))]
        assert (None in atoms) == (None in events)
        if None not in atoms:
            assert max(events) == max(atoms)
            assert all(max(x, y) <= max(atoms) for x, y in zip(events, reversed(events)))
    print(f"PASS one trial | {len(laws)**2} pairs of laws including singular changes")

    # Distinct laws in different positions. Check all events of up to
    # three independent binary trials, including events of mixed outcomes.
    binary = [(1, 3), (2, 2), (3, 1)]
    count = 0
    for r in (1, 2, 3):
        for pairs in product(tuple(product(binary, repeat=2)), repeat=r):
            top = prod(max(distortion(a, b) for a, b in zip(u, v)) for u, v in pairs)
            u, v = (subsets([prod(row) for row in product(*law)]) for law in zip(*pairs))
            assert all(a <= b*top and b <= a*top for a, b in zip(u, v))
            if len(set(pairs)) == 1:
                assert any(a and (a == b*top or b == a*top) for a, b in zip(u, v))
            count += len(u)
    for r in range(1, 33):
        assert distortion(2**r, 1) == 2**r
    print(f"PASS products | {count} event comparisons and powers through 32 repetitions")


def permutations_and_tails():
    n = 7
    d = [int((H[j]-H[j-1])*M[n]) for j in range(1, n+1)]
    count = 0
    for perm in permutations(range(n)):
        moved = [j for j in range(n) if perm[j] != j]
        if moved:
            i = max(moved)
            assert perm[i] < i and d[perm[i]] > (P[i-1]-1)*d[i]
        count += 1
    assert Q(d[0], d[1]) == Q(5, 2)
    for j in range(1, 129):
        assert (H[j]-H[j-1])/(H[j+1]-H[j]) > P[j-1]-1
        assert (J[j]-J[j-1])/(J[j+1]-J[j]) == Q(P[j], P[j-1]-1)
        assert (1-J[j])/(1-H[j]) == PHI[j] >= 2**j
    assert PHI[3] == 48
    # Two binary tests. All 16 Boolean events agree exactly when the
    # four joint cells agree. Equal marginals alone allow disagreements.
    joint = [r for r in product(range(5), repeat=4) if sum(r) == 4]
    different = 0
    for u, v in product(joint, repeat=2):
        assert (subsets(u) == subsets(v)) == (u == v)
        if u != v and u[1]+u[3] == v[1]+v[3] and u[2]+u[3] == v[2]+v[3]:
            assert u[3] != v[3]
            different += 1
    assert different > 0
    print(f"PASS names and tails | {count} permutations, 128 ratios, "
          f"{len(joint)**2} joint pairs including {different} with equal margins only")


def finite_symmetries():
    """Finite examples for CH27.CONJ001. No intrinsic rule is assumed."""
    rows = checks = 0
    for m in range(1, 7):
        # Exhaust laws with denominator m. One rotation generates the group.
        for law in product(range(m+1), repeat=m):
            if sum(law) == m:
                assert (law == law[1:]+law[:1]) == (law == (1,)*m)
                rows += 1
        # Treat both tests jointly. For every choice of the two tests and
        # every rotation on the larger group, compare all four cell counts
        # with twice those downstairs, including cells of zero mass.
        before = checks
        for a, b in product(range(1 << m), repeat=2):
            cells = [((a >> i) & 1, (b >> i) & 1) for i in range(m)]
            base = Counter(cells)
            for shift in range(2*m):
                lifted = Counter(cells[((i+shift) % (2*m)) % m] for i in range(2*m))
                assert lifted == base+base
                checks += 1
        if m == 3:
            assert checks-before == 384
    print(f"PASS finite symmetries | {rows} laws and {checks} rotated joint lifts, "
          "including 384 from three to six")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    repetition()
    grids = columns()
    shared_lists()
    surjections()
    ordered(grids)
    diagonals()
    twins()
    recoding()
    permutations_and_tails()
    finite_symmetries()
