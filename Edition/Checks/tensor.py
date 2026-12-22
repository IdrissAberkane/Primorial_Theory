"""Independent finite tests for the tensor and parking chapters, Python >= 3.10.

Run python3 -B Edition/Checks/tensor.py from the repository root.
No external packages, filesystem state, randomness or network are needed.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product, combinations
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


PRIMES = tuple(p for p in range(2, 1000) if prime(p))


def addresses():
    for ps in permutations((2, 3, 5)):
        N = prod(ps)
        e = {p: (N // p) * pow(N // p, -1, p) for p in ps}
        assert sum(e.values()) % N == 1
        for n in range(N):
            a = 0
            d = 1
            q = n
            for p in ps:
                digit = ((n % p) - a) * pow(d, -1, p) % p
                assert digit == q % p
                q //= p
                a += d * digit
                d *= p
                assert q == n // d
                for t in range(-2 * N, 2 * N):
                    y = (n + t) % N
                    for B in (p, p * p):
                        b, c = divmod(t - N * ((n + t) // N), B)
                        assert y // B == n // B + b + ((n % B) + c) // B
                        assert y % B == (n + c) % B
                    z = (n + t * e[p]) % N
                    for r in ps:
                        if r != p:
                            dh = -t * pow(p, -1, r) + (n % p + t) // p
                            assert (z // p - n // p - dh) % r == 0
                            assert (z // r - n // r - t * pow(r, -1, p)) % p == 0
            assert a == n and q == 0
    assert (1 + 3) // 2 == 2 and (-pow(2, -1, 3)) % 3 == 1


def edges():
    for D in range(1, 9):
        for u in range(D):
            period = D // gcd(u, D)
            for L in range(1, 2 * D + 1):
                h, s = divmod(L, period)
                counts = Counter(j * u % D for j in range(L))
                arc = {j * u % D for j in range(s)}
                assert all(counts[j * u % D] == h + int(j * u % D in arc)
                           for j in range(period))
                by_size = {}
                for mask in range(1 << period):
                    m = mask.bit_count()
                    scaled = period * sum(counts[j * u % D] for j in range(period)
                                          if mask >> j & 1) - L * m
                    by_size.setdefault(m, set()).add(scaled)
                for m, errors in by_size.items():
                    assert min(errors) == -min(s * m, (period - s) * (period - m))
                    assert max(errors) == min(s * (period - m), (period - s) * m)
                assert max(max(x) for x in by_size.values()) == s * (period - s)
    for B, D in product(range(1, 10), repeat=2):
        for a in range(B * D):
            assert Counter(n // B % D for n in range(a, a + B * D)) == {
                r: B for r in range(D)}


def gap_set(D):
    units = [k for k in range(D) if gcd(k, D) == 1]
    return {b - a for a, b in zip(units, units[1:] + [D + 1])}


def masks():
    # Extend many nonprimorial wheels as well.
    for D in range(3, 101):
        old = gap_set(D)
        for q in (3, 5, 7, 11, 13):
            if D % q:
                new = gap_set(D * q)
                assert old < new and max(old) < max(new)
    assert gap_set(6) == {2, 4}
    rows = [
        # p, q, largest gap, early count, later survivors, later primes, low, high, mirror counts
        (5, 7, 6, 12, 78, 53, 6, 6, (6, 6)),
        (7, 11, 10, 26, 277, 187, 11, 9, (12, 14)),
        (11, 13, 14, 34, 419, 288, 25, 15, (17, 17)),
        (13, 17, 22, 55, 887, 595, 33, 14, (26, 29)),
        (17, 19, 26, 65, 1171, 810, 54, 21, (31, 34)),
    ]
    for p, q, last, before, n, u, low, high, pair in rows:
        P = prod(r for r in PRIMES if r <= p)
        assert gap_set(P) == set(range(2, last + 1, 2)) - ({20} if p == 13 else set())
        E = {k for k in range(2, q * q) if gcd(k, P) == 1}
        assert len(E) == before and all(prime(x) for x in E)
        assert pair == tuple(sum(k % 6 == v for k in E) for v in (1, 5))
        if p in (7, 17):
            pairs = tuple(sum(k % 30 == v for k in E)
                          for v in (1, 29, 7, 23, 11, 19, 13, 17))
            assert pairs == {7: (2, 3, 3, 4, 4, 3, 4, 3), 17: (8, 8, 8, 9, 8, 7, 8, 9)}[p]
        F = {k for k in range(q*q, q**3) if gcd(k, P) == 1}
        assert len(F) == n and sum(prime(x) for x in F) == u
        # The largest possible second factor is < q^2 <= 361.
        assert {k for k in F if not prime(k)} == {
            r*t for r in PRIMES if r >= q and r*r < q**3
            for t in PRIMES if t >= r and r*t < q**3}
        low_set = {x for x in E if x <= p*p}
        assert len(low_set) == low
        assert sum(prime(P - x) for x in low_set) == high
    for n, A, beta in [
            (29, 655556, 327778), (30, 0, 327778), (36, 66667, 327778),
            (209, 483455, 387998), (210, 40793, 387998), (2309, 582787, 444612),
            (2310, 360230, 444612), (4549, 696378, 454506),
            (30029, 543421, 476032), (30030, 441356, 476032),
            (510509, 503329, 491536), (510510, 465138, 491536)]:
        primes = tuple(r for r in PRIMES if r*r < n)
        a = sum(Fraction(n % r, r) for r in primes) / len(primes)
        b = sum(Fraction(r - 1, 2 * r) for r in primes) / len(primes)
        assert (round(10**6*a), round(10**6*b)) == (A, beta)
        if n == 210:
            assert a == Fraction(35, 858)


def parking_bills(s, primes):
    n = len(s)
    full, bits = {}, {}
    for h in range(1 << len(primes)):
        S = [r for j, r in enumerate(primes) if h >> j & 1]
        D = prod(S)
        E = prod(max(1, r - 2) for r in S)
        full[D] = bits[D] = 0
        for a in range(n):
            counts = Counter(s[(a+j) % n] % D for j in range(D))
            full[D] += sum(abs(counts[i] - 1) for i in range(D))
            hits = sum(v for i, v in counts.items() if gcd(i*i - 1, D) == 1)
            bits[D] += abs(hits - E)
    return full, bits


def bills():
    for s in permutations(range(6)):
        full, bits = parking_bills(s, (2, 3))
        assert (sum(full.values()) == 0) == all(
            s[i] % r == s[(i+r) % 6] % r for i in range(6) for r in (2, 3))
        assert (sum(bits.values()) == 0) == all(
            (s[i] % r == 0) == (s[(i+r) % 6] % r == 0) for i in range(6) for r in (2, 3))
        assert all(2 * bits[D] <= full[D] for D in full)
    for a in range(30):
        for b in range(a + 1, 30):
            s = list(range(30))
            s[a], s[b] = b, a
            full, bits = parking_bills(s, (2, 3, 5))
            for D in full:
                size = min(b - a, 30 - b + a, D, 30 - D)
                assert full[D] == 4 * size * (a % D != b % D)
                assert bits[D] == 2 * size * ((gcd(a*a-1, D) == 1) != (gcd(b*b-1, D) == 1))
            if (a, b) == (11, 12):
                assert (sum(full.values()), sum(bits.values())) == (24, 12)
            for r in (2, 3, 5):
                bad = sum(len({gcd(x*x-1, r) == 1 for x in s[i::r]}) > 1 for i in range(r))
                assert bad <= bits[r]
            for L in range(1, 31):
                actual = sum(gcd(x*x-1, 30) == 1 for x in s[:L])
                cheapest = 3 * (L // 30) + max(0, L % 30 // 6 - 2)
                assert cheapest - actual <= sum((L+r-1)//r * bits[r] for r in (2, 3, 5))


def survivors(p, L, translated):
    h = L // 6
    current = {(1 << h) - 1}
    for r in PRIMES:
        if not 5 <= r <= p:
            continue
        masks = [sum(1 << j for j in range(i, h, r)) for i in range(r)]
        t = pow(6, -1, r)
        pairs = ([(masks[(i-t) % r], masks[(i+t) % r]) for i in range(r)]
                 if translated else list(combinations(masks, 2)))
        current = {w & ~(a | b) for w in current for a, b in pairs}
    return min(w.bit_count() for w in current)


def twin_windows():
    for p, milli in zip((5, 7, 11, 13, 17, 19, 23, 29),
                        (2500, 3500, 7071, 8357, 12610, 14093, 18856, 27910)):
        P = prod(r for r in PRIMES if r <= p)
        A = prod(r - 2 for r in PRIMES if 5 <= r <= p)
        assert round(Fraction(1000 * p * p * A, P)) == milli
    for p, a, b, t in [(5, 1, 1, 2), (7, 1, 1, 4), (11, 2, 4, 7), (13, 1, 3, 9)]:
        L = p*p - p - 2
        P = prod(q for q in PRIMES if q <= p)
        f = [int(gcd(n*n - 1, P) == 1) for n in range(P)]
        assert sum(f[p+2:p*p]) == t == sum(prime(n-1) and prime(n+1)
                                            for n in range(p+2, p*p))
        assert survivors(p, L, False) == a
        S = sum(f[:L])
        least = S
        for i in range(P):
            S += f[(i+L) % P] - f[i]
            least = min(S, least)
        assert survivors(p, L, True) == b == least
        print(f"p={p:2}, L={L:3}, independent={a}, Peano={b}, physical={t}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    addresses()
    edges()
    masks()
    bills()
    twin_windows()
    print("Tensor and parking checks passed.")
