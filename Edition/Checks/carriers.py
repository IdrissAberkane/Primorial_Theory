"""Finite tests of carrier windows and ACV births, independent of book scripts.

python3 carriers.py           standard-library tests
python3 carriers.py --large   also verify the 15-trit certificate using NumPy

Run without -O. All comparisons are integer or rational.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, comb
import sys


def carrier(m, start, Q):
    """Expand actual maps, including the initial C loop, on one common interval."""
    h = m//2
    L = Q*3**h
    assert m == 2*h and Q % 3**(h+1) == 0
    # Return chronological words from a backward stopping tree.
    def decode(s, cost):
        if cost >= m:
            yield s, cost
        else:
            for letter, width in zip("ACV", (1, 2, 2)):
                yield from decode(letter+s, cost+width)
    groups = {}
    for word, e in decode("", 0):
        M, d, D = 1, 0, 1
        for c in word:
            A, b, C = {"A": (2, 0, 3), "C": (4, 1, 3), "V": (4, 1, 1)}[c]
            M, d, D = A*M, A*d+b*D, C*D
        assert M == 2**e
        u = d*pow(M, -1, D) % D
        beta = ((M*u-d)//D) % (2**m)
        counts = [0]*Q
        for x in range(start + (u-start) % D, start+L, D):
            counts[((M*x-d)//D) % Q] += 1
        groups.setdefault(beta, []).append((M, D, counts))
    assert len(groups) == 2**m
    completed, split = Counter(), Counter()
    lab, missing, grouped = F(0), F(0), F(0)
    # Deficiency relative to the reference total L, before normalization.
    # Work in units of one grouped cell's reference weight L/(2^m Q).
    for leaves in groups.values():
        assert len(leaves) in (1, 2)
        D = min(d for _, d, _ in leaves)
        j = next(k for k in range(m+1) if D == 3**k)
        completed[j] += 1
        if len(leaves) == 2:
            split[j] += 1
            assert sorted(d for _, d, _ in leaves) == [D, 3*D]
        actual = [F(0)]*Q
        for M, d, counts in leaves:
            assert M == 2**m*len(leaves)
            for i, count in enumerate(counts):
                weight = F(d*count, 3**h*len(leaves))
                actual[i] += weight
                lab += max(0, F(1, len(leaves))-weight)
        grouped += sum(max(0, 1-x) for x in actual)
        missing += actual.count(0)
    assert all(completed[j] == comb(m, j) for j in range(m+1))
    for j in range(m+1):
        unfinished = sum(comb(m-i-1, j-1) for i in range(1, m, 2)
                         if j > 0 and j-1 <= m-i-1)
        assert split[j] == unfinished
    assert (grouped-missing)/Q == F(split[h], 3)
    p = sum(completed[j] for j in range(h+1, m+1))  # in units 1/2^m
    a = sum(F(completed[j], 3**(j-h)) for j in range(h+1, m+1))
    b = sum(F(split[j], 3**(j-h+1)) for j in range(h+1, m+1))
    assert p-lab/Q == a-b-F(split[h], 3)
    saved = p-missing/Q
    assert a <= saved <= a+b
    if start == 1:
        assert saved == a+b
    if (4*start-1) % (3**m*Q) == 0:
        assert saved == a
    return saved


def check_carriers():
    for m in (2, 4, 6, 8):
        Q = 3**(m//2+1)
        for start in (1, 13, 577, pow(4, -1, 3**m*Q)):
            carrier(m, start, Q)
    # m=2 has no unfinished prefix above the centre. m=4 has one,
    # allowing an exact average over all 27*81 starts via a smaller cycle.
    # At high j=3, the one unfinished word is a terminal 1 after three
    # zeros. Compute the two input residue sets separately.
    D, Q, L = 27, 27, 243
    P = D*Q
    both = 0
    for target in range(Q):
        c = (pow(8, -1, P)*D*target) % P
        u = ((1+c)*pow(4, -1, P)) % P
        w = ((1+3*c)*pow(4, -1, 3*P)) % (3*P)
        assert (w-3*u+pow(2, -1, 3*P)) % (3*P) == 0
        both += sum((u-start) % P < L and (w-start) % (3*P) < L
                    for start in range(3*P))
    assert F(both, 3*P*Q) == F(L, P)**2/3
    print("carrier windows 16, exact overlap on", 3*P*Q, "phase-start pairs")


def mixed():
    # Build ordered lists directly by appending any affordable next packet.
    exact = [1]+[0]*30
    for i in range(31):
        for d, period in ((2, 3), (4, 5)):
            for j in range(i+d, 31, period):
                exact[j] += exact[i]
    H = [sum(exact[:i+1]) for i in range(31)]
    assert H[15] == 200 and H[30] == 48010
    lags = (2, 5, 8, 11, 14, 4, 9, 14, 15)
    for i, count in enumerate(H):
        assert count == int(i < 15)+sum(H[i-lag] for lag in lags if lag <= i)
    for q in (1, 3, 5, 15, 45):
        for d in (3, 5):
            u, hits = 1, []
            for _ in range(d*q):
                z = 16*u-1
                if z % d == 0:
                    hits.append((z//d) % q)
                u = z % (d*q)
            assert sorted(hits) == list(range(q))
    print("mixed charges through 30, five simultaneous phase wheels")


def horizontal(x):
    """Odd coordinate, reduced convention."""
    if x == 1 or x % 3 == 0:
        return None
    return (2*x-1)//3 if x % 3 == 2 else (4*x-1)//3


def rows():
    levels = [{(): 1}]
    unique = {1}
    for v in range(1, 10):
        row = {}
        for prefix, parent in levels[-1].items():
            x, j = 4*parent+1, 0
            while x is not None:
                assert x not in unique and j < 256
                unique.add(x)
                row[prefix+(j,)] = x
                j += 1
                x = horizontal(x)
        assert sum(x % 3 == 0 for x in row.values()) == len(levels[-1])
        levels.append(row)
    counts = list(map(len, levels))
    assert counts == [1, 2, 6, 18, 41, 130, 399, 1186, 3591, 10684]
    assert len(unique) == 16058
    a = list(levels[9])
    ranks = [a.index(max(levels[j])+(0,)*(9-j)) for j in range(2, 10)]
    assert ranks == [7333, 9234, 10332, 10544, 10661, 10674, 10682, 10683]
    slopes = [F(r*n, n-1) for r, n in zip(ranks, counts[1:-1])]
    assert all(p > q for p, q in zip(slopes, slopes[1:]))
    assert [sum(h[:2] == key for h in levels[5]) for key in levels[2]] == [
        23, 22, 10, 10, 26, 39]
    for v, row in enumerate(levels):
        for h in row:
            k = sum(h)
            assert (k+v)**2 == (k-v)**2+4*k*v
            if v:
                slots = (1,)+tuple(i+1 for i in h[:-1])
                prefix = tuple(u-1 for u in slots[1:])
                assert prefix+(k-sum(prefix),) == h
            else:
                assert h == ()
        assert sum(v-max([i+1 for i, z in enumerate(h) if z]+[0])+1
                   for h in row) == sum(counts[:v+1])
    print("odd rows through nine Vs", counts)
    return levels


def holes(levels):
    hull = {(a, b, c) for a in range(2) for b in range(4*a+1)
            for c in range(3+a+b//4)}
    assert hull-set(levels[3]) == set(product((1,), (1, 2), (1, 2, 3)))
    for v in range(3, 10):
        n = (v-3)//3
        missing = Counter()
        for c, bits in product(range(1, 4), product((0, 1), repeat=n)):
            u, w = (1, 0, c), (1, 3, c)
            for bit in bits:
                opts = [(0, 0, 0)] if not bit else [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
                row = levels[len(u)+3]
                z = next(z for z in opts if u+z in row and w+z in row)
                u, w = u+z, w+z
            u += (0,)*(v-len(u))
            w += (0,)*(v-len(w))
            assert u in levels[v] and w in levels[v]
            for i in (1, 2):
                h = (1, i)+u[2:]
                assert h not in levels[v] and not missing[h]
                missing[h] += 1
        assert len(missing) == 6*2**n
        for j in range(n+1):
            assert sum(sum(p[3:]) == j for p in missing) == 6*comb(n, j)
    print("propagated holes through nine Vs", len(missing))


def clock(q):
    z, ticks = 1, {}
    for j in range(q):
        ticks[z % q] = j
        z = (4*z+1) % q
    assert len(ticks) == q
    return ticks


def fold():
    pairs = 0
    for q in (3, 9, 27, 81):
        h = q//2
        ticks = clock(q)
        y, shifts = 1, []
        for j in range(q):
            x = 4*y+1
            d = (ticks[((2*x-1)//3) % q]-ticks[((4*y-1)//3) % q]) % q
            shifts.append(d)
            assert (d == h+1) == ((8*y+1) % (3*q) == 0)
            y = (64*y+21) % (3*q)
        assert sorted(shifts) == list(range(q))
        assert all((d+e) % q == 0 for d, e in zip(shifts, reversed(shifts)))
        for t in range(q):
            cover = list(range(t+1))
            missed = [q-len(set(cover+[(d+s) % q for s in range(t)]))
                      for d in shifts]
            assert missed.count(0) == max(0, 2*t-q+2)
            assert sum(missed) == (q-t)*(q-t-1)
            pairs += q
    # All genuine launches before the proposed optimum on the 27-wheel.
    ticks = clock(27)
    origins = {1: [], 2: []}
    y = 1
    for wait in range(1, 23):
        y = 4*y+1
        z = horizontal(y)
        if z is not None:
            origins[y % 3].append((wait, ticks[z % 27]))
    caps, balanced = [], []
    for (m, a), (n, b) in product(origins[1], origins[2]):
        d = (b-a) % 27
        if d:
            cap = max(m+d-1, n+26-d)
            caps.append(cap)
            if d in (13, 14):
                balanced.append(cap)
    assert min(caps) == 17 and min(balanced) == 22
    print("adjacent pair and cap comparisons", pairs)


def phase_tests(levels):
    marks = [(v, sum(h), x) for v, row in enumerate(levels[:9])
             for h, x in row.items()]
    for q, expected in ((243, [1, 3, 9, 27, 68, 161, 235, 243, 243]),
                        (729, [1, 3, 9, 27, 68, 195, 474, 703, 729])):
        assert [len({x % q for v, _, x in marks if v <= j}) for j in range(9)] == expected
    assert [min(v for v, k, x in marks if x % 2187 == a % 2187)
            for a in (3077, 1619, 161, 31, 27)] == [6, 7, 8, 7, 8]
    assert sorted(x for v, _, x in marks if x % 2187 == 27) == [27, 39393, 109377]
    assert [min(v for v, k, x in marks if (x+1) % 243 == 0 and k <= K)
            for K in range(4, 9)] == [8, 8, 8, 7, 6]
    for K, cap in enumerate((121, 27, 21, 9)):
        # No search through a hidden action at 1. Explore both chronological
        # letters independently whenever legal and within the two caps.
        pending, best = [(1, 0, 0)], cap+1
        while pending:
            x, v, k = pending.pop()
            if (x+1) % 243 == 0:
                best = min(v, best)
            if v < cap:
                pending.append((4*x+1, v+1, k))
            z = horizontal(x)
            if k < K and z is not None:
                pending.append((z, v, k+1))
        assert best == cap
    starts = [3077, 1619, 161]
    for i in range(5):
        q = 3**(6-i)
        ticks = clock(3*q)
        a, b, c = [ticks[x % (3*q)] for x in starts]
        assert (b-a) % (3*q) == (c-b) % (3*q) == ((-1)**i*q) % (3*q)
        starts = [horizontal(x) for x in starts]
    print("all five-trit cost thresholds and three-lift rotations")


def diagonal():
    # Read the odd-coordinate graph on 3^i residues. All its launch
    # representatives are above 1. This avoids the half-coordinate indexing
    # and separates the terminal charge from the horizontal count.
    prior = [[1]]*19
    for depth in range(1, 10):
        n = 3**depth
        labels = [[0]*n for _ in range(19)]
        for x in range(n):
            col = x
            for j in range(19):
                if col % 3:
                    z = ((4 if col % 3 == 1 else 2)*col-1)//3
                    # Count the new summand at wait j in every budget >= j.
                    for k in range(j, 19):
                        labels[k][x] += prior[k-j][z % (n//3)]
                col = (4*col+1) % n
        prior = labels
    minima = list(map(min, prior))
    assert minima == [0]*5+[9, 34, 106, 278, 634, 1325, 2600, 4819, 8555,
                            14592, 24151, 38732, 60662, 92828]
    coeff = [a-b for a, b in zip(minima, [0]+minima)]
    def f(t, derivative):
        return sum(a*(i-9 if derivative else 1)*t**(i-9-derivative)
                   for i, a in enumerate(coeff))
    assert f(F(428, 1000), 1) < 0 < f(F(43, 100), 1) < 159
    assert f(F(43, 100), 0) > F(27907, 10)
    assert F(27907, 10)-159*F(2, 1000) > F(24146, 10000)**9
    print("rank charges on", n, "classes and strict rational tangent")


def large():
    """The fifteen-trit positivity witness. No floating arithmetic."""
    import numpy as np
    # Small stages may be extended by copying all three lifts. After d
    # updates F_d depends on at most d trits. Check the index convention
    # with plain scalar substitutions before using it on the large table.
    def vertical(f):
        n = len(f)
        return np.concatenate([f[-1:], f[3::4], f[(3-n)%4::4],
                               f[(3-2*n)%4::4], f[(3-3*n)%4:-1:4]])

    def plus_horizontal(out, f):
        m = len(f)//3
        low = np.tile(f.reshape(3, m).min(axis=0), 4)
        out[::3] += low[:2*m:2]
        out[1::3] += low[1::4]
        return out

    f = np.array([10**6], dtype=np.uint32)
    for i in range(72):
        if i < 15:
            f = np.tile(f, 3)
        # Both 500*V f and the subsequent discounted sum fit uint32.
        assert 0 < int(f.min()) <= int(f.max()) < (2**32)//500
        val = vertical(f)
        val *= 500
        val //= 1457
        out = plus_horizontal(val, f)
        if i <= 8:
            n, m = len(f), len(f)//3
            for a in range(n):
                b = (2*a//3 if a % 3 == 0 else (4*a-1)//3) % m
                floor = 500*int(f[(4*a-1) % n])//1457
                add = 0 if a % 3 == 2 else int(min(f[b::m]))
                assert out[a] == floor+add
        f = out
    n, m = len(f), len(f)//3
    assert n == 14348907
    assert (int(f.min()), int(f.max()), int(f[3]), int(f.sum(dtype=np.int64))) == (
        211857, 4863479, 664339, 16724723699534)
    p, q = 14571, 5000
    assert 20*int(f.max()) < 2**32
    v = vertical(f)
    g = np.zeros_like(f)
    for i in range(19):
        g = plus_horizontal(v.copy(), g)
    # For the final two inequalities substitute the actual indices for
    # every row, separately from the table-generation permutation.
    minimum = [10**18, 10**18]
    failing = 0
    for left in range(0, n, 65536):
        a = np.arange(left, min(left+65536, n), dtype=np.int64)
        def xlower(table):
            k = np.where(a % 3 == 0, 2*a//3, (4*a-1)//3) % m
            return np.where(a % 3 == 2, 0, np.minimum(
                table[k], np.minimum(table[k+m], table[k+2*m]))).astype(np.int64)
        fa = f[a].astype(np.int64)
        va = f[(4*a-1) % n].astype(np.int64)
        margins = (q*va-p*(fa-xlower(f)), q*(va+xlower(g))-p*fa)
        for i, values in enumerate(margins):
            minimum[i] = min(minimum[i], int(values.min()))
        failing += int((q*g[a].astype(np.int64) < p*fa).sum())
    assert minimum == [93680, 93680] and failing == 436
    a = 466289
    assert a % 3 == 2 and (f[a], f[(4*a-1) % n]) == (231920, 675880)
    print("full certificate", n, minimum, "shorter failures", failing)


def guarantees():
    for B, count in ((20, 533162722), (24, 38453616584)):
        assert 2*ceil(F(664339, 4863479)*F(14571, 5000)**B) == count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this certificate")
    check_carriers()
    mixed()
    all_rows = rows()
    holes(all_rows)
    fold()
    phase_tests(all_rows)
    diagonal()
    guarantees()
    if "--large" in sys.argv:
        large()
