"""Exact finite checks of order and valuation allocations on odd prime donors.

Run python3 -B Edition/Checks/forest_allocation.py. No donor list is assumed
to satisfy a multiperfect equation.
"""
from collections import Counter
from math import gcd, prod


def valuation(n, q):
    assert n > 0
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def factors(n):
    counts = Counter()
    q = 2
    while q * q <= n:
        while n % q == 0:
            counts[q] += 1
            n //= q
        q += 1 if q == 2 else 2
    if n > 1:
        counts[n] += 1
    return counts


def repunit(p, m):
    return sum(p**j for j in range(m))


def order(p, q, m):
    return next(d for d in range(1, m + 1) if pow(p, d, q) == 1)


def check_row(p, m):
    # Compute each cyclotomic factor by exact division. Count a repeated
    # receiver once per valuation unit, even across different factors.
    parts, weights, row = {}, {}, Counter()
    for d in range(2, m + 1):
        if m % d:
            continue
        parts[d], rem = divmod(repunit(p, d), prod(x for j, x in parts.items() if d % j == 0))
        assert rem == 0
        weights[d] = sum(gcd(j, d) == 1 for j in range(1, d + 1))
        scale = p**weights[d]
        assert scale < 2 * parts[d] < 4 * scale
        primes = factors(parts[d])
        for q, v in primes.items():
            f = order(p, q, d)
            assert f == d // q**valuation(d, q)
            assert f == d or v == 1
        assert any(order(p, q, d) == d for q in primes)
        row.update(primes)
    assert sum(weights.values()) == m - 1
    assert prod(q**v for q, v in row.items()) == repunit(p, m)

    cuts = 0
    for q, v in row.items():
        f = order(p, q, m)
        assert v == valuation(m, q) + valuation(repunit(p, f), q)
        if m % q:
            t = m // gcd(m, q - 1)
            for d in range(2, t + 1):
                if t % d == 0:
                    assert valuation(repunit(p, m // d), q) == v
                    cuts += 1
    for ell, u in factors(m).items():
        short = m // ell**u
        block = prod(x for d, x in parts.items() if d % ell == 0)
        assert block == repunit(p**short, ell**u)
        assert sum(w for d, w in weights.items() if d % ell == 0) == m - short
        assert all(q == ell or q % ell == 1 for q in row if block % q == 0)
    return cuts


def check_products(q, m, bases):
    # Strip the q-part of the length before counting distinct small products.
    u = valuation(m, q)
    n = m // q**u
    depth = min(valuation(repunit(p, m), q) for p in bases) - u
    assert depth > 0
    modulus = q**depth
    values = [1]
    for p in bases:
        assert pow(p, n, modulus) == 1
        for v in values.copy():
            while v * p < modulus:
                v *= p
                values.append(v)
    assert len(set(values)) == len(values) <= gcd(n, q - 1)
    assert all(pow(v, n, modulus) == 1 for v in values)
    return depth, len(values)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    a, b = repunit(5, 9), repunit(7, 9)
    assert a == 31 * 19 * 829 and b == 3**2 * 19 * 37 * 1063
    assert gcd(a, b) == 19 and valuation(a * b, 19) == 2
    assert (order(5, 19, 9), order(7, 19, 9), order(7, 3, 9)) == (9, 3, 1)
    assert valuation(repunit(7, 3), 3) == 1 < valuation(b, 3)
    rows = [(p, m) for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
            for m in (3, 5, 7, 9, 15)]
    rows += [(3, m) for m in (11, 13, 21, 25, 27, 45)]
    cuts = sum(check_row(p, m) for p, m in rows)
    assert cuts > 0
    assert check_products(19, 9, (5, 7)) == (1, 3)
    for m in (3, 93):
        assert check_products(31, m, (439, 521)) == (2, 3)
    assert check_products(109, 27, (3, 5, 7))[1] > 4
    print("PASS", len(rows), "donor rows,", cuts, "proper truncations, 4 product checks")
