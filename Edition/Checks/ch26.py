"""Independent finite checks for the record and local-count estimates.

No input files or network. The sieves and classifications use exact integers.
Decimal and floating-point checks test identities and normalizations. They
are not certificates for analytic error terms, RH or eventual thresholds.
Run with python3 -B Edition/Checks/ch26.py from the repository root.
"""
from bisect import bisect_right
from decimal import Decimal as D, localcontext
from math import comb, factorial, fsum, isclose, isqrt, log, log1p, prod

def primes_through(n):
    tags = bytearray(b"\1") * (n + 1)
    tags[:2] = b"\0\0"
    for q in range(2, isqrt(n) + 1):
        if tags[q]:
            tags[q * q::q] = b"\0" * ((n - q * q) // q + 1)
    return [q for q, ok in enumerate(tags) if ok]

def records_and_pricing(limit=20160):
    # The running maximum is computed independently of any digit rule.
    sums = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for m in range(d, limit + 1, d):
            sums[m] += d
    assert [n for n in range(1, 10080) if 21 * sums[n] >= 80 * n] == [5040, 7560]
    assert 62 * sums[10080] * 5040 == 63 * sums[5040] * 10080
    assert sums[10080] == 39312

    primes = primes_through(limit)
    # Finite list for whole and fractional purchases. Every excluded rate is
    # at most 1/(limit log 2), checked below at the final threshold.
    gain = {}
    expense = {}
    for q in primes:
        power, j, den = q, 1, 0
        while power <= limit:
            den += power
            gain[q, j] = log1p(1 / den)
            expense[q, j] = log(q)
            power *= q
            j += 1
    digits = sorted(gain, key=lambda a: gain[a] / expense[a], reverse=True)
    records, winner, i, m, value, prefix = [], 1, 0, 1, 0.0, set()
    observed = []
    for x in range(1, limit + 1):
        if x == 1 or sums[x] * winner > sums[winner] * x:
            records.append(x)
            winner = x
        while m * digits[i][0] <= x:
            digit = digits[i]
            q, j = digit
            assert j == 1 or (q, j - 1) in prefix
            m *= q
            prefix.add(digit)
            value += gain[digit]
            i += 1
        direction = digits[i]
        price = gain[direction] / expense[direction]
        assert price > 1 / (limit * log(2))
        u = value + price * log(x / m)
        integer = log(sums[winner] / winner)
        # Compare (R2) at both a maximizer and a general competitor.
        for n in (winner, x):
            t, bought = n, set()
            for q in primes:
                if q * q > t:
                    if t > 1:
                        bought.add((t, 1))
                    break
                j = 0
                while t % q == 0:
                    t //= q
                    j += 1
                    bought.add((q, j))
            assert prod(q for q, j in bought) == n
            mismatch = fsum(abs(gain[g] / price - expense[g]) for g in prefix ^ bought)
            gap = (u - log(sums[n] / n)) / price
            assert isclose(gap, log(x / n) + mismatch, rel_tol=2e-12, abs_tol=2e-12)
        assert u + 2e-12 >= integer
        assert (u - integer) / price <= log(x / m) + 2e-12
        if x in (180, 210, 5040, 10080):
            observed.append((x, winner, m, direction, round((u - integer) / price, 8)))
    assert records[-1] == 15120
    assert [n for n in records if n <= 210][-1] == 180
    assert 10080 in records and 15120 in records
    print("R2 identities", 2 * limit, "records", len(records))
    print("budget, exact winner, prefix, next digit, normalized slack", observed)

def finite_differences():
    # Solve w + log w = log D + log t with log D = v + log v.
    # The high precision is needed to evaluate alternating differences.
    def radius_log(v, t):
        rhs = v + v.ln() + D(t).ln()
        w = v
        for _ in range(8):
            w += (rhs - w - w.ln()) / (1 + 1 / w)
        assert abs(w + w.ln() - rhs) < D('1e-255')
        return w / D(t)
    with localcontext() as ctx:
        ctx.prec = 310
        for a in (1, 2, 3):
            k = 4 * a + 7
            ratios = []
            for h in (16, 64, 256, 1024, 4096):
                v = D(h ** 4)
                step = sum((-1) ** i * comb(k, i) * radius_log(v, h + i)
                           for i in range(k + 1))
                ratios.append(step * D(h) ** (k + 1) / (factorial(k) * v))
                epsilon = v ** (-2 * a - 10)
                assert step > 10 * (2 ** k) * epsilon
                # Check that all neighboring heights bracket a digit on
                # the desired side of the price, even at band endpoints.
                for j in (h, h + k):
                    z = radius_log(v, j)
                    for sign in (-1, 1):
                        zq = z + sign * epsilon
                        assert sign * (j * zq + zq.ln() - v - v.ln()) > 0
                        assert (j - 1) * zq + zq.ln() < v + v.ln()
                        assert (j + 1) * zq + zq.ln() > v + v.ln()
            assert all(0 < x < y < 1 for x, y in zip(ratios, ratios[1:]))
            assert ratios[-1] > D('0.94')
            print("R3 order", k, "ratios", [round(float(r), 6) for r in ratios])

def omissions():
    n = 25200
    qs = primes_through(100)
    assert min(d for d in range(1, n + 2) if n % d) == 11
    first = []
    for q in qs:
        if n % q:
            continue
        d = q
        while n % d == 0:
            d *= q
        first.append(d)
    assert first == [32, 27, 125, 49]
    assert min(first) == 27 < 7 ** 2
    # In a finite threshold model compare the first omitted power
    # with the first excluded prime at each represented height.
    test_count = exceptions = 0
    for p in (13, 17, 29, 101, 997, 10007, 99991):
        primes = primes_through(p)
        assert primes[-1] == p
        columns, cutoff, price = {}, {}, p * log(p)
        for q in primes:
            a = 1
            den = q
            while price * log1p(1 / (den + q ** (a + 1))) > log(q):
                a += 1
                den += q ** a
            columns[q] = a
            for j in range(1, a + 1):
                cutoff[j] = q
        for j in range(2, max(cutoff) + 1):
            t = min(q ** (a + 1) for q, a in columns.items() if a >= j - 1)
            assert all(q ** j >= t or a >= j for q, a in columns.items() if a >= j - 1)
            candidate = primes[bisect_right(primes, cutoff[j])]
            if candidate <= cutoff[j - 1]:
                assert columns[candidate] == j - 1
                assert t <= candidate ** j
                test_count += 1
                exceptions += (t != candidate ** j)
    print("Eligible finite layers", test_count, "exceptions to eventual equality", exceptions)

def inverse(limit=256):
    # Direct prime counts, geometric weights, endpoint formula (243).
    primes = primes_through((2 * limit) ** 2)
    counts, deposits, deficits = {}, {}, {}
    cumulative = {2: 4 - log(6)}
    for k in range(2, 2 * limit):
        counts[k] = bisect_right(primes, (k + 1) ** 2) - bisect_right(primes, k * k)
        deposits[k] = (k + 0.5) ** 2
        deficits[k] = 2 * k + 1 - counts[k] * log(deposits[k])
        cumulative[k + 1] = cumulative[k] + deficits[k]
    def a(x):
        return 1 / (x * log(x))
    def scale(m):
        return m * log(m * m)
    def c(m):
        return scale(m) * (a(m * m) - a(4 * m * m))
    def band(m, end):
        local = fsum(a(deposits[k]) * deficits[k] for k in range(m, end))
        return scale(m) * (a(m * m) * cumulative[m]
                           - a(end * end) * cumulative[end] + local)
    def score(m):
        a1, a4, a16 = (a(j * m * m) for j in (1, 4, 16))
        weights = [(a4 - a16) * (a1 - a(deposits[k])) / (a1 - a4)
                   if k < 2 * m else a(deposits[k]) - a16
                   for k in range(m, 4 * m)]
        assert all(w > 0 for w in weights)
        return scale(2 * m) * fsum(w * deficits[k]
                                   for k, w in enumerate(weights, m))
    b = {m: band(m, 2 * m) for m in range(2, limit + 1)}
    z, noise = {2: 0.0, 3: 0.0}, {2: 0.0, 3: 0.0}
    assert abs(score(7) - 0.746736) < 1e-6
    for n in range(4, limit + 1):
        h = n // 2
        v = c(2 * h) / c(h)
        assert 0 < v < 0.5
        reading = score(h)
        assert abs(reading - (b[2 * h] - v * b[h])) < 1e-11
        z[n] = reading + v * z[h]
        noise[n] = 1 + v * noise[h]
        assert noise[n] < 2
        error = b[n] - z[n]
        exact = v * (b[h] - z[h]) + (b[n] - b[2 * h])
        assert abs(error - exact) < 1e-11
        # Independently unroll the recurrence over floored ancestors.
        u, factor, total, ancestor_error = n, 1.0, 0.0, 0.0
        while u >= 4:
            t = u // 2
            total += factor * score(t)
            ancestor_error += factor * (b[u] - b[2 * t])
            factor *= c(2 * t) / c(t)
            u = t
        assert abs(z[n] - total) < 1e-11
        assert abs(b[n] - total - ancestor_error - factor * b[u]) < 1e-11
    steps = 0
    for m in range(2, limit + 1):
        v, total, amplification = m, 0.0, 0.0
        while v <= limit:
            coeff = scale(m) / scale(v)
            total += coeff * b[v]
            amplification += coeff * noise[v]
            assert amplification < 4
            assert abs(total - band(m, 2 * v)) < 1e-11
            steps += 1
            v *= 2
    print("R8 ancestor identities", limit - 3, "R9 finite telescopes", steps)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    records_and_pricing()
    finite_differences()
    omissions()
    inverse()
