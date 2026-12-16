"""Independent finite checks for Chapter 26 VI–IX. Standard library only.

Run with assertions enabled. Use a common fixed-point grid and round outwards.
Search by intersecting the possible tangent denominators, without sorting digits.
Only the final section uses formal sequences in place of observations.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt, prod

S = 10**26


class Box:
    def __init__(self, lo, hi=None):
        if hi is None:
            v = Q(lo)*S
            lo, hi = v//1, -(-v//1)
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, b):
        b = asbox(b)
        return Box(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, b):
        return self + (-asbox(b))

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, b):
        b = asbox(b)
        t = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Box(min(t)//S, -(-max(t)//S))

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = asbox(b)
        assert b.lo > 0
        return self*Box(S*S//b.hi, -(-S*S//b.lo))

    def __rtruediv__(self, b):
        return asbox(b)/self

    def rounded(self, s):
        v = (self-Q(s))*2*10**len(s.split('.')[1])
        assert -S < v.lo <= v.hi < S, (s, self.lo, self.hi)


def asbox(t):
    return t if isinstance(t, Box) else Box(t)


def unit(x):
    """For 1 <= x <= 2 the positive series has tail < 10**-26."""
    assert 1 <= x <= 2
    z = Box((x-1)/(x+1))
    w = z*z
    total = Box(0)
    for k in reversed(range(30)):
        total = Box(Q(2, 2*k+1)) + w*total
    assert 2*9*S < 8*61*3**61
    return z*total + Box(0, 1)


LOG2 = unit(Q(2))


@lru_cache(None)
def logq(t):
    x = Q(t)
    assert x > 0
    e = x.numerator.bit_length()-x.denominator.bit_length()
    x /= Q(2)**e
    if x < 1:
        x *= 2
        e -= 1
    return unit(x)+LOG2*e


def log(t):
    if not isinstance(t, Box):
        return logq(t)
    return Box(logq(Q(t.lo, S)).lo, logq(Q(t.hi, S)).hi)


def primes(k):
    return [q for q in range(2, k+1) if all(q % i for i in range(2, isqrt(q)+1))]


def euler():
    # The correction H_n - log n - 1/(2n) increases to gamma.
    # Its increments are trapezoid errors on [k,k+1], bounded by 1/(6 k^3)
    # using the second derivative of 1/x. Sum by integration from n-1.
    n = 10**6
    s = sum(S//j for j in range(1, n+1))
    g = Box(s, s+n)-log(n)-Q(1, 2*n)+Box(0, -(-S//(12*(n-1)**2)))
    g.rounded('0.57721566490')
    return g


def candidates(p, gamma):
    qs = primes(p)
    P = prod(qs)
    theta = log(P)
    D0, top = theta*log(theta), theta*theta*log(theta*theta)
    unit_mass = Q(prod(q-1 for q in qs), P)
    E = -log(unit_mass)-gamma-log(log(theta))

    @lru_cache(None)
    def inverse(q, j):
        den = (q**(j+1)-q)//(q-1)
        return log(q)/logq(Q(den+1, den))

    def visit(i, lo, hi, n, sig):
        if i == len(qs):
            s = log(n)
            D = s*log(s)
            if D.hi < lo.lo or D.lo > hi.hi:
                return
            assert lo.hi < D.lo <= D.hi < hi.lo
            R = Q(sig, n)
            T = -log(R*unit_mass)
            B = log(log(s))-log(log(theta))
            gap = gamma-log(R)+log(log(s))
            err = T+B-E-gap
            assert err.lo <= 0 <= err.hi and err.hi-err.lo < 2*10**13
            yield n//P, T+B, gap
            return
        q = qs[i]
        j = 1
        # At height j, the next inverse rate bounds D from above.
        while lo.lo < hi.hi:
            t = inverse(q, j+1)
            if lo.lo < t.hi:
                yield from visit(i+1, lo, Box(min(hi.lo, t.lo), min(hi.hi, t.hi)),
                                 n*q**j, sig*((q**(j+1)-1)//(q-1)))
            lo = Box(max(lo.lo, t.lo), max(lo.hi, t.hi))
            j += 1

    rows = sorted(visit(0, D0, top, 1, 1))
    m, C, gap = min(rows, key=lambda a: a[1].lo)
    assert all(C.hi < b.lo for a, b, _ in rows if a != m)
    assert gap.lo > 0
    if p == 13:
        gap.rounded('0.027324')
        C.rounded('0.254166')
        E.rounded('0.226842')
    if p == 101:
        root = isqrt(101*S*S)
        (gap*log(p)*Box(root, root+1)).rounded('0.776044')
        linear = 1
        for q in qs:
            j = 2
            while inverse(q, j).hi < D0.lo:
                linear *= q
                j += 1
            assert inverse(q, j).lo > D0.hi
        assert linear == 6652800 and m == linear*39
    return m, rows


def band():
    # Rebuild the square counts by marking composites in one sieve.
    m = 7
    end = m*m
    sieve = bytearray([1])*(end*end+1)
    for r in range(2, end+1):
        for j in range(r*r, len(sieve), r):
            sieve[j] = 0
    A = {k: sum(sieve[k*k+1:(k+1)**2+1]) for k in range(2, end)}
    assert A[7] == 3 and sum(A[k] for k in range(7, 14)) == 29
    assert sum(A[k] for k in range(14, 28)) == 93
    z = {k: Q((2*k+1)**2, 4) for k in A}
    d = {k: 2*k+1-A[k]*log(z[k]) for k in A}

    def a(t):
        return 1/(log(t)*t)

    def K(k):
        return k*log(k*k)

    def F(i, j):
        # Integrate the difference of the two staircases cell by cell.
        D = 4-log(6)+sum(d[k] for k in range(2, i))
        val = 0
        for k in range(i, j):
            val += D*(a(k*k)-a(z[k]))
            D += d[k]
            val += D*(a(z[k])-a((k+1)**2))
        return K(i)*val

    b, c = F(7, 14), F(14, 28)
    b.rounded('1.377310')
    c.rounded('1.423859')
    F(7, 49).rounded('2.072698')
    l, h, r = a(49), a(196), a(784)
    v = K(14)*(h-r)/(K(7)*(l-h))
    direct = K(14)*sum(d[k]*((h-r)*(l-a(z[k]))/(l-h) if k < 14 else a(z[k])-r)
                       for k in range(7, 28))
    err = direct-(c-v*b)
    assert err.lo <= 0 <= err.hi and err.hi-err.lo < 10**10
    direct.rounded('0.746736')


def inversion():
    count = 0
    for N in range(65):
        r = 2**(N+1)
        scale = r+Q(1, r)
        weights = {}
        for j in range(-N, N+1):
            t = 2**(N+1-abs(j))
            weights[j] = Q(4, 3)*(t-Q(1, t))/scale
        assert weights[N] == 2/scale
        assert sum(weights.values()) == 4*(1-weights[N])
        # Each basis vector checks one coefficient of the entire finite map.
        for j in range(-N-1, N+2):
            c = 5*weights.get(j, 0)-2*(weights.get(j-1, 0)+weights.get(j+1, 0))
            expected = 4*(j == 0)-2*weights[N]*(abs(j) == N+1)
            assert c == expected
            count += 1
        if N == 10:
            assert weights[N]*Q(46192, 10**6) < Q(46, 10**6)
    return count


if __name__ == '__main__':
    assert __debug__
    g = euler()
    out = {p: candidates(p, g) for p in (13, 29, 31, 97, 101)}
    assert [v[0] for v in out.values()] == [24, 1440, 10080, 259459200, 259459200]
    for p, bounds in [(29, ('0.158212247', '0.158927239')),
                      (97, ('0.069767116', '0.069736863'))]:
        rows = out[p][1]
        assert len(rows) == 2
        for (_, cost, _), v in zip(rows, bounds):
            assert -S < ((cost-Q(v))*10**9).lo <= ((cost-Q(v))*10**9).hi < S
    band()
    print('PASS CH26 VI–IX | five tangent searches, two band formulas,',
          inversion(), 'inverse coefficients at radii 0 through 64')
