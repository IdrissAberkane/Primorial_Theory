"""Independent integer and rational checks for Chapter 27 I–VII.

Run with Python 3 and assertions enabled. Infinite limits and Robin's
criterion are not inferred by testing finite inputs.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, prod


ODD = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def differences():
    """Form all ordered differences, using no CRT construction."""
    total = 0
    for k in range(1, 5):
        primes = (2,) + ODD[:k]
        m = prod(primes)
        starts = [x for x in range(m) if gcd(x*(x+2), m) == 1]
        counts = Counter((y-x) % m for x in starts for y in starts)
        freqs = Counter(counts[h] for h in range(m))
        if m == 210:
            assert freqs == {0: 175, 3: 8, 4: 4, 5: 2, 6: 8, 8: 4,
                             9: 4, 10: 2, 12: 2, 15: 1}
        for h in range(m):
            local = prod(q-len({0, 2 % q, h % q, (h+2) % q}) for q in primes)
            assert counts[h] == local == counts[-h % m]
            assert bool(counts[h]) == (h % 6 == 0)
        least = min(counts.values())
        assert least == counts[6 % m]
        assert Q(m * least, len(starts)**2) > Q(98, 45)
        assert freqs[least] == prod(q-3 for q in primes[2:])
        total += m
    print("PASS differences |", total, "shifts, four primorials")


def stopping():
    """Construct two weight tables by enumerating the actual addresses."""
    m = prod(ODD[:5])
    first, other = Counter(), Counter()
    for x in range(m):
        z = next((i for i, q in enumerate(ODD[:5]) if x % q == 0), 5)
        d = next((i for i, q in enumerate(ODD[:5]) if x % q != 0), 5)
        assert (z == 0) != (d == 0)
        first[z] += 1
        other[d] += 1
    assert sum(first.values()) == sum(other.values()) == m
    assert other[5] == 1 and first[5] == prod(q-1 for q in ODD[:5])
    for mask in range(32):
        a = sum(first[i] for i in range(5) if mask >> i & 1)
        b = sum(other[i] for i in range(5) if mask >> i & 1)
        assert (a+b >= m if mask % 2 else a+b <= m)
    # Verify the forced-bit exclusion on rational targets and every branch.
    count = 0
    for r in range(1, m):
        stack = [(0, r)]
        while stack:
            i, a = stack.pop()
            if i == 5:
                continue
            v = first[i]
            tail = sum(first[j] for j in range(i+1, 6))
            assert 0 < a < v+tail
            if i < 4 and a <= v:
                assert a < tail-first[i+1]
            if i < 4 and a >= tail:
                assert a-v > first[i+1]
            if a < tail:
                stack.append((i+1, a))
            if a > v:
                stack.append((i+1, a-v))
            count += 1
    print("PASS two readings |", m, "addresses,", count, "interior choices")


def variation():
    """Compare every signed prefix and its entire possible tail interval.

    At radius delta a prefix can be feasible only if its input interval
    meets [0,delta]. Bound its output above by filling its tail with ones.
    Independently lower-bound the modulus by every prefix completed with
    ones that actually fits. Compare the records at every interval endpoint.
    """
    checks = separated = 0
    for n in range(1, 10):
        primes = ODD[:n]
        m = prod(primes)
        v = [prod(q-1 for q in primes[:i])*prod(primes[i+1:]) for i in range(n)]
        w = [(q-1)*prod(primes[i+1:]) for i, q in enumerate(primes)]
        tail = prod(q-1 for q in primes)
        assert sum(v)+tail == m == sum(w)+1
        words = []
        upper = Counter()
        lower = Counter()
        for e in product((-1, 0, 1), repeat=n):
            x = sum(a*b for a, b in zip(e, w))
            y = sum(a*b for a, b in zip(e, v))
            if x+1 < 0:
                continue
            words.append((x, y))
            upper[max(0, x-1)] = max(upper[max(0, x-1)], y+tail)
            lower[x+1] = max(lower[x+1], y+tail)
            if x >= 1:
                j = max(i for i, a in enumerate(e) if a > -1)
                # Compare the sequence e followed by minus ones with
                # decreasing its last available digit and taking plus ones.
                xp = x-1-w[j]+2*(sum(w[j+1:])+1)
                yp = y-tail-v[j]+2*(sum(v[j+1:])+tail)
                assert 0 <= xp <= x-1 and yp > y-tail
                separated += 1
        # For a fixed radius the final eligible prefix is the greedy one.
        # All earlier prefixes can be completed with ones and still fit.
        # Their best output equals L_n by the first different digit.
        assert all(x < y for (x, _), (y, _) in zip(words, words[1:]))
        high = low = pos = alternatives = 0
        for r in sorted(set(upper) | set(lower) | {0, 1, primes[-1]-2, m}):
            high = max(high, upper[r])
            low = max(low, lower[r])
            while pos+1 < len(words) and words[pos+1][0]-1 <= r:
                xx, yy = words[pos]
                assert xx+1 <= r
                alternatives = max(alternatives, yy+tail)
                pos += 1
            assert alternatives <= low <= high <= alternatives+tail
            if r in (1, primes[-1]-2):
                assert high >= tail >= low
            if n >= 2 and r == 1:
                assert high == tail == low
                assert alternatives == 0
            checks += 1
        assert high == low == m
    print("PASS signed distances |", checks, "radii,", separated, "tail replacements")


# All natural logarithms use integer range reduction and rational enclosures.
SCALE = 10**20


def enclose(a, b):
    return Q((a*SCALE)//1, SCALE), Q(-((-b*SCALE)//1), SCALE)


def reduced(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lo = 2*sum(z**i/i for i in range(1, 51, 2))
    return enclose(lo, lo+2*z**51/(51*(1-z*z)))


def log_bound(x):
    x = Q(x)
    assert x > 0
    if x < 1:
        a, b = log_bound(1/x)
        return -b, -a
    j = 0
    while x >= 2:
        x /= 2
        j += 1
    a, b = reduced(x)
    u, v = reduced(Q(2))
    return a+j*u, b+j*v


def gamma_bound(m=1024):
    # A_n = H_n - log(n) - 1/(2n) + 1/(12n^2) tends to gamma.
    # In A_n - A_{n+1}, t = 1/(2n+1) gives odd coefficients
    # 2/(2l+1)-2+4l/3 for t^(2l+1). The first two vanish, the
    # rest are positive and bounded by 4l/3. Their sum with the powers
    # is below 4 t^5 < 1/(8 n^5). Integrate from m-1 for the tail.
    a = sum(Q(1, j) for j in range(1, m+1)) - Q(1, 2*m) + Q(1, 12*m*m)
    u, v = log_bound(m)
    return enclose(a-v-Q(1, 32*(m-1)**4), a-u)


def robin():
    g, h = gamma_bound()
    for n, low, high in ((5040, -6, -5), (10080, 14, 15)):
        sigma = sum(j for j in range(1, n+1) if n % j == 0)
        ratio = Q(sigma, n)
        a, b = log_bound(n)
        for _ in range(2):
            a, b = log_bound(a)[0], log_bound(b)[1]
        c, d = log_bound(ratio)
        gap = (g+a-d, h+b-c)
        assert Q(low, 1000) < gap[0] <= gap[1] < Q(high, 1000)
        for k in range(3, 13):
            V = prod(Q(q-1, q) for q in ODD[:k])
            B = Q(1)
            rem = n
            for q in (2,)+ODD[:k]:
                power = q
                while rem % q == 0:
                    power *= q
                    rem //= q
                B *= 1-Q(1, power)
            assert rem == 1 and 2*B == V*ratio
            u, v = log_bound(V)
            l, r = log_bound(2*B)
            lower, upper = l-h-b, r-g-a
            assert max(gap[0], u-upper) <= min(gap[1], v-lower)
            if n == 10080 and k == 3:
                assert B == Q(156, 175) and V == Q(16, 35)
                assert log_bound(Q(450659936895, 10**12))[1] < lower
                assert upper < log_bound(Q(450659936905, 10**12))[0]
    print("PASS Robin | two opposite signs, ten endpoints, threshold enclosed")


def lists():
    # Three rows index the names 1, 2, and all later names. The last
    # row is exactly the event that the first two digits both vanish.
    def name(x):
        return 1 if x % 3 else 2 if x % 5 else 3
    assert Counter(map(name, range(15))) == {1: 10, 2: 4, 3: 1}
    cases = 0
    for size in (1, 2, 3):
        data = Counter()
        for x in range(15**size):
            pattern = 0
            for i in range(size):
                a, b = x//(3**i) % 3, x//(5**i) % 5
                index = 1 if a else 2 if b else 3
                pattern |= 1 << (index-1)
            data[pattern] += 1
        assert sum(n for s, n in data.items() if s & 4) == 15**size-14**size
        if size == 2:
            assert data[3] == 80 and Q(data[3], 225) == Q(16, 45)
        for mask in range(128):
            rows = [r for r in range(1, 8) if mask >> (r-1) & 1]
            actual = sum(n for s, n in data.items() if any(s & r == 0 for r in rows))
            predicted = 0
            for j in range(1, len(rows)+1):
                for sub in combinations(rows, j):
                    miss = sum(all((1 << (name(x)-1)) & r == 0 for r in sub)
                               for x in range(15))
                    predicted += (-1)**(j+1)*miss**size
            assert actual == predicted
            cases += 1
    print("PASS shared lists |", cases, "families and lengths over three name classes")


if __name__ == "__main__":
    differences()
    stopping()
    variation()
    robin()
    lists()
