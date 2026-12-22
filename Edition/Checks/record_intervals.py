"""Support optima and the two adjacent fractional comparisons. No external data.

For each prime from 13 to 10^7 certify a unique optimal residual by strict
score enclosures and single crossing. Check ordinary record status at the
two ends of each run, independently of the ordinary record enumeration.
"""
from bisect import bisect_left, bisect_right
from decimal import Decimal as D, localcontext
from functools import lru_cache
from math import isqrt, prod

from records import primes
from recursion import add, ln, price, sub


def times(x, y):
    assert x[0] >= 0 and y[0] >= 0
    return (x[0]*y[0]).next_minus(), (x[1]*y[1]).next_plus()


def divide(x, y):
    assert x[0] >= 0 and y[0] > 0
    return (x[0]/y[1]).next_minus(), (x[1]/y[0]).next_plus()


def less(x, y):
    if x[1] < y[0]:
        return True
    assert y[1] < x[0], (x, y)
    return False


@lru_cache(None)
def log_prime(p):
    return ln(p)


@lru_cache(None)
def digit(p, j):
    a, b = price(p, j)
    gain = sub(ln(a), ln(b))
    return divide(gain, log_prime(p)), gain


def ceiling(n):
    # s = theta + log t < U. Every purchase has q**j < R = U b(U).
    # At most sqrt(R) bases, each contributing at most b(R) to log t.
    u = n*n
    while True:
        r = u*u.bit_length()
        v = 3*n//2 + 1 + isqrt(r)*r.bit_length()
        if v >= u:
            return u, r
        u = v


def candidates(n, ps):
    u, r = ceiling(n)
    # Any omitted optional digit has rate below 1/(R log 2), and
    # every optimizer buys only digits strictly above that threshold.
    assert ps[-1]**2 >= r
    table = []
    for p in ps:
        if p*p >= r:
            break
        j = 2
        while p**j*(p.bit_length()-1) < r:
            rate, gain = digit(p, j)
            table.append((rate, gain, p, j))
            j += 1
    table.sort(reverse=True)
    assert all(less(y[0], x[0]) for x, y in zip(table, table[1:]))
    threshold = divide((D(1), D(1)), times((D(r), D(r)), log_prime(2)))
    zero = (D(0), D(0))
    sizes, costs, gains, rates = [1], [zero], [zero], []
    for rate, gain, p, _ in table:
        if not less(threshold, rate):
            break
        sizes.append(sizes[-1]*p)
        costs.append(add(costs[-1], log_prime(p)))
        gains.append(add(gains[-1], gain))
        rates.append(rate)
    return (u, r, len(table)), sizes, costs, gains, rates


def compress(lo, hi, exponent):
    # Keep lo*2^exponent <= P <= hi*2^exponent. No logarithms yet.
    shift = max(0, hi.bit_length()-128)
    return lo >> shift, -((-hi) >> shift), exponent+shift


def support_logs(ps):
    step = 128
    blocks = [(1, 1, 0)]
    for i in range(0, len(ps), step):
        x = prod(ps[i:i+step])
        a, b, e = blocks[-1]
        blocks.append(compress(a*x, b*x, e))

    def theta(i):
        # i counts primes, including p_i. Enclose the primorial logarithm.
        k = i//step
        a, b, e = blocks[k]
        x = prod(ps[k*step:i])
        a, b, e = compress(a*x, b*x, e)
        z = ln((a, b))
        return add(z, times((D(e), D(e)), log_prime(2))) if e else z

    return theta


def runs(ps, stop, costs, gains):
    theta = support_logs(ps)
    intervals = []
    tests = 0

    def append(lo, hi, j):
        if intervals:
            a, b, k = intervals[-1]
            assert lo == b+1 and j >= k
            if j == k:
                intervals[-1] = a, hi, j
                return
        intervals.append((lo, hi, j))

    def solve(lo, hi, left, right):
        nonlocal tests
        if lo > hi:
            return
        if left == right:
            append(lo, hi, left)
            return
        i = (lo+hi)//2
        y = theta(i)
        vals = [(sub(gains[j], ln(ln(add(y, costs[j])))), j)
                for j in range(left, right+1)]
        tests += len(vals)
        (a, _), best = max(vals)
        assert all(j == best or u < a for (_, u), j in vals)
        solve(lo, i-1, left, best)
        append(i, i, best)
        solve(i+1, hi, best, right)

    assert ps[5] == 13
    solve(6, stop, 0, len(costs)-1)
    assert intervals[0][0] == 6 and intervals[-1][1] == stop
    return intervals, tests


