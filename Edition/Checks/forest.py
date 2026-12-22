"""Finite integer checks for the Mersenne forest. Run python3 -B Edition/Checks/forest.py."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, lcm, prod


def factors(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = 1
    return result


def valuation(n, q):
    assert n > 0
    v = 0
    while n % q == 0:
        v += 1
        n //= q
    return v


def sigma(n):
    # Count divisors directly, independently of the prime-power formula.
    return sum(d + (n // d if d * d != n else 0)
               for d in range(1, isqrt(n) + 1) if n % d == 0)


def budget(n, D):
    B = sum(prod(j + 1 for j in factors((e + 1) // D).values())
            for e in factors(n).values() if (e + 1) % D == 0)
    V = sum(j for q, j in factors(sigma(n)).items() if q % D == 1)
    return B, V


def check_budgets():
    cases = 0
    for n in (*range(3, 10_001, 2), 3**14, 3**8 * 29**2):
        for D in range(3, 16):
            B, V = budget(n, D)
            assert B <= V, (n, D, B, V)
            cases += 1
    assert factors(sigma(3**8)) == {13: 1, 757: 1}
    assert factors(sigma(29**2)) == {13: 1, 67: 1}
    collision = 3**8 * 29**2
    assert valuation(sigma(collision), 13) == 2
    assert budget(collision, 3) == (3, 4)
    return cases


def first_hit(b, n, repunit=False):
    # R_{j+1} = b R_j + 1. For the power test tick b^j instead.
    x = goal = 0 if repunit else 1
    for j in range(1, n + 1):
        x = (b * x + int(repunit)) % n
        if x == goal:
            return j
    raise AssertionError((b, n, repunit))


def hosts(b, n):
    H = h = 1
    for q, e in factors(n).items():
        d = first_hit(b, q)
        local = d * q**max(0, e - valuation(b**d - 1, q))
        H = lcm(H, local)
        h = lcm(h, q**e if d == 1 else local)
    return H, h


def check_hosts():
    cases = 0
    for b, n in product(range(2, 21), range(3, 302, 2)):
        if gcd(b, n) != 1:
            continue
        H, h = hosts(b, n)
        assert H == first_hit(b, n)
        assert h == first_hit(b, n, True) == first_hit(b, (b - 1) * n)
        cases += 1
    assert hosts(2, 45) == (12, 12)
    assert hosts(4, 45) == (6, 18)
    assert [sum(2**j for j in range(d)) for d in (3, 5, 7)] == [7, 31, 127]
    return cases


def local_laws(q, b):
    """Count min(v_q(1+X+...+X^e), b+1) over units, retaining the overflow bin."""
    modulus = q**(b + 1)
    total = (q - 1) * q**b
    laws = {e: [0] * (b + 2) for e in range(1, 13)}
    for x in range(1, modulus):
        if x % q == 0:
            continue
        y = 1
        for e, counts in laws.items():
            y = (y * x + 1) % modulus
            counts[valuation(y, q) if y else b + 1] += 1
    for e, counts in laws.items():
        assert sum(counts) == total
        u, g = valuation(e + 1, q), gcd(e + 1, q - 1)
        for j in range(1, b + 2):
            # The identity residue contributes only through level u.
            lifted = (g - 1) * q**(b + 1 - max(1, j - u))
            assert sum(counts[j:]) == lifted + (q**b if j <= u else 0)
        if (e + 1) % (q - 1):
            assert 2 * counts[0] >= total
        moment = sum(c * 2**j for j, c in enumerate(counts))
        assert moment * (q - 2) <= total * 2**(u + 1) * (q - 1)
        assert moment <= total * 2**(u + 2)
    return laws


def profiles(maximum):
    for length in (1, 2, 3):
        yield from combinations_with_replacement(range(1, maximum + 1), length)


def check_internal():
    singles = columns = regular = 0
    for q, b in product((3, 5, 7, 11, 13), (1, 2, 3)):
        laws = local_laws(q, b)
        singles += len(laws)
        for exps in profiles(12):
            # Convolve exact multiplicities. Higher sums cannot return to b.
            sums = [1] + [0] * b
            for e in exps:
                sums = [sum(sums[i] * laws[e][s - i] for i in range(s + 1))
                        for s in range(b + 1)]
            total = ((q - 1) * q**b)**len(exps)
            if all((e + 1) % (q - 1) for e in exps):
                assert 2 * sums[b] <= total
                regular += 1
            assert 2**b * sums[b] <= total * 2**sum(valuation(e + 1, q) + 2 for e in exps)
            columns += 1
    return singles, columns, regular


def external_count(exps, k, r):
    """Test F_e=0 over every unit tuple, including fibres where a factor vanishes."""
    assert k % r
    e, *rest = sorted(exps)
    units = range(1, r)
    terms = {j: [(sum(x**i for i in range(j + 1)) % r, pow(x, j, r))
                 for x in units] for j in set(exps)}
    hits = 0
    for tail in product(*(terms[j] for j in rest)):
        a = prod(u for u, _ in tail)
        c = k * prod(v for _, v in tail)
        roots = sum((a * u - c * v) % r == 0 for u, v in terms[e])
        assert roots <= e
        hits += roots
    total = (r - 1)**len(exps)
    assert hits * (r - 1) <= min(exps) * total
    return hits, total


def check_external():
    cases = 0
    for exps, k, r in product(profiles(4), range(2, 7), (2, 3, 5, 7, 11, 13)):
        if k % r:
            external_count(exps, k, r)
            cases += 1
    example = [external_count((1, 2), 2, r) for r in (7, 31, 127)]
    assert example == [(4, 36), (26, 900), (124, 15876)]
    mass = prod(Fraction(*pair) for pair in example)
    assert mass == Fraction(403, 16074450)
    return cases, example, mass


def check_adapter():
    """Compare the two external columns with independent divisor counts."""
    primes = (2**5 - 1, 2**7 - 1)
    assert all(factors(r) == {r: 1} for r in primes)
    bound = 30
    assert min(primes) > bound
    # log X < X, even the larger integer bound suffices.
    assert prod(primes) > bound * (3 + 1 + bound)
    for k, expected in [(2, [[6, 28], [6, 28]]), (3, [[21], []])]:
        live = list(range(2, bound + 1))
        for r, stage in zip(primes, expected):
            def passes(n):
                observed = prod(sum(pow(p, j, r) for j in range(e+1))
                                for p, e in factors(n).items())
                return (observed - k*n) % r == 0
            live = [n for n in live if passes(n)]
            assert live == stage
        assert live == [n for n in range(2, bound+1) if sigma(n) == k*n]
        assert not any(n % 2 for n in live)
    return "through 30 for k = 2 and 3, both parities"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    print("PASS primorial adapter:", check_adapter())
    print("PASS budgets:", check_budgets(), "host pairs:", check_hosts())
    print("PASS internal (laws, columns, regular columns):", check_internal())
    print("PASS external (grid size, example counts, mass):", check_external())
