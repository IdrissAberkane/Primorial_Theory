"""Chapter 26 I–III. Exact finite checks for records, layers and digit charts.

Run with Python 3 and assertions enabled. All rational intervals are directed
outwards. This tests examples and finite reductions, not the universal sign.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, gcd, isqrt, lcm, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def factor(n):
    pairs = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            a = 0
            while n % d == 0:
                n //= d
                a += 1
            pairs.append((d, a))
        d += 1
    if n > 1:
        pairs.append((n, 1))
    return tuple(pairs)


def divisors(n):
    small = {k for k in range(1, isqrt(n) + 1) if n % k == 0}
    return small | {n // k for k in small}


def log_unit(t):
    """For 1 ≤ t ≤ 2 use the first 24 terms of 2 atanh(z), 0 ≤ z ≤ 1/3."""
    assert 1 <= t <= 2
    z = (t - 1) / (t + 1)
    lo = 2 * sum(z**i / i for i in range(1, 49, 2))
    return lo, lo + 2*z**49 / (49*(1-z*z))


LOG2 = log_unit(Q(2))
GRID = 10**22


@lru_cache(None)
def ln(t):
    """Range reduction and monotone outward rounding, also for t < 1."""
    t = Q(t)
    assert t > 0
    if t < 1:
        a, b = ln(1/t)
        return -b, -a
    k = (t.numerator // t.denominator).bit_length() - 1
    # Keep the mantissa short even for the deliberately extended binary train.
    x = GRID*t / (2**k)
    a = log_unit(Q(x//1, GRID))[0]
    b = log_unit(Q(-((-x)//1), GRID))[1]
    lo, hi = a + k*LOG2[0], b + k*LOG2[1]
    return Q((GRID*lo)//1, GRID), Q(-((-GRID*hi)//1), GRID)


def ln_interval(bounds):
    a, b = bounds
    return ln(a)[0], ln(b)[1]


def gamma():
    # H_m - log m - gamma is the sum from k=m of the integrals on [0,1]
    # of (1-t)/((k+t)(k+1)). Bound each by 1/(2(k+1)(k+2)) and 1/(2k(k+1)).
    m = 10**6
    scaled = sum(GRID//k for k in range(1, m + 1))
    a = Q(scaled, GRID) - ln(m)[1] - Q(1, 2*m)
    b = Q(scaled + m, GRID) - ln(m)[0] - Q(1, 2*m + 2)
    assert Q("0.577215664901") < a < b < Q("0.577215664902")
    return a, b


def score(n, ratio):
    a, b = ln(ratio)
    c, d = ln_interval(ln_interval(ln(n)))
    return a - d, b - c


def entrance(sigma):
    """Full integer sieve, independent of prime ordering and record structure."""
    equal_or_better = [n for n in range(1, 10080) if 21*sigma[n] >= 80*n]
    assert equal_or_better == [5040, 7560]
    assert all(105*sigma[n] < 403*n for n in range(1, 5040))
    assert all(10*sigma[n] < 39*n for n in range(1, 10080))
    ratios = {
        12: Q(7, 3), 24: Q(5, 2), 30: Q(12, 5), 42: Q(16, 7),
        60: Q(14, 5), 90: Q(13, 5), 120: Q(3), 180: Q(91, 30), 210: Q(96, 35),
        2520: Q(26, 7), 5040: Q(403, 105), 6300: Q(806, 225),
        7560: Q(80, 21), 7920: Q(403, 110), 8400: Q(1922, 525),
        9240: Q(288, 77), 9360: Q(217, 60), 10080: Q(39, 10),
        15120: Q(248, 63), 55440: Q(1612, 385),
    }
    assert all(Q(sigma[n], n) == value for n, value in ratios.items())
    assert ratios[10080] / ratios[5040] == Q(63, 62)
    assert ratios[12] / ratios[24] == Q(14, 15) == Q(56, 60)
    # Swapping entire exponents at q < r increases 5040 by (r/q)^(a_q-a_r).
    # For a strictly larger result below 10080 we need r<2q and q|5040.
    exps = dict(factor(5040))
    larger = set()
    for q, a in exps.items():
        for r in range(q+1, 2*q):
            e = a - exps.get(r, 0)
            if e > 0 and prime(r):
                larger.add(5040 // q**e * r**e)
    assert {n for n in larger if n < 10080} == {7920, 8400, 9360}
    # For 0 < x < 8, the terms of the exponential series after term seven
    # decrease by a ratio at most x/8. This certifies the short entrance proof.
    def A(x):
        return sum(x**i / factorial(i) for i in range(7))

    def B(x):
        assert 0 < x < 8
        return A(x) + x**7 / (factorial(7)*(1-x/8))

    H10 = sum(Q(1, k) for k in range(1, 11))
    assert H10 == Q(7381, 2520)
    assert B(Q("2.13"))**4 < 5016 < 5041
    assert B(Q("2.142")) < Q("8.52")
    assert Q("2.142")*A((H10-Q(1, 20))/3)**3/10 > Q("3.811") > Q(80, 21)
    g, h = gamma()
    assert score(5040, Q("3.81687"))[1] < g
    assert score(5040, Q("3.81688"))[0] > h
    assert score(5040, ratios[5040])[0] > h
    assert score(5041, Q(80, 21))[1] < g
    assert score(5041, Q("3.8169187357"))[1] < g
    assert score(5041, Q("3.8169187358"))[0] > h
    assert score(10080, Q("3.95610"))[1] < g
    assert score(10080, Q("3.95611"))[0] > h
    assert Q("5.34710") < ln(210)[0] <= ln(210)[1] < Q("5.34711")
    for n, rounded in ((5040, "0.582759252"), (7560, "0.553837135"),
                       (10080, "0.562932760"), (15120, "0.553056422"),
                       (55440, "0.560327829")):
        a, b = score(n, ratios[n])
        assert Q(rounded)-Q(1, 2*10**9) < a <= b < Q(rounded)+Q(1, 2*10**9)
    # Compare c - 1/(exp(gamma)*log log n) with each decimal endpoint
    # by substituting the reciprocal of c - endpoint into the score.
    for n, rounded in ((5040, "-0.001448"), (10080, "0.003636"),
                       (15120, "0.006064"), (55440, "0.004000")):
        c = 1/ratios[n] - Q(rounded)
        err = Q(1, 2*10**6)
        assert score(n, 1/(c+err))[1] < g
        assert score(n, 1/(c-err))[0] > h
    print("PASS CH26 I | entrance through 10080, three inverse swaps, rational thresholds")


def greedy(sigma):
    """Compare every affordable one-digit extension again at each step."""
    n = 1
    seen = [n]
    while 2*n <= 210:
        offers = []
        for q in range(2, 210//n + 1):
            if prime(q):
                j = 1 + dict(factor(n)).get(q, 0)
                gain = Q(sigma[n*q], q*sigma[n])
                assert gain == 1 + Q(1, sum(q**k for k in range(1, j + 1)))
                a, b = ln(gain)
                offers.append((a / ln(q)[1], b / ln(q)[0], q))
        lo, _, chosen = max(offers)
        assert all(hi < lo for _, hi, q in offers if q != chosen)
        n *= chosen
        seen.append(n)
    assert seen == [1, 2, 6, 12, 60, 120]
    assert Q(15, 14) < Q(13, 12)
    assert all(30*sigma[n] < 91*n for n in range(1, 211) if n != 180)
    assert all(35*sigma[n] < 96*n for n in range(1, 210)
               if all(a == 1 for _, a in factor(n)))
    assert Q(91, 30) / Q(96, 35) == Q(637, 576)
    assert Q(91, 30) - Q(96, 35) == Q(61, 210)


def records(pairs):
    n0, s0 = 1, 0
    for n, s in pairs:
        if s*n0 > n*s0:
            n0, s0 = n, s
            yield n


def layer_profiles(n, layers, bases, limit):
    """Enumerate nonincreasing primorials, not exponent profiles."""
    yield n, layers
    for i, base in enumerate(bases):
        if n*base > limit:
            break
        yield from layer_profiles(n*base, layers+(base,), bases[:i+1], limit)


def factorial_products(limit):
    found = {1}
    todo = [1]
    while todo:
        n = todo.pop()
        j = 2
        while n*factorial(j) <= limit:
            v = n*factorial(j)
            if v not in found:
                found.add(v)
                todo.append(v)
            j += 1
    return found


def layers(sigma):
    limit = 21621600
    primorial = 1
    bases = []
    for q in range(2, 24):
        if prime(q):
            primorial *= q
            if primorial > limit:
                break
            bases.append(primorial)
    assert primorial > limit
    table = {}
    sums = {}
    count = 0
    for n, parts in layer_profiles(1, (), bases, limit):
        assert n not in table and prod(parts) == n
        table[n] = parts
        f = factor(n)
        rebuilt = tuple(prod(q for q, a in f if a >= j) for j in range(1, len(parts)+1))
        assert parts == rebuilt
        ds = divisors(n)
        count += len(ds)
        sums[n] = sum(ds)
        assert sums[n] == prod(sum(q**j for j in range(a+1)) for q, a in f)
        if n < len(sigma):
            assert sigma[n] == sums[n]
    rec = list(records(sorted(sums.items())))
    direct = list(records(enumerate(sigma[1:], 1)))
    assert [n for n in rec if n < len(sigma)] == direct
    assert (len(table), count, len(rec), len(direct)) == (582, 92630, 39, 25)
    assert rec[18:21] == [5040, 10080, 15120] and 7560 not in rec
    assert 55440 in rec and 10810800 in rec
    assert table[55440] == (2310, 6, 2, 2)
    assert table[10810800] == (30030, 30, 6, 2)
    assert sums[10810800] == 51663360 and Q(sums[10810800], 10810800) == Q(30752, 6435)
    quotients = [prod(table[n][1:]) for n in rec]  # 1 has the empty list.
    assert (len(set(quotients)), max(quotients)) == (15, 720)
    support = Counter(tuple(q for q, _ in factor(r)) for r in quotients)
    assert support == {(): 3, (2,): 9, (2, 3): 20, (2, 3, 5): 7}
    attainable = factorial_products(720)
    for r in range(1, 721):
        f = dict(factor(r))
        if all(q <= 5 for q in f):
            a, b, c = (f.get(q, 0) for q in (2, 3, 5))
            assert (r in attainable) == (b >= c and a >= b+2*c)
    assert [n for n, r in zip(rec, quotients) if r not in attainable] == [10810800]
    assert rec[-2:] == [10810800, 21621600] and quotients[-1] == factorial(6)
    assert 55440 // 2310 == factorial(4) in attainable
    assert 10810800 // 30030 == 360 not in attainable
    assert factorial(13) > 10810800
    g, _ = gamma()
    assert all(score(n, Q(sums[n], n))[1] < g for n in rec if n > 5040)
    print("PASS CH26 II | budget 210, 582 unique profiles, 39 records, 25 by sieve, factorials")


def long_trains():
    """Finite calibrations of the two lcm families. No inference of limits."""
    examples = {
        16: ("0.549891723", "-0.120750639"),
        32: ("0.548562435", "-0.075950492"),
        64: ("0.550141567", "-0.099175799"),
        128: ("0.560571289", "-0.093080211"),
    }
    n = 1
    for y in range(2, 129):
        n = lcm(n, y)
        exps = []
        for q in range(2, y + 1):
            if prime(q):
                a = 1
                while q**(a+1) <= y:
                    a += 1
                assert q**a <= y < q**(a+1)
                exps.append((q, a))
        assert prod(q**a for q, a in exps) == n
        full = prod(Q(q, q-1) for q, _ in exps)
        previous = None
        for extra in (0, y*y):
            m = n << extra
            digits = [(q, a + (extra if q == 2 else 0)) for q, a in exps]
            truncation = prod(1-Q(1, q**(a+1)) for q, a in digits)
            assert 1-Q(len(exps), y) < truncation < 1
            ratio = Q(prod((q**(a+1)-1)//(q-1) for q, a in digits), m)
            assert ratio == full*truncation
            if y in examples:
                lo, hi = score(m, ratio)
                target = Q(examples[y][int(extra != 0)])
                assert target - Q(1, 2*10**9) < lo <= hi < target + Q(1, 2*10**9)
                if previous:
                    value, lower = previous
                    assert ratio > value and hi < lower
                previous = ratio, lo
    print("PASS CH26 II | base and extended binary trains at 127 lcm cutoffs")


def large_trains():
    """Certify the four labelled cutoffs of the long-train figure."""
    ps = [q for q in range(2, 100001) if prime(q)]
    assert len(ps) == 9592
    for y, base, extended in ((100, "0.551970", "-0.107670"),
                              (1000, "0.571618", "-0.094254"),
                              (10000, "0.575890", "-0.096961"),
                              (100000, "0.576917", "-0.100133")):
        powers = []
        for q in ps:
            if q > y:
                break
            power = q
            while power*q <= y:
                power *= q
            powers.append(power)
        n = prod(powers)
        sigma = prod((q*p-1)//(q-1) for q, p in zip(ps, powers))
        ratio = Q(sigma, n)
        a, b = score(n, ratio)
        err = Q(1, 2*10**6)
        assert Q(base)-err < a <= b < Q(base)+err
        # Replace the finite binary train by its infinite one. The new train
        # lies within 1/GRID of this limit in relative terms since 2^(y*y)>GRID.
        assert y*y > GRID.bit_length()
        limit = ratio*Q(2*powers[0], 2*powers[0]-1)
        lo, hi = ln_interval((limit*(1-Q(1, GRID)), limit))
        u, v = ln(n)
        c, d = ln_interval(ln_interval((u+y*y*LOG2[0], v+y*y*LOG2[1])))
        assert Q(extended)-err < lo-d <= hi-c < Q(extended)+err


def digits(r, q, size):
    """Least significant coordinate first, with zeros to fill the tuple."""
    assert 0 <= r < q**size
    return tuple((r // q**i) % q for i in range(size))


def normalize(v, q):
    if not any(v):
        return None
    u = pow(next(x for x in v if x), -1, q)
    return tuple(x*u % q for x in v)


@lru_cache(None)
def local(q, a):
    raw = [normalize(digits(x, q, a+1), q) for x in range(q**(a+1))]
    assert raw[0] is None
    lines = Counter(raw[1:])
    assert set(lines.values()) == {q-1}
    sizes = Counter(v.index(1) for v in lines)
    assert sizes == {j: q**(a-j) for j in range(a+1)}
    return raw, tuple(lines)


def general_linear(q, a):
    """List ordered bases by extending independent prefixes outside their span."""
    zero = (0,)*(a+1)
    vectors = set(product(range(q), repeat=a+1))
    first = Counter()

    def extend(span, depth, line):
        if depth == a+1:
            first[line] += 1
            return
        for w in vectors-span:
            enlarged = {tuple((x+c*y) % q for x, y in zip(v, w))
                        for c in range(q) for v in span}
            assert len(enlarged) == q**(depth+1)
            extend(enlarged, depth+1, line if depth else normalize(w, q))

    extend({zero}, 0, None)
    assert set(first) == set(local(q, a)[1]) and len(set(first.values())) == 1
    total = sum(first.values())
    assert total == prod(q**(a+1)-q**i for i in range(a+1))
    return total


def hnf(point, axes):
    """Normalize each stratum to a lattice basis (a,0), (x,d) with ad=n."""
    x, a, d = 0, 1, 1
    for (q, exponent), v in zip(axes, point):
        j = v.index(1)
        d *= q**j
        b = q**(exponent-j)
        if b > 1:
            r = sum(z*q**i for i, z in enumerate(v[j+1:]))
            x += a * (((r-x)*pow(a, -1, b)) % b)
            a *= b
    assert 0 <= x < a
    return a, x, d


def projection(points, axes, n):
    """Forget the last q-digit of a repeated prime and count the exceptional fibre."""
    for j, (q, a) in enumerate(axes):
        if a == 1:
            continue
        left, right = axes[:j], axes[j+1:]
        smaller = left + ((q, a-1),) + right
        target = set(product(*(local(p, b)[1] for p, b in smaller)))
        lift = Counter()
        lost = 0
        for pt in points:
            prefix = pt[j][:-1]
            if any(prefix):
                lift[pt[:j]+(prefix,)+pt[j+1:]] += 1
            else:
                lost += 1
        assert lift == {v: q for v in target}
        assert lost == sum(divisors(n // q**a))
        if (n, q) == (24, 2):
            assert (len(points), lost, len(target), sum(lift.values())) == (60, 4, 28, 56)


def charts(n):
    axes = factor(n)
    sets = [local(*pair)[1] for pair in axes]
    points = set(product(*sets))
    labels = {pt: hnf(pt, axes) for pt in points}
    expected = {(n//d, x, d) for d in divisors(n) for x in range(n//d)}
    assert len(labels) == len(expected) == sum(divisors(n))
    assert set(labels.values()) == expected
    assert Counter(d for a, x, d in labels.values()) == {d: n//d for d in divisors(n)}
    primitive = sum(gcd(a, x, d) == 1 for a, x, d in labels.values())
    assert primitive == prod(q**(a-1)*(q+1) for q, a in axes)
    open_chart = {pt for pt in points if all(v[0] == 1 for v in pt)}
    assert len(open_chart) == n
    for r in range(n):
        pt = tuple((1,)+digits(r % q**a, q, a) for q, a in axes)
        assert pt in open_chart and labels[pt] == (n, r, 1)
    # Exact variation via the positive and negative parts of the density.
    total = len(points)
    tv_num = sum(abs((total if pt in open_chart else 0)-n) for pt in points)
    assert Q(tv_num, 2*n*total) == 1-Q(n, total)
    projection(points, axes, n)

    # Run through the full CRT modulus n rad(n), including excluded vectors.
    tables = [local(*pair)[0] for pair in axes]
    period = n*prod(q for q, a in axes)
    fibre = prod(q-1 for q, a in axes)
    lifts, units = Counter(), Counter()
    for t in range(period):
        pt = tuple(row[t % len(row)] for row in tables)
        if None not in pt:
            lifts[pt] += 1
            if gcd(t, n) == 1:
                units[pt] += 1
    assert lifts == {pt: fibre for pt in points}
    assert units == {pt: fibre for pt in open_chart}
    assert sum(lifts.values()) == prod(q**(a+1)-1 for q, a in axes)
    if n == 12:
        assert (period, sum(lifts.values()), sum(units.values()), fibre) == (72, 56, 24, 2)
        assert Q(sum(units.values()), sum(lifts.values())) == Q(3, 7)
        assert sum(t % 8 != 0 and t % 9 != 0 for t in range(72)) == 56
        assert (primitive, len(points)-primitive) == (24, 4)
    return len(divisors(n)), total, n, period, sum(lifts.values())


def main():
    bound = 162754
    sigma = [0]*(bound+1)
    for d in range(1, bound+1):
        for multiple in range(d, bound+1, d):
            sigma[multiple] += d
    entrance(sigma)
    greedy(sigma)
    layers(sigma)
    long_trains()
    large_trains()
    groups = [general_linear(q, a) for q, a in ((2, 2), (3, 1), (2, 3), (3, 2), (5, 1))]
    assert groups == [168, 48, 20160, 11232, 480]
    census = [charts(n) for n in range(1, 181)]
    strata, points, chart, addresses, eligible = map(sum, zip(*census))
    assert (strata, points, chart, addresses, eligible) == (971, 26820, 16290, 1349708, 1183914)
    print("PASS CH26 III | invertible matrices, strata, points, chart, CRT, eligible",
          sum(groups), strata, points, chart, addresses, eligible)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
