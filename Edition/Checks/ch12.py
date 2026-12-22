"""Independent exact checks for temporal cells, peak gaps, loss and disagreements.

Run python3 -B ch12.py. The checks use integer counts, with rational arithmetic
for the finite curvature inequality. They do not certify analytic limits.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial, isqrt, lcm, prod


def spin_coefficients():
    """Check the Laurent recurrence, parity and peak on all prime subsets."""
    primes = [q for q in range(3, 60, 2) if all(q % j for j in range(2, isqrt(q)+1))]
    total = 0
    for use in product((False, True), repeat=11):
        chosen = [q for q, yes in zip(primes, use) if yes]
        k = len(chosen)
        row = {0: 1}
        for q in chosen:
            nxt = Counter()
            for e, v in row.items():
                nxt[e] += v
                nxt[e - 1] += v * ((q - 1)//2)
                nxt[e + 1] += v * ((q - 1)//2)
            row = nxt
        assert sum(row.values()) == prod(chosen)
        assert sum((1 if j % 2 == 0 else -1)*x for j, x in row.items()) == (
            (-1)**k * prod(q - 2 for q in chosen))
        peak = {j for j, n in row.items() if n == max(row.values())}
        assert peak == ({0} if k % 2 == 0 else ({-1, 0, 1} if chosen == [3] else {-1, 1}))
        total += 1
    return total


def class_conditioning():
    """Enumerate all histories in every admissible trit class for short words."""
    def follow(word, x):
        out = [x]
        for letter in word:
            if letter == "V":
                x = 4*x+1
            else:
                x, rem = divmod((2 if letter == "A" else 4)*x - 1, 3)
                if rem:
                    return None
            out.append(x)
        return tuple(v % 35 for v in out)

    classes = 3**4
    total = starts = 0
    for ell in range(5):
        for word in map("".join, product("ACV", repeat=ell)):
            k = len(word) - word.count("V")
            seen = 0
            reference = None
            for u in range(1, classes+1):
                histories = [follow(word, 2*(u+classes*j)-1) for j in range(35)]
                starts += len(histories)
                if histories[0] is None:
                    assert all(t is None for t in histories)
                    continue
                assert all(t is not None for t in histories)
                assert sorted(t[-1] for t in histories) == list(range(35))
                if reference is None:
                    reference = Counter(histories)
                assert reference == Counter(histories)
                seen += 1
            assert seen == 3**(4-k)
            total += seen

    # Uniform input followed by uniformly choosing a legal letter, versus
    # a uniform legal pair. Cross-check both exact probabilities of A.
    eligible = [int(follow("A", 2*u-1) is not None) for u in range(1,4)]
    assert sum(Fraction(a, 1+a) for a in eligible)/3 == Fraction(1, 6)
    assert Fraction(sum(eligible), sum(a+1 for a in eligible)) == Fraction(1, 4)
    return total, starts


def time_choices(word, maximal):
    costs = [1 if letter == "A" else 2 for letter in word]
    choices = [(cost,) if maximal else tuple(range(1, cost + 1)) for cost in costs]
    yield from product(*choices, (1,))


def temporal(word, bits):
    """Count all half-open pieces directly, then reconstruct each by its last boundary."""
    k = len(word) - word.count("V")
    ell = len(word)
    b = [2 * 3**k]
    for letter in word:
        value, rem = divmod(b[-1] * (2 if letter == "A" else 4), 1 if letter == "V" else 3)
        assert rem == 0
        b.append(value)
    d = [2**r for r in bits]
    f = [u*v for u, v in zip(b, d)]
    D = prod(d)
    grid = lcm(*f)
    strides = [grid // x for x in f]
    cuts = sorted({j for step in strides for j in range(0, grid, step)})
    pieces, lengths = Counter(), Counter()
    for left, right in zip(cuts, cuts[1:] + [grid]):
        code = tuple((left // step) % bins for step, bins in zip(strides, d))
        pieces[code] += 1
        lengths[code] += right - left
    assert len(lengths) == D
    assert set(lengths.values()) == {grid//D}

    # For each possible last boundary count only the allowed ternary tails.
    suffix = {}
    for i, letter in enumerate(word):
        if letter == "V":
            continue
        choices = 3**sum(c != "V" for c in word[i:])
        suffix[i] = Counter(
            tuple((u * f[h] // f[i]) % d[h] for h in range(i+1, ell+1))
            for u in range(choices) if u % 3
        )
        cap = prod((3 + d[h] - 1)//d[h] for h in range(i+1, ell+1) if word[h-1] != "V")
        assert max(suffix[i].values(), default=0) <= cap

    for code, count in pieces.items():
        expected = f[-1] // D
        for i, values in suffix.items():
            power = f[i] & -f[i]
            assert power % prod(d[:i+1]) == 0
            expected += power // prod(d[:i+1]) * values[code[i+1:]]
        assert count == expected
        assert D*count <= (12 + 8*word.count("C"))*4**ell

    return len(cuts), D, max(pieces.values())


def disagreement_curvature():
    checked = 0
    for m in range(2, 101):
        for k in range(1, m):
            for h in range(1, min(k, m-k)):
                second = Fraction(2*m, h) + Fraction(m, k-h) + Fraction(m, m-k-h)
                assert second >= 16
                assert (second == 16) == (4*h == m == 2*k)
                checked += 1
    return checked


def affine_prefix():
    """Certify the prefix count bound on total log loss, using integer arithmetic."""
    rates = [Fraction(2, 3) for _ in range(400)]
    for h in range(1, 199):
        power = 4**h
        rows = []
        for a in range(h+1):
            for b in range(h-a+1):
                count = comb(h, a)*comb(h-a, b)
                rows.append((2**a * 3**(a+b), 2**a * count, count))
        rows.sort(reverse=True)
        for j in (2*h + 2, 2*h + 3):
            n = 2**j
            W = H = 0
            den = 6*n*power
            best = 2*den//3
            for g, w, c in rows:
                # A(t) <= (3g+2W)t/(3*power) + (3h+g+4H)/3.
                # Divide by t-1/2 >= n, with t/(t-1/2) <= (2n+1)/(2n).
                num = (2*n+1)*(3*g+2*W) + 2*power*(3*h+g+4*H)
                best = min(best, num)
                W += w
                H += c
            assert W == power and H == 3**h
            rates[j] = Fraction(best, den)
    rounded = sum((10**8*z.numerator + z.denominator - 1)//z.denominator
                  for z in rates[1:])
    assert rounded == 3361781985
    log2_upper = Fraction(694, 1000)
    assert sum(log2_upper**i/factorial(i) for i in range(5)) > 2
    r = Fraction(9692, 10000)
    first = log2_upper * rounded / (6*10**8)
    last = log2_upper/6*(Fraction(1, 100000) + 7*r**200/(1-r))
    assert Fraction(802, 2**400) < Fraction(1, 100000)
    assert first < Fraction(3889, 1000) and last < Fraction(51, 1000)
    assert first + last < Fraction(394, 100)
    return rounded


def main():
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    print("PASS peak rows", spin_coefficients())
    print("PASS total affine loss below 3.94, sum of upward roundings", affine_prefix())
    print("PASS trit class pairs and starts checked", class_conditioning())
    paths = cells = atoms = 0
    for ell in range(6):
        for word in map("".join, product("ACV", repeat=ell)):
            for bits in time_choices(word, maximal=ell >= 5):
                n, d, _ = temporal(word, bits)
                paths += 1
                cells += n
                atoms += d
    print("PASS temporal profiles, cells, codes", paths, cells, atoms)
    for letter in "ACV":
        word = letter*7
        print("PASS", word, temporal(word, next(time_choices(word, maximal=True))))
    print("PASS curvature cases", disagreement_curvature())


if __name__ == "__main__":
    main()
