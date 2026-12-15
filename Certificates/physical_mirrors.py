"""Physical mirrors, DIA.L09, L10, L12, L22–L24 and L31.

Run with assertions enabled. Use actual odd launches, including C(1)
for integrality and omitting it for reduced depth. All tests are finite.
For geometric colour shares compare coefficients of the two seed weights
separately, using only integer and rational operations.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb


def V(x):
    return 4*x+1


def S(x):
    return 2*x+1


def G(x):
    return 2*x-1


def run(x, word, pruned=False):
    for c in word:
        if c == 'V':
            x = V(x)
        elif c == 'C' and x%3 == 1 and not (pruned and x == 1):
            x = (4*x-1)//3
        elif c == 'A' and x%3 == 2:
            x = (2*x-1)//3
        else:
            return None
    return x


def pincers():
    count = 0
    for x in range(1, 8192, 2):
        a, c = run(x, 'A'), run(x, 'C')
        assert run(S(x), 'A') == (S(a) if a else None)
        assert run(G(x), 'C') == (G(c) if c else None)
        assert run(V(x), 'A') == (S(c) if c else None)
        m, ell = 2*x+1, 0
        while m%3 == 0:
            m //= 3
            ell += 1
            z = run(x, 'C'+'A'*(ell-1))
            y = run(x, 'V'+'A'*ell)
            assert z == 2**ell*m-1 and y == S(z)
            if m%3:
                assert {z%3, y%3} == {0, 1}
                b = z if z%3 == 0 else y
                assert run(V(b), 'C') is not None
            else:
                assert z%3 == y%3 == 2
            count += 1
    assert run(1, 'C') == 1 and run(1, 'C', True) is None
    print(f"PASS L09 | 4096 odd inputs, {count} legal pincers including shorter runs")


def pure(x, d, pruned=False):
    word = ''
    for _ in range(d):
        c = 'BCA'[x%3]
        x = run(x, c, pruned)
        if x is None:
            return None
        word += c
    return word, x


def diagonals():
    tested = 0
    for d in range(1, 7):
        q = 3**d
        x, live, reduced = 1, {}, set()
        for t in range(9*q):
            entry = pure(x, d)
            if entry:
                live[t] = entry
            if pure(x, d, True):
                reduced.add(t)
            x = V(x)
            tested += 1
        assert reduced == live.keys()-{0} and live[0] == ('C'*d, 1)
        for r in range(3):
            row = {t: v for t, v in live.items() if t < q*3**r}
            assert len(row) == 2**d * 3**r
            pairs = [t for t in row if t+1 in row]
            assert pairs == [(q-3)//2 + j*q for j in range(3**r)]
            assert Q(2*len(pairs), len(row)) == Q(2, 2**d)
            assert sum(t in reduced and t+1 in reduced for t in pairs) == 3**r-(d == 1)
            digits = ''
            for t in pairs:
                word, z = row[t]
                assert word == 'C'+'A'*(d-1) and row[t+1] == ('A'*d, S(z))
                digits += ''.join(str(row[i][1]%3 or 3) for i in (t, t+1))
            if r:
                assert digits == ('132231' if d%2 else '312213')*3**(r-1)
    print(f"PASS L10 | {tested} launches at d=1..6, r=0..2, both root conventions")


def phase_cost():
    tested = 0
    for d in range(7):
        q = 3**d
        # Identify all seats by running the actual words forced by each launch.
        x, seats = 1, {}
        for t in range(q):
            entry = pure(x, d)
            if entry:
                word, _ = entry
                assert word not in seats
                seats[word] = t
            x = V(x)
        assert len(seats) == 2**d
        # Scan one complete lap from each phase, recording first arrivals.
        by_tick = {t: w for w, t in seats.items()}
        wait = {}
        for p in range(q):
            for t in range(q):
                word = by_tick.get((p+t)%q)
                if word is not None:
                    wait[p, word] = t

        def mirror(p, w):
            v = ''.join('A' if c == 'C' else 'C' for c in w)
            return (p+seats[v]-seats[w])%q, v

        for (p, w), t in wait.items():
            h, v = mirror(p, w)
            assert mirror(h, v) == (p, w) and wait[h, v] == t == (seats[w]-p)%q
            # Compare products after exponentiating the height sum in base two.
            a, b = [2**(2*t+s.count('A')+2*s.count('C')) for s in (w, v)]
            assert a*b == 2**(4*t+3*d) and 3**len(w)*3**len(v) == 3**(2*d)
            tested += 1
    assert next(t for t in range(4) if run(1, 'V'*t+'C', True)) == 3
    print(f"PASS L12 | {tested} word and phase pairs at d=0..6")


def descent():
    targets = 0
    for size in range(5):
        for word in product('ACV', repeat=size):
            # Recover the affine coefficients from two direct evaluations.
            d = size-word.count('V')
            m = 3**d
            x = next(x for x in range(1, 2*m, 2) if run(x, word))
            y = run(x, word)
            a = (run(x+2*m, word)-y)//2
            b = m*y-a*x
            assert a == 2**(2*size-word.count('A'))
            for j in range(4):
                modulus = m*3**j
                target = -(b+m)*pow(a, -1, modulus)%modulus
                full = word+('A',)*j
                hits = [u for u in range(1, 2*modulus, 2) if run(u, full)]
                assert len(hits) == 1 and hits[0]%modulus == target
                targets += 1

    # Actual equal-cost packets, with all possible nonempty interval cuts.
    cuts = 0
    N = 91
    for x, w in ((5, 'A'), (13, 'CA')):
        stride = 3**len(w)
        row = [run(x, 'V'*(i*stride)+w+'V'*((N-1-i)*stride)) for i in range(N)]
        assert row == sorted(set(row))
        for j in range(1, 5):
            for pincer in (False, True):
                suffix = 'C'+'A'*(j-1) if pincer else 'A'*j
                counts = [0]
                for u in row:
                    z = run(u, suffix)
                    size = 2*u+1 if pincer else u+1
                    assert bool(z) == (size%3**j == 0)
                    if z:
                        for n in (z.bit_length()-1, z.bit_length()):
                            assert (2**j*size <= 3**j*2**n) == (z < 2**n)
                    counts.append(counts[-1]+bool(z))
                for i in range(N):
                    for k in range(i+1, N+1):
                        assert abs(3**j*(counts[k]-counts[i])-(k-i)) < 3**j
                        cuts += 1
    assert 2**5*(2*121+1) == 3**5*2**5
    assert [run(121, 'C'+'A'*k) for k in range(5)] == [161, 107, 71, 47, 31]
    assert run(121, 'VAAAAA') == 63
    print(f"PASS L22 | {targets} target classes, {cuts} packet cuts, 121 to 31 and 63")


def parse(y):
    t = 0
    while y%8 == 5:
        y = (y-1)//4
        t += 1
    m, a = y+1, 0
    while m%2 == 0:
        m //= 2
        a += 1
    upper = int(3**a*m%4 != 3)
    ell = a-upper
    assert ell >= 1 and 3**ell*m%4 == 3
    return ell, m, 2*t+upper, (3**ell*m-1)//2


def partition():
    # Independently compute X-depth by following the unique parent to 1.
    depths = {1: 0}

    def depth(y):
        chain = []
        while y not in depths:
            chain.append(y)
            assert len(chain) < 512
            if y%8 == 5:
                y = (y-1)//4
            elif y%8 == 1:
                y = (3*y+1)//4
            else:
                y = (3*y+1)//2
        k = depths[y]
        for x in reversed(chain):
            k += x%8 != 5
            depths[x] = k
        return k

    seen = set()
    for ell in range(1, 16):
        for m in range(1, 2**(15-ell)+1, 2):
            if 3**ell*m%4 != 3:
                continue
            u = (3**ell*m-1)//2
            for upper, prefix in enumerate(('C'+'A'*(ell-1), 'V'+'A'*ell)):
                y, t = run(u, prefix), 0
                while y < 2**15:
                    assert y not in seen and parse(y) == (ell, m, 2*t+upper, u)
                    seen.add(y)
                    exception = (ell, m, upper) == (1, 1, 0)
                    assert depth(y) == (0 if exception else depth(u)+ell)
                    y, t = V(y), t+1
    assert seen == set(range(1, 2**15, 2))
    print(f"PASS L23 | partition and reduced depths for all {len(seen)} odds below 2^15")


def histories():
    # Two full periods even for the longest histories. Keep parsing at 1.
    first, visits, census = {}, Counter(), Counter()
    for y in range(1, 2**15, 2):
        u, s, e, labels = y, 0, 0, ()
        while True:
            ell, _, j, u = parse(u)
            s += ell
            e += ell+j+1
            if e > 13:
                break
            labels += ((ell, j),)
            if labels not in first:
                assert 0 < y < 2**(e+1) and 0 < u < 2*3**s
                first[labels] = y, u
                census[len(labels), s, e] += 1
            y0, u0 = first[labels]
            assert y == y0+visits[labels]*2**(e+1)
            assert u == u0+visits[labels]*2*3**s
            visits[labels] += 1
    for labels, count in visits.items():
        assert count*2**sum(ell+j+1 for ell, j in labels) == 2**14
    assert census == {(g, s, e): comb(s-1, g-1)*comb(e-s-1, g-1)
                      for e in range(2, 14) for g in range(1, e//2+1)
                      for s in range(g, e-g+1)}
    assert census[3, 6, 13] == 150
    print(f"PASS L24 | {len(first)} histories through binary depth 13, {len(census)} triples")


def colours():
    # Evaluate sums of monomials at ρ by reducing the power modulo 1
    # or 4. In the latter case ρ^4 = 1/512 exactly. Store each coefficient.
    tested = 0
    for degree, denominator in ((1, 8), (4, 512)):
        def evaluate(exponents):
            out = [Q(0)]*degree
            for t in exponents:
                out[t%degree] += Q(1, denominator**(t//degree))
            return out

        for z in (1, 7, 11, 17, 31, 127):
            assert parse(z)[:2] == parse(S(z))[:2]
            for seed in (z, S(z)):
                row = [run(seed, 'V'*t) for t in range(12)]
                for t, y in enumerate(row):
                    assert 3*y+1 == 4**t*(3*seed+1)
                for a in range(3):
                    ticks = [t for t, y in enumerate(row) if y%3 == a]
                    offset = (a-seed)%3
                    # Four complete colour cycles have the full ray profile.
                    assert evaluate(t+i for t in ticks for i in range(3)) == evaluate(
                        t+offset for t in range(len(row)))
                    if z%3 == 2 and a == 2:
                        assert offset == 0
                        if degree == 1:
                            assert evaluate(ticks)[0]/evaluate(range(len(row)))[0] == Q(448, 511)
                    tested += 1
    lo, hi = Q(210224103813, 10**12), Q(210224103814, 10**12)
    assert 512*lo**4 < 1 < 512*hi**4
    assert Q(7971822619, 10**10) < 1/(1+hi+hi**2) < 1/(1+lo+lo**2) < Q(7971822620, 10**10)
    print(f"PASS L31 | {tested} rail coefficients, A-shares at 3/2 and 9/8")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    pincers()
    diagonals()
    phase_cost()
    descent()
    partition()
    histories()
    colours()
