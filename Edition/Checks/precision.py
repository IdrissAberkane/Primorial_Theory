"""Exact finite checks for the integer-precision argument on full Legendre rows."""
from collections import Counter
from fractions import Fraction as F
from math import comb, isqrt

R = [1, -3, 5, -6, 5, -3, 1]
AT_37 = [0, 0, 7, 40, 106, 205, 311, 270, 228, 104, 49, 10, 2]


def multiply(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def arc():
    # z^-3 R(z) = (u-1)(u+1)u, u = z+z^-1-1.
    assert multiply(multiply(multiply([1, -1], [1, -1]), [1, 0, 1]), [1, -1, 1]) == R
    assert multiply(multiply([1, -2, 1], [1, 0, 1]), [1, -1, 1]) == R
    # On a unit semicircle with nonnegative real part, -1 <= u <= 1.
    # (1-3u^2)^2*(4-3u^2) = 4-27u^2*(1-u^2)^2.
    assert multiply(multiply([1, -3], [1, -3]), [4, -3]) == [4, -27, 54, -27]
    assert F(4, 27) < F(2, 5)**2
    slope = sum(i*abs(a) for i, a in enumerate(R)) * F(257, 256)**5
    assert slope < 80 and F(2, 5)+F(80, 256) < F(3, 4)
    for i in range(-20, 21):
        # z=(1+ib)/(1-ib) covers a rational grid of the semicircle.
        b = F(i, 20)
        u = 2*(1-b*b)/(1+b*b)-1
        assert abs(u*(1-u*u)) < F(2, 5)


def cost(k, h):
    return F(comb(2*k, 2*h), comb(k, h))


def chebyshev(k):
    # Coefficients in ordinary powers of t of T_k(2t-1).
    left, right = [1], [-1, 2]
    for _ in range(k):
        new = multiply([-2, 4], right)
        for i, a in enumerate(left):
            new[i] -= a
        left, right = right, new
    return left


def stencil(n, a, h):
    return sum(c*n[h+j] for j, c in enumerate(a))


def extract(n, h, a):
    """Fourier extraction using the constant coefficient of a Laurent polynomial."""
    k = len(n)-1
    rho = F(h, k-h)
    v = [cost(k, i)*rho**i for i in range(k+1)]
    assert v[h] == max(v)
    g = [(-1)**i * n[i] * v[i] for i in range(k+1)]
    q, beta_ratio = [], F(1)
    for j, c in enumerate(a):
        # Consecutive beta integrals, including the radial factor rho^-1.
        assert beta_ratio == v[h]/v[h+j]
        q.append((-1)**j*c*beta_ratio)
        if j+1 < len(a):
            beta_ratio *= F(2*(h+j)+1, 2*(k-h-j)-1)/rho
    # Multiplication by z^degree converts q(1/z) to a polynomial.
    value = (-1)**h * multiply(g, q[::-1])[h+len(a)-1] / v[h]
    assert value == stencil(n, a, h)
    return value


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(r+1, len(a)):
            q = a[i][j]/a[r][j]
            a[i] = [x-q*y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def recurrence():
    # This synthetic integer sequence satisfies the exact order-six recurrence.
    n = [10+j + (1, -1, -1, 1)[j%4] + (1, 1, 0, -1, -1, 0)[j%6] for j in range(63)]
    assert all(stencil(n, R, h) == 0 for h in range(len(n)-len(R)+1))
    s, h = 25, 31
    for a in (R, multiply(R, R)):
        assert extract(n, h, a) == 0
    matrix = [[n[h+i-j] for j in range(s)] for i in range(s)]
    assert rank(matrix) == len(R)-1
    assert sum(matrix[i][i] for i in range(s)) == s*n[h] <= (len(R)-1)*sum(n)


def menus():
    primes = [q for q in range(2, 200) if all(q % j for j in range(2, isqrt(q)+1))]
    total = 0
    for k, p in enumerate(primes, start=1):
        ps = primes[:k]
        hist = Counter(sum(2*(y % q) < q for q in ps) for y in range(p+1, p*p+1))
        n = [hist[h] for h in range(k+1)]
        assert sum(n) == p*p-p
        total += sum(n)

        # Count yeses independently by complete turns and the final remainder.
        def yes(stop, q):
            cycles, rem = divmod(stop+1, q)
            return cycles*((q+1)//2)+min(rem, (q+1)//2)
        assert sum(i*c for i, c in enumerate(n)) == sum(yes(p*p, q)-yes(p, q) for q in ps)

        if k >= 12:
            extract(n, k//2-3, R)
        if k >= 24:
            extract(n, k//2-6, multiply(R, R))

        if p == 37:
            assert n == AT_37 and sum(n) == 1332 and k == 12
            assert extract(n, 3, R) == -349
            # The signed cost lower bound is independent of the stencil.
            f = chebyshev(k)
            coeffs = [sum(a*F(comb(h, j), comb(k, j)) for j, a in enumerate(f))
                      for h in range(k+1)]
            assert coeffs == [(-1)**(k-h)*cost(k, h) for h in range(k+1)]
            price = sum(a*b for a, b in zip(n, coeffs))/sum(n)
            assert price == F(414845, 3663) and price > 113
    print('PASS | semicircle, beta extraction, rank six,', len(primes),
          'Legendre intervals through', primes[-1], 'and', total, 'rows')


if __name__ == '__main__':
    arc()
    recurrence()
    menus()
