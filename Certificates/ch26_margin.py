"""Finite checks for Chapter 26 VIII–IX. Run with assertions enabled.

All decisions use integers or rational bounds. Reuse the directed logarithms
of ch26_layers and the finite tangent search of ch26_optimum. Recompute the
small range without any ordering assumption. Finite comparisons do not give
the asymptotic margin or decide Robin's inequality for every prime.
"""
from fractions import Fraction as Q
from math import gcd, isqrt, prod

from ch26_layers import ln, ln_interval, prime, score
from ch26_optimum import (add, fixed, inv, lt, mul, primes, rounded, same,
                          scan, split, sub, tau)


def times(x, y):
    """Signed interval product."""
    ends = [a*b for a in x for b in y]
    return min(ends), max(ends)


def sqrt_interval(x):
    assert x[0] >= 0
    d = 10**23
    a, b = [isqrt((t*d*d)//1) for t in x]
    return Q(a, d), Q(b+1, d)


def atan(d):
    # Alternating sums through the 18th and 19th terms enclose atan(1/d).
    assert d >= 5
    x = Q(1, d)
    lo = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(18))
    return lo, lo + x**37/37


def gamma():
    # A_m = H_m - log m - 1/(2m) + 1/(12m²) tends to gamma.
    # With z=1/(2m+1), the expansion of A_m-A_{m+1} has coefficient
    # 2/(2k+1)-2+4k/3 at z^(2k+1). The first two vanish. For k>=2
    # they are positive and <=4k/3. Hence the difference is at most
    # (4/3) z^5 (2-z²)/(1-z²)^2 < 4 z^5 < 1/(8m^5).
    # Summing the integral majorant leaves < 1/(32(m-1)^4).
    m, d = 100_000, 10**29
    h = sum(d//j for j in range(1, m+1))
    c = Q(1, 2*m) - Q(1, 12*m*m)
    return (Q(h, d)-ln(m)[1]-c-Q(1, 32*(m-1)**4),
            Q(h+m, d)-ln(m)[0]-c)


def constants():
    # Machin's formula. tan(4 atan(1/5)) = 120/119. Subtracting
    # atan(1/239) gives tangent one, with the angle in (0,pi/2).
    t = Q(5, 12)  # tan(2 atan(1/5))
    u = 2*t/(1-t*t)
    assert u == Q(120, 119) and (239*u-1)/(239+u) == 1
    pi = sub(mul(fixed(16), atan(5)), mul(fixed(4), atan(239)))
    rounded(pi, '3.14159265358979323846')
    g = gamma()
    rounded(g, '.5772156649015328606')
    eg = Q('1.78107241799019798523'), Q('1.78107241799019798525')
    assert lt(ln(eg[0]), g) and lt(g, ln(eg[1]))
    beta = sub(add(fixed(2), g), ln_interval(mul(fixed(4), pi)))
    delta = sub(mul(fixed(2), sqrt_interval(fixed(2))), add(fixed(2), beta))
    rounded(beta, '.046191417932')
    rounded(delta, '.782235706814')
    assert lt(fixed(0), delta)
    print("PASS CH26 VIII | pi, gamma, exp(gamma), beta and signed-margin constant")
    return g, eg


def smooth(cut, qs):
    """Generate each positive integer below cut supported on a subset of qs.

    At each prime append all legal powers, including exponent zero. In
    particular no prime is required and exponents need not be sorted.
    """
    rows = [(1, 1, ())]
    for q in qs:
        next_rows = []
        for n, s, exps in rows:
            a = 0
            power = 1
            while n*power < cut:
                sigma = (power*q-1)//(q-1)
                next_rows.append((n*power, s*sigma, exps+(a,)))
                power *= q
                a += 1
        rows = next_rows
    return sorted(rows)


def initial(g, eg):
    cut = 3_000_000
    qs = primes(11)
    cap = prod(Q(q, q-1) for q in qs)
    assert cap == Q(77, 16)
    threshold = mul(eg, tau(cut))
    rounded(threshold, '4.813007323202')
    rounded(sub(g, score(cut, cap)), '.000105412252')
    rounded(mul(eg, tau(5041)), '3.816918735715')
    rounded(sub(g, score(5041, Q(80, 21))), '.001939286493')
    assert lt(fixed(cap), threshold)

    # The segment up to 10079 can be checked without any factorization.
    divisors = [0]*10080
    for d in range(1, 10080):
        for n in range(d, 10080, d):
            divisors[n] += d
    assert [n for n in range(5041, 10080) if 21*divisors[n] >= 80*n] == [7560]
    assert 21*divisors[7560] == 80*7560
    assert lt(score(5041, Q(80, 21)), g)

    # Compare every integer in the small-prime range, using domination
    # by the earlier, no smaller ratio whenever possible. The running
    # maximum starts afresh at 5041 so 5040 is never a witness here.
    rows = [(n, Q(s, n), a) for n, s, a in smooth(cut, qs) if n > 5040]
    assert len(rows) == len({n for n, _, _ in rows}) == 2903
    assert sum(n < 10080 for n, _, _ in rows) == 127
    groups = {p: [] for p in qs}
    best = 0
    leaders = {}
    for n, ratio, a in rows:
        assert ratio < cap
        if n >= 10080 and tuple(sorted(a, reverse=True)) == a:
            groups[qs[sum(j > 0 for j in a)-1]].append((n, ratio))
        if ratio > best:
            best = ratio
            leaders[n] = sub(g, score(n, ratio))
    assert sum(map(len, groups.values())) == 272
    for p, count, n, ratio, gap, value in (
        (2, 8, 16384, Q(32767, 16384), '.704999091193', '-.127783426291'),
        (3, 53, 10368, Q(10285, 3456), '.286057569855', '.291158095046'),
        (5, 92, 10800, Q(961, 270), '.109058350919', '.468157313982'),
        (7, 78, 10080, Q(39, 10), '.014282904820', '.562932760082'),
        (11, 41, 55440, Q(1612, 385), '.016887836306', '.560327828596')
    ):
        assert len(groups[p]) == count and (n, ratio) in groups[p]
        top = score(n, ratio)
        rounded(top, value)
        rounded(sub(g, top), gap)
        assert all(lt(score(m, r), top) for m, r in groups[p] if m != n)
    winner = leaders[10080]
    rounded(winner, '.014282904820')
    assert lt(fixed(0), winner)
    assert all(lt(winner, gap) for n, gap in leaders.items() if n != 10080)
    print("PASS CH26 VIII | 5039 entrance integers, 2903 unrestricted 11-smooth integers, 272 sorted profiles, cutoff at 3000000")


def window(n, ratio, eg, gap):
    """Intersect the actual divisor cells with the half-window endpoints."""
    bound = mul(tau(n), fixed(Q(1, 2)))
    total = Q(0)
    d = 1
    while n % d == 0:
        total += Q(1, d)
        d += 1
    assert lt(bound, fixed(total))
    # Weight a complete cell by its reciprocal label, a partial cell by
    # the distance from its left endpoint. Divide by the abundancy ratio.
    def mass(z):
        pos = covered = Q(0)
        j = 1
        while pos < z:
            width = Q(1, j)
            if n % j == 0:
                covered += min(width, z-pos)
            pos += width
            j += 1
        return covered/ratio

    prob = tuple(mass(z) for z in bound)
    assert prob == mul(bound, fixed(1/ratio))
    relative = mul(mul(fixed(2), eg), prob)
    same(ln_interval(relative), gap)
    assert lt(fixed(1), relative)
    return prob, relative, d


def supports(g, eg):
    """Use all 21 finite optima from VI, with divisor sums recomputed here."""
    assert sum(Q(1, k*k) for k in range(1, 6))+Q(1, 5) < Q(5, 3)
    assert 2*ln(2)[1] < Q(3, 2) and Q(3, 2)**5 < 13
    rows = []
    for p in primes(101)[5:]:
        qs = primes(p)
        base = prod(qs)
        theta = ln(base)
        log_theta = tau(base)
        _, _, k, costs = scan(p)
        n = base*k
        sigma = prod(sum(q**j for j in range(a+1)) for q, a in zip(qs, split(qs, k)))
        ratio = Q(sigma, n)
        unit = prod(Q(q-1, q) for q in qs)
        c = costs[k]
        error = sub(sub(ln(1/unit), g), ln_interval(log_theta))
        assert lt(fixed(0), error) and lt(error, c)
        gap = sub(c, error)
        same(gap, sub(g, score(n, ratio)))
        prob, relative, m = window(n, ratio, eg, gap)
        assert lt(ln(n), fixed(m*m))
        assert prime(m) and m > p and all(not prime(j) for j in range(p+1, m))
        root = sqrt_interval(fixed(p))
        scale = mul(root, ln(p))
        # Two descriptions of the signed prime-product error.
        cp = mul(sub(fixed(1/unit), mul(eg, log_theta)), sqrt_interval(theta))
        denominator = mul(mul(eg, sqrt_interval(theta)), log_theta)
        same(error, ln_interval(add(fixed(1), mul(cp, inv(denominator)))))
        tangent = times(sub(theta, fixed(p)), inv(mul(fixed(p), ln(p))))
        j = sub(tangent, ln_interval(mul(log_theta, inv(ln(p)))))
        assert lt(fixed(0), j)
        sj = exponential(j)
        row = dict(p=p, k=k, C=c, E=error, gap=gap, K=scale, KC=mul(scale, c),
                   KE=mul(scale, error), Kgap=mul(scale, gap), G=prob, ratio=relative,
                   J=j, cP=cp, tau=tau(n), m=m, expJ=sj, sqrtp=root)
        rows.append(row)
    assert len(rows) == 21
    for i, kc, ke, kd, prob in (
        (0, '2.350538639060', '2.097845280659', '.252693358401', '.288506142137'),
        (4, '2.868932764561', '2.379820651924', '.489112112638', '.288404891142'),
        (19, '3.142041635806', '2.367880445149', '.774161190658', '.285595009357'),
        (20, '3.116422253878', '2.340378296023', '.776043957856', '.285466370507')
    ):
        for key, decimal in zip(('KC', 'KE', 'Kgap', 'G'), (kc, ke, kd, prob)):
            rounded(rows[i][key], decimal)
    print("PASS CH26 IX | 21 optimized gaps, Nicolas normalizations and direct half-window masses")
    return rows


def exponential(interval):
    # Positive series of exp(x), x <= 1/10. After term 12 the tail
    # starting at term 13 is bounded by twice that term.
    assert 0 < interval[0] <= interval[1] < Q(1, 10)
    result = []
    for x in interval:
        total = term = Q(1)
        for k in range(1, 13):
            term *= x/k
            total += term
        result.append(total if not result else total+2*term*x/13)
    return tuple(result)


def moving(limit=4096):
    # For real t in [a,a+1), the sieve cutoff and the endpoint in
    # integers are constant. Rebuild the live product at each square.
    # Between squares, process only the newest candidate. Compare with
    # an independent prime-prefix product, so log weights are exact.
    prefix = [1]
    for j in range(1, limit+1):
        prefix.append(prefix[-1]*(j if prime(j) else 1))
    squares = 0
    for a in range(4, limit+1):
        r = isqrt(a)
        modulus = prefix[r]
        if a == r*r:
            product = prod(j for j in range(r+1, a+1) if gcd(j, modulus) == 1)
            squares += 1
        elif gcd(a, modulus) == 1:
            product *= a
        assert product*modulus == prefix[a]
    assert squares == isqrt(limit)-1
    rounded(ln(Q(prefix[49], prefix[7])), '35.613111900635')
    print("PASS CH26 VIII |", limit-3, "moving windows including", squares, "squares")
    return prefix


def slope(t):
    return inv(mul(fixed(t), ln(t)))


def envelope():
    """Test branch differences relative to 17 on a quarter-unit mesh.

    At y=q use the algebraic identity log q/(q log q)=1/q, without
    mistaking two overlapping intervals for an exact tie. A preceding
    and a following prime are included outside the sampled range.
    """
    qs = primes(103)[4:]
    assert len(qs) == 23 and qs[0] == 11
    ties = internal = 0
    for i in range(13*4, 101*4+1):
        y = Q(i, 4)
        a = slope(y)
        value = fixed(0)
        branches = {}
        for q in qs:
            if q != y:
                jump = sub(fixed(Q(1, q)), mul(a, ln(q)))
                assert (lt(fixed(0), jump) if q < y else lt(jump, fixed(0)))
                value = add(value, jump)
            branches[q] = value
        by17 = {q: sub(v, branches[17]) for q, v in branches.items()}
        active = max(q for q in qs if q < y)
        assert all(lt(v, by17[active]) for q, v in by17.items()
                   if q != active and q != y)
        if y in qs:
            assert by17[y] == by17[active]
            ties += 1
            if active >= 13:
                internal += 1
        # Restrict to the theorem domain p >= 13. At y = 13 there
        # is no longer a tie once the extra branch at 11 is excluded.
        winners = {q for q in qs if q >= 13 and by17[q] == by17[active]}
        assert winners == {q for q in qs if q >= 13 and q in (active, y)}
        # Check the normalization independently using the total log
        # weight between the two prime cutoffs, in either direction.
        for p in qs:
            segment = [q for q in qs if min(p, 17) < q <= max(p, 17)]
            u = sum((Q(1, q) for q in segment), Q(0))
            direct = sub(fixed(u), mul(a, ln(prod(segment))))
            same(by17[p], direct if p >= 17 else sub(fixed(0), direct))
    assert ties == 21 and internal == 20
    print("PASS CH26 VIII | 23 branches at 353 cuts, 21 exact ties, 20 in the stated domain")


def legendre(prefix):
    """Compare actual prime locations with mass and count approximations."""
    counts = {}
    escaped = []
    for k in range(2, 64):
        left, right = k*k, (k+1)**2
        z = Q((2*k+1)**2, 4)
        # A fixed cutoff k uses an OPEN right endpoint. The square at
        # (k+1)^2 would pass that sieve precisely when k+1 is prime.
        qs = [q for q in range(left+1, right) if gcd(q, prefix[k]) == 1]
        if gcd(right, prefix[k]) == 1:
            escaped.append(k+1)
        assert gcd(right, prefix[k+1]) > 1
        assert qs == [q for q in range(left+1, right+1) if prime(q)]
        assert prod(qs)*prefix[left] == prefix[right]
        counts[k] = count = len(qs)
        weight = ln(prod(qs))
        exact = sum((Q(1, q) for q in qs), Q(0))
        assert Q(count, right) <= exact <= Q(count, left)
        at_left, mid, at_right = [mul(weight, slope(t)) for t in (left, z, right)]
        by_count = Q(count, 1)/z
        if count:
            assert lt(at_right, fixed(exact)) and lt(fixed(exact), at_left)
            assert lt(at_right, mid) and lt(mid, at_left)
        # The location correction is the sum of the signed changes
        # from assigning the mass to z instead of each actual prime q.
        correction = fixed(0)
        for q in qs:
            correction = add(correction, times(sub(slope(z), slope(q)), ln(q)))
        same(correction, sub(mid, fixed(exact)))
        if k == 7:
            assert qs == [53, 59, 61] and z == Q(225, 4)
            assert exact == Q(9959, 190747) and by_count == Q(4, 75)
            rounded(weight, '12.158703221631')
            rounded(at_left, '.063758545214')
            rounded(mid, '.053638989504')
            rounded(at_right, '.045680470941')
            rounded(correction, '.001428469810')
            rounded(fixed(by_count-exact), '.001122813640')
            parts = [mul(ln(q), sub(slope(q), slope(right))) for q in qs]
            assert lt(add(parts[1], parts[2]), parts[0])
            for value, decimal in zip(parts, ('.00395147', '.00162977', '.00094881')):
                rounded(value, decimal)
            same(add(parts[0], add(parts[1], parts[2])), sub(fixed(exact), at_right))
    assert escaped == list(primes(61)[1:])
    print("PASS CH26 VIII | 62 Legendre cells, log masses, counts, positions and midpoints")
    return counts


def count_statistics(counts):
    """Finite endpoints only. No uncomputed tail is treated as zero."""
    d = {}
    drift = {2: sub(fixed(4), ln(6))}
    mid = {}
    for k in range(2, 64):
        z = Q((2*k+1)**2, 4)
        d[k] = sub(fixed(2*k+1), mul(fixed(counts[k]), ln(z)))
        drift[k+1] = add(drift[k], d[k])
        mid[k] = slope(z)
    rounded(drift[7], '7.714151564470')
    rounded(d[7], '2.910581876746')
    rounded(drift[8], '10.624733441216')
    assert sum(counts[k] for k in range(7, 14)) == 29
    assert sum(counts[k] for k in range(14, 28)) == 93

    def scale(m):
        return mul(fixed(m), ln(m*m))

    def coefficient(m, stop):
        return mul(scale(m), sub(slope(m*m), slope(stop*stop)))

    def local(m, stop):
        # Subtract the endpoint slope before summing. The initial
        # value of D_m no longer occurs in this term.
        s = fixed(0)
        for k in range(m, stop):
            s = add(s, times(sub(mid[k], slope(stop*stop)), d[k]))
        return times(scale(m), s)

    block = {}
    for m, stop, value in (
        (4, 8, '1.389399985042'), (4, 16, '1.867559939271'),
        (7, 14, '1.377309750798'), (7, 49, '2.072697653815'),
        (8, 16, '1.434479862686'), (8, 64, '2.142156556515'),
        (14, 28, '1.423859031656'), (16, 32, '1.359060844869'),
        (32, 64, '1.320192513353')
    ):
        s = sub(times(slope(m*m), drift[m]), times(slope(stop*stop), drift[stop]))
        for k in range(m, stop):
            s = add(s, times(mid[k], d[k]))
        f = times(scale(m), s)
        rounded(f, value)
        same(f, add(times(coefficient(m, stop), drift[m]), local(m, stop)))
        if stop == 2*m:
            block[m] = f
    for m, value in (
        (4, '.757147369977'), (7, '.746736077040'),
        (8, '.652855374008'), (16, '.647740532819')
    ):
        c, c2 = coefficient(m, 2*m), coefficient(2*m, 4*m)
        v = mul(c2, inv(c))
        if m == 7:
            rounded(c, '.116523197680')
            rounded(v, '.491627213286')
        result = sub(block[2*m], times(v, block[m]))
        rounded(result, value)
        # Reconstruct the difference from k=m through 4m-1 alone.
        increment = fixed(0)
        for k in range(m, 2*m):
            increment = add(increment, d[k])
        localized = add(times(c2, increment),
                        sub(local(2*m, 4*m), times(v, local(m, 2*m))))
        same(result, localized)
        # Both sets of direct location weights are strictly positive.
        direct = fixed(0)
        for k in range(m, 4*m):
            if k < 2*m:
                w = mul(mul(v, scale(m)), sub(slope(m*m), mid[k]))
            else:
                w = mul(scale(2*m), sub(mid[k], slope(16*m*m)))
            assert lt(fixed(0), w)
            direct = add(direct, times(w, d[k]))
        same(result, direct)
    print("PASS CH26 IX | nine finite count statistics and four local dyadic differences")


def changes(rows, prefix):
    """Check all paired finite identities by integrating each prime interval.

    On [a,b) with consecutive primes a,b, the integrand is
    (t-theta(a))*(1+log t)/(t log t)^2. A primitive is
    log log t - 1/log t + theta(a)/(t log t).
    """
    def primitive(t, theta):
        return add(sub(tau(t), inv(ln(t))), mul(theta, inv(mul(fixed(t), ln(t)))))

    pieces = []
    for u, v in zip(rows, rows[1:]):
        p, r = u['p'], v['p']
        assert prefix[p]*r == prefix[r]
        theta = ln(prefix[p])
        integral = sub(primitive(r, theta), primitive(p, theta))
        tail = sub(ln(Q(r, r-1)), fixed(Q(1, r)))
        assert lt(fixed(0), tail)
        jump = sub(ln(Q(r, r-1)), sub(ln_interval(tau(prefix[r])), ln_interval(tau(prefix[p]))))
        same(sub(v['E'], u['E']), jump)
        pieces.append((integral, tail))
    count = 0
    for i, u in enumerate(rows):
        total = fixed(0)
        for j in range(i+1, len(rows)):
            v = rows[j]
            total = add(total, sub(*pieces[j-1]))
            rhs = add(sub(u['J'], v['J']), total)
            same(sub(u['E'], v['E']), rhs)
            count += 1
    assert count == 210
    print("PASS CH26 VIII | 20 prime jumps, 210 finite weighted integrals")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so that all assertions are checked.')
    g, eg = constants()
    initial(g, eg)
    prefix = moving()
    envelope()
    counts = legendre(prefix)
    count_statistics(counts)
    rows = supports(g, eg)
    changes(rows, prefix)
