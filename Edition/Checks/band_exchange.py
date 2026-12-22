"""Exact checks for the eight prime counts in BAND.EX001 and the signed
extensions in HARM.THM009 and Edition/Review/BandFinoga.md.

All interval endpoints are integers or rational numbers. The permutation
law is a reference on the fixed multiset of counts. The checks make no
assumption about the distribution of primes in other intervals.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import ceil, floor, isqrt


def short_log(y):
    """Enclose log(y) for 1 <= y <= 2 by a positive series and its tail."""
    assert 1 <= y <= 2
    u = F(y-1, y+1)
    low = 2*sum(u**(2*i+1)/(2*i+1) for i in range(16))
    return low, low + 2*u**33/(33*(1-u*u))


def log_bounds(x):
    power = 0
    assert x >= 1
    while x >= 2:
        x = F(x, 2)
        power += 1
    return tuple(a + power*b for a, b in zip(short_log(x), short_log(2)))


def point(x):
    return F(x), F(x)


def difference(a, b):
    return a[0]-b[1], a[1]-b[0]


def multiply(a, b):
    assert a[0] >= 0 and b[0] >= 0
    return a[0]*b[0], a[1]*b[1]


def divide(a, b):
    assert a[0] >= 0 and b[0] > 0
    return a[0]/b[1], a[1]/b[0]


def add_all(intervals):
    return tuple(map(sum, zip(*intervals)))


def a(x):
    return divide(point(1), multiply(point(x), log_bounds(x)))


def triangle(s, n, t):
    """Return V and b such that the band reading is V minus b dot N."""
    left, peak, right = (a(i*i) for i in (s, n, t))
    slope = divide(difference(peak, right), difference(left, peak))
    scale = multiply(point(n), log_bounds(n*n))
    lengths, coefficients = [], []
    for k in range(s, t):
        z = F(2*k+1, 2)**2
        hat = multiply(slope, difference(left, a(z))) if k < n else difference(a(z), right)
        weight = multiply(scale, hat)
        lengths.append(multiply(weight, point(2*k+1)))
        coefficients.append(multiply(weight, log_bounds(z)))
    return add_all(lengths), coefficients


def outward(bounds, scale):
    return floor(scale*bounds[0]), ceil(scale*bounds[1])


def reading(v, b, counts):
    assert len(b) == len(counts) and min(counts) >= 0
    debit = add_all((x*low, x*high) for x, (low, high) in zip(counts, b))
    return difference(v, debit)


def magnitude(bounds):
    low, high = bounds
    assert low <= high and (low > 0 or high < 0)
    return (low, high) if low > 0 else (-high, -low)


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x)+1))


def exchange():
    s, n, t = 14, 18, 22
    counts = tuple(sum(prime(x) for x in range(k*k+1, (k+1)**2+1)) for k in range(s, t))
    assert counts == (4, 6, 7, 5, 6, 6, 7, 7)
    swapped = list(counts)
    i, j = 17-s, 21-s
    swapped[i], swapped[j] = swapped[j], swapped[i]
    orbit = set(permutations(counts))
    size = len(orbit)
    assert size == 1120
    assert all(sum(x) == 48 for x in orbit)
    for i in range(8):
        assert sum(x[i] for x in orbit) == 6*size
        assert sum((x[i]-6)**2 for x in orbit) == size
        for j in range(i):
            assert 7*sum((x[i]-6)*(x[j]-6) for x in orbit) == -size
    # The same mean and covariance at nine positions would force negative variance.
    assert 9 - F(9*8, 7) < 0

    value, weights = triangle(s, n, t)
    # First reproduce the 12-place integer certificate in the review.
    v = outward(value, 10**12)
    b = [outward(w, 10**12) for w in weights]
    floors = [2993830894175, 19863277107, 54574813892, 83872537436, 108917446237,
              101092378102, 67048179760, 37523991998, 11714588990]
    assert [v] + b == [(x, x+1) for x in floors]
    coarse = [reading(v, b, x) for x in orbit]
    assert all(high-low == 49 for low, high in coarse)
    assert max(high for low, high in coarse if high < 0) == -228836974
    assert min(low for low, high in coarse if low > 0) == 298144419
    assert sum(high < 0 for low, high in coarse) == 246
    assert sum(low > 0 for low, high in coarse) == 874

    # Retain three further places to certify rounding of the displayed readings.
    scale = 10**15
    v = outward(value, scale)
    b = [outward(w, scale) for w in weights]
    physical = reading(v, b, counts)
    changed = reading(v, b, swapped)
    assert physical == (101720495046144, 101720495046194)
    assert changed == (-92685219446506, -92685219446456)
    bands = [reading(v, b, x) for x in orbit]
    magnitudes = [magnitude(interval) for interval in bands]
    closest = tuple(map(min, zip(*magnitudes)))
    assert closest == (228836997257, 228836997307)
    negatives = sum(high < 0 for low, high in bands)
    assert negatives == 246

    # Compare the direct variance with the covariance formula
    # Var(T) = sum_{i < j} (b_i - b_j)^2 / 7.
    totals = add_all(bands)
    assert totals[0] > 0
    mean = totals[0]//size, -(-totals[1]//size)
    assert mean == (86187613020564, 86187613020614)
    second = add_all((x*x, y*y) for x, y in magnitudes)
    num = difference(tuple(size*x for x in second), tuple(x*x for x in totals))
    direct = num[0]//(scale*size**2), -(-num[1]//(scale*size**2))
    gaps = [magnitude(difference(x, y)) for x, y in combinations(b, 2)]
    squares = add_all((x*x, y*y) for x, y in gaps)
    variance = squares[0]//(7*scale), -(-squares[1]//(7*scale))
    assert direct == (10486243068453, 10486243068474)
    assert variance == (10486243068462, 10486243068464)
    assert direct[0] <= variance[0] <= variance[1] <= direct[1]
    print('PASS band permutations', size, 'negative', negatives, 'positive', size-negatives)
    print('Bounds in units of 10^-15 for the physical and swapped readings', physical, changed)
    print('Minimum absolute reading, mean and variance in the same units', closest, mean, variance)


def witness(k, z):
    """Signed weights indexed by the number of zeros, a quadratic in [0,1]
    written as an integer numerator and denominator, and the proposed cost.
    """
    v, r = k*z, (k+1)//2
    if v <= 1:
        return {0: 1-v, 1: v}, lambda i: 0, 1, F(0)
    if v >= F(k*r, k+r-1):
        mass = (k-1)*v/(r*(k-r))
        last = (v-r*mass)/k
        assert last <= 0 and 1-mass-last <= 0 and mass >= 1
        den = r*(k-r)
        return {0: 1-mass-last, r: mass, k: last}, lambda i: den-i*(k-i), den, mass-1

    # The middle branch lies between adjacent knots c_j = jk/(k+j-1).
    j = next(j for j in range(1, r) if F(j*k, k+j-1) <= v <= F((j+1)*k, k+j))
    first = ((j+1)*k-(k+j)*v)/(k-j)
    second = ((k+j-1)*v-k*j)/(k-j-1)
    den = (k-j)*(k-j-1)
    cost = j*(2*v-j-1)/den
    assert first >= 0 and second >= 0 and cost >= 0
    return {j: first, j+1: second, k: -cost}, lambda i: (i-j)*(i-j-1), den, cost


def verify_extension(k, z):
    v, b = k*z, 1-2*z
    weights, numerator, den, cost = witness(k, z)
    assert all(0 <= i <= k for i in weights)
    assert sum(weights.values()) == 1
    assert sum(i*x for i, x in weights.items()) == v == sum(i*i*x for i, x in weights.items())
    assert sum(max(0, -x) for x in weights.values()) == cost
    # A quadratic f has fixed expectation f(0) + v*(f(1)-f(0)) for
    # every law with these moments. If that is -cost it proves optimality.
    values = [numerator(i) for i in range(k+1)]
    assert den > 0 and min(values) >= 0 and max(values) <= den
    assert len({c-2*y+x for x, y, c in zip(values, values[1:], values[2:])}) == 1
    assert values[0] + v*(values[1]-values[0]) == -cost*den
    assert (cost == 0) == (v <= 1)
    if k == 3:
        assert cost == max(0, (1-3*b)/2)
    if k == 4:
        assert cost == max(0, (1-3*b)/2, (1-2*b)/3)
    infinite = 1-2*b if b <= F(1, 3) else z*z/b
    assert cost <= infinite
    return cost


def extensions():
    cases, by_z = 0, {}
    tie = F(103, 311)
    for k in range(2, 101):
        grid = {F(i, 192) for i in range(97)} | {tie}
        grid.update(F(j, k+j-1) for j in range(1, (k+1)//2+1))
        previous = None
        for z in sorted(grid):
            cost = verify_extension(k, z)
            assert previous is None or cost > previous or cost == previous == 0
            assert cost >= by_z.get(z, 0)
            previous = by_z[z] = cost
            cases += 1
        if k in (3, 4):
            assert by_z[tie] == (0 if k == 3 else F(101, 933))
    assert cases == 12033
    print('PASS finite signed extensions and quadratic witnesses', cases, 'lengths 2 through 100')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    exchange()
    extensions()
