"""Exact finite checks for primorial alignment, both ends and repeated strikes.

No asymptotic prime-count hypothesis is tested here. Run with Python 3.10+.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, lcm, prod
from random import Random


def require(condition):
    if not condition:
        raise ArithmeticError("angle or endpoint inequality failed")


def prime(q):
    return q >= 2 and all(q % j for j in range(2, isqrt(q) + 1))


def aligned(P, primes):
    c = pow(primes[0], -1, P)
    slopes = []
    for q in primes:
        k, r = divmod(c * q - 1, P)
        require(not r and prime(q) and 0 < k < q and gcd(k, q) == 1)
        slopes.append(F(k, q))
    require(slopes == sorted(slopes))
    require(slopes[-1] - slopes[0] ==
            F(primes[-1] - primes[0], P * primes[-1] * primes[0]))
    return slopes


def scan(slopes, L, w, u, returns=False):
    """Sweep all rotations exactly. Each integer arc endpoint is in common ticks."""
    m = len(slopes)
    h = w / m
    d = lcm(h.denominator, u.denominator * prod(s.denominator for s in slopes))
    beta = [int(d * s) for s in slopes]
    step = int(d * h)
    span = beta[-1] - beta[0]
    offset = [int(b * u * L) for b in beta]
    events = {0: 0, d: 0}
    mean = 0
    for n in range(L):
        # theta belongs to (beta(n-uL) - i*h - h, beta(n-uL) - i*h].
        parts = []
        for i, b in enumerate(beta):
            right = (b * n - offset[i] - i * step) % d
            left = right - step
            if left < 0:
                parts.append((d + left, d))
            parts.append((max(0, left), right))
        merged = []
        for a, b in sorted(parts):
            if a == b:
                continue
            if merged and a <= merged[-1][1]:
                merged[-1][1] = max(b, merged[-1][1])
            else:
                merged.append([a, b])
        covered = sum(b - a for a, b in merged)
        excess = span * n - offset[-1] + offset[0]
        deficit = d - m * step
        require(d - covered <= deficit + max(excess, 0) + max(0, -excess - deficit))
        if u == 1 and L * span <= deficit:
            require(covered == m * step)
        mean += covered
        for a, b in merged:
            events[a] = events.get(a, 0) + 1
            events[b] = events.get(b, 0) - 1

    best = area = count = 0
    t = sorted(events)
    for a, b in zip(t, t[1:]):
        count += events[a]
        area += count * (b - a)
        if count > best:
            best, theta2 = count, a + b
    require(mean == area and d * best >= area and count + events[d] == 0)
    if u == F(2, 3) and L * span <= 3 * deficit and L % 3 == 0:
        require(3 * (L * d - area) <= 4 * L * deficit)
    H = prod(s.denominator for s in slopes) + 6
    s_count = 3
    pad = F(s_count, m * m)
    menus, large = [], []
    for i, (b, s) in enumerate(zip(beta, slopes)):
        q = s.denominator
        seq = [(2 * (b * r - offset[i] - i * step) - theta2) % (2 * d)
               for r in range(q)]
        if returns:
            require((-H * s) % 1 <= F(1, m * m))
        menu = {r for r, z in enumerate(seq) if z < 2 * step}
        require(len(menu) <= q * h + 1 and len(menu) < q)
        menus.append(menu)
        if returns:
            wide = {r for r, z in enumerate(seq)
                    if (F(z, 2 * d) + pad) % 1 < h + 2 * pad}
            require(len(wide) <= q * (h + 2 * pad) + 1 and len(wide) < q)
            large.append(wide)

    hits = set()
    for i, (s, menu) in enumerate(zip(slopes, menus)):
        q = s.denominator
        for n in range(L):
            if n % q in menu:
                if returns:
                    require(all((n + j * H) % q in large[i] for j in range(s_count)))
                hits.add(n)
    require(len(hits) == best)
    dsmall = prod(1 - F(len(menu), s.denominator) for s, menu in zip(slopes, menus))
    # A final prime above L^3 uses at most L-best residues. Here 2.718 < exp(1).
    require(dsmall * (1 - F(L - best, L**3)) * F(2718, 1000) > 1)
    if L == 3072:
        require(F(theta2, 2 * d) == F(81337, 181365))
        require(list(map(len, menus)) == [27, 29, 31])
        require(dsmall == F(473304, 1221191))
        require(dsmall * (1 - F(750, 3072**3)) > F(387, 1000))
    return L, best, sum(map(len, menus))


@lru_cache(maxsize=None)
def profile(t):
    # Slopes 1 and 1/2 until t=1/2 and t=3/2 respectively, then constant.
    return min(t, F(1, 4) + t / 2, F(1))


@lru_cache(maxsize=None)
def envelope(z):
    return max(0, 1 - 2 * z, F(2, 3) * (1 - z))


def endpoints():
    rng = Random(107)
    slopes_cost = F(1, 2) + F(1, 4)
    checks = singles = 0
    for L in range(1, 101):
        for S in (F(3, 2), F(5), F(27, 4), F(35)):
            strikes = [0] * L
            charges = [F(0)] * L
            total = debt = F(0)
            for q in (2, 3, 5, 7, 11, 13, 17, 107):
                r = L % q
                menu = rng.sample(range(q), rng.randrange(q))
                lam = profile(q / S) / (q / S)
                total += len(menu) * lam
                debt += len(menu) * F(r, q)
                for n in menu:
                    for m in range(n, L, q):
                        strikes[m] += 1
                    if n >= r:
                        debt += 1
                        continue
                    e = L - r + n
                    a = envelope(2 * n / S) / 2
                    b = envelope(2 * (L - 1 - e) / S) / 2
                    require(a + b >= lam - F(r - 1, q))
                    charges[n] += a
                    charges[e] += b
                    singles += (e == n)
            waste = sum(max(0, j - 1) for j in strikes)
            mesh = sum(envelope(2 * n / S) for n in range(L))
            require(total - debt <= sum(charges) <= waste + mesh)
            require(mesh <= 1 + S * slopes_cost / 4)
            checks += 1
    require(singles > 0)
    return checks, singles


def main():
    require(sum(F(1, j) for j in range(1, 1001)) > F(7485, 1000))
    series = term = F(1)
    for j in range(1, 33):
        term *= F(7485, 1000 * j)
        series += term
    require(F(32 * 1001, 9) < F(1189, 1000)**4 * series)
    s = aligned(6, [101, 107, 113])
    require([b.numerator for b in s] == [84, 89, 94])
    print("Separating arcs and repeated strikes", scan(s, 640, F(7, 10), F(1), True))
    critical = scan(s, 3072, F(4, 5), F(2, 3))
    require(critical == (3072, 2322, 87))
    print("Critical alignment", critical)
    v = aligned(30, [101, 131, 191])
    print("A second primorial", scan(v, 1200, F(73, 100), F(1)))
    print("Endpoint tests and coincident first/last charges", endpoints())


if __name__ == "__main__":
    main()
