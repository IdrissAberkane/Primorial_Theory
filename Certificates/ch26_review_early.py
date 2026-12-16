"""Independent exact checks for Chapter 26 I–V.

Use integer intervals in units of 10^(-28), with logarithms built by
telescoping log((k+1)/k). All divisions round outwards. No external data.
"""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, prod

S = 10**28


def up(a, b):
    return -(-a // b)


def atanh2(a, b):
    """Enclose 2 atanh(a/b). Each omitted term is at most 1/9 of its predecessor."""
    assert 0 <= 3*a <= b
    x, y = 2*a*S, b
    low = high = 0
    j = 1
    while x >= j*y:
        low += x // (j*y)
        high += up(x, j*y)
        x *= a*a
        y *= b*b
        j += 2
    return low, high + up(9*x, 8*j*y)


def peak(m):
    """(105), (110) and (111). Trap the limit using the m-th pair of extrema."""
    L = U = h = H = lo = hi = 0
    for j in range(1, m+1):
        # L and U bound S log j before the increment.
        h += S // j
        H += up(S, j)
        lo += L // j
        hi += up(U, j)
        a, b = atanh2(1, 2*j+1)
        if j != m:
            L += a
            U += b
    # (110) and (112) straddle gamma using the adjacent integer logs.
    g = h-U-up(S, 2*m)
    G = H-L-a//2
    assert 0 < g < G
    # Phi(gamma+log m) = (gamma+log m)^2/2 - log(m)*H_m + sum log(j)/j.
    # At H_m the decrease is strictly below 1/(8m^2).
    lower = ((g+L)**2 - 2*U*H)//(2*S)+lo-up(S, 8*m*m)
    upper = up((G+U)**2 - 2*L*h, 2*S)+hi
    print("Limits for gamma and a in grid units", (g,G), (lower,upper))
    return g, G, lower, upper


def log_ratio(a, b):
    """Endpoints for S log(a/b), a >= b > 0."""
    assert a >= b > 0
    l, u = atanh2(1, 3)
    r = 0
    while 2*b <= a:
        b *= 2
        r += 1
    x, y = atanh2(a-b, a+b)
    return r*l+x, r*u+y


def next_log(pair):
    return log_ratio(pair[0], S)[0], log_ratio(pair[1], S)[1]


def entrance_and_records(g, G):
    # Direct sieve for the entire entrance and the first few records.
    sums = [0]*10081
    for d in range(1, len(sums)):
        for n in range(d, len(sums), d):
            sums[n] += d
    assert [n for n in range(1, 10080) if 21*sums[n] >= 80*n] == [5040, 7560]
    assert 10*sums[10080] == 39*10080
    assert max(range(1, 211), key=lambda n: Q(sums[n], n)) == 180
    assert log_ratio(80, 21)[1] < g + next_log(next_log(log_ratio(5041, 1)))[0]

    # Exponent profiles, starting at the highest power of 2. A ninth
    # prime cannot fit. Accumulate local divisor sums by recurrence.
    cap = 21621600
    primes = (2,3,5,7,11,13,17,19,23)
    assert prod(primes) > cap
    def profiles(i, n, s, last):
        yield n, s
        prime = primes[i]
        u = 1
        for depth in range(1, last+1):
            n *= prime
            if n > cap:
                break
            u = u*prime + 1
            yield from profiles(i+1, n, s*u, depth)
    candidates = sorted(profiles(0, 1, 1, cap.bit_length()))
    best = Q(0)
    records = []
    for n, s in candidates:
        if n <= 10080:
            assert s == sums[n]
        if Q(s, n) > best:
            records.append((n,s))
            best = Q(s, n)
    assert (len(candidates), len(records)) == (582, 39)
    assert [n for n,s in records[-2:]] == [10810800, 21621600]
    assert len(records[19:]) == 20 and records[19][0] == 10080

    # Charge the fractional cell directly in raw harmonic length.
    signs = []
    for n,s in records[18:]:
        tau = next_log(log_ratio(n, 1))
        a,b = next_log(tau)
        x,y = log_ratio(s, n)
        signs.append((g+a-y, G+b-x))
        raw = Q(0)
        d = 1
        while raw <= Q(tau[1], 2*S):
            assert n % d == 0
            raw += Q(1, d)
            d += 1
        if n == 10080:
            assert d == 3 and Q(tau[0], 2*S) > 1
            assert Q(tau[0]-2*S, S) > Q(22119, 100000)
            assert Q(tau[1]-2*S, S) < Q(22120, 100000)
            assert 5*tau[0]*10**10 > 2847681493*39*S
            assert 5*tau[1]*10**10 < 2847681495*39*S
    assert records[18][0] == 5040 and signs[0][1] < 0
    assert min(a for a,b in signs[1:]) > S//1000
    print("Entrance, ordered profiles, records, positive gaps", 10079, len(candidates),
          len(records), len(signs)-1)


def chart_count():
    # Build homogeneous representatives from individual eligible addresses.
    maps = total = eligible = 0
    for n in range(1, 101):
        primes = [q for q in range(2, n+1)
                  if n % q == 0 and all(q % k for k in range(2, q))]
        rad = prod(primes)
        fibre = prod(q-1 for q in primes)
        def local(t, q):
            w = n
            digits = [t % q]
            while w % q == 0:
                w //= q
                t //= q
                digits.append(t % q)
            v = next((x for x in digits if x), 0)
            if v:
                return tuple((pow(v,-1,q)*x) % q for x in digits)
        c = Counter()
        for t in range(n*rad):
            point = tuple(local(t, q) for q in primes)
            if None not in point:
                d = prod(q**v.index(1) for q,v in zip(primes, point))
                assert d == gcd(t,n)
                c[point, d] += 1
        assert set(c.values()) == {fibre}
        D = [d for d in range(1, n+1) if n%d == 0]
        assert Counter(d for z,d in c) == {d:n//d for d in D}
        for m in D:
            counts = Counter()
            for z,d in c:
                if m%d:
                    continue
                addr = []
                for v,q in zip(z,primes):
                    w, j = m, 1
                    while w%q == 0:
                        w //= q
                        j += 1
                    assert any(v[:j])
                    if j > 1:
                        addr.append(v[:j])
                counts[tuple(addr)] += 1
            assert set(counts.values()) == {n//m}
            assert len(counts) == sum(d for d in D if m%d == 0)
            maps += 1
        total += len(c)
        eligible += sum(c.values())
    print("Eligible addresses, projective points, projections", eligible,total,maps)


def prime_strip():
    # For p <= m < 2p, only single primes can break smoothness.
    bound = 2020
    largest = [1]*bound
    for p in range(2, bound):
        if largest[p] == 1:
            for x in range(p, bound, p):
                largest[x] = p
    pairs = 0
    for p in range(2, 1010):
        if largest[p] == p:
            for x in range(p+1, 2*p):
                assert (largest[x] > p) == (largest[x] == x)
                pairs += 1
    print("Tested positions above a prime", pairs)


if __name__ == "__main__":
    assert __debug__
    g, G, a, b = peak(1048576)
    assert 93773116419*S < a*10**12 < b*10**12 < 93773116423*S
    assert G+log_ratio(19,13)[1] < S and Q(1,17)+Q(1,19) == Q(36,323)
    entrance_and_records(g, G)
    chart_count()
    prime_strip()
