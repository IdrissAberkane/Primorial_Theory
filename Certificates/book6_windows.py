#!/usr/bin/env python3
"""Book VI, Chapters 18–19. Finite checks for the seven source passages.

Run with ordinary Python 3. No files or third-party packages are needed.
All sector limits, counts and ratios below are exact.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd


def tv(votes, q):
    """Total variation from the uniform distribution on the q labels."""
    counts = Counter(votes)
    n = sum(counts.values())
    assert n > 0 and all(0 <= x < q for x in counts)
    return F(sum(abs(q*counts[a] - n) for a in range(q)), 2*n*q)


def sector(ticks):
    """Extrema on both sides of each distinct tick, in count units."""
    mass = sum(ticks.values())
    prior = low = high = 0
    for x, weight in sorted(ticks.items()):
        left = prior - mass*x
        low = min(low, left)
        high = max(high, left + weight)
        prior += weight
    return high - low


def row_error(primes, displacement, theta):
    """Check all consecutive bands of a shifted row with a shared column law."""
    maximum = 0
    for i, j in combinations(range(len(primes)+1), 2):
        ticks = Counter()
        for q in primes[i:j]:
            for t in range(q):
                ticks[F((displacement+t) % q, q)] += (1-theta)/q + theta*(t == 0)
        error = sector(ticks)
        assert error <= sum(theta + (1-theta)/q for q in primes[i:j])
        maximum = max(maximum, error)
    return maximum


def aligned_windows():
    """ARC.S08.00. The full turns add a constant to the singleton score."""
    cases = 0
    for primes in ((3, 5), (3, 5, 7), (3, 5, 7, 11, 13)):
        u = sum(F(1, q) for q in primes)
        for theta in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
            target = u + theta*(len(primes)-u)
            assert row_error(primes, 0, theta) == target
            cases += 1
    n0 = 100
    primes = (3, 5, 7)
    turns = (2, 1, 1)
    base = sum(turns)
    u = sum(F(1, q) for q in primes)
    assert (base, u) == (4, F(71, 105))
    tests = 0
    for direction in (-1, 1):
        windows = [range(n0, n0+direction*(q*l+1), direction)
                   for q, l in zip(primes, turns)]
        rows = sorted(set().union(*windows))
        assert sum(map(len, windows)) == 21
        assert min(rows) > 7**2 and max(rows) < 11**2
        scores = Counter()
        for shifts in product(*(range(q) for q in primes)):
            hits = sum((n+t) % q == 0 for q, t, w in zip(primes, shifts, windows)
                       for n in w)
            assert hits == base + sum((n0+t) % q == 0 for q, t in zip(primes, shifts))
            if not any(shifts):
                assert hits == 5
            scores[hits] += 1
            tests += 1
        assert scores == {4: 48, 5: 44, 6: 12, 7: 1}
        for score in (base+u, F(5), F(11, 2), F(6), F(13, 2), F(7)):
            theta = (score-base-u)/(len(primes)-u)
            assert 0 <= theta <= 1
            # One shift distribution for the entire column, concentrated at -n0
            # with probability theta and otherwise uniform.
            observed = sum((1-theta)/q + theta*((n-n0) % q == 0)
                           for q, w in zip(primes, windows) for n in w)
            assert observed == score
            assert max(row_error(primes, n-n0, theta) for n in rows) == score-base
    print(f"ARC.S08.00 | {cases} row mixtures, {tests} deterministic alignments,"
          " 12 aligned window mixtures, 21 cells, arithmetic score 5.")


def projections():
    """GEN.P04. Compare complete and frozen parameter populations."""
    cases = 0
    for q in range(1, 13):
        for a, b in product(range(q), repeat=2):
            for i, j in product((0, 1), repeat=2):
                g = gcd(gcd(q, a*i), b*j)
                counts = Counter((a*x+b*y) % q
                                 for x in range(q if i else 1)
                                 for y in range(q if j else 1))
                assert set(counts) == set(range(0, q, g))
                assert len(set(counts.values())) == 1
                assert tv(counts, q) == F(g-1, g)
                cases += 1
    assert Counter((2*i+3*j) % 6 for i, j in product(range(6), repeat=2)) == {
        a: 6 for a in range(6)}
    assert Counter(2*i % 6 for i in range(6)) == {0: 2, 2: 2, 4: 2}
    for size, evens in ((3, [0, 2, 4, 6, 8, 10]), (2, [0, 4, 6, 10])):
        ticks = [(4*i+6*j) % 12 for i in range(size) for j in range(2)]
        assert sorted(ticks) == evens
        assert tv(ticks, 12) == 1-F(size, 6)
        assert tv([x//2 for x in ticks], 6) == 1-F(size, 3)
        # Reinstating the two choices of t fills the missing parity.
        assert tv([x+t for x in ticks for t in (0, 1)], 12) == 1-F(size, 3)
    print(f"GEN.P04 | {cases} digit populations, Q=12 full and clipped"
          " evens, ambient TV 1/2 and 2/3, coset TV 0 and 1/3.")


def apply_word(x, word):
    """Chronological action on odd inputs, with None for an illegal step."""
    for letter in word:
        if letter == "V":
            x = 4*x+1
        else:
            assert letter in "AC"
            x, remainder = divmod((2 if letter == "A" else 4)*x-1, 3)
            if remainder:
                return None
    return x


def chronological():
    """GEN.P30. Check the waits and both cuts, including terminal runs."""
    assert apply_word(5, "AVC") == 17
    assert apply_word(1, "VC") is None and apply_word(1, "VVC") is None
    assert apply_word(1, "VVVC") == 113
    continuations = 0
    for root in range(3, 50, 2):
        for m in range(6):
            for pattern in product("AC", repeat=m):
                z, v = root, 0
                for letter in pattern:
                    for delay in range(3):
                        daughter = apply_word(z, "V"*delay + letter)
                        if daughter is not None:
                            break
                    assert daughter is not None
                    z, v = daughter, v+delay
                assert v <= 2*m
                continuations += 1

    def marks(words):
        counts = Counter()
        for w in words:
            y = apply_word(5, w)
            if y is not None:
                counts[(w.count("A"), w.count("C"), w.count("V"), y <= 100, y)] += 1
        return counts

    def cut(n, chosen, other):
        # Construct independent complementary runs with a final run included.
        def runs(length, blocks):
            if blocks == 1:
                for w in product(other, repeat=length):
                    yield ("".join(w),)
                return
            for first in range(length+1):
                for w in product(other, repeat=first):
                    for tail in runs(length-first, blocks-1):
                        yield ("".join(w),)+tail
        for k in range(n+1):
            for letters in product(chosen, repeat=k):
                for gaps in runs(n-k, k+1):
                    yield "".join(g+l for g, l in zip(gaps, letters)) + gaps[-1]

    for n in range(8):
        direct = marks("".join(w) for w in product("ACV", repeat=n))
        assert direct == marks(cut(n, "AC", "V")) == marks(cut(n, "V", "AC"))
    print(f"GEN.P30 | {continuations} prescribed continuations, both operator"
          " cuts and the direct count through seven letters.")


def clocks():
    """ISO.R34 and ISO.R43. Growing launches, exchanges and short windows."""
    def vertical(x, t):
        return 16**t*x - (16**t-1)//15

    for m in (2, 8):
        moving, fixed = [], []
        for j in range(15):
            z, r = divmod(m*vertical(3, 3*j), 3)
            assert not r
            moving.append(z % 15)
            fixed.append(vertical(z, 42-3*j) % 15)
        assert sorted(moving) == list(range(15))
        assert len(set(fixed)) == 15//gcd(m-3, 15)
        if m == 8:
            assert fixed == [11, 6, 1]*5
        for stride in range(1, 16):
            assert len({moving[stride*j % 15] for j in range(15)}) == 15//gcd(stride, 15)
    for q in (2, 3, 5, 7, 11, 15, 25, 27, 105, 2310):
        for h in range(1, 81):
            j = h % q
            error = tv([i % q for i in range(h)], q)
            assert error == F(j*(q-j), h*q) <= F(q, 4*h)
    assert max(tv([i % q for i in range(60)], q) for q in (2, 3, 5, 7, 11)) == F(1, 22)
    assert tv(range(60), 2310) == F(75, 77)
    print("ISO.R34 and ISO.R43 | two fixed and moving laws, 30 strides,"
          " 800 windows, prime TV 1/22 versus joint TV 75/77.")


SPECTRA = (
    (7, 2, 6, 49, "CVC VAVA"),
    (31, 4, 10, 387, "CAVCVA VAACCV CVVCAA"),
    (133, 5, 13, 4481, "CVVACCC VACAVCVA VAVAACCV VACVVCAA"),
    (3845, 8, 20, 614403,
     "ACVCVCCCCVA ACVVACCCCCV ACVCVCVAVCAA ACVCVVAVCAAC ACVVACCVAVCA "
     "AVACAVCCCVAV ACVVACVAVVAAA AVACAVCCVAVC ACVVAVAVCAAVA AVAVAACCCCVV "
     "AVACAVCVAVVAA"),
)


def tiling():
    """PFM.L18. Check the original spectra, then cut actual pairs at both ends."""
    for x, k, e, y, labels in SPECTRA:
        period = 2*3**k
        for i, word in enumerate(labels.split()):
            assert len(word)-word.count("V") == k
            assert 2*len(word)-word.count("A") == e
            assert [z for z in range(1, period, 2) if apply_word(z, word) is not None] == [x]
            assert apply_word(x, word) == y+2*i
            assert apply_word(x+period, word) == y+2*i+2**(e+1)
    pairs = [(apply_word(7+18*t, "CVC"), apply_word(7+18*t, "VAVA")) for t in range(6)]
    assert pairs == [(49+128*t, 51+128*t) for t in range(6)]
    assert len(set(y for pair in pairs for y in pair)) == 2*len(pairs)
    residues = [y % 3 for pair in pairs[:3] for y in pair]
    assert tv(residues, 3) == 0 and tv(residues[:-1], 3) == F(2, 15)
    assert Counter(residues[:-1]) == {0: 2, 1: 1, 2: 2}
    cases = 0
    for a in range(1, 257, 2):
        u = ((49-a)//2) % 64
        for length in range(1, 196):
            end = a+2*(length-1)
            assert end < pairs[-1][0]
            kept = [int(a <= x <= end)+int(a <= y <= end) for x, y in pairs]
            assert kept.count(2) == (length+62-u)//64
            assert kept.count(1) == int(u == 63)+int((length-1) % 64 == u)
            cases += 1
    print(f"PFM.L18 | 20 words, widths 2, 3, 4, 11, {cases} two-sided cuts,"
          " clipped ternary TV 2/15.")


def orientation():
    """DIA.L39. Coefficients in a formal free A/C weight ratio."""
    for f in range(9):
        for a in range(4):
            signed, total = Counter(), Counter()
            for word in product("AC", repeat=f):
                i = word.count("A")
                signed[i] += (-1)**(a+i)
                total[i] += 1
            for i in range(f+1):
                assert total[i] == comb(f, i)
                assert signed[i] == (-1)**(a+i)*comb(f, i)
    for n in range(8):
        for word in product("ACV", repeat=n):
            e = sum(1 if letter == "A" else 2 for letter in word)
            assert (-1)**word.count("A") == (-1)**e
    print("DIA.L39 | 36 reference faces, orientation fixed by expenditure"
          " through seven letters.")


def selected_mass():
    """Check the frequency example after (64a) and the two-group square identity."""
    n = 0
    base = F(1, 3)
    for j in range(1, 20):
        theta = F(j, 20)
        for k in range(1, 40):
            shift = F(k, 120)
            law = (base + shift, base - shift, base)
            assert all(p > 0 for p in law) and sum(law) == 1
            tv = sum(abs(p - base) for p in law) / 2
            # The rational upper bound obtained by log(x) <= x - 1.
            upper = theta * sum(p * (p / base - 1) for p in law)
            assert tv == shift and upper == 6 * theta * tv**2
            for other in (F(0), F(1, 6), F(1, 3)):
                mean = theta * tv + (1 - theta) * other
                second = theta * tv**2 + (1 - theta) * other**2
                assert second - mean**2 == theta * (1 - theta) * (tv - other)**2
                n += 1
    print("CH19 (64a) | 741 selected laws and", n, "weighted square identities.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this certificate.")
    aligned_windows()
    projections()
    chronological()
    clocks()
    tiling()
    orientation()
    selected_mass()
