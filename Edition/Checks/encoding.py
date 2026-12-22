"""Independent finite checks for CODE. Python 3.10+, standard library.

The effective code checks concern explicit prefix decoders. No calculation
of a shortest universal description or of an asymptotic constant is assumed.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, prod


def prefixes(requests):
    """Online allocation, for requests in arbitrary order."""
    free = {""}
    words = []
    for length in requests:
        v = max((w for w in free if len(w) <= length), key=len)
        free.remove(v)
        while len(v) < length:
            free.add(v + "1")
            v += "0"
        words.append(v)
        assert len(set(map(len, free))) == len(free)
    check_words(words)
    return words


def check_words(words):
    ordered = sorted(words)
    assert all(not b.startswith(a) for a, b in zip(ordered, ordered[1:]))
    assert sum(Fraction(1, 1 << len(w)) for w in ordered) <= 1


def check_register():
    # Finite halted programs with several contributions to the same widths.
    for lengths in [(5, 6, 2, 6, 3, 1, 4), (0,), (3,) * 8, (11, 2, 7, 1)]:
        prefixes(lengths)
        mass = Counter()
        requests = []
        first = {}
        for h, length in enumerate(lengths):
            j = (h + 1).bit_length()
            old = mass[j]
            mass[j] += Fraction(1, 1 << length)
            for n in range(1, max(lengths) + 2):
                if old <= Fraction(1, 1 << n) < mass[j]:
                    requests.append(n + 1)
                    first[j] = min(first.get(j, n + 1), n + 1)
        prefixes(requests)
        for j in mass:
            assert mass[j] * (1 << first[j]) <= 4
    for m in range(1, 8):
        primes = (2, 3, 5, 7, 11, 13, 17)[:m]
        P = prod(primes)
        logs = []
        for q in primes:
            quotients = [v // q for v in (0, P - 1, 0)]
            log = tuple(b - a for a, b in zip(quotients, quotients[1:]))
            assert sum(log) == 0 and P // (1 + log[0]) == q
            logs.append(log)
        assert len(set(logs)) == m


def check_scores():
    # A finite adaptive search over all n-bit tables with equal program width.
    tested = 0
    for n in range(1, 8):
        for h in range(1, n + 1):
            largest = [Fraction(0)] * n
            for mask in product((0, 1), repeat=n):
                errors = [n * sum((mask * 2)[i:i + h]) - h * sum(mask)
                          for i in range(n)]
                assert sum(errors) == 0
                squared = [d * d for d in errors]
                area = sum(squared)
                if not area:
                    continue
                tested += 1
                # Length ceil(log_2(M/Z(x))) for each positive rational score.
                lengths = [((area - 1) // u).bit_length() for u in squared if u]
                prefixes(sorted(lengths))
                for i, u in enumerate(squared):
                    score = Fraction(n * u, area * (1 << n))
                    largest[i] = max(largest[i], score)
            assert sum(largest) <= n
            for t in set(largest):
                assert t * sum(z >= t for z in largest) <= n
    return tested


def greedy(n, target):
    covers = [{(a - t) % n for a in target} for t in range(n)]
    unknown = set(range(n))
    choices, gains, words = [], [], []
    width = ((n - 1) // len(target)).bit_length()
    block = 1 << width
    while unknown:
        t = max(range(n), key=lambda s: len(unknown & covers[s]))
        served = unknown & covers[t]
        assert len(served) * n >= len(target) * len(unknown)
        q, r = divmod(len(choices), block)
        word = "1" * q + "0" + (format(r, f"0{width}b") if width else "")
        words.append(word)
        choices.append(t)
        gains.append(len(served))
        unknown -= served
        assert len(unknown) * n ** len(choices) <= n * (n - len(target)) ** len(choices)
    check_words(words)
    assert sum(w * len(a) for w, a in zip(gains, words)) * 5 <= n * (5 * width + 8)
    # Test the lower bound without floating-point logarithms.
    assert 2 ** sum(w * len(a) for w, a in zip(gains, words)) * len(target) ** n >= n ** n
    return choices, gains


def check_translation():
    for n in range(1, 10):
        for size in range(1, n + 1):
            for target in combinations(range(n), size):
                greedy(n, target)
    n = 35
    good = {x for x in range(n) if gcd(36 * x * x - 1, 210) == 1}
    bad = {x for x in range(n) if {x, (x + 1) % n}.isdisjoint(good)}
    assert len(good) == 15 and bad == {8, 13, 14, 15, 19, 20, 21, 26}
    assert sorted(Counter(v % 7 for v in bad).values()) == [2] * 4
    assert greedy(n, bad) == ([0, 3, 19, 16, 4, 15, 1], [8, 8, 8, 6, 2, 2, 1])

    def served(motions):
        return len({(v - t) % n for t in motions for v in bad})

    assert served((0, 1, 4, 16, 19, 20)) == n
    assert served((0, 14, 18, 22, 32)) == 33
    assert max(served((0,) + k) for k in combinations(range(1, n), 4)) == 33


def check_masks():
    masks = {}
    counts = Counter()
    for a, b in product(combinations(range(5), 2), combinations(range(7), 2)):
        flags = [x % 5 in a or x % 7 in b for x in range(35)]
        starts = [i for i in range(35) if flags[i] and flags[(i + 1) % 35]]
        masks[a, b] = sum(1 << x for x in starts)
        counts.update(starts)
    assert len(masks) == 210 and counts == Counter({x: 60 for x in range(35)})
    assert max((a | b | c).bit_count() for a, b, c in combinations(masks.values(), 3)) == 31

    def coverage(spec):
        result = 0
        for word in spec.split():
            a, b = word.split("/")
            result |= masks[tuple(map(int, a)), tuple(map(int, b))]
        return result.bit_count()

    assert coverage("01/01 04/12 23/45") == 31
    assert coverage("01/01 02/46 12/23 34/46") == 35


def check_repair():
    n = 6
    primes = (2, 3)
    symmetric = 0
    repaired = 0
    for s in permutations(range(n)):
        entropy = all((i % q == j % q) == (s[i] % q == s[j] % q)
                      for i, j in combinations(range(n), 2) for q in primes)
        full = all(len({s[(a + i) % n] % q for i in range(q)}) == q
                   for q in primes for a in range(n))
        assert entropy == full
        symmetric += entropy
        for masks in product(range(1, 4), range(1, 8)):
            bills = []
            true, fixed = set(range(n)), set(range(n))
            for q, m in zip(primes, masks):
                bits = [(m >> (t % q)) & 1 for t in s]
                true &= {k for k in range(n) if bits[k]}
                bill = sum(abs(sum((bits * 2)[a:a + q]) - m.bit_count()) for a in range(n))
                bills.append((q, bill))
                ones = {i for i in range(q) if all(bits[i::q])}
                mixed = [i for i in range(q) if len(set(bits[i::q])) > 1]
                assert len(mixed) <= bill
                keep = ones.union(mixed[:m.bit_count() - len(ones)])
                assert len(keep) == m.bit_count()
                fixed &= {i for i in range(n) if i % q in keep}
            assert len(true) == len(fixed)
            for h in range(1, n + 1):
                allowance = sum((h + q - 1) // q * b for q, b in bills)
                for x in range(n):
                    cut = {(x + i) % n for i in range(h)}
                    assert len((fixed ^ true) & cut) <= allowance
                    repaired += 1
    assert symmetric == 12 and repaired == 544320
    return repaired


if __name__ == "__main__":
    check_register()
    scores = check_scores()
    check_translation()
    check_masks()
    cases = check_repair()
    print(f"PASS CODE: {scores} rational scores, six vs four motions, 210 masks, {cases} repair comparisons")
