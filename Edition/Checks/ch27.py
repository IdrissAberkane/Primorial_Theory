"""Finite checks for the primorial logic extensions. Standard library only.

All assertions use integers or fractions. The Robin threshold enclosure at
10080 is an input from CH27.COR007, independently certified in ch27_readings.
These tests do not infer infinite limits from finite data.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import comb, gcd, prod


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23)
V = [F(1)]
W = [F(1)]
for q in PRIMES:
    V.append(V[-1] * F(q-1, q))
    W.append(W[-1] / q)
v = [a-b for a, b in zip(V, V[1:])]
w = [a-b for a, b in zip(W, W[1:])]


def price():
    # A two-cell target at 1/2. Ratios preserve both conditional laws.
    initial = [F(x, 12) for x in (1, 2, 3, 6)]
    optimum = [F(x, 6) for x in (1, 2, 1, 2)]
    assert sum(optimum[:2]) == F(1, 2)
    assert prod((b/a)**int(6*b) for a, b in zip(initial, optimum)) == F(4, 3)**3
    # Compare every feasible law on the grid, using the sixth power of
    # the likelihood product instead of rounding logarithms.
    checked = 0
    for i, j in product(range(4), repeat=2):
        law = [i, 3-i, j, 3-j]
        obj = prod((F(n, 6)/a)**n for n, a in zip(law, initial))
        assert obj >= F(4, 3)**3
        assert (obj == F(4, 3)**3) == (i == j == 1)
        checked += 1
    print("soft score grid", checked)


def shifts():
    # Compute each intersection on the full turn by a bit rotation.
    primes = (2, 3, 5, 7, 11, 13)
    P = prod(primes)
    mask = sum(1 << x for x in range(P) if gcd(x*(x+2), P) == 1)
    S = mask.bit_count()
    counts = Counter()
    for h in range(0, P, 6):
        n = (mask & ((mask >> h) | (mask << (P-h)))).bit_count()
        direct = prod(q - len({0, 2, h % q, (h+2) % q}) for q in primes[2:])
        assert n == direct
        counts[n] += 1
    assert min(counts) == prod(q-4 for q in primes[2:])
    assert counts[min(counts)] == prod(q-3 for q in primes[2:])
    assert sum(n*m for n, m in counts.items()) == S*S
    for q in primes[2:]:
        assert 4+q-5+1 == q and 2+q-5 == q-3  # fair-coin splitting
    print("compatible shifts", sum(counts.values()), "minimizers", counts[min(counts)])


def inverse(y, n, strict):
    c = h = F(0)
    digits = []
    for j in range(n):
        for d in ((-1, 0, 1) if c else (0, 1)):
            top = h + d*v[j] + V[j+1]
            if top > y or (not strict and top == y):
                digits.append(d)
                h += d*v[j]
                c += d*w[j]
                break
        else:
            raise AssertionError("no feasible completion")
    return tuple(digits), c-W[n], c+W[n]


def words():
    for k, expected in ((2, 4), (3, 6)):
        weights = [sum(x*t for x, t in zip(bits, v))
                   for bits in product(range(2), repeat=k)]
        assert sum(t <= F(1, 2) <= t+V[k] for t in weights) == expected
    n = 7
    # Exhaust all signed words, retaining both ties in code value at q=3.
    table = []
    for digits in product((-1, 0, 1), repeat=n):
        c = sum(d*t for d, t in zip(digits, w))
        if c >= 0:
            table.append((digits, sum(d*t for d, t in zip(digits, v))+V[n], c))
    checks = 0
    targets = {F(i, 101) for i in range(1, 101)}
    targets.update((F(11, 15), *V[1:n+1]))
    targets.update(h for _, h, _ in table[::11] if 0 < h < 1)
    for y, strict in product(targets, (True, False)):
        word, lo, hi = inverse(y, n, strict)
        feasible = [(digits, c) for digits, h, c in table
                    if h > y or (h == y and not strict)]
        assert word == feasible[0][0]
        assert min(c for _, c in feasible) == (lo+hi)/2
        checks += 1
    assert inverse(F(11, 15), n, False)[2] == F(7, 15)
    assert inverse(F(11, 15), n, True) == (
        (1, 0, 0, 0, 1, 1, 1), F(3237427, 4849845), F(257, 385))
    print("inverse radii", checks, "over", 3**n, "signed words")


def lists():
    # Three rows. Each row has an arbitrary decisive subset of three names.
    # A missed positive row changes from true to false. Empty rows stay false.
    def boolean(a, kind):
        x, y, z = (bool(a & (1 << j)) for j in range(3))
        return (all((x, y, z)), any((x, y, z)), (x or y) and z,
                x or (y and z))[kind]
    checks = 0
    hist = [Counter(sum(1 << val for val in set(word))
                    for word in product(range(3), repeat=r)) for r in range(1, 5)]
    for sets, kind in product(product(range(8), repeat=3), range(4)):
        def answers(hits):
            return sum(1 << j for j, a in enumerate(sets) if a & hits)
        exact = answers(7)
        target = boolean(exact, kind)
        cuts = []
        for mask in range(1, 8):
            if (mask & exact) != mask or any((mask & b) == b for b in cuts):
                continue
            if boolean(exact ^ mask, kind) != target:
                cuts.append(mask)
        terms = Counter()
        for flags in range(1, 1 << len(cuts)):
            union = 0
            for i, mask in enumerate(cuts):
                if flags & (1 << i):
                    for j, a in enumerate(sets):
                        if mask & (1 << j):
                            union |= a
            terms[3-union.bit_count()] += (-1)**(flags.bit_count()+1)
        for r, freq in enumerate(hist, 1):
            actual = sum(m for hits, m in freq.items()
                         if boolean(answers(hits), kind) != target)
            assert actual == sum(m*base**r for base, m in terms.items())
            checks += 1
    print("shared-list sentence errors", checks)


def maxima():
    # Exact counts for two length-r samples, with all entries through
    # level k distributed as in (43), and the rest in one last bin.
    checks = 0
    for tail in (W, V):
        m = prod(PRIMES[:4])
        sizes = [int(m*(1-x)) for x in tail[:5]] + [m]
        for a, b in product(range(1, 11), repeat=2):
            atom_a = [y**a-x**a for x, y in zip(sizes, sizes[1:])]
            atom_b = [y**b-x**b for x, y in zip(sizes, sizes[1:])]
            tie = sum(x*y for x, y in zip(atom_a, atom_b))
            win = sum(x**a*y for x, y in zip(sizes, atom_b))
            residue = b*m**(a+b)-(a+b)*win
            assert 0 <= residue <= (a+b)*tie
            exactly_two = sum(a*b*(y-x)**2*x**(a+b-2)
                              for x, y in zip(sizes, sizes[1:]))
            assert abs(2*residue-(a+b)*tie) <= (a+b)*(tie-exactly_two)
            checks += 1
    # The four-bucket estimate for the actual untruncated D law.
    # Compute lower and upper win counts by allowing ties in the final
    # unresolved tail to resolve either way.
    m = prod(PRIMES[:5])
    sizes = [int(m*(1-x)) for x in W[:6]]
    excess = False
    for r in range(1, 251):
        counts = [x**r for x in sizes]
        whole = m**r
        lower = sum(x*(y-x) for x, y in zip(counts, counts[1:]))
        lower += counts[-1]*(whole-counts[-1])
        upper = lower+(whole-counts[-1])**2
        for j in (1, 2, 3, 4):
            l, p, h = counts[j-1], counts[j], whole-counts[j+1]
            approx = p*(whole-p)+p*l+(whole-p)*h
            assert approx-l*l-h*h <= lower <= upper <= approx
            checks += 1
        if r == 105:
            excess = 4*lower > whole**2
    assert excess
    print("maximum and tie comparisons", checks)


def transcripts():
    # Adversarial adaptive binary kernels on denominator-six grids.
    # Enumerate both branches at every node, retaining integer numerators.
    kernels = [(x, y) for x, y in product(range(7), repeat=2)
               if x <= 2*y and y <= 2*x and 6-x <= 2*(6-y) and 6-y <= 2*(6-x)]

    @lru_cache(None)
    def opt(x, y, r):
        if not r:
            return max(x-y, 0)
        return max(opt(x*i, y*j, r-1) + opt(x*(6-i), y*(6-j), r-1)
                   for i, j in kernels)

    for r in range(1, 6):
        maj = sum(comb(r, j)*(2**j-2**(r-j)) for j in range(r//2+1, r+1))
        assert opt(1, 1, r) == maj*2**r
    assert F(opt(1, 1, 3), 6**3) == F(13, 27)
    print("adaptive likelihood states", opt.cache_info().currsize)


def markers():
    # Histories with three markers and arbitrary permutations at 3, 5, 7.
    perms = list(permutations(range(3)))
    checks = 0
    for seq in product(perms, repeat=3):
        table = [[0]*3 for _ in range(3)]
        for start, x, y, z in product(range(3), range(3), range(5), range(7)):
            end = start
            for d, sig in zip((x, y, z), seq):
                if not d:
                    end = sig[end]
            table[start][end] += 1
        for start in range(3):
            mass = [int(i == start) for i in range(3)]
            for sig, q in zip(seq, PRIMES):
                prev = mass
                mass = [(q-1)*prev[i]+prev[sig.index(i)] for i in range(3)]
            assert mass == table[start]
            checks += 1
    print("marker projections", checks)


def parity():
    # Directly enumerate favourable / unfavourable patterns on small blocks.
    checks = 0
    for n in range(1, 6):
        ps = [F(q-1, 2*q) for q in PRIMES[3:3+n]]
        avg = F(0)
        for flags in product((False, True), repeat=n):
            mass = prod(p if good else 1-p for p, good in zip(ps, flags))
            r = prod(p for p, good in zip(ps, flags) if not good)
            avg += mass*r
            checks += 1
        assert avg == prod(p*(2-p) for p in ps) >= F(2, 3)**n
    print("partial block patterns", checks)


def budgets():
    # At each breakpoint use the multiplier c(q)/(1-f(q)).
    # Exponentiate after clearing rational denominators, comparing integers.
    primes = PRIMES[:4]
    paths = [seq for n in range(5) for seq in permutations(primes, n)]
    checks = 0
    for task in range(2):
        fail = {q: F(1 if task else q-1, q) for q in primes}
        for j, q in enumerate(primes):
            scale = prod(primes)*(q-1)
            def power(frac):
                exponent = frac*scale
                assert exponent.denominator == 1
                return exponent.numerator

            def objective(path):
                reach, bill = F(1), 1
                for r in path:
                    bill *= r**power(reach)
                    reach *= fail[r]
                return bill*q**power(reach/(1-fail[q]))

            best = objective(primes[:j])
            assert best == objective(primes[:j+1])
            for seq in paths:
                value = objective(seq)
                assert value >= best
                assert (value == best) == (seq in (primes[:j], primes[:j+1]))
                checks += 1
    print("mean budget comparisons", checks)


def certification():
    # Every singleton bit pattern on a 3-by-5 wheel and each of the four
    # cylinder partitions. Flipping one representative in a marked class
    # refines the class to 7 continuations with both answers represented.
    cells = [[list(range(15))],
             [[n for n in range(15) if n % 3 == r] for r in range(3)],
             [[n for n in range(15) if n % 5 == r] for r in range(5)],
             [[n] for n in range(15)]]
    masks = [(1 << j) for j in range(15)] + [0, (1 << 15)-1]
    checks = 0
    for a, h in product((0, 1, 3, 1111, 9999, 32767), masks):
        for partition in cells:
            for cell in partition:
                score = sum((a >> i) & 1 for i in cell)
                mixed = 0 < score < len(cell)
                touches = any((h >> i) & 1 for i in cell)
                answers = {((a >> i) & 1) ^ (d == 0 and ((h >> i) & 1))
                           for i in cell for d in range(7)}
                assert (len(answers) > 1) == (mixed or touches)
                checks += 1
    print("mixed cell and exception tests", checks)


def robin():
    divisors = [d for d in range(1, 10081) if 10080 % d == 0]
    assert len(divisors) == 72 and sum(divisors) == 39312
    s = F(sum(gcd(j, 105) == 1 for j in range(105)), 105)
    assert s == F(16, 35) and 2*F(156, 175)/s == F(sum(divisors), 10080)
    for bound in (F(450659936895, 10**12), F(450659936905, 10**12)):
        assert 47 < 105*bound < 48 and 7 < 1155*(s-bound) < 8
        assert s/bound > (1-bound)/(1-s)
    print("Robin margin", "1 label at 105 and 8 at 1155")


if __name__ == "__main__":
    for check in (price, shifts, words, lists, maxima, transcripts,
                  markers, parity, budgets, certification, robin):
        check()
