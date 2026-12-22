"""Exhaustive projection of lifted divisor congruences onto the original digits.

Run python3 -B Edition/Checks/forest_internal.py from the repository root.
Each case specifies (receiver q, target valuation a, multiplicity k,
off-diagonal exponents). These are local tests, not asserted solutions.
"""
from collections import Counter, defaultdict
from itertools import product
from math import prod


CASES = (
    (3, 1, 2, (1,)), (3, 1, 2, (1, 5, 2, 1)),
    (3, 2, 2, (1,)), (3, 2, 2, (1, 1)), (3, 2, 2, (1, 1, 1)),
    (3, 2, 3, (5,)), (3, 2, 4, (8,)), (3, 2, 3, (2, 2)),
    (3, 3, 2, (1, 1)), (3, 3, 6, (5, 1)), (3, 3, 18, (8, 1)),
    (3, 4, 9, (17,)), (3, 5, 3, (5,)), (3, 6, 2, (17,)),
    (5, 2, 2, (3, 1)), (5, 2, 5, (19,)), (5, 3, 25, (19,)),
    (7, 1, 2, (1, 2, 3)), (7, 2, 2, (2,)), (7, 2, 7, (20,)),
    (11, 2, 2, (9,)), (13, 2, 13, (11,)),
)


def val(x, q):
    assert x > 0
    j = 0
    while x % q == 0:
        j += 1
        x //= q
    return j


def units(q, modulus):
    return (x for x in range(1, modulus) if x % q)


def ratio(x, e, modulus):
    # Evaluate 1 + x^(-1) + ... + x^(-e) directly in the residue ring.
    y = pow(x, -1, modulus)
    if y == 1:
        return (e + 1) % modulus
    return (pow(y, e + 1, modulus * (y - 1)) - 1) // (y - 1)


def project(q, a, exps, diagonal, target):
    """Enumerate *all* full unit tuples before forgetting the higher digits."""
    high, low = q**(2 * a), q**(a + 1)
    if len(exps) == 1:
        return {(x % low,) for x in units(q, high)
                if (diagonal * ratio(x, exps[0], high) - target) % high == 0}
    tables = [[(x % low, ratio(x, e, high)) for x in units(q, high)] for e in exps]
    passing = set()
    for row in product(*tables):
        if (diagonal * prod(v for _, v in row) - target) % high == 0:
            passing.add(tuple(x for x, _ in row))
    return passing


def entries(q, a, e):
    """Read each short word and check the normalized unit on each root class."""
    m, u = e + 1, val(e + 1, q)
    low, high = q**(a + 1), q**(2 * a)
    roots = {r: next(d for d in range(1, q) if pow(r, d, q) == 1)
             for r in range(2, q) if pow(r, m, q) == 1}
    fibres = defaultdict(Counter)
    table = []
    for x in units(q, low):
        r = x % q
        # This second calculation uses positive powers and a geometric sum.
        numerator = (x**m - 1) // (x - 1) if x != 1 else m
        value = numerator * pow(x, -e, high) % high
        lam = 0
        if r in roots:
            lam = min(a + 1, val(x**roots[r] - 1, q))
            if lam <= a:
                modulus = q**(a + 1 - lam)
                assert val(numerator, q) == u + lam
                normalized = numerator // q**(u + lam) * pow(x, -e, modulus) % modulus
                fibres[r, lam][normalized] += 1
        extra = u if r == 1 or lam else 0
        assert min(a + 1, val(numerator, q)) == min(a + 1, extra + lam)
        table.append((x, r, value, extra, lam))
    assert len(fibres) == a * len(roots)
    for (_, lam), counts in fibres.items():
        assert counts == Counter(units(q, q**(a + 1 - lam)))
    return table, len(fibres)


def check(q, a, k, exps):
    own = a - val(k, q)
    assert own >= 1
    diagonal = sum(q**j for j in range(own + 1))
    target = k * q**own
    passing = project(q, a, exps, diagonal, target)
    indexed = [entries(q, a, e) for e in exps]
    first = Counter()
    hits = Counter()
    for row in product(*(table for table, _ in indexed)):
        xs, residues, values, extras, depths = zip(*row)
        t = sum(lam > 0 for lam in depths)
        h = max(depths)
        key = residues, t
        first[key] += 1
        hit = xs in passing
        if hit:
            hits[key] += 1
            assert sum(extras) + sum(depths) == a
        if t:
            # After division by q^a the unit test reads a+1-h digits.
            depth = 2 * a + 1 - h
            predicted = (sum(extras) + sum(depths) == a and
                         (diagonal * prod(values) - target) % q**depth == 0)
            assert hit == predicted, (q, a, k, exps, xs)
        elif hit:
            assert sum(extras) == a
    assert len(first) == (q - 1)**len(exps)
    assert sum(hits.values()) == len(passing)
    for key, size in first.items():
        _, t = key
        assert size == q**(a * len(exps))
        if t:
            assert hits[key] * q**a <= min(t, a) * size
        if t > a:
            assert hits[key] == 0
    full = ((q - 1) * q**(2 * a - 1))**len(exps)
    return full, sum(first.values()), len(first), sum(n for _, n in indexed), len(passing)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    rows = {case: check(*case) for case in CASES}
    for case, expected in {
        (3, 2, 2, (1,)): (1, 18),
        (3, 2, 2, (1, 1)): (24, 324),
        (3, 2, 4, (8,)): (6, 18),
        (3, 3, 6, (5, 1)): (72, 2916),
        (3, 6, 2, (17,)): (1, 1458),
        (5, 3, 25, (19,)): (3, 500),
    }.items():
        assert (rows[case][-1], rows[case][1]) == expected
    for case, (_, size, _, _, hits) in rows.items():
        print(case, "projected hits", hits, "/", size)
    print("PASS", len(rows), "cases. Full tuples, short tuples, first classes,"
          " normalized fibres, projected hits:", tuple(map(sum, zip(*rows.values()))))
