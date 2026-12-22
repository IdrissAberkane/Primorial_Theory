"""Independent finite comparisons for Chapter 11.

Only Python integers and Fractions enter the certificates. The physical
histograms use a literal wait rectangle, then an analytic majorant for its
complement. The suffix test computes all residue multiplicities at small
depth. The separate large-depth estimates use a proved combinatorial bound.
Run with python3 -B ch11.py and assertions enabled. Add --rows15 to
include the slower physical determinants for the fourteenth and fifteenth
V rows. The unweighted census and tail comparisons always run.
"""
from fractions import Fraction as F
from math import comb, isqrt
import sys

SCALE = 10**50


def weight(x):
    """Lower endpoint in units 10^(-50), for s=9/8."""
    ninth = (3*x + 1)**9
    top = SCALE**8
    root = isqrt(isqrt(isqrt(top // ninth)))
    assert root**8 * ninth <= top < (root+1)**8 * ninth
    return root


def fixed_run(x, forbidden=0):
    """All positive prefixes of one forced horizontal direction."""
    mode = x % 3
    if mode == 0 or mode == forbidden:
        return
    while x % 3 == mode:
        x = ((4 if mode == 1 else 2)*x - 1)//3
        yield x, mode


def moments(z, h):
    """Geometric sums of 1, n and n^2 from n=h to infinity."""
    a = z**h/(1-z)
    b = z/(1-z)
    return a, a*(h+b), a*(h*h+2*h*b+b+2*b*b)


def omitted():
    # Enclose logarithms by the odd-power series, and exponentials by
    # a positive Taylor series with the remaining ratios bounded above.
    def ln_bounds(x):
        y = F(x-1, x+1)
        floor = sum(2*y**n/n for n in range(1, 50, 2))
        return floor, floor + 2*y**51/(51*(1-y*y))

    def exp_bounds(y):
        assert 0 < y < 1
        term = floor = F(1)
        for n in range(1, 24):
            term *= y/n
            floor += term
        return floor, floor + term*y/(24-y)

    a, length, r, u, c = map(F, ("0.6309298", "1.2618596", "0.5375003",
                                  "0.3738181", "1.6355728"))
    l2, h2 = ln_bounds(2)
    l3, h3 = ln_bounds(3)
    low, high = l2/h3, h2/l3
    s = F(9, 8)
    assert high < a and 2*a == length
    assert exp_bounds(s*high*h2)[1] < c
    assert exp_bounds(2*s*low**2*l2)[0] * r > 1
    assert exp_bounds(2*s*low*l2)[0] * u > 1

    def bound(h, b):
        d0, d1, d2 = moments(r, h)
        e0, e1, _ = moments(u, b)
        return c*length*((d1+d0)*(a*e0+length*e1) +
                         length**2*(d2+2*d1+d0)*e0)

    one = length*sum(moments(u, 111)[:2])
    two = bound(111, 0) + bound(0, 91)
    assert one < F("1e-44") and two < F("1.729e-25")
    return one, two


def physical_rows():
    # This rectangle uses both waits directly, with no phase-cell expansion.
    x = 1
    counts, sums = [[0]*3 for _ in range(3)], [[0]*3 for _ in range(3)]

    def put(order, y):
        counts[order][y % 3] += 1
        sums[order][y % 3] += weight(y)

    put(0, x)
    for _ in range(1, 111):
        x = 4*x + 1
        for y, mode in fixed_run(x):
            put(1, y)
            z = y
            for wait in range(91):
                for out, _ in fixed_run(z, mode if wait == 0 else 0):
                    put(2, out)
                z = 4*z + 1
    assert list(map(sum, counts)) == [1, 107, 9667]
    loss1, loss2 = omitted()

    def masses(up):
        rho = F(weight(1) + up, SCALE)
        base = [[F(value + up*count, SCALE) for value, count in zip(row, ns)]
                for row, ns in zip(sums, counts)]
        ray = [rho**(1+(b-1) % 3)/(1-rho**3) for b in range(3)]
        one = [ray[b] + base[1][b] + up*loss1 for b in range(3)]
        two = [ray[b] + base[2][b] +
               sum(rho**h * base[1][(b-h) % 3] for h in range(3))/(1-rho**3)
               + up*(loss2 + loss1/(1-rho)) for b in range(3)]
        return [ray, one, two]

    for order, (lo, hi) in enumerate(zip(masses(0), masses(1))):
        def digits(l, h):
            value = int(10**20 * l)
            assert l <= h and value == int(10**20 * h)
            return "0." + str(value).rjust(20, "0")

        total = digits(sum(lo), sum(hi))
        low = [x/sum(hi) for x in lo]
        high = [x/sum(lo) for x in hi]
        tv = digits(sum(max(0, x-F(1, 3)) for x in low),
                    sum(max(0, x-F(1, 3)) for x in high))
        print("PASS | order, total, TV floors at 20 decimals", order, total, tv)


def signed_covariance():
    # A direct stack by exact V count, unrelated to the pairwise coefficient
    # test. Test the seven-V price transition at t=7/5.
    row = [(1, 0)]
    rows = []
    for v in range(8):
        if v:
            incoming, row = row, []
            for x, depth in incoming:
                y = 4*x+1
                while True:
                    row.append((y, depth))
                    assert depth <= 34
                    if y % 3 == 0:
                        break
                    y = ((2 if y % 3 == 2 else 4)*y-1)//3
                    depth += 1
        z = [0, 0]
        kz = [0, 0]
        for x, depth in row:
            p = 7**depth*5**(34-depth)
            lo = p*weight(x)
            for i, t in enumerate((lo, lo+p)):
                z[i] += t
                kz[i] += depth*t
        rows.append((z, kz))

    def moments_at(price, up):
        terms = [(a[up]*price.numerator**v * price.denominator**(7-v),
                  b[up]*price.numerator**v * price.denominator**(7-v), v)
                 for v, (a, b) in enumerate(rows)]
        return (sum(a for a, b, v in terms), sum(b for a, b, v in terms),
                sum(v*a for a, b, v in terms), sum(v*b for a, b, v in terms))

    def sign(price):
        lz, lk, lv, lkv = moments_at(price, 0)
        uz, uk, uv, ukv = moments_at(price, 1)
        if lz*lkv > uk*uv:
            return 1
        if uz*ukv < lk*lv:
            return -1
        raise ArithmeticError("Insufficient precision")

    left, right = F(0), F(10000)
    assert sign(right) < 0
    for _ in range(64):
        mid = (left+right)/2
        if sign(mid) > 0:
            left = mid
        else:
            right = mid
    unit = 10**9
    a = int(unit*left)
    assert sign(F(a, unit)) == 1 and sign(F(a+1, unit)) == -1
    print("PASS | unique crossing at t=7/5, price bracket / 10^9", a, a+1)


def suffix_tables():
    # m[d][x] counts legal words XV*...XV* on each ternary input.
    # A first X is forced. For every choice of following wait, recurse
    # on the remaining X letters. The terminal wait contributes to d too.
    depth_cap, cost_cap = 6, 21
    data = [[int(d == 0)] for d in range(cost_cap+1)]
    checks = 0
    for k in range(1, depth_cap+1):
        q = 3**k
        new = [[0]*q for _ in range(cost_cap+1)]
        for x in range(q):
            a = x % 3
            if not a:
                continue
            y = ((4 if a == 1 else 2)*x-1)//3
            for d0 in range(int(a == 1), cost_cap+1, 2):
                for d in range(d0, cost_cap+1):
                    new[d][x] += data[d-d0][y % (q//3)]
                y = 4*y+1
        data = new
        for d, counts in enumerate(data):
            assert sum(counts) == comb(k+d-1, d)
            assert max(counts) <= comb(k+d//2-1, d//2)
            checks += q
    print("PASS | suffix multiplicities checked", checks)


def pressure():
    """Outward rational bounds for the finite-shift inequalities."""
    for k, s, cutoff, price, floor, total, drift in (
        (7, F(91, 100), 40, F(1, 1250), 1879045, F("1.009"), -4),
        (7, F(95, 100), 40, F(1, 4000), 1931872, F("1.001"), -3),
        (12, F(99, 100), 60, F(7, 2000000), 1986184, F("1.0006"), -5),
        (53, F(999, 1000), 160, F(1, 10**18), 1998614, F("1.0007"), -22),
    ):
        shift = (3**k).bit_length()-1-k
        assert 2**(k+shift) < 3**k < 2**(k+shift+1)
        low, high = F(floor, 10**6), F(floor+1, 10**6)
        assert low**s.denominator < 2**s.numerator < high**s.denominator
        weight_sum = bias = F(0)
        for d in range(cutoff+1):
            j = shift-d
            count = F(comb(k+d-1, d), 3**k)
            limit = comb(k+d//2-1, d//2)
            coefficient = max(0, count-price*limit)
            weights = coefficient * low**j, coefficient * high**j
            weight_sum += min(weights)
            bias += max(j*x for x in weights)
        assert weight_sum > total and bias < drift
        print("PASS | s, depth, TV, total above, drift below",
              s, k, price, total, drift)


def prescribed_endings():
    """Algebraic suffix codes only. No assumption of reaching the test hosts."""
    lifts = 0
    for m in range(1, 11):
        for residue in range(1, 2**m, 2):
            x = residue
            k = exponent = 0
            code = []
            while exponent < m-1:
                if x % 4 == 3:
                    x = (3*x+1)//2
                    code.append("A")
                    k += 1
                    exponent += 1
                elif x % 8 == 1:
                    x = (3*x+1)//4
                    code.append("C")
                    k += 1
                    exponent += 2
                else:
                    x = (x-1)//4
                    code.append("V")
                    exponent += 2
                assert x > 0 and x % 2
            for q in (1, 3, 9, 27):
                targets = set()
                for j in range(q, 2*q):
                    y = x + 2*3**k*j
                    for letter in reversed(code):
                        if letter == "V":
                            y = 4*y+1
                        else:
                            assert y % 3 == (2 if letter == "A" else 1)
                            y = ((2 if letter == "A" else 4)*y-1)//3
                    assert y == residue + 2**(exponent+1)*j
                    assert y % 2**m == residue
                    targets.add(y % q)
                    lifts += 1
                assert len(targets) == q
    print("PASS | simultaneous odd binary and ternary output tests", lifts)


def extended_rows(physical):
    """Preorder traversal. New rows must end by blockage, never by a depth cap."""
    maxima = (0, 1, 5, 9, 12, 21, 31, 34, 40, 46, 53, 57, 64, 70, 81, 87)
    counts = [[0]*(k+1) for k in maxima]
    weights = [[0]*(k+1) for k in maxima]
    power = 2**(8*112)

    def visit(x, v, k):
        while True:
            assert k <= maxima[v]
            counts[v][k] += 1
            if physical:
                weights[v][k] += isqrt(isqrt(isqrt(power//(3*x+1)**9)))
            if v < 15:
                visit(4*x+1, v+1, k)
            if v == 0 or x % 3 == 0:
                break
            x = ((2 if x % 3 == 2 else 4)*x-1)//3
            k += 1

    visit(1, 0, 0)
    assert all(min(row) > 0 for row in counts)
    assert [sum(c) for c in counts[14:]] == [2610430, 7835374]
    assert counts[14][-1] == counts[15][-1] == 1
    tails = 0
    for v in (14, 15):
        a, b = counts[v-1], counts[v]
        for h in range(1, len(b)):
            poly = [0]*(len(a)+len(b)-1)
            for i, ca in enumerate(a):
                for j, cb in enumerate(b):
                    poly[i+j] += ca*cb*((j >= h) - (i >= h))
            assert min(poly) == 0 and max(poly) > 0
            tails += 1
    print("PASS | depth maxima, new tail polynomials", maxima[-2:], tails)
    if not physical:
        return
    pairs = terms = 0
    for b in (14, 15):
        for a in range(b):
            low = [0]*(maxima[a]+maxima[b]+1)
            high = low.copy()
            for i, x in enumerate(weights[a]):
                for j, y in enumerate(weights[b]):
                    u = (j-i)*x*y
                    v = (j-i)*(x+counts[a][i])*(y+counts[b][j])
                    low[i+j] += min(u, v)
                    high[i+j] += max(u, v)
            assert low[0] == high[0] == 0
            for degree in range(1, len(low)):
                if (a, b, degree) == (13, 14, 1):
                    assert low[degree] <= 0 <= high[degree]
                else:
                    assert low[degree] > 0, (a, b, degree)
                terms += 1
            pairs += 1
    print("PASS | new physical pairs, positive-degree terms", pairs, terms)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    physical_rows()
    signed_covariance()
    suffix_tables()
    pressure()
    prescribed_endings()
    extended_rows("--rows15" in sys.argv)
