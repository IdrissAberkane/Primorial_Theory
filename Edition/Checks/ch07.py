"""Exact CH07 checks for ACV holes, labelled and grouped discrepancy.

Enumerate legal integer paths independently of the hitting-time formula.
Run python3 -B Edition/Checks/ch07.py. No external dependencies.
"""
from collections import Counter
from fractions import Fraction as F
from math import comb


def words(m):
    """Decode each binary carrier residue, including both ties at one bit."""
    for beta in range(2**m):
        y, left = beta, m
        suffix = ""
        while left > 0:
            if y % 2 == 0:
                suffix, y, left = "A" + suffix, 3 * y // 2, left - 1
            elif left == 1:
                break
            elif y % 4 == 1:
                suffix, y, left = "C" + suffix, (3 * y + 1) // 4, left - 2
            else:
                suffix, y, left = "V" + suffix, (y + 1) // 4, left - 2
        # The unspent odd bit leaves two equally likely completions.
        yield suffix, (["V" + suffix, "C" + suffix] if left else [suffix])


def run(word, u):
    for letter in word:
        if letter == "V":
            u = 4 * u - 1
        else:
            u, rem = divmod(2 * u if letter == "A" else 4 * u - 1, 3)
            if rem:
                return None
    return u


def trits(word):
    return word.count("A") + word.count("C")


def gaps(suffix, leaves, a, Q):
    """Gaps between successful inputs for one grouped (beta, a) cell."""
    D = 3**trits(suffix)
    P = D * Q
    if len(leaves) == 1:
        return [P]
    # Undo the known tail, solving one congruence before each division.
    h, modulus = a, Q
    for letter in reversed(suffix):
        d = 1 if letter == "V" else 3
        modulus *= d
        h = ((d*h + int(letter != "A")) *
             pow(2 if letter == "A" else 4, -1, modulus)) % modulus
    assert modulus == P
    g = (h * pow(2, -1, P)) % P
    return [P, P, P-g, g]


def check(m, Q):
    B = 2**m
    turns = 3**m * Q
    mass_unit = 2 * B
    groups = list(words(m))
    assert Counter(trits(s) for s, _ in groups) == {j: comb(m, j) for j in range(m+1)}
    # All Q output phases for each stopping leaf.
    steps = [[] for _ in range(turns)]
    hole_gaps = []
    labels = []
    parent = []
    jacobians = 0
    for beta, (suffix, leaves) in enumerate(groups):
        occupied = [[] for _ in range(Q)]
        for word in leaves:
            D = 3**trits(word)
            weight = 2 // len(leaves)
            jacobians += weight * D
            offset = len(labels)
            labels.extend([weight] * Q)
            parent.extend(beta * Q + i for i in range(Q))
            for u in range(1, turns+1):
                y = run(word, u)
                if y is not None:
                    assert y % B == beta
                    occupied[y % Q].append(u)
                    steps[u-1].append((offset + y % Q, weight * D))
        for a, xs in enumerate(occupied):
            gs = gaps(suffix, leaves, a, Q)
            repeat = turns // sum(gs)
            xs = sorted(set(xs))
            observed = sorted(y-x for x, y in zip(xs, xs[1:]+[xs[0]+turns]))
            assert observed == sorted([g for g in gs if g > 0] * repeat)
            assert max(observed) == Q * 3**trits(suffix)
            hole_gaps.append(gs)
    assert sum(labels) == mass_unit * Q
    assert jacobians * 5 == 2 * (6 * 4**m - (-1)**m)
    central = F(comb(m, m//2), B)
    lengths = sorted({1, 2, 5, max(1, turns-1), turns, turns+1,
                      *(Q * 3**j for j in range(m+1))})
    for L in lengths:
        p = F(sum(comb(m, j) for j in range(m+1) if Q * 3**j > L), B)
        expected = sum(F(sum(max(g-L, 0) for g in gs), sum(gs))
                       for gs in hole_gaps) / (B * Q)
        assert 0 <= p - expected <= 2 * central
        if (m, Q, L) == (2, 3, 5):
            assert expected == F(11, 27)
        fine, projected = [0] * len(labels), [0] * (B * Q)

        def update(t, sign):
            for i, weight in steps[t % turns]:
                fine[i] += sign * weight
                projected[parent[i]] += sign * weight

        for t in range(L):
            update(t, +1)
        hole_sum = 0
        total_errors = [0, 0]
        for start in range(turns):
            total = sum(fine)
            assert total == sum(projected) > 0
            assert abs(total - L * mass_unit) <= jacobians
            missing = projected.count(0)
            hole_sum += missing
            assert 0 <= p - F(missing, B * Q) <= 2*central + 2*p/Q
            comparison = 1 - (1-p)*F(L*mass_unit, max(L*mass_unit, total))
            for t, (weights, reference) in enumerate(((fine, labels), (projected, [2]*(B*Q)))):
                denom = total * mass_unit * Q
                error = F(sum(abs(x * mass_unit * Q - total * y)
                              for x, y in zip(weights, reference)), 2 * denom)
                assert error >= F(missing, B * Q)
                deviation = abs(error - comparison)
                assert deviation <= (F(7, 2) + F(3, 2*Q**2))*central + 2*p/Q
                total_errors[t] += deviation
            update(start, -1)
            update(start + L, +1)
        assert F(hole_sum, turns * B * Q) == expected
        assert all(t <= F(7, 2) * central * turns for t in total_errors)
    return B * Q, len(lengths) * turns


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    tests = [check(m, 3**r) for m in range(1, 6) for r in range(6-m)]
    print(f"PASS CH07: {sum(x for x, _ in tests)} cell gap lists, "
          f"{sum(x for _, x in tests)} windows with both discrepancy laws")
