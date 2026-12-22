"""Independent exact checks for the opposite-sign Fibonacci collision weight.

Finite arithmetic only. No lower density or unbounded prime-pattern assertion.
Run from the root with python3 -B Edition/Checks/fibonacci_weight.py.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def sieve(limit):
    flag = bytearray([1])*limit
    flag[:2] = bytes(2)
    for d in range(2, isqrt(limit)+1):
        if flag[d]:
            flag[d*d::d] = bytes((limit-1-d*d)//d+1)
    return flag


def assess(x, prime):
    fib = [0, 1]
    while len(fib) <= 2*x:
        fib.append(fib[-1]+fib[-2])
    rows = [p for p in range(x+1, 2*x+1) if prime[p]]
    assert min(fib[p] for p in rows) > x**4

    # Directly generate the two signed lists through the strict small cutoff.
    lanes = {1: {}, -1: {}}
    for p, sign in product(rows, lanes):
        for q in range(2*p+sign, x*x, 2*p):
            if prime[q]:
                assert q not in lanes[sign]
                lanes[sign][q] = p

    # Separately compute both signed CRT representatives per unordered pair.
    observed = {}
    for p, r in product(rows, repeat=2):
        if p == r:
            continue
        k = -pow(p, -1, r) % r
        q = 2*k*p+1
        assert q+2*r*(-pow(r, -1, p) % p)+1 == 2*p*r
        if q < x*x and prime[q]:
            assert q not in observed
            observed[q] = p, r
    assert observed == {q: (lanes[1][q], lanes[-1][q])
                        for q in lanes[1].keys() & lanes[-1].keys()}

    if x == 40:
        assert 283 in observed

    # The same prime is shared, regardless of agreement of the two phases.
    fixed, agree = 0, 0
    weight = F(0)
    for q, (p, r) in observed.items():
        k, j = (q-1)//(2*p), (q+1)//(2*r)
        assert j*r-k*p == 1 and gcd(k, j) == 1
        assert 6 <= k*j and (k*j) % 6 == 0 and k < 2*j and j < 2*k
        assert F(1, k*j) == F(4*p*r, q*q-1)
        weight += F(1, k*j)
        a = -fib[p]*pow(2*p, -1, q) % q
        b = -fib[r]*pow(2*r, -1, q) % q
        assert a == k*fib[p] % q and b == -j*fib[r] % q
        assert (a == b) == ((k*fib[p]+j*fib[r]) % q == 0)
        if x == 40 and q == 283:
            assert (p, r, k, j, a, b) == (47, 71, 3, 2, 162, 236)
        agree += a == b
        fixed += (k, j) == (3, 2)
        if max(k, j) <= 10:
            u, v = (2, 3) if q % 5 in (1, 4) else (-3, -2)
            # Z = sqrt(5) F_p and W = sqrt(5) F_r. Evaluate even
            # polynomials using only Z^2 and W^2, also at nonsplit primes.
            for n, val, target in [(k, fib[p], u), (j, fib[r], v)]:
                sq = 5*val**2 % q
                assert sum(c*sq**i for i, c in enumerate(trace(2*n)[::2])) % q == target % q
    count = 0
    for n in range(x//2+1):
        p, r, q = 4*n+3, 6*n+5, 24*n+19
        if x < p and r <= 2*x and q < x*x and prime[p] and prime[r] and prime[q]:
            count += 1
            assert observed[q] == (p, r)
    assert fixed == count
    return len(rows), len(observed), fixed, agree, round(10**6*weight)


def trace(n):
    # T_n(t+t^{-1}) = t^n + t^{-n}, coefficients in ascending order.
    a, b = [2], [0, 1]
    for _ in range(1, n):
        a, b = b, [x-y for x, y in zip([0]+b, a+[0, 0])]
    return b


def determinant(mat):
    # Fraction-free elimination with exact divisions at every step.
    a = [list(row) for row in mat]
    d, sign = 1, 1
    for t in range(len(a)-1):
        if not a[t][t]:
            n = next((i for i in range(t+1, len(a)) if a[i][t]), None)
            if n is None:
                return 0
            a[n], a[t] = a[t], a[n]
            sign *= -1
        for i in range(t+1, len(a)):
            for j in range(t+1, len(a)):
                v = a[t][t]*a[i][j]-a[i][t]*a[t][j]
                assert v % d == 0
                a[i][j] = v//d
        d = a[t][t]
    return sign*a[-1][-1]


def obstruction(k, j, u, v):
    # Multiplication on Z[z]/(T_{2k}(z)-u). The multiplier is
    # j^{2j} (T_{2j}(-kz/j)-v), the product over the second root list.
    a, b = trace(2*k), trace(2*j)
    a[0] -= u
    b[0] -= v
    h = [c*(-k)**i*j**(2*j-i) for i, c in enumerate(b)]
    matrix = []
    for _ in range(2*k):
        while len(h) > 2*k:
            t = h.pop()
            for i, c in enumerate(a[:-1]):
                h[i-2*k] -= c*t
        h += [0]*(2*k-len(h))
        matrix.append(h)
        h = [0]+h
    return determinant(matrix)


def integer_tests():
    checked = 0
    for k, j in product(range(1, 11), range(2, 11)):
        for u, v in [(2, 3), (-3, -2)]:
            n = obstruction(k, j, u, v)
            assert 0 < abs(n) <= (3*(k+j))**(4*k*j)
            assert n == obstruction(j, k, v, u)
            checked += 1
    assert obstruction(3, 2, 2, 3) == 19304283344896
    assert obstruction(3, 2, -3, -2) == 171156751470721
    # A finite common root must be detected even without an actual prime row.
    examples = 0
    for k, j in [(3, 2), (2, 3), (3, 4), (4, 3), (5, 6), (6, 5)]:
        for u, v in [(2, 3), (-3, -2)]:
            n = obstruction(k, j, u, v)
            for q in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
                for z in range(q):
                    w = -z*k*pow(j, -1, q) % q
                    if all(sum(c*t**i for i, c in enumerate(trace(2*s))) % q == b % q
                           for t, s, b in ((z, k, u), (w, j, v))):
                        assert n % q == 0
                        examples += 1
    assert checked == 180 and examples == 18
    return checked, examples


def sieve_tests():
    # The two-coordinate fourth moment on the inverse graph.
    pairs = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        sums = Counter(((a+b) % p, (pow(a, -1, p)+pow(b, -1, p)) % p)
                       for a, b in product(range(1, p), repeat=2))
        assert sums[0, 0] == p-1
        assert max(v for (s, t), v in sums.items() if s) == 2
        assert sum(v*v for v in sums.values()) == 3*(p-1)*(p-2)
        pairs += (p-1)**2

    # Orthogonal square with d <= 15 and the complete product of 3,5,7.
    primes = (3, 5, 7)
    masks = [tuple(q for q, s in zip(primes, flags) if s)
             for flags in product(range(2), repeat=3)]
    use = [m for m in masks if prod(m) <= 15]
    g = {q: F(2*q-1, q*q) for q in primes}
    G = sum(prod(g[q]/(1-g[q]) for q in mask) for mask in use)
    law = Counter(tuple(q for q in primes if r*(2*j*r-1) % q == 0)
                  for j, r in product(range(prod(primes)), repeat=2))
    square = 0
    for mask in masks:
        prob = prod(g[q] if q in mask else 1-g[q] for q in primes)
        assert prob*prod(primes)**2 == law[mask]
        f = sum(prod((g[q]-int(q in mask))/(1-g[q]) for q in m) for m in use)
        if not mask:
            assert f == G
        square += prob*f*f
    assert square == G
    assert pairs == 7704 and prod(primes)**2 == 11025
    return pairs, prod(primes)**2


def transfer_test():
    # Three private witnesses and the three edges of a compatible triangle.
    # Choose the lexicographically first or last usable record, then draw
    # a uniform assignment within that record. Retain zero as private.
    private, shared = (5, 7, 11), (13, 17, 19)
    opts = list(product((0, 13, 19), (0, 13, 17), (0, 17, 19)))
    actual = [Counter(), Counter()]
    for bits in product([0, 1], repeat=6):
        trials = list(zip(private+shared, bits))
        hits = {p for p, bit in trials if bit}
        mass = prod(F(1, p) if bit else F(p-1, p) for p, bit in trials)
        records = {}
        for a in opts:
            if len(set(a)-{0}) < sum(bool(u) for u in a):
                continue
            if all((u and u in hits and p not in hits) or (not u and p in hits)
                   for p, u in zip(private, a)):
                records.setdefault(tuple(sorted(a)), []).append(a)
        if records:
            for select, law in zip((min, max), actual):
                words = records[select(records)]
                for a in words:
                    law[a] += mass/len(words)
    success = sum(actual[0].values())
    assert success == sum(actual[1].values()) == F(20231, 1616615)
    assert actual[0] != actual[1]
    for size in range(4):
        kept = set(shared[:size])
        bound = Counter()
        for a in opts:
            if any(a.count(x) >= 2 for x in kept):
                continue
            m = prod(F(1, p) if not u else F(p-1, p*u) for p, u in zip(private, a))
            bound[a] = m/2 if set(a) == kept == set(shared) else m
        total = sum(bound.values())
        for law in actual:
            assert all(law[a] <= bound[a] for a in opts)
            tv = sum(abs(law[a]/success-bound[a]/total) for a in opts)/2
            assert tv <= 1-success/total
    assert 1-success/total == F(560, 20791)
    return 2*4


if __name__ == '__main__':
    expected = {
        40: (10, 7, 1, 0, 424315),
        80: (15, 9, 0, 0, 184690),
        160: (29, 47, 0, 0, 414539),
        320: (49, 112, 1, 0, 639081),
        640: (92, 339, 2, 0, 933351),
        1280: (168, 1029, 5, 0, 2036488),
        2560: (310, 3190, 3, 0, 2722643),
    }
    flags = sieve(max(expected)**2)
    for x, target in expected.items():
        assert assess(x, flags) == target
    print('PASS | 7 Fibonacci blocks, small shared primes', sum(t[1] for t in expected.values()))
    print('PASS | integer obstruction tests and modular witnesses', integer_tests())
    print('PASS | inverse pairs and sieve sites', sieve_tests())
    print('PASS | actual versus truncated assignment laws', transfer_test())
