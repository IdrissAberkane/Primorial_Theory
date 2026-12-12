"""Finite clock grids in Chapter 7. Exact divisions use signed integers.

An address with a failed test still has a Euclidean record. The direct
legal-word computation stops at the first rejection. No hidden filtering by
numeric endpoint, reduced ancestry or physical mass is applied.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH07 phase grid check failed")


# One stage is (clock B, numerator M, offset d, denominator D).
A = (4, 2, 0, 3)
C = (4, 4, 1, 3)
AA = (4, 4, 0, 9)
CC = (4, 16, 7, 9)
F = (16, 2, 1, 3)
G = (16, 4, 1, 5)


@lru_cache(maxsize=4096)
def orbit(b, t):
    scale = b**t
    return scale, (scale - 1) // (b - 1)


def euclidean(root, stages, waits, widths):
    """Use exact unreduced integers at every stage, including rejected paths."""
    u = root
    result = []
    for (b, m, d, den), t, width in zip(stages, waits, widths):
        a, c = orbit(b, t)
        u, r = divmod(m * (a * u - c) - d, den)
        result.append((r, u % width))
    return tuple(result)


def direct(root, stages, waits):
    """Repeat each action individually and reject failed divisions."""
    u = root
    for (b, m, d, den), t in zip(stages, waits):
        for _ in range(t):
            u = b*u - 1
        num = m*u - d
        if num % den:
            return None
        u = num // den
    return u


def grid(root, stages, lo, q, counts):
    n = len(stages)
    check(n > 0 and len(lo) == n)
    periods = [q * prod(s[3] for s in stages[i:]) for i in range(n)]
    widths = periods[1:] + [q]
    rows = [range(l, l+p) for l, p in zip(lo, periods)]
    digits = [list(product(range(s[3]), range(r))) for s, r in zip(stages, widths)]
    tables = []
    for p, (b, m, d, den) in zip(periods, stages):
        check(gcd(b*m, p) == 1)
        # Affine clock at any root has a full cycle. Retain the actual times.
        tables.append({})
    all_codes = set()
    good = {}
    counts["grids"] += 1
    for ts in product(*rows):
        rec = euclidean(root, stages, ts, widths)
        check(rec not in all_codes)
        all_codes.add(rec)
        counts["addresses"] += 1
        actual = direct(root, stages, ts)
        check((actual is not None) == all(rem == 0 for rem, _ in rec))
        if actual is not None:
            phases = tuple(v for _, v in rec)
            check(actual % q == phases[-1] and phases not in good)
            good[phases] = ts
            counts["legal"] += 1
        # A simultaneous perturbation of all waits preserves the full record.
        lifted = tuple(t + p*(1+(t+i) % 2) for i, (t, p) in enumerate(zip(ts, periods)))
        check(euclidean(root, stages, lifted, widths) == rec)
        counts["lifts"] += 1
        # Separate the direct legality and fixed-axis tests from the coding.
        if actual is not None:
            for i in range(n):
                key = ts[:i] + ts[i+1:] + (actual % q,)
                check(key not in tables[i])
                tables[i][key] = ts[i]
                counts["axis hits"] += 1
    check(all_codes == set(product(*digits)))
    check(set(good) == set(product(*(range(r) for r in widths))))
    check(Counter(a[-1] for a in good) == {z: prod(widths[:-1]) for z in range(q)})
    for i, p in enumerate(periods):
        # If and only if the prefix is legal, every final phase has one hit
        # as t_i traverses its p consecutive representatives.
        for fixed in product(*(rows[:i]+rows[i+1:])):
            exists = direct(root, stages[:i], fixed[:i]) is not None
            for z in range(q):
                check((fixed+(z,) in tables[i]) == exists)
                counts["axis tests"] += 1
    # Invert the triangular code using modular launch arithmetic only.
    for phases, ts in good.items():
        state = root % periods[0]
        for (b, m, d, den), p, row, a, t in zip(stages, periods, rows, phases, ts):
            target = ((d + den*a) * pow(m, -1, p)) % p if p > 1 else 0
            x = state
            for _ in range(row.start):
                x = (b*x - 1) % p
            for j in row:
                if x == target:
                    check(j == t)
                    break
                x = (b*x - 1) % p
            else:
                raise ArithmeticError("missing launch")
            state = a
            counts["inverse digits"] += 1
    return good


def run():
    counts = Counter()
    for n in (1, 2, 3):
        for stages in product((A, C), repeat=n):
            lo = tuple(int((i == 0 and w == C) or (i and w == stages[i-1]))
                       for i, w in enumerate(stages))
            # Consecutive identical letters use a positive separating wait.
            for q in (1, 3):
                g = grid(1, stages, lo, q, counts)
                if stages == (A, C) and q == 3:
                    print("EXACT | AC, u=1, initial waits by u1 mod 9 and u2 mod 3")
                    for i in range(9):
                        print(i, *(g[i, j] for j in range(3)))
    for root in (1, 7):
        grid(root, (AA, C), (0, 1), 3, counts)
        grid(root, (C, CC), (1, 1), 3, counts)
    for root in (1, -2):
        for stages in ((F, G), (G, F)):
            for q in (1, 3, 5, 15):
                g = grid(root, stages, (0, 0), q, counts)
                if stages == (F, G) and q == 15 and root == 1:
                    check(len(g) == 1125)
                    print("EXACT | two-prime wait pair for residuals 0 and 0", g[0, 0])
    grid(3, ((13, 5, 2, 2), (25, 7, 1, 3)), (0, 2), 6, counts)
    grid(5, ((4, 2, 0, 3), (16, 2, 1, 1)), (3, 4), 9, counts)
    print("PASS | exact triangular clock grids", dict(counts))


if __name__ == "__main__":
    run()
