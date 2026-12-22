"""Independent finite tests of the parent imbalance and the five tests at 45.

The ACV samples are finite lists of births with each entire V ray summed
geometrically. An absent horizontal child in this restricted model makes
the parent's ratio d, even if the full tree admits a horizontal move there.
Only parents whose optional child was retained use the full two-child ratio.
All comparisons, including log bounds, use integers or rational arithmetic.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm, prod


SCALE = 10**20


def root_bounds(x, a, b):
    """Enclose x**(a/b) to within 1/SCALE by bracketing its bth power."""
    power = F(x)**a * SCALE**b
    lower, upper = 0, SCALE
    while upper**b <= power:
        upper *= 2
    while upper-lower > 1:
        mid = (lower+upper)//2
        if mid**b <= power:
            lower = mid
        else:
            upper = mid
    assert lower**b <= power < upper**b
    return F(lower, SCALE), F(upper, SCALE)


def signs():
    # Except at the root, positive C candidates have y >= 7.
    assert F(1, 4)**9 < F(211, 1000)**8
    assert F(11, 14)**9 < F(763, 1000)**8
    # Compare the direct sum of powered child ratios against the exact
    # algebraic threshold, using disjoint rational intervals for both.
    count = 0
    for a, b, last in ((101, 100, 43), (33, 32, 13), (17, 16, 7),
                       (11, 10, 0), (9, 8, 0), (3, 2, 0), (2, 1, 0)):
        dlo, dhi = root_bounds(F(1, 4), a, b)
        base_lo = root_bounds(1-dhi, b, a)[0]
        base_hi = root_bounds(1-dlo, b, a)[1]
        assert 4*base_lo > 3
        cutoff_lo = 1/(4*base_hi-3)
        cutoff_hi = 1/(4*base_lo-3)
        extra = []
        for y in range(1, 302, 2):
            # Weight uses Z(y)=3y+1. Include the root as its own parent.
            if y == 1:
                child = y
            elif y % 3 == 2:
                child = (2*y-1)//3
            elif y % 3 == 1:
                child = (4*y-1)//3
            else:
                child = None
            if child is None:
                lo = hi = F(0)
            else:
                lo, hi = root_bounds(F(3*y+1, 3*child+1), a, b)
            assert hi+dhi < 1 or lo+dlo > 1
            if y > 1 and y % 3 == 1:
                assert y < cutoff_lo or y > cutoff_hi
                if lo+dlo > 1:
                    extra.append(y)
            assert (lo+dlo > 1) == (y == 1 or y % 3 == 2 or
                                    (y % 3 == 1 and y < cutoff_lo))
            count += 1
        assert cutoff_hi < 301
        assert extra == list(range(7, last+1, 6))
    path = (1, 5, 3, 13, 17, 11, 7)
    assert all(parent(y) == x for x, y in zip(path, path[1:]))
    assert F(1, 16)+F(8, 5)**2 == F(1049, 400)
    assert F(1, 16)+F(11, 14)**2 == F(1, 16)+F(121, 196)
    return count


@lru_cache(maxsize=None)
def small_log(x):
    """Enclose log x for 1 <= x <= 2 by integrated geometric series."""
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    # Round t down before expansion. The derivative of 2 atanh t is < 3.
    m = (SCALE*t.numerator)//t.denominator
    z = F(m, SCALE)
    lo = sum(2*z**k/k for k in range(1, 34, 2))
    tail = 2*z**35/(35*(1-z*z))
    return (lo*SCALE).__floor__(), ((lo+tail)*SCALE).__ceil__()+3


@lru_cache(maxsize=None)
def ln(x):
    """Integer lower and upper bounds on SCALE times the natural log."""
    x = F(x)
    assert x > 0
    if x < 1:
        lo, hi = ln(1/x)
        return -hi, -lo
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    a, b = small_log(x/2**k)
    c, d = small_log(F(2))
    return a+k*c, b+k*d


def combine(*terms):
    # Sparse linear combinations of logarithms. A zero table verifies
    # cancellation exactly, independently of any numerical log enclosure.
    out = defaultdict(F)
    for multiplier, form in terms:
        for x, weight in form.items():
            if x != 1:
                out[x] += multiplier*weight
    return {x: w for x, w in out.items() if w}


def entropy(p):
    assert sum(p) == 1 and min(p) >= 0
    out = defaultdict(F)
    for x in p:
        if x:
            out[x] -= x
    return dict(out)


def divergence(p, q):
    assert sum(p) == sum(q) == 1
    out = defaultdict(F)
    for x, y in zip(p, q):
        if x:
            assert x > 0 and y > 0
            out[x] += x
            out[y] -= x
    return dict(out)


def enclosure(form):
    low = high = F(0)
    for x, c in form.items():
        a, b = ln(x)
        low += min(c*a, c*b)
        high += max(c*a, c*b)
    return low/SCALE, high/SCALE


def check_mixture(d, mu, rho, gap):
    nu = [d*x+(1-d)*y for x, y in zip(mu, rho)]
    assert sum(nu) == sum(mu) == sum(rho) == 1
    delta = sum(abs(x-y) for x, y in zip(nu, mu))/2
    event = [i for i in range(len(nu)) if nu[i] > mu[i]]
    a, b, c = [sum(v[i] for i in event) for v in (mu, nu, rho)]
    assert delta > 0 and b == a+delta and c == a+delta/(1-d)
    assert (b+1-a)/2 == (1+delta)/2
    kl = combine((d, divergence(mu, nu)), (1-d, divergence(rho, nu)))
    assert kl == gap
    jlo, jhi = enclosure(gap)
    projected = combine((d, divergence((a, 1-a), (b, 1-b))),
                        (1-d, divergence((c, 1-c), (b, 1-b))))
    plo, phi = enclosure(projected)
    square = 2*d*(a-b)**2+2*(1-d)*(c-b)**2
    assert square == 2*d*delta**2/(1-d)
    assert jhi-jlo < F(1, 10**14)
    assert jlo > phi >= plo > square
    return delta


def parent(y):
    if y % 8 == 5:
        return (y-1)//4
    if y % 8 == 1:
        return (3*y+1)//4
    return (3*y+1)//2


def ancestors(births, d, zsum, w):
    # Endpoints with at least t terminal Vs push to exactly d**t times
    # the original law. Accumulate all other contributions individually.
    lengths = {1: 0}
    for x in births:
        y = x
        length = 0
        while y != 1:
            y = parent(y)
            length += 1
        lengths[x] = length

    def tail(j):
        return sum(w(x)*d**max(0, j-lengths[x]) for x in births)/zsum

    for t in (2, 3, 5):
        q = d**t
        extra = defaultdict(F)
        reached_depth = {}
        for x in births:
            v = x
            for j in range(t):
                y = v
                for _ in range(t):
                    y = parent(y)
                extra[y] += (1-d)*w(v)/zsum
                height = max(0, lengths[x]+j-t)
                assert reached_depth.setdefault(y, height) == height
                v = 4*v+1
        mu = [(1-d)*w(y)/zsum for y in extra]
        mu.append(1-sum(mu))
        rho = [extra[y]/(1-q) for y in extra]+[F(0)]
        nu = [q*x+(1-q)*y for x, y in zip(mu, rho)]
        gap = combine((1, entropy(nu)), (-q, entropy(mu)), (q-1, entropy(rho)))
        delta = check_mixture(q, mu, rho, gap)
        assert tail(1)-tail(t+1) <= delta <= tail(1)
        for j in range(1, t+3):
            moved = q*tail(j)+sum(extra[y] for y in extra if reached_depth[y] >= j)
            assert moved == tail(j+t)


def geometric_rays(depth, s):
    # The dictionary is birth -> parent. Its keys have no terminal V.
    births = {1: 1}
    layer = [1]
    d = F(1, 4**s)
    for _ in range(depth):
        children = []
        for v in layer:
            y = v
            for _ in range(3):
                if y > 1 and y % 3:
                    z = ((2 if y % 3 == 2 else 4)*y-1)//3
                    assert z not in births and z % 8 != 5
                    births[z] = y
                    children.append(z)
                y = 4*y+1
        layer = children
    assert len(set(births.values())) == len(births)

    def w(y):
        return F(1, (3*y+1)**s)

    zsum = sum(w(x) for x in births)
    # Each retained birth starts a whole geometric V ray with mass w/zsum.
    # Group all parents lacking a retained non-V child into one final atom.
    mu = [(1-d)*w(y)/zsum for y in births.values()]
    mu.append(1-sum(mu))
    rho = [w(x)/zsum for x in births]+[F(0)]
    nu = [d*x+(1-d)*y for x, y in zip(mu, rho)]
    for i, (x, y) in enumerate(births.items()):
        assert nu[i] == (1-d)*(w(4*y+1)+w(x))/zsum
        assert (nu[i] > mu[i]) == (y == 1 or y % 3 == 2)
    assert nu[-1] == d*mu[-1] > 0

    # H(mu) = H(birth) + h(d)/(1-d). All within-atom entropy lies
    # in the last atom. The conditional law there is identical under nu.
    bit = entropy([d, 1-d])
    h_mu = combine((1, entropy(rho)), (1/(1-d), bit))
    h_nu = combine((1, entropy(nu)), (d, h_mu), (-d, entropy(mu)))
    gap = combine((1, bit), (-1, h_mu), (1, h_nu))
    check_mixture(d, mu, rho, gap)
    assert enclosure(combine((1, h_mu), (-1, h_nu)))[0] > 0
    if depth == 4 and s == 2:
        ancestors(births, d, zsum, w)
    return len(births)


def valuation(n, q):
    assert n > 0
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def repunit(b, n):
    return sum(b**i for i in range(n))


def forest():
    # MF.THM001: enumerate returns by modular multiplication and addition.
    n = 45
    expected = {2: (12, 12), 7: (12, 36), 31: (3, 45), 127: (4, 36)}
    for b, (h_power, h_sum) in expected.items():
        power, series = 1, 0
        for i in range(1, 361):
            series = (series+power) % n
            power = power*b % n
            assert (power == 1) == (i % h_power == 0)
            assert (series == 0) == (i % h_sum == 0)
    assert 2**12-1 == 91*n
    assert lcm(*(h for _, h in expected.values())) == 180
    assert [i for i in range(1, 361) if all(repunit(b, i) % n == 0
                                            for b in expected)] == [180, 360]
    # MF.PROP001: the coprimality rule and its failed edge.
    primes = (7, 31, 127)
    for ell, child in zip((3, 5, 7), primes):
        assert child == repunit(2, ell) and gcd(child, n) == 1
        assert child % (2*ell) == 1
        assert min(i for i in range(1, ell+1) if pow(2, i, child) == 1) == ell
    assert repunit(7, 3) == 57 and gcd(57, n) == 3 and n % 57 != 0
    exclusions = {2: [], 7: [3], 31: [3, 5], 127: [3]}
    for b in expected:
        failed = [ell for ell in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
                  if gcd(repunit(b, ell), n) != 1]
        assert failed == exclusions[b]
    # MF.PROP002: actual valuation totals versus the target.
    sigma = sum(j for j in range(1, n+1) if n % j == 0)
    assert sigma == repunit(3, 3)*repunit(5, 2) == 78
    assert sigma-2*n == -12
    assert [(valuation(sigma, q), valuation(2*n, q)) for q in (2, 3, 5, 13)] == [
        (1, 1), (1, 2), (0, 1), (1, 0)]
    assert 5 % 4 == 1 and valuation(6, 2)+valuation(2, 2)-1 == 1
    # MF.LEM002: entire truncated distributions, including overflow.
    law = {}
    for q, length in ((3, 2), (5, 3)):
        cut = valuation(2*n, q)+1
        law[q] = Counter(min(cut, valuation(repunit(x, length), q))
                         for x in range(1, q**cut) if x % q)
    assert law[3] == {0: 9, 1: 6, 2: 2, 3: 1}
    assert law[5] == {0: 20}
    assert F(law[3][2], sum(law[3].values())) == F(1, 9)
    assert F(law[5][1], sum(law[5].values())) == 0
    assert [x for x in range(1, 27) if x % 3 and valuation(1+x, 3) == 2] == [8, 17]
    assert [x for x in range(1, 81) if x % 3 and (13*(1+pow(x, -1, 81))-18) % 81 == 0] == [35]
    # MF.EX001: count pairs directly with the uncancelled divisor residual.
    passing = []
    for r in primes:
        hits = 0
        for x in range(1, r):
            for y in range(1, r):
                residual = repunit(x, 2)*repunit(y, 3)-2*x*y*y
                hits += residual % r == 0
                if (x, y) == (5, 3):
                    assert residual == -12 and residual % r
        passing.append(hits)
    assert passing == [4, 26, 124]
    densities = [F(h, (r-1)**2) for r, h in zip(primes, passing)]
    mass = prod(densities)
    assert mass == F(403, 16074450)
    assert F(1475, 10000) < sum(densities) < F(1485, 10000)
    assert F(2852, 1000) < 3-sum(densities) < F(2853, 1000)
    # A two-sided price in bits, by powering positive rational numbers.
    assert 2**15283 < (1/mass)**1000 < 2**15284
    return passing


if __name__ == "__main__":
    print("Pointwise parent tests", signs())
    print("Geometric births per sample",
          [geometric_rays(k, s) for s in (2, 3) for k in range(1, 6)])
    print("Passing forest pairs", forest())