def compare(ps, intervals, sizes, costs, gains, rates):
    def fractional(j, p, wider):
        # U_2(log(t/p)) or U_2(log(tp)). The boundary is located by
        # exact integer comparisons, including a possible whole prefix.
        t = sizes[j]
        numerator, denominator = (t, p) if wider else (t*p, 1)
        k = bisect_right(sizes, numerator//denominator)-1
        assert k >= 0
        if sizes[k]*denominator == numerator:
            return gains[k]
        assert k < len(rates)
        b = (sub if wider else add)(costs[j], log_prime(p))
        return add(gains[k], times(sub(b, costs[k]), rates[k]))

    narrow, wide = [], []
    for lo, hi, j in intervals:
        p = ps[hi-1]
        g = digit(p, 1)[1]
        margin = sub(g, sub(fractional(j, p, False), gains[j]))
        assert margin[0] > 0
        narrow.append((divide(margin, g), p))
        r = ps[lo]
        if sizes[j] > r:
            g = digit(r, 1)[1]
            margin = sub(sub(gains[j], fractional(j, r, True)), g)
            assert margin[0] > 0
            wide.append((divide(margin, g), ps[lo-1]))

    def minimum(rows):
        (lo, hi), p = min(rows)
        assert all(q == p or hi < a for (a, _), q in rows)
        return p, lo, hi

    return len(narrow), len(wide), minimum(narrow), minimum(wide)


def adjacent_examples():
    # A separate depth-first traversal with no loss tests or row caps.
    # Check the ceiling between P_8 and P_9. Include width eight.
    ps = primes(23)
    limit = 48*prod(ps[:7])
    assert prod(ps[:-1]) <= limit < prod(ps)
    rows = []

    def visit(n, sigma, k, previous):
        rows.append((n, sigma))
        p = ps[k]
        factor = 1
        for e in range(1, previous+1):
            n *= p
            if n > limit:
                return
            factor = 1+p*factor
            visit(n, sigma*factor, k+1, e)

    visit(1, 1, 0, limit.bit_length())
    records, ties = [], []
    previous = {}
    u, v = 1, 0
    for n, s in sorted(rows):
        if n in (1440, limit):
            previous[n] = u
        if s*u > v*n:
            u, v = n, s
            records.append(n)
        elif s*u == v*n:
            ties.append((u, n))
            assert 11*s == 48*n
    assert (limit, len(rows), len(records)) == (24504480, 597, 39)
    assert previous == {1440: 1260, limit: 21621600}
    assert [i for i in range(2, 8) if 48*prod(ps[:i]) in records] == [4, 5, 6]
    assert ties == [(332640, 360360)]
    print("Ordered profiles, records, equal-gain rivals:", len(rows), len(records), ties)


def main():
    adjacent_examples()
    n = 10**7
    ps = primes(n+100)
    stop = bisect_right(ps, n)
    params, sizes, costs, gains, rates = candidates(n, ps)
    intervals, tests = runs(ps, stop, costs, gains)
    print("Bounds U, R, listed digits, prefixes, scores:", *params, len(sizes), tests)
    assert params == (15560397, 373449528, 894)
    assert (len(sizes), tests) == (881, 24243)
    assert stop == 664579 and ps[stop-1] == 9999991
    assert len(intervals) == 731
    for last in (23159, ps[stop-1]):
        end = bisect_left(ps, last)+1
        assert ps[end-1] == last
        selected = [(a, min(b, end), j) for a, b, j in intervals if a <= end]
        assert selected[-1][1] == end and sum(b-a+1 for a, b, j in selected) == end-5
        a, b, lower, upper = compare(ps, selected, sizes, costs, gains, rates)
        print(last, "supports", end-5, "comparisons", a, b, "closest", lower, upper)
        if last == 23159:
            assert (end-5, a, b) == (2579, 81, 81)
            assert (lower[0], upper[0]) == (20707, 10301)
            # Compare every baseline winner against the shifted record search.
            from recursion import optimize
            old, _ = optimize(ps[:end])
            assert all(old[i][0] == sizes[j] for lo, hi, j in selected
                       for i in range(lo, hi+1))
            failures = []
            for lo, hi, j in selected:
                for i in range(lo, hi+1):
                    assert less(rates[j], digit(ps[i-1], 1)[0])
                    if less(rates[j-1], digit(ps[i], 1)[0]):
                        failures.append(ps[i-1])
            assert len(failures) == 232 and failures[0] == 71
            print("Common price certifies", end-5-len(failures))
            i = ps.index(71)+1
            j, = [j for lo, hi, j in selected if lo <= i <= hi]
            assert sizes[j] == 3326400
            for k, (p, h) in enumerate([(2, 7), (5, 3), (11, 2), (2, 8), (3, 5), (13, 2)], j-3):
                assert rates[k] == digit(p, h)[0]
            assert 11*5 < 73 < 11*5*2 and 2*3 < 71 < 2*3*13
            _, _, x, y = compare(ps, [(i, i, j)], sizes, costs, gains, rates)
            assert D(".28583454383") < x[1] < x[2] < D(".28583454385")
            assert D(".14533782647") < y[1] < y[2] < D(".14533782649")
        else:
            assert (end-5, a, b) == (664574, 731, 731)
            assert (lower[0], upper[0]) == (6486941, 1673183)
            assert D(".00038188239") < lower[1] < lower[2] < D(".00038188240")
            assert D(".00008370014") < upper[1] < upper[2] < D(".00008370015")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use assertions.")
    with localcontext() as ctx:
        ctx.prec = 34
        main()
