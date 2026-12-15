"""Chapter 27 III–VI. Exact finite tests of the two prime readings.

Use integer counts at the common denominator M throughout the code tests.
A final optional bit gives all later indices the same answer. This tests
the endpoints of every prefix interval, including ties in signed differences.
The finite tests do not prove the infinite statements or Robin's criterion.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod

from ch26_layers import divisors, factor, gamma, prime, score


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23)


def weights(k):
    """Return M and two lists of counts, each including the unread tail."""
    m = prod(PRIMES[:k])
    t, s = [m], [m]
    for q in PRIMES[:k]:
        a, b = t.pop(), s.pop()
        assert a % q == b % q == 0
        t.extend((a//q, a-a//q))
        s.extend((b-b//q, b//q))
        assert 0 < t[-2] < t[-1] and s[-2] > s[-1] > 0
    assert sum(t) == sum(s) == m and s[-1] == 1
    assert t[-1] == prod(q-1 for q in PRIMES[:k])
    return m, t, s


def addresses():
    total = 0
    for k in range(1, 7):
        m, t, s = weights(k)
        joint = Counter()
        for x in range(m):
            # Zero-based stopping indices. Index k denotes the unread tail.
            i = j = k
            for index, q in enumerate(PRIMES[:k]):
                if x % q == 0:
                    i = min(i, index)
                else:
                    j = min(j, index)
            joint[i, j] += 1
            assert (i == k) == (gcd(x, m) == 1)
            assert (j == k) == (x == 0)
        expected = {(i, 0): t[i] for i in range(1, k+1)}
        expected.update({(0, j): s[j] for j in range(1, k+1)})
        assert joint == expected
        assert [sum(joint[i, j] for j in range(k+1)) for i in range(k+1)] == t
        assert [sum(joint[i, j] for i in range(k+1)) for j in range(k+1)] == s
        if m == 105:
            assert t == [35, 14, 8, 48] and s == [70, 28, 6, 1]
        total += m
    print(f"PASS shared CRT | {total} addresses on six wheels through {m}")


def dot(bits, weights):
    return sum(bit*w for bit, w in zip(bits, weights, strict=True))


def decoding():
    k = len(PRIMES)
    m, t, s = weights(k)
    starts = sorted(dot(bits, t[:-1]) for bits in product((0, 1), repeat=k))
    assert starts[0] == 0 and starts[-1]+t[-1] == m
    assert all(b < a+t[-1] for a, b in zip(starts, starts[1:]))
    for numerator in range(1001):
        # Denominator 1000, in units of 1/M. Choose by strict overlap.
        r = numerator*m
        for i in range(k):
            tail = 1000*sum(t[i+1:])
            if r >= tail:
                assert r > 1000*t[i]
                r -= 1000*t[i]
            assert 0 <= r <= tail
    codes = {}
    for bits in product((0, 1), repeat=k+1):
        code = dot(bits, s)
        assert code not in codes
        codes[code] = bits
        r = code
        for j in range(k):
            assert (r > sum(s[j+1:])) == bool(bits[j])
            r -= bits[j]*s[j]
        assert r == bits[-1]
        if code:
            j = bits.index(1)
            assert s[j] <= code <= sum(s[j:])
    for x, y in product(codes, repeat=2):
        if x == y:
            continue
        j = next(i for i, (a, b) in enumerate(zip(codes[x], codes[y])) if a != b)
        assert s[j]-sum(s[j+1:]) <= abs(x-y) <= sum(s[j:])
    print(f"PASS range | {len(starts)} intervals, 1001 targets, "
          f"{len(codes)} decoded endpoints, {len(codes)*(len(codes)-1)} ordered gaps")


def boolean():
    # A full truth table for both operations, including the sharp infinite
    # tail example represented by the last bit.
    _, _, s = weights(3)
    codes = [sum(w for j, w in enumerate(s) if (a >> j) & 1)
             for a in range(1 << len(s))]
    for a, b, c, d in product(range(len(codes)), repeat=4):
        bound = 2*(abs(codes[a]-codes[b])+abs(codes[c]-codes[d]))
        assert abs(codes[a & c]-codes[b & d]) <= bound
        assert abs(codes[a | c]-codes[b | d]) <= bound
    a, b = 1, len(codes)-2
    assert codes[a] == 2*(codes[a]-codes[b]) > 0
    assert codes[a & a]-codes[b & a] == codes[a]
    print(f"PASS Boolean operations | {len(codes)**4} ordered quadruples")


def greedy(radius, t, s):
    """Largest feasible signed word and all first strict reductions."""
    x = y = best = 0
    sx, sy = sum(s), sum(t)
    for v, w in zip(t, s, strict=True):
        sx -= w
        sy -= v
        g = next(d for d in (1, 0, -1) if x+d*w-sx <= radius)
        if g > -1:
            candidate = x+(g-1)*w+sx
            if candidate >= 0:
                assert candidate <= radius
                best = max(best, y+(g-1)*v+sy)
        x += g*w
        y += g*v
    assert 0 <= x <= radius
    return max(best, y)


def moduli():
    checks = pairs = scales = 0
    for k in range(1, len(PRIMES)+1):
        m, t, s = weights(k)
        for endpoints in (False, True):
            v, w = (t, s) if endpoints else (t[:-1], s[:-1])
            points = [(dot(bits, w), dot(bits, v))
                      for bits in product((0, 1), repeat=len(w))]
            # Independent optimization on unordered pairs. Between consecutive
            # distances the feasible set is constant, so test all breakpoints.
            at = {0: 0}
            for i, (x, y) in enumerate(points):
                for a, b in points[:i]:
                    assert a < x
                    at[x-a] = max(at.get(x-a, 0), abs(y-b))
            pairs += len(points)*(len(points)-1)//2
            maximum = 0
            for radius in sorted(at):
                maximum = max(maximum, at[radius])
                assert greedy(radius, v, w) == maximum
                checks += 1
            for j in range(1, k+1):
                radius = m//prod(PRIMES[:j])
                assert max(value for d, value in at.items() if d <= radius) == sum(v[j:])
                if endpoints:
                    assert sum(v[j:]) == radius*prod(p-1 for p in PRIMES[:j])
                    scales += 1
        # At radius 1/3 the gap between the two first-bit blocks is attained
        # only by the two facing endpoints. Their output gap is 1/3, not 2/3.
        half = len(points)//2
        cross = [(b-a, abs(u-z)) for a, u in points[:half] for b, z in points[half:]
                 if 3*(b-a) <= m]
        assert cross == [(m//3, m//3)] and sum(t[1:]) == 2*m//3
    print(f"PASS signed greedy | {pairs} unordered pairs, {checks} breakpoints, "
          f"{scales} matched scales, {len(PRIMES)} first-scale cross pairs")


def robin():
    g, h = gamma()
    # Target T=2B/(exp(gamma) log log n). The comparison T>r is equivalent
    # to score(n, 2B/r)>gamma. Use directed rational bounds from Chapter 26.
    cases = {10080: "0.45065993690", 8192: "0.27239976212",
             6561: "0.20664686615", 5041: "0.06792023008"}
    for n, rounded in cases.items():
        exponents = dict(factor(n))
        p = max(5, max(exponents))
        qs = [q for q in range(2, p+1) if prime(q)]
        b = prod(1-Q(1, q**(exponents.get(q, 0)+1)) for q in qs)
        v = prod(1-Q(1, q) for q in qs[1:])
        ratio = Q(sum(divisors(n)), n)
        assert n > 5040 and 2*b/v == ratio
        extra = next(q for q in range(p+1, 2*p) if prime(q))
        scale = 1-Q(1, extra)
        assert 2*(b*scale)/(v*scale) == ratio
        if n == 10080:
            assert exponents == {2: 5, 3: 2, 5: 1, 7: 1}
            assert b == Q(156, 175) and v == Q(16, 35) and ratio == Q(39, 10)
        if n == 8192:
            assert p == 5 and b == (1-Q(1, 2**14))*Q(2, 3)*Q(4, 5)
        err = Q(1, 2*10**11)
        lo, hi = Q(rounded)-err, Q(rounded)+err
        assert score(n, 2*b/lo)[0] > h and score(n, 2*b/hi)[1] < g
        assert hi < v
    print(f"PASS Robin | {len(cases)} divisor sums and directed thresholds, "
          f"T(10080) rounds to {cases[10080]}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    addresses()
    decoding()
    boolean()
    moduli()
    robin()
