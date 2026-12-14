"""Chapter 26 IV–V. Harmonic cuts, digit switches and the variance comparison.

Run with Python 3 and assertions enabled. Use the outward rational logarithms
and Euler constant enclosure of ch26_layers. Enumerate exponent profiles here
directly. The finite checks do not infer a rate, a limiting law or RH.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, prod

from ch26_layers import divisors, factor, gamma, ln, ln_interval, prime, score


@lru_cache(None)
def H(k):
    return sum((Q(1, j) for j in range(1, k+1)), Q(0))


def rounded(bounds, decimal):
    """Both ends are strictly within half a unit of the last decimal."""
    lo, hi = bounds
    err = Q(1, 2 * 10**len(decimal.split('.')[1]))
    assert Q(decimal)-err < lo <= hi < Q(decimal)+err, (bounds, decimal)


def profile(g, h, c0, c1):
    """First 128 extrema of the harmonic interpolation error profile.

    At either u_m = gamma + log m or H_m, the nonzero summands are all
    among j <= m. Include the zero summand at the left endpoint u_m.
    Evaluate directly from the partial sums, independently of recurrences.
    """
    assert Q("0.093532952518") < c0*g*g/2 <= c1*h*h/2 < Q("0.093532952519")
    minimum, maximum = Q(0), Q(1)
    lo = hi = Q(0)
    for m in range(1, 129):
        u, v = g+ln(m)[0], h+ln(m)[1]
        assert H(m-1) < u <= v < H(m)
        lo += u/m
        hi += v/m
        trough = lo-H(m)**2/2, hi-H(m)**2/2
        peak = lo-H(m)*v+u*u/2, hi-H(m)*u+v*v/2
        assert minimum < trough[0] <= trough[1] < peak[0] <= peak[1] < maximum
        minimum, maximum = trough[1], peak[0]
    assert Q("0.093770593086") < trough[0] <= trough[1] < Q("0.093770593090")
    assert Q("0.093778202623") < peak[0] <= peak[1] < Q("0.093778202632")


def constants():
    # Bound c by taking logs at two rationals. The Dickman tail integral T
    # follows by subtracting the first two pieces from 1/c.
    g, h = gamma()
    c0, c1 = Q("0.561459483566"), Q("0.561459483568")
    assert ln(c0)[1] < -h <= -g < ln(c1)[0]
    rounded((c0/2, c1/2), "0.2807297418")
    profile(g, h, c0, c1)
    a, b = ln(2)
    s0, s1 = 6-8*b+2*b*b, 6-8*a+2*a*a
    t0, t1 = 1/c1-3+2*a, 1/c0-3+2*b
    assert 0 < s0 <= s1 and 0 < t0 <= t1 and 0 < a <= b < 1
    lower = 1-c1*(s1+(1-a)*t1), 1-c0*(s0+(1-b)*t0)
    upper = 1-c1*s1, 1-c0*s0
    rounded(lower, "0.1762909040")
    rounded(upper, "0.2051257607")
    assert Q("0.17629") < lower[0] < upper[1] < Q("0.20513")
    return g, c1


def records(limit):
    """Walk nonincreasing exponent lists. Check R with ordinary divisor pairs."""
    primes = [q for q in range(2, 24) if prime(q)]
    assert prod(primes) > limit
    table = {}

    def visit(i, cap, n, s):
        assert n not in table and s == sum(divisors(n))
        table[n] = Q(s, n)
        q = primes[i]
        power = 1
        for a in range(1, cap+1):
            power *= q
            if n*power > limit:
                break
            visit(i+1, a, n*power, s*((q*power-1)//(q-1)))

    visit(0, limit.bit_length(), 1, 1)
    result = {}
    best = 0
    for n, r in sorted(table.items()):
        if r > best:
            result[n] = best = r
    assert (len(table), len(result)) == (582, 39)
    return {n: r for n, r in result.items() if n > 5040}


def exchanges(n, ratio):
    axes = factor(n)
    p = axes[-1][0]
    r = next(j for j in range(p+1, 2*p) if prime(j))
    assert p >= 5 and all(n % q == 0 for q in range(2, p+1) if prime(q))
    for q, a in axes:
        if q < p:
            b = n//p*q
            assert b < n and Q(sum(divisors(b)), b) < ratio
            assert p < sum(q**j for j in range(1, a+2)) < 2*q**(a+1)
            assert q**(a+1) > 1+Q(p*(q-1), q) >= 1+Q(p, 2)
        ell = 1
        while q**ell <= r:
            ell += 1
        if a >= ell:
            b = n//q**ell*r
            assert b < n and Q(sum(divisors(b)), b) < ratio
            assert (1+Q(1, r))*(1-Q(1, q**(a-ell+1))) < 1-Q(1, q**(a+1))
            assert q**(a+1) < (r+1)*q**ell-r
        assert q**a < (r+1)*q**(ell-1) <= r*(r+1) <= (2*p)**2
    if n == 10080:
        assert n//7*3 == 4320 and Q(40, 39) < Q(8, 7)
        assert n//16*r == 6930 and Q(12, 11)*Q(3, 4) < Q(63, 64)
    k = p//2
    assert ln(n)[1] < (p+1)*ln(2*p)[0]
    assert H(k) >= 1 + ln(Q(k+1, 2))[1]
    assert (p+1)*ln(2*p)[1] < Q(7*(p+1)**2, 16)
    assert ln_interval(ln(n))[1] < 2*H(k)
    assert all(n % j == 0 for j in range(1, k+1))
    return len(axes)


def first_gap(n):
    m = next(j for j in range(2, n+2) if n % j)
    axes = factor(n)
    absent = next(q for q in range(2, n+2) if prime(q) and n % q)
    assert m == min([absent] + [q**(a+1) for q, a in axes])
    return m


def cells(n, ratio):
    """At each cell, check both endpoints and two internal fractions.

    The raw cut x is t log log n. The direct computation conditions on
    projective labels, counting n/d points per label. Compare to the total
    missing length in the harmonic partition, including the last fraction.
    """
    m = first_gap(n)
    sigma = sum(divisors(n))
    assert Q(sigma, n) == ratio
    points = 0
    missing = Q(0)
    tests = 0
    for d in range(1, 2*m+1):
        block = n//d if n % d == 0 else 0
        assert H(d)-H(d-1) == Q(1, d)
        for u in (Q(0), Q(1, 3), Q(1, 2), Q(1)):
            cut = H(d-1)+u/d
            cdf = (points+u*block)/sigma
            deficit = missing + (u/d if block == 0 else 0)
            assert 0 <= cdf <= 1 and ratio*cdf+deficit == cut
            assert (deficit == 0) == (cut <= H(m-1))
            if n == 12 and d == 5:
                assert deficit == u/5 and cdf == Q(25, 28)
            tests += 1
        points += block
        if not block:
            missing += Q(1, d)
    return tests


def half_window(rec, g, c1):
    # First missing integer, normalized end of covered prefix, log log n,
    # interpolated half-window mass and score. Every decimal is checked.
    samples = {
        10080: (11, "1.3186472971", "2.2211915654", "0.2847681494", "0.5629327601"),
        15120: (11, "1.2935787878", "2.2642364590", "0.2875945502", "0.5530564218"),
        55440: (13, "1.2979388653", "2.3908758427", "0.2855109179", "0.5603278286"),
        720720: (17, "1.2993803884", "2.6018008455", "0.2885061421", "0.5498917228"),
    }
    assert len(rec) == 20 and samples.keys() <= rec.keys()
    checks = count = 0
    for n, ratio in rec.items():
        count += exchanges(n, ratio)
        checks += cells(n, ratio)
        m = first_gap(n)
        assert factor(n)[-1][0] < 2*m
        lo, hi = ln_interval(ln(n))
        # Throughout this finite list the cut lies inside the second cell.
        assert 1 < lo/2 < hi/2 < H(2) < H(m-1)
        sigma = sum(divisors(n))
        for t in (lo, hi):
            assert (n+(t-2)*(n//2))/sigma == t/(2*ratio)
        assert lo/(2*ratio) > c1/2
        f = score(n, ratio)
        assert f[1] < g
        if n in samples:
            gap, end, size, mass, value = samples[n]
            assert m == gap
            rounded((H(m-1)/hi, H(m-1)/lo), end)
            rounded((lo, hi), size)
            rounded((lo/(2*ratio), hi/(2*ratio)), mass)
            rounded(f, value)
        if n == 10080:
            rounded((100*(lo-2), 100*(hi-2)), "22.12")
    for n, m in ((12, 5), (30, 4), (2**32, 3)):
        ratio = Q(sum(divisors(n)), n)
        assert first_gap(n) == m
        checks += cells(n, ratio)
    # 2^32: the half cut is strictly inside the first missing cell.
    lo, hi = ln_interval(ln(2**32))
    R = 2-Q(1, 2**32)
    assert H(2) < lo/2 < hi/2 < H(3)
    rounded((H(2)/hi, H(2)/lo), "0.4839922808")
    rounded((lo/(2*R), hi/(2*R)), "0.7748057456")
    rounded((H(2)/R, H(2)/R), "0.7500000001")
    assert (count, checks) == (106, 2416)
    print("PASS CH26 IV | 20 records, prime axes and rational cell cuts", count, checks)


def pair(q, a):
    """Joint law under the shared uniform threshold, including q=2."""
    local = [q**(a-j) for j in range(a+1)]
    weights = [Q(w, sum(local)) for w in local]
    alpha = sum(weights[1:])
    b = Q(1, q-1)
    assert Q(1, q+1) <= alpha < Q(1, q) < b <= 1
    joint = {(0, 0): 1-b, (0, 1): b-alpha}
    joint.update({(j, 1): weights[j] for j in range(1, a+1)})
    assert sum(joint.values()) == 1 and min(joint.values()) >= 0
    assert sum(w*k for (j, k), w in joint.items()) == b
    assert [sum(w for (i, k), w in joint.items() if i == j)
            for j in range(a+1)] == weights
    excess = sum(w*(j-1) for j, w in enumerate(weights) if j)
    cost = sum(w*abs(j-k) for (j, k), w in joint.items())
    assert excess <= Q(1, q*(q-1))
    assert cost == b-alpha+excess <= Q(2, q*q-1)+Q(1, q*(q-1))
    expected = {(2, 5): (Q(31, 63), Q(26, 63), Q(58, 63)),
                (3, 2): (Q(4, 13), Q(1, 13), Q(7, 26)),
                (5, 1): (Q(1, 6), Q(0), Q(1, 12))}
    if (q, a) in expected:
        assert (alpha, excess, cost) == expected[q, a]
    return joint, cost


def suffix_test(suffix, q, distances):
    """Check all closed intervals [t,t q^j] anchored at a suffix atom t.

    Sliding the left endpoint up to the first included atom can only add
    mass. These checks cover arbitrary placements for each possible j>0.
    """
    ds = sorted(suffix)
    count = 0
    for j in distances:
        if j == 0:
            continue
        right = 0
        total = Q(0)
        for t in ds:
            while right < len(ds) and ds[right] <= t*q**j:
                total += Q(1, ds[right])
                right += 1
            assert total <= 1+j*ln(q)[0]
            total -= Q(1, t)
            count += 1
    return count


def switches(n):
    """Switch in increasing order and evaluate the exact CDF on every atom.

    Compare both marginal CDFs to the probability of crossing each threshold
    in either direction. A direct suffix count controls the latter.
    """
    prefix = {1: Q(1)}
    ds = divisors(n)
    sigma = sum(ds)
    old = {d: Q(n//d, sigma) for d in ds}
    suffix_modulus = n
    intervals = cuts = 0
    for q, a in factor(n):
        joint, cost = pair(q, a)
        suffix_modulus //= q**a
        suffix = divisors(suffix_modulus)
        normalizer = Q(sum(suffix), suffix_modulus)
        assert normalizer == sum(Q(1, d) for d in suffix)
        assert normalizer >= prod(1+Q(1, r) for r, e in factor(suffix_modulus))
        if (n, q) == (55440, 5):
            assert suffix == {1, 7, 11, 77} and normalizer == Q(96, 77)
            assert sum(1/(d*normalizer) for d in suffix if 12 < 5*d <= 60) == Q(18, 96)
        intervals += suffix_test(suffix, q, {abs(j-k) for j, k in joint if joint[j, k]})
        before, after, events = defaultdict(Q), defaultdict(Q), defaultdict(Q)
        for (j, k), w in joint.items():
            if w == 0:
                continue
            for b, u in prefix.items():
                for d in suffix:
                    weight = w*u/(d*normalizer)
                    x, y = b*d*q**j, b*d*q**k
                    before[x] += weight
                    after[y] += weight
                    events[min(x, y)] += weight
                    events[max(x, y)] -= weight
        assert before == old and sum(after.values()) == 1
        crossing = discrepancy = Q(0)
        bound = (1+ln(q)[0])*cost/normalizer
        for t in sorted(events):
            crossing += events[t]
            discrepancy += before.get(t, 0)-after.get(t, 0)
            assert abs(discrepancy) <= crossing <= bound
            cuts += 1
        assert crossing == discrepancy == 0
        old = after
        bq = Q(1, q-1)
        prefix = {d*k: u*w for d, u in prefix.items()
                  for k, w in ((1, 1-bq), (q, bq)) if w}
    assert old == prefix
    return intervals, cuts, prefix


def geometric_profiles(rec):
    """First missing powers below p and the cost of the smooth-law conditioning."""
    # Each tested record actually contains every d through p. Add one
    # non-record for which the two exceptional sets are both nonempty.
    example = 2**3 * 3**2 * 5**2 * 7**2 * 11**2 * 13 * 17
    extra = {example: Q(sum(divisors(example)), example)}
    for n, ratio in {**rec, **extra}.items():
        axes = factor(n)
        p = axes[-1][0]
        missing = {d for d in range(1, p+1) if n % d}
        powers = {q**(a+1) for q, a in axes}
        assert missing == {d for d in powers if d <= p}
        assert all(2*d > p for d in powers)
        repeated = {q for q, a in axes if q*q > 4*p and a >= 2}
        assert len(repeated) <= 1
        if n == example:
            assert missing == {16} and repeated == {11}
            assert Q(sum(divisors(n//11*2)), n//11*2) > ratio
        else:
            assert not missing and not repeated
        normalizer = prod(Q(q, q-1) for q, a in axes)
        assert ratio/normalizer == prod(1-Q(1, d) for d in powers)
        assert 1-ratio/normalizer <= sum(Q(1, d) for d in powers)


def staircase(p, limit):
    """Compare coefficients in the centered size-bias identity.

    At t = (log X + gamma)/log p, multiply both sides by M log p.
    Index 0 stores the coefficient of gamma, each prime q that of log q.
    The left side counts smooth labels directly, with multiplicities v_q.
    The right side enumerates all jumps from a label m and a power q^j,
    entering exactly at X = m q^j. Include the gamma term at X = m.
    """
    primes = [q for q in range(2, p+1) if prime(q)]
    keys = [0]+primes
    smooth = {}
    jumps = defaultdict(lambda: defaultdict(Q))
    for m in range(1, limit+1):
        exponents = dict(factor(m))
        if any(q > p for q in exponents):
            continue
        smooth[m] = exponents
        jumps[m][0] += Q(1, m)
        for q in primes:
            power = q
            while m*power <= limit:
                jumps[m*power][q] += Q(1, m*power)
                power *= q
    left = dict.fromkeys(keys, Q(0))
    right = left.copy()
    assert jumps.keys() == smooth.keys()
    for x in range(1, limit+1):
        if x in smooth:
            left[0] += Q(1, x)
            for q, a in smooth[x].items():
                left[q] += Q(a, x)
        for key, weight in jumps.get(x, {}).items():
            right[key] += weight
        assert left == right
        if p == 3 and x == 6:
            assert left == {0: Q(9, 4), 2: Q(7, 6), 3: Q(1, 2)}
    return len(smooth)


def inclusion_exclusion(p, limit):
    """Compare every reciprocal smooth sum through X with inclusion-exclusion.

    Each square-free product d of primes above p appears once in increasing
    order. At multiples x of d the summand (-1)^k H_floor(X/d)/d jumps by
    (-1)^k/x. Collect its numerator before adding to the cumulative sum.
    """
    primes = [q for q in range(p+1, limit+1) if prime(q)]
    products = {}

    def visit(i, d, k):
        assert d not in products
        products[d] = k
        for j in range(i, len(primes)):
            v = d*primes[j]
            if v > limit:
                break
            visit(j+1, v, k+1)

    visit(0, 1, 0)
    coeff = [0]*(limit+1)
    for d, k in products.items():
        for x in range(d, limit+1, d):
            coeff[x] += (-1)**k
    direct = alternating = Q(0)
    harmonics = [Q(0)]
    for x in range(1, limit+1):
        harmonics.append(harmonics[-1]+Q(1, x))
        if all(q <= p for q, _ in factor(x)):
            direct += Q(1, x)
        alternating += Q(coeff[x], x)
        assert direct == alternating
        if x in (105, 1155, limit):
            terms = defaultdict(Q)
            for d, k in products.items():
                if d <= x:
                    terms[k] += harmonics[x//d]/d
            assert direct == sum((-1)**k*w for k, w in terms.items())
            if p == 2 and x == 105:
                assert terms[3] == Q(1, 105) and direct == Q(127, 64)
            if p == 2 and x == 1155:
                assert terms[4] == Q(1, 1155) and direct == Q(2047, 1024)
    return max(products.values())


def variance(bernoulli):
    """Compare the Chapter 22 projection mixture to all 30030 translates."""
    n, p, modulus = 720720, 13, 30030
    ratio = Q(248, 55)
    assert Q(sum(divisors(n)), n) == ratio
    assert first_gap(n) == 17
    lo, hi = ln_interval(ln(n))
    assert hi < H(16)
    flags = [int(gcd(i, modulus) == 1) for i in range(modulus)]
    assert sum(flags) == 5760
    flags.extend(flags[:p])
    for length, expected, decimal in ((1, Q(809, 1001), "0.0000000000"),
                                      (3, Q(38211, 64064), "0.2471443673"),
                                      (13, Q(18665, 64064), "0.5770122843")):
        estimates = [sum(flags[i:i+length]) for i in range(modulus)]
        v = Q(sum(k*k for k in estimates), sum(estimates))-Q(sum(estimates), modulus)
        mixture = sum(w*Q((length % d)*(d-length % d), d*length)
                      for d, w in bernoulli.items())
        assert v == mixture == expected
        # The complete prefix contains every cut t=log L/log p through t=1.
        rounded((lo*ln(length)[0]/(ratio*ln(p)[1]),
                 hi*ln(length)[1]/(ratio*ln(p)[0])), decimal)
        if length == 3:
            assert length**2 <= p < (length+1)**2
            rounded((v+lo/(2*ratio), v+hi/(2*ratio)), "0.8849565667")


def main():
    g, c1 = constants()
    rec = records(21621600)
    half_window(rec, g, c1)
    geometric_profiles(rec)
    steps = [staircase(p, 4096) for p in (2, 3, 7, 13)]
    assert steps == [13, 56, 248, 490]
    orders = [inclusion_exclusion(p, 4096) for p in (2, 3, 7, 13)]
    assert orders == [4, 3, 3, 2]
    print("PASS CH26 V | 128 harmonic profile peaks and troughs")
    print("PASS CH26 V | inclusion-exclusion at 16384 cuts, maximum orders", *orders)
    print("PASS CH26 V | centered identity at 16384 cuts, smooth labels", *steps)
    intervals = cuts = 0
    for n in rec:
        i, j, weights = switches(n)
        intervals += i
        cuts += j
        if n == 720720:
            variance(weights)
    assert (intervals, cuts) == (3868, 7680)
    print("PASS CH26 V | suffix intervals and switch thresholds", intervals, cuts)
    print("PASS CH26 V | 30030 translates at 3 lengths, 0.17629 < TV limit < 0.20513")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
