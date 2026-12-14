"""Finite tests for Chapter 26 VI–VII. Run with Python 3 and assertions enabled.

All decisions use integers or rational enclosures. Logs use the positive series
and outward rounding in ch26_layers. No test assumes the sign of Robin's gap.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt, prod

from ch26_layers import ln, ln_interval, prime


def fixed(x):
    return Q(x), Q(x)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[1], x[1]-y[0]


def mul(x, y):
    assert x[0] >= 0 and y[0] >= 0
    return x[0]*y[0], x[1]*y[1]


def inv(x):
    assert x[0] > 0
    return 1/x[1], 1/x[0]


def lt(x, y):
    return x[1] < y[0]


def compare(x, y):
    """Refuse to decide a comparison by midpoint or a possible tie."""
    assert lt(x, y) or lt(y, x), (x, y)
    return lt(x, y)


def rounded(x, decimal, log_scale=False):
    """Check a printed value to the last place. Optionally compare its log."""
    error = Q(1, 2 * 10**len(decimal.split('.')[1]))
    a, b = Q(decimal)-error, Q(decimal)+error
    if log_scale:
        a, b = ln(a)[1], ln(b)[0]
    assert a < x[0] <= x[1] < b, (x, decimal)


def same(x, y):
    # Consistency check for two independent enclosures. No equality inference.
    assert max(x[0], y[0]) <= min(x[1], y[1])


def scale(p):
    d = 10**22
    a = isqrt(p*d*d)
    return mul((Q(a, d), Q(a+1, d)), ln(p))


@lru_cache(None)
def primes(p):
    assert prime(p)
    return tuple(q for q in range(2, p+1) if prime(q))


def split(qs, k):
    """Recover the full exponents from k = n/(p#)."""
    exponents = []
    for q in qs:
        a = 1
        while k % q == 0:
            k //= q
            a += 1
        exponents.append(a)
    assert k == 1
    assert exponents == sorted(exponents, reverse=True)
    return tuple(exponents)


def reciprocal_truncation(qs, exponents):
    return prod(Q(q**(a+1), q**(a+1)-1) for q, a in zip(qs, exponents))


@lru_cache(None)
def gain(q, j):
    return ln(1+Q(1, sum(q**i for i in range(1, j+1))))


@lru_cache(None)
def rate(q, j):
    return mul(gain(q, j), inv(ln(q)))


@lru_cache(None)
def price(n):
    s = ln(n)
    return inv(mul(s, ln_interval(s)))


@lru_cache(None)
def tau(n):
    return ln_interval(ln(n))


def cost_terms(p, k):
    qs = primes(p)
    base = prod(qs)
    t = ln(reciprocal_truncation(qs, split(qs, k)))
    b = sub(ln_interval(tau(base*k)), ln_interval(tau(base)))
    return t, b, add(t, b)


def cap_and_digits(p):
    """Let S = theta^exp(T0). Compare log f_j(q) with log(S log S).

    Since rates decrease with j, one strict rejection closes a whole prime
    column. Strict separation is checked here for the finite examples only.
    """
    qs = primes(p)
    log_s = mul(fixed(reciprocal_truncation(qs, [1]*len(qs))), tau(prod(qs)))
    limit = add(log_s, ln_interval(log_s))
    digits = []
    for q in qs:
        j = 2
        while compare(ln_interval(inv(rate(q, j))), limit):
            digits.append((q, j))
            j += 1
    digits.sort(key=lambda d: rate(*d)[0], reverse=True)
    assert all(lt(rate(*b), rate(*a)) for a, b in zip(digits, digits[1:]))
    return log_s, digits


def scan(p):
    # Any minimizer is one of these prefixes by the tangent condition.
    # Check every prefix, not merely a fixed point found by iteration.
    log_s, digits = cap_and_digits(p)
    base = prod(primes(p))
    k = 1
    survivors = []
    for j in range(len(digits)+1):
        if compare(log_s, tau(base*k)):
            break  # k can only increase
        slope = price(base*k)
        included = j == 0 or compare(slope, rate(*digits[j-1]))
        excluded = j == len(digits) or compare(rate(*digits[j]), slope)
        if included and excluded:
            exponents = split(primes(p), k)
            for q, a in zip(primes(p), exponents):
                assert a == 1 or lt(slope, rate(q, a))
                assert lt(rate(q, a+1), slope)
            survivors.append(k)
        if j < len(digits):
            q, depth = digits[j]
            assert k % q**(depth-2) == 0 and k % q**(depth-1) != 0
            k *= q
    assert survivors
    costs = {k: cost_terms(p, k)[2] for k in survivors}
    best = min(costs, key=lambda a: costs[a][0])
    assert all(lt(costs[best], costs[k]) for k in survivors if k != best)
    return digits, tuple(survivors), best, costs


def profiles(qs, bound, n=1, sigma=1, previous=None):
    """Independent enumeration by positive exponents in decreasing order."""
    if not qs:
        yield n, sigma
        return
    q = qs[0]
    power = local = 1
    max_exponent = previous if previous is not None else bound.bit_length()
    for exponent in range(1, max_exponent+1):
        power *= q
        if n*power >= bound:
            break
        local += power
        yield from profiles(qs[1:], bound, n*power, sigma*local, exponent)


def independent13():
    # The upper endpoint S of the log-size range is below log(2^64).
    qs = primes(13)
    base = prod(qs)
    unit = prod(Q(q-1, q) for q in qs)
    assert base == 30030 and unit == Q(192, 1001)
    assert reciprocal_truncation(qs, [1]*6) == Q(715715, 442368)
    for k, ratio, t, b in (
        (1, Q(2304, 715), '.481140', '.000000'),
        (24, Q(248, 55), '.145164', '.109002'),
        (48, None, '.129164', '.128080')
    ):
        if ratio is not None:
            assert unit*ratio*reciprocal_truncation(qs, split(qs, k)) == 1
        trunc, size, _ = cost_terms(13, k)
        rounded(trunc, t)
        rounded(size, b)
    log_s, digits = cap_and_digits(13)
    rounded(log_s, '43.587888339744', log_scale=True)
    assert lt(log_s, tau(2**64))
    log_cutoff = sub(fixed(0), add(log_s, ln_interval(log_s)))
    rounded(log_cutoff, '.006078', log_scale=True)
    rounded(rate(2, 4), '.04730571')
    rounded(rate(2, 5), '.02308361')
    rounded(rate(3, 3), '.02304526')
    assert digits == [(2, 2), (2, 3), (3, 2), (2, 4), (2, 5),
                      (3, 3), (5, 2), (2, 6), (7, 2), (3, 4)]
    rows = sorted(profiles(qs, 2**64))
    assert len(rows) == len(set(n for n, _ in rows)) == 9159
    a, b = rows[8284][0], rows[8285][0]
    assert (a, b) == (8506369456865280000, 8511559056000000000)
    assert lt(tau(a), log_s) and lt(log_s, tau(b))
    # Every profile from 2^30 onward has cost at least this size cost.
    lower = sub(ln_interval(tau(2**30)), ln_interval(tau(base)))
    rounded(lower, '0.262905457494')
    # No marginal-gain assumptions below 2^30. Rank by sigma/(n log log n)
    # using the independently accumulated divisor sums from the recursion.
    ratios = {n: mul(fixed(Q(s, n)), inv(tau(n))) for n, s in rows if n < 2**30}
    assert len(ratios) == 120
    selected = (720720, 1441440, 2162160)
    for n in selected:
        v = ratios.pop(n)
        assert all(lt(other, v) for other in ratios.values())
        assert lt(cost_terms(13, n//base)[2], lower)
    first, second, third = (cost_terms(13, n//base)[2] for n in selected)
    rounded(second, '0.257243093813')
    rounded(third, '0.258499849251')
    rounded(sub(second, first), '0.003077404239')
    # These three different profiles nevertheless give strict records.
    bound = selected[-1]+1
    assert base*17 < bound < base*17*19
    all_candidates = dict(z for k in range(1, 8)
                          for z in profiles(primes(17)[:k], bound))
    for n in selected:
        assert all(all_candidates[n]*m > s*n
                   for m, s in all_candidates.items() if m < n)
    # Equal truncation at k=24 and at the trial k=60 comes from
    # exactly equal gains at (2,4) and (5,2), both log(31/30).
    assert sum(2**j for j in range(1, 5)) == 5+25 == 30
    assert reciprocal_truncation(qs, split(qs, 24)) == reciprocal_truncation(qs, split(qs, 60))
    print("PASS CH26 VI | 9159 profiles below 2^64, 8285 within cap, 120 below 2^30, top three strict records")


def tangent_examples():
    # p, size of digit list, all surviving quotients, best quotient,
    # nearest values of C_p and K_p C_p.
    rows = (
        (13, 10, (24,), 24, '.254165689574', '2.350538639060'),
        (17, 12, (720,), 720, '.220834713730', '2.579711156562'),
        (19, 15, (720,), 720, '.193669727210', '2.485656429314'),
        (23, 16, (720,), 720, '.174111296638', '2.618164149492'),
        (29, 18, (1440, 10080), 1440, '.158212247103', '2.868932764561'),
        (31, 19, (10080,), 10080, '.144778157168', '2.768105025826'),
        (37, 22, (30240,), 30240, '.132719983590', '2.915108991651'),
        (41, 24, (30240,), 30240, '.122888351668', '2.922096161099'),
        (43, 24, (60480,), 60480, '.114878993307', '2.833356942139'),
        (47, 24, (60480,), 60480, '.108058706961', '2.852240055524'),
        (53, 26, (60480,), 60480, '.102263579250', '2.955843002359'),
        (59, 29, (60480, 302400), 60480, '.097310338945', '3.047775326945'),
        (61, 29, (302400,), 302400, '.092653111838', '2.974808946350'),
        (67, 30, (302400,), 302400, '.088584369470', '3.048798711220'),
        (71, 32, (3326400,), 3326400, '.084863386416', '3.048121337885'),
        (73, 35, (6652800,), 6652800, '.081302563533', '2.980365107949'),
        (79, 36, (6652800,), 6652800, '.078026746020', '3.030285878577'),
        (83, 36, (19958400,), 19958400, '.075046972776', '3.021207548115'),
        (89, 37, (19958400,), 19958400, '.072280029262', '3.060749217228'),
        (97, 37, (19958400, 259459200), 259459200, '.069736862954', '3.142041635806'),
        (101, 40, (259459200,), 259459200, '.067191225705', '3.116422253878'),
    )
    assert tuple(row[0] for row in rows) == primes(101)[5:]
    previous = 1
    for p, count, candidates, winner, c, kc in rows:
        digits, survivors, best, costs = scan(p)
        assert (len(digits), survivors, best) == (count, candidates, winner)
        assert best % previous == 0
        if p == 31:
            assert best == previous*7
        previous = best
        rounded(costs[best], c)
        rounded(mul(scale(p), costs[best]), kc)
        if len(candidates) == 2:
            a, b = candidates
            q = {29: 7, 59: 5, 97: 13}[p]
            assert a*q == b
            terms = cost_terms(p, b), cost_terms(p, a)
            secant = mul(sub(terms[0][1], terms[1][1]), inv(ln(q)))
            if p in (29, 97):
                length = 8 if p == 29 else 15
                assert sum(split(primes(p), a))-len(primes(p)) == length
                assert sum(split(primes(p), b))-len(primes(p)) == length+1
            mu_a = price(prod(primes(p))*a)
            mu_b = price(prod(primes(p))*b)
            u = rate(q, 3 if p == 59 else 2)
            assert lt(mu_b, u) and lt(u, mu_a)
            assert lt(mu_b, secant) and lt(secant, mu_a)
            assert compare(u, secant) == (p != 97)
            gap = sub(costs[b], costs[a])
            rounded(gap, {29: '.000714992181', 59: '.000011052915',
                          97: '-.000030252981'}[p])
            if p == 29:
                assert Q(714992180, 10**12) < gap[0] <= gap[1] < Q(714992181, 10**12)
                assert prod(primes(p))*a == 9316358251200
                assert prod(primes(p))*b == 65214507758400
                rounded(secant, '.00946322')
                rounded(mu_a, '.009858786658')
                rounded(mu_b, '.009086791927')
                rounded(u, '.009095783332')
                rounded(costs[b], '.158927239283')
            if p == 97:
                rounded(costs[a], '.069767115935')
                rounded(mu_a, '.002157350566')
                rounded(mu_b, '.002092248496')
                rounded(u, '.002136286141')
    mu13, mu17 = price(30030*24), price(510510*720)
    assert lt(rate(17, 1), mu13) and lt(mu13, rate(13, 1))
    assert lt(mu17, rate(19, 1)) and lt(rate(19, 1), rate(17, 1))
    for x, val in ((mu13, '.028495625817'), (mu17, '.017004653346'),
                   (rate(13, 1), '.028892567387'), (rate(17, 1), '.020174412195'),
                   (rate(19, 1), '.017420396466')):
        rounded(x, val)
    print("PASS CH26 VI |", len(rows), "supports,",
          sum(r[1] for r in rows), "eligible digits,",
          sum(len(r[2]) for r in rows), "strict tangent profiles")


def trial(qs):
    p = qs[-1]
    k = 1
    for q in qs:
        if q**3 <= p:
            power = q
            while power*q <= p:
                power *= q
            assert power <= p < power*q
            k *= power//q
        elif q*q <= 2*p:
            k *= q
    split(qs, k)
    return k


def trial_and_layers():
    for p, quotient, t, b, total, scaled in (
        (13, 60, '.145163846355', '.133949660729', '.279113507084', '2.581257463129'),
        (101, 4324320, '.038965384106', '.034980396918', '.073945781024', '3.429707899324')
    ):
        assert trial(primes(p)) == quotient
        a, size, combined = cost_terms(p, quotient)
        rounded(a, t)
        rounded(size, b)
        rounded(combined, total)
        rounded(mul(scale(p), combined), scaled)
    p = 101
    qs = primes(p)
    base = prod(qs)
    exact = 259459200
    t, b, optimum = cost_terms(p, exact)
    rounded(t, '.023895317778')
    rounded(b, '.043295907926')
    rounded(ln(exact), '19.374110022775')
    linear, nonlinear = price(base), price(base*exact)
    rounded(linear, '.002525967998')
    rounded(inv(linear), '395.887834242386')
    rounded(inv(nonlinear), '504.066027126467')
    assert lt(nonlinear, linear)
    # On a single prime, j=9 already loses even at the lower price.
    # The remaining sum therefore telescopes without numerical extrapolation.
    assert lt(rate(2, 9), nonlinear)
    linear_k = 1
    corridor = []
    parts = []
    for j in range(2, 9):
        segment = fixed(0)
        bought = []
        for q in qs:
            g = gain(q, j)
            if compare(linear, rate(q, j)):
                piece = mul(linear, ln(q))
                bought.append(q)
                linear_k *= q
            else:
                piece = g
                if compare(nonlinear, rate(q, j)):
                    corridor.append((q, j))
            segment = add(segment, piece)
        assert bought == [q for q in qs if q <= (11, 5, 3, 2, 2, 2, 2)[j-2]]
        parts.append(segment)
    assert linear_k == 6652800
    assert corridor == [(13, 2), (3, 5)] and linear_k*13*3 == exact
    rounded(inv(rate(13, 2)), '468.102086524634')
    rounded(inv(rate(3, 5)), '399.345315070967')
    parts.append(ln(reciprocal_truncation(qs, [8]*len(qs))))
    summed = fixed(0)
    for bounds, decimal in zip(parts, (
        '.039288300982', '.012764939758', '.006284852528', '.004818397820',
        '.002725460718', '.002067138118', '.001854690716', '.002006378702'
    )):
        rounded(bounds, decimal)
        summed = add(summed, bounds)
    alt = add(cost_terms(p, linear_k)[0], mul(linear, ln(linear_k)))
    same(summed, alt)
    rounded(alt, '.071810159342')
    gap = sub(alt, optimum)
    rounded(gap, '.004618933637')
    assert Q('.00461893363700') < gap[0] <= gap[1] < Q('.00461893363702')
    # Evaluate the two objectives at one another's minimizers.
    ceiling = sub(mul(linear, ln(exact)), b)
    floor = sub(mul(linear, ln(linear_k)), cost_terms(p, linear_k)[1])
    assert lt(floor, gap) and lt(gap, ceiling)
    print("PASS CH26 VII | two trial profiles, seven layer costs and exact tail, two corridor digits")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so that all assertions are checked.')
    independent13()
    tangent_examples()
    trial_and_layers()
