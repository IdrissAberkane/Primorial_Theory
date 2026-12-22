"""Exact finite checks of forward progression transfer, with integer arithmetic."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import gcd
from random import Random


def divisors(q):
    return [b for b in range(1, q + 1) if q % b == 0]


def census(q, d, length, starts):
    v = [0] * q
    for a in starts:
        for i in range(length):
            v[(a + d * i) % q] += 1
    return v


def row_deficit(v, low):
    """D times the total deficit in counts relative to each observed row mean."""
    depth = len(v) // low
    total = 0
    for r in range(low):
        row = v[r::low]
        n = sum(row)
        total += sum(max(n - depth * x, 0) for x in row)
    return total


def packets(q, d, length, low, maxn):
    """Generate all integral start multisets from the two packet descriptions."""
    g = gcd(q, d)
    t = gcd(low, d)
    m = gcd(q, length * d)
    blocks = [tuple(range(a, q, low)) for a in range(low)] if q // low <= maxn else []
    if (q // m) * (g // t) <= maxn:
        for s in range(t):
            for choices in product(*(range(a, m, g) for a in range(s, g, t))):
                blocks.append(tuple(sorted(x for c in choices for x in range(c, q, m))))
    levels = [{()}] + [set() for _ in range(maxn)]
    for i in range(1, maxn + 1):
        for block in blocks:
            if len(block) <= i:
                for base in levels[i - len(block)]:
                    levels[i].add(tuple(sorted(base + block)))
    return levels


def fixed_optimum(q, d, length, low, number):
    """Interpolated minimum scaled by D*N*L and minimum empty cell count."""
    depth = q // low
    t = gcd(low, d)
    b = low // t
    g = gcd(q, d) // t
    period = depth // g
    loss = holes = 0
    for j in range(min(b, length)):
        k = len(range(j, length, b))
        for s in range(g):
            count = number // g + (s < number % g)
            f, r = divmod(k * count, period)
            loss += (period - r) * max(0, k * number - depth * f)
            loss += r * max(0, k * number - depth * (f + 1))
            if f == 0:
                holes += period - r
    return loss, holes


def integer_checks():
    cases = 0
    for q in range(1, 9):
        for low in divisors(q):
            for d in divisors(q):  # d=q gives the stationary walk
                for length in range(1, 2 * q + 1):
                    t = gcd(low, d)
                    h = gcd(q // gcd(q, d), length)
                    size = q // (h * t)
                    depth = q // low
                    every = t * min(size, depth * ((low // t + length - 1) // length))
                    expected = packets(q, d, length, low, 3)
                    for n in range(1, 4):
                        possible = any((n - i * size) % depth == 0 for i in range(1 + n // size))
                        assert bool(expected[n]) == possible
                        best = fewest = 10 ** 6
                        complete = False
                        for xs in combinations_with_replacement(range(q), n):
                            v = census(q, d, length, xs)
                            loss = row_deficit(v, low)
                            assert (loss == 0) == (xs in expected[n])
                            if loss == 0 and min(v):
                                complete = True
                            if all(x % low == 0 for x in xs):
                                best = min(best, loss)
                                holes = v.count(0) - (low - min(low // t, length)) * depth
                                fewest = min(fewest, holes)
                            cases += 1
                        assert (best, fewest) == fixed_optimum(q, d, length, low, n)
                        if complete:
                            assert n >= every
                        if n == every:
                            assert complete
    return cases


def transfer_checks():
    rng = Random(7143)
    for _ in range(1200):
        q = rng.randrange(1, 50)
        low = rng.choice(divisors(q))
        d = rng.randrange(-2 * q, 2 * q + 1)
        length = rng.randrange(1, 2 * q + 3)
        starts = [rng.randrange(q) for _ in range(rng.randrange(1, 20))]
        depth = q // low
        v = census(q, d, length, starts)
        t = gcd(d, low)
        b = low // t
        g = gcd(d, q)
        m = gcd(length * d, q)
        f = Counter(starts)
        # q times a class average
        def p(a, x):
            return a * sum(f[y] for y in range(x % a, q, a))
        c = [p(g, x) - p(t, x) for x in range(q)]
        z = [q * f[x] - p(low, x) - p(m, x) + p(gcd(m, low), x) for x in range(q)]
        assert (row_deficit(v, low) == 0) == (not any(c) and not any(z))
        assert 2 * q * row_deficit(v, low) >= depth * length * sum(map(abs, c))
        via_rows = [0] * q
        for r in range(low):
            for x in starts:
                if (r - x) % t:
                    continue
                j0 = 0 if b == 1 else ((r - x) // t * pow(d // t, -1, b)) % b
                k = max(0, 1 + (length - 1 - j0) // b)
                for i in range(k):
                    quotient = ((x + d * j0 - r) // low + d // t * i) % depth
                    via_rows[r + low * quotient] += 1
        assert via_rows == v
        measured = [q * v[x] - low * sum(v[x % low::low]) for x in range(q)]
        assert measured == [
            length * c[x] + sum(z[(x - d * j) % q] for j in range(length)) for x in range(q)]
        # Apply the cyclic inverse to the observed sample, without subtracting c.
        n = q // m
        recovered = [sum((n - 1 - 2 * i) * (
            measured[(x - d * length * i) % q] - measured[(x - d * length * i - d) % q])
            for i in range(n)) for x in range(q)]
        assert recovered == [2 * n * w for w in z]
        direct = (2 * length * (n * n // 4)) if n > 1 else 0
        if g == m and n > 1:
            u = pow(length, -1, n)
            direct = length * (n * min(u, n-u) if g == 1 else 2 * u * (n-u))
        assert n * length * sum(map(abs, z)) <= direct * sum(map(abs, measured))



def inverse_checks():
    """All extreme input and output pairs in stride coordinates. Scale preimages by n."""
    count = 0
    for period in range(2, 27):
        for length in range(1, 2 * period + 1):
            h = gcd(period, length)
            n = period // h
            if n == 1:
                continue
            s = min(length % period, (-length) % period)
            if h == 1:
                u = pow(length, -1, n)
                cap = n * length * min(u, n - u)
            else:
                cap = 2 * length * (n * n // 4)
            col = [0] * period
            for i in range(n):
                col[(i * length) % period] = n - 1 - 2 * i
            direct = 2 * length * u * (n - u) if h == 1 else cap
            assert length * sum(abs(x - col[i-1]) for i, x in enumerate(col)) == 2 * direct
            best = reverse = 0
            for j in range(1, n):
                a = (j * length) % period
                v = census(period, 1, length, [0])
                best = max(best, sum(max(0, x - v[(i - a) % period]) for i, x in enumerate(v)))
                arc = {(i * length) % period for i in range(j)}
                w = [n * (i in arc) - j * (i % h == 0) for i in range(period)]
                f = [length * (x - w[i - 1]) for i, x in enumerate(w)]
                assert all(sum(f[k::h]) == 0 for k in range(h))
                for i in range(period):
                    assert sum(f[(i - k) % period] for k in range(length)) == (
                        n * length * ((i == 0) - (i == a)))
                reverse = max(reverse, sum(max(0, x) for x in f))
                count += 1
            assert (best, reverse) == (s, cap)
    return count


def examples():
    for q, low, d, length, starts, num, den in (
        (24, 4, 2, 3, [0, 6, 12, 18], 0, 1),
        (24, 4, 2, 3, [0, 12], 4, 9),
        (12, 3, 1, 4, [0, 6], 1, 4),
        (12, 1, 2, 3, [0, 1, 6, 7], 0, 1),
        (12, 1, 2, 3, [0, 6], 1, 2),
        (12, 2, 2, 3, [0, 6], 0, 1),
        (35, 7, 5, 3, [a + 7 * j for a in range(3) for j in range(5)], 0, 1),
    ):
        v = census(q, d, length, starts)
        assert den * row_deficit(v, low) == num * (q // low) * sum(v)
    assert min(row_deficit(census(24, 2, 3, p), 4)
               for p in combinations_with_replacement(range(24), 2)) == 16
    assert census(6, 1, 3, [0, 1])[::2] == [1, 2, 0]
    assert census(12, 2, 3, [0, 1, 2, 3])[8:] == [0] * 4
    assert census(35, 5, 3, [a + 7 * j for a in range(3) for j in range(5)]).count(2) == 10


if __name__ == "__main__":
    examples()
    transfer_checks()
    print("stride:", integer_checks(), "start profiles,", inverse_checks(), "extreme pairs, 1200 weighted checks")
