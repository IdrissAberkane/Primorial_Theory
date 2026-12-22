"""Independent finite checks for the growing exponent and omission estimates."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction
from math import comb, exp, expm1, isclose, isqrt, log, log1p


def crossing(v, t):
    """Solve w+log(w)=v+log(v)+log(t) by high precision Newton steps."""
    target = v + v.ln() + D(t).ln()
    w = v
    for _ in range(10):
        w -= (w + w.ln() - target) * w / (w + 1)
    return w / D(t)


def alternating(h, precision):
    with localcontext() as c:
        c.prec = precision
        v = D(36 * h * h)
        z = [crossing(v, i) for i in range(h, 2*h+1)]
        diff = z.copy()
        for _ in range(h):
            diff = [u-vv for u, vv in zip(diff, diff[1:])]
        signed = sum((-1)**i * comb(h, i) * z[i] for i in range(h+1))
        leading = v / (h * comb(2*h, h))
        assert abs(diff[0]-signed) < leading * D("1e-25")
        assert z[-1] >= 18*h
        assert min(u-vv for u, vv in zip(z, z[1:])) > 2
        # The exact rational main term for the smooth part of z.
        assert sum(Fraction((-1)**i * comb(h, i), h+i)
                   for i in range(h+1)) == Fraction(1, h*comb(2*h, h))
        delta = D(-5*h).exp()
        assert 2**h * delta < signed/2
        assert signed > 0 and abs(leading-signed) <= leading * D("0.03")
        return signed, signed / leading


def check_exchanges():
    for h in (1, 2, 4, 8, 16, 32, 64):
        v, ratio = alternating(h, 2*h+42)
        again, _ = alternating(h, 2*h+65)
        assert abs(v-again) < v * D("1e-25")
        if h == 8:
            print("Order 8 increment and ratio to smooth value:", f"{v:.12f}", f"{ratio:.12f}")


def primes_through(n):
    return [p for p in range(2, n+1) if all(p % d for d in range(2, isqrt(p)+1))]


def valuation(n, p):
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def records(limit):
    sigma = [0] * (limit+1)
    for i in range(1, limit+1):
        for j in range(i, limit+1, i):
            sigma[j] += i
    out = [1]
    for i in range(2, limit+1):
        if sigma[i]*out[-1] > i*sigma[out[-1]]:
            out.append(i)
    return out, sigma


def rate_inverse(q, j):
    return log(q) / log1p(1/sum(q**i for i in range(1, j+1)))


def check_records():
    recs, sigma = records(125000)
    assert 10080 in recs and 15120 in recs and 25200 in recs
    assert max(Fraction(sigma[n], n) for n in range(5041, 10080)) == Fraction(80, 21)
    assert Fraction(sigma[10080], 10080) == Fraction(39, 10)
    primes = primes_through(101)
    order = sorted((rate_inverse(q, j), q, j) for q in primes for j in range(1, 16))
    for n in recs[1:]:
        assert n % 2 == 0
        heights = [valuation(n, q) for q in primes]
        assert heights == sorted(heights, reverse=True)
        end = heights.index(0)
        p, r = primes[end-1:end+1]
        assert n == prod_int(q**a for q, a in zip(primes, heights))
        for q, a in zip(primes, heights):
            if a:
                assert 2*q**(a+1) > 2+p
                assert q**a < r*(r+1)
        for j in range(2, heights[0]+2):
            size = prod_int(q**(a-j+1) for q, a in zip(primes, heights) if a >= j)
            layers = prod_int(q for i in range(j, heights[0]+1)
                              for q, a in zip(primes, heights) if a >= i)
            assert size == layers
            eligible = [q**(a+1) for q, a in zip(primes, heights) if a >= j-1]
            for k in (1, 2, 3):
                raw = sum(Fraction(1, t**k) for t in eligible)
                by_height = sum(Fraction(1, q**(k*e)) for e in range(j, heights[0]+2)
                                for q, a in zip(primes, heights) if a == e-1)
                assert raw == by_height
        # Independently build a prefix at the log-size budget of the exact record.
        prefix = set()
        m = 1
        for inv, q, j in order:
            if m*q > n:
                break
            prefix.add((q, j))
            m *= q
        assert inv < min(rate_inverse(101, 1), rate_inverse(2, 15))
        whole = {(q, i) for q, a in zip(primes, heights) for i in range(1, a+1)}
        U = log(sigma[m]/m) + log(n/m)/inv
        scaled = inv*(U-log(sigma[n]/n))
        mismatch = sum(log(q)*abs(inv/rate_inverse(q, i)-1)
                       for q, i in prefix.symmetric_difference(whole))
        assert isclose(scaled, mismatch, abs_tol=2e-12)
    return len(recs)


def prod_int(entries):
    result = 1
    for x in entries:
        result *= x
    return result


def check_draws():
    # Directly enumerate one period and combine its exact marked sets.
    for powers in ((64, 27), (4, 9, 25), (8, 27, 25, 49)):
        period = prod_int(powers)
        counts = Counter(sum(1 << i for i, t in enumerate(powers) if a % t == 0)
                         for a in range(period))
        both = Counter()
        for m, n in counts.items():
            for j, v in counts.items():
                both[m & j] += n*v
        assert both[0] == prod_int(t*t - 1 for t in powers)
        assert sum(m.bit_count()*n for m, n in both.items()) == sum(
            (period//t)**2 for t in powers)
        if powers == (64, 27):
            assert period**2 == 2985984 and both[3] == 1
            assert period**2 - both[0] == 4824


def check_transition():
    # Smooth proxies only. Use logarithms of ratios, never the enormous primes.
    for h in (100, 1000, 10000):
        lam = h*h
        def log_mass(t):
            w = lam + log(t)
            for _ in range(4):
                w = lam + log(t) - log(w/lam)
            return w/t - w - log((1-1/t)*w)
        start = log_mass(h)
        mass = sum(exp(log_mass(h+i)-start) for i in range(2*h))
        assert abs(1/mass + expm1(-1)) < 3/h


if __name__ == "__main__":
    check_exchanges()
    count = check_records()
    check_draws()
    check_transition()
    print("exponents:", count, "records tested. Exchange, CRT and transition checks passed.")
