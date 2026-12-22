"""Finite divisor, spectrum and exchangeability checks using exact arithmetic.

Run python3 -B Edition/Checks/forest_spectrum.py. The example 45 is not perfect.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


N, K = 45, 2
CORE = tuple(d for d in range(1, N + 1) if N % d == 0)
EDGES = (7, 31, 127)


def divisors(n):
    small = {d for d in range(1, isqrt(n) + 1) if n % d == 0}
    return small | {n // d for d in small}


def primitive(r, n):
    return (r % n == 1 and len(divisors(r)) == 2 and pow(2, n, r) == 1
            and all(pow(2, d, r) != 1 for d in divisors(n) if d < n))


def check_core():
    assert len(CORE) == 6 and {N // d for d in CORE} == set(CORE)
    inverse_sum = sum(F(1, d) for d in CORE)
    assert inverse_sum == F(sum(CORE), N) == F(26, 15) != K
    for r in EDGES:
        assert all(N * pow(d, -1, r) % r == (N // d) % r for d in CORE)
        assert sum(pow(d, -1, r) for d in CORE) % r == sum(CORE) * pow(N, -1, r) % r
    return inverse_sum


def check_faces():
    assert all(primitive(r, n) for r, n in zip(EDGES, (3, 5, 7)))
    assert (2**420 - 1) % (N * prod(EDGES)) == 0
    assert all(r % 8 == 7 for r in EDGES)
    sizes = []
    for length in range(len(EDGES) + 1):
        edges = EDGES[:length]
        host = N * prod(edges)
        words, colours = set(), Counter()
        for d, bits in product(CORE, product((0, 1), repeat=length)):
            extra = prod(r**b for r, b in zip(edges, bits))
            value = d * extra
            words.add(value)
            assert gcd(value, N) == d
            assert (N % value == 0) == (sum(bits) == 0)
            for j in range(length + 1):
                projected = gcd(value, N * prod(edges[:j]))
                assert projected == d * prod(r**b for r, b in zip(edges[:j], bits))
            # Recover the mask from the prime columns, then the core from
            # the other columns modulo 330 = 2*3*5*11.
            mask = tuple(int(value % r == 0) for r in edges)
            assert mask == bits
            factor = prod(r**b for r, b in zip(edges, mask))
            assert value * pow(factor, -1, 330) % 330 == d
            assert value % 8 == d * (-1)**sum(bits) % 8
            colours[tuple((b, d * r**b % 8) for r, b in zip(edges, bits))] += 1
        assert words == divisors(host) and len(words) == 6 * 2**length
        assert sum(F(1, v) for v in words) == F(26, 15) * prod(1 + F(1, r) for r in edges)
        assert all(colours[key] == colours[tuple(sorted(key))] for key in colours)
        sizes.append(len(words))
    return sizes


def check_frozen():
    orders = (12, 24, 48, 96)
    roots = (13, 241, 97, 193)
    assert len(set(roots)) == len(orders)
    for r, n in zip(roots, orders):
        assert primitive(r, n) and gcd(r, K * N) == 1
    assert (2**96 - 1) % (N * prod(roots)) == 0
    for d, bits in product(CORE, product((0, 1), repeat=len(roots))):
        path = [d]
        for r, b in zip(roots, bits):
            path.append(path[-1] * r**b)
        for j, n in enumerate(orders):
            assert {v % n for v in path[j:]} == {path[j] % n}
    return roots


def check_nested_modulus():
    """First two exact levels of (28) for N=3, k=2, j0=3."""
    from math import factorial, lcm

    W = 3
    states = {1, 3}
    for j, r in enumerate((241, 1214641), 1):
        order = lcm(factorial(j + 3), W)
        assert primitive(r, order) and r % W == 1
        new = {x * r**b for x in states for b in (0, 1)}
        assert len(new) == 2 * len(states)
        assert all(gcd(x, W) % W == x % W for x in new)
        W *= r
        assert new == divisors(W)
        states = new
    return W


def check_hidden_board():
    beta = (F(1, 2), F(1, 3), F(1, 4))
    v = prod(beta)
    odds = tuple(1 / p - 1 for p in beta)
    boards = {b: prod(p if bit else 1 - p for p, bit in zip(beta, b))
              for b in product((0, 1), repeat=3)}
    assert sum(boards.values()) == 1
    for h in range(21):
        # One board is drawn, then its anonymous indices are sampled with replacement.
        p_h = sum(mass * F(sum(b), 3)**h for b, mass in boards.items())
        if h <= 6:
            words = Counter()
            for board, mass in boards.items():
                for indices in product(range(3), repeat=h):
                    words[tuple(board[i] for i in indices)] += mass / 3**h
            assert all(words[w] == words[tuple(sorted(w))] for w in words)
            assert words[(1,) * h] == p_h
        expansion = sum(prod(w for w, hit in zip(odds, b) if not hit) * F(sum(b), 3)**h
                        for b in boards)
        first = sum(odds) * F(2, 3)**h
        assert 1 + first <= p_h / v == expansion <= prod(1 + w * F(2, 3)**h for w in odds)
    return v


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    print("PASS nested moduli (28), last modulus", check_nested_modulus())
    print("PASS core inverse sum", check_core(), "divisor counts", check_faces())
    print("PASS frozen residues at 12, 24, 48, 96 with primes", check_frozen())
    print("PASS anonymous words through 6, mixture bounds through 20, v =", check_hidden_board())
