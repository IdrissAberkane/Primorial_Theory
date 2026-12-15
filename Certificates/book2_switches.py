"""Book II, Chapter 6. Independent checks of timing and physical boundaries.

DIA.L15, GEN.P31, DIA.U03. All comparisons are by integers or fractions.
Physical weights relative to the least Z in one packet are enclosed with
outward rounding. The clipping tests use both endpoints of these enclosures.
Only finite examples are tested here. Run with Python 3, standard library.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

CASES = Counter()
SCALE = 1 << 160
POWERS = (F(9, 8), F(3, 2))


def check(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def physical(z0, z, s):
    """Integer interval for SCALE * (z0/z)^s. Denominator of s is 2 or 8."""
    a, b = s.numerator, s.denominator
    num, den = (SCALE**b) * z0**a, z**a
    t = num // den
    for _ in range(b.bit_length()-1):
        t = isqrt(t)
    check(t**b*den <= num < (t+1)**b*den)
    return t, t + (t**b*den != num)


def vertical(x, t):
    check(t >= 0)
    return ((3*x + 1) * 4**t - 1) // 3


def evaluate(x, letters, times, total):
    """Chronological evaluation rejects a crossing before applying any letter."""
    if not (0 <= times[0] and times[-1] <= total and
            all(a <= b for a, b in zip(times, times[1:]))):
        return None
    prev = 0
    for b, t in zip(letters, times, strict=True):
        x, r = divmod(b*vertical(x, t-prev)-1, 3)
        if r:
            return None
        check(x > 0 and x % 2 == 1)
        prev = t
    return vertical(x, total-prev)


def wave_square(weights):
    """Squared modulus of the unnormalized ternary sum."""
    a, b, c = weights
    return a*a + b*b + c*c - a*b - b*c - a*c


def signed_schedules():
    # Allow either sign of each move. Individual legality can miss a crossing.
    # Enumerate every legal baseline even when several seats coincide.
    T = 27
    ticks = range(T+1)
    for x, word in product(range(1, 18, 2), product((2, 4), repeat=2)):
        ys = {(a, b): evaluate(x, word, (a, b), T)
              for a, b in product(ticks, repeat=2)}
        for (a, b), low in ys.items():
            if low is None:
                continue
            left, right = [], []
            for t in ticks:
                check((ys[t, b] is not None) == (t <= b and (t-a) % 9 == 0))
                check((ys[a, t] is not None) == (a <= t and (t-b) % 3 == 0))
                if t != a and ys[t, b] is not None:
                    left.append(t)
                if t != b and ys[a, t] is not None:
                    right.append(t)
                CASES['single choices'] += 2
            for u, v in product(left, right):
                high = ys[u, v]
                ordered = max(a, u) <= min(b, v)
                check((high is not None) == ordered)
                if high is None:
                    CASES['crossings after two legal moves'] += 1
                    continue
                dy1, dy2 = ys[u, b]-low, ys[a, v]-low
                check(high == low+dy1+dy2)
                check((u-a)*dy1 > 0 and (v-b)*dy2 > 0)
                # The trit of Y is read from the Z displacement divided by 3.
                prim = ((u-a) % 27 != 0, (v-b) % 9 != 0)
                check(prim == (dy1 % 3 != 0, dy2 % 3 != 0))
                h = Counter(y % 3 for y in (low, low+dy1, low+dy2, high))
                check(wave_square([h[r] for r in range(3)]) == 4**(2-sum(prim)))
                CASES['ordered signed squares'] += 1
                CASES['squares with silent directions'] += int(not all(prim))
                CASES['touching seats'] += int(max(a, u) == min(b, v))
    for k in ('crossings after two legal moves', 'squares with silent directions',
              'touching seats'):
        check(CASES[k] > 0)


def cube(root, word, sizes, strides):
    """Prepare a low schedule directly on the odd coordinate, then replay."""
    x = root
    t = 0
    times = []
    for b, n, p in zip(word, sizes, strides, strict=True):
        wait = next(j for j in range(3) if (b*vertical(x, j)-1) % 3 == 0)
        times.append(t+wait)
        cost = 2+(n-1)*p
        x = vertical((b*vertical(x, wait)-1)//3, cost-wait)
        t += cost
    points = {}
    for js in product(*map(range, sizes)):
        moved = [a+p*j for a, p, j in zip(times, strides, js, strict=True)]
        y = evaluate(root, word, moved, t)
        check(y is not None)
        points[js] = y
    check(len(set(points.values())) == len(points))
    return points


def cut_boxes():
    # Each square has two complete directions. Clipping by endpoint height
    # requires new differences even if both factors in the original box cancel.
    for x, word, s in product((3, 5, 7, 9), product((2, 4), repeat=2), POWERS):
        points = cube(x, word, (3, 3), (9, 3))
        z0 = 3*min(points.values())+1
        weights = {p: physical(z0, 3*y+1, s) for p, y in points.items()}
        for p in points:
            check({points[p[0], j] % 3 for j in range(3)} == {0, 1, 2})
            check({points[j, p[1]] % 3 for j in range(3)} == {0, 1, 2})
        for bound in [0]+sorted(points.values()):
            for end in (0, 1):
                w = {p: weights[p][end] if y <= bound else 0
                     for p, y in points.items()}
                diff = {(i, j): w[i,j]-w.get((i+1, j), 0)-w.get((i, j+1), 0)
                        + w.get((i+1, j+1), 0) for i, j in points}
                check(sum(diff.values()) == w[0, 0])
                if bound == max(points.values()):
                    check(min(diff.values()) >= 0)
                if min(diff.values()) < 0:
                    CASES['clipped arrays with negative drops'] += 1
                for r in range(3):
                    # Centred counts are scaled by 3. Every terminal prefix
                    # on a full axis vanishes, but the new cut may be internal.
                    f = {p: 3*(y % 3 == r)-1 for p, y in points.items()}
                    B = {(i, j): sum(f[a, b] for a in range(i+1) for b in range(j+1))
                         for i, j in points}
                    check(all(B[p] == 0 for p in points if 2 in p))
                    direct = sum(f[p]*w[p] for p in points)
                    check(direct == sum(B[p]*diff[p] for p in points))
                    check(abs(direct) <= sum(abs(B[p]*diff[p]) for p in points))
                    # An interior stencil has all four weights observed.
                    interior = sum(B[i,j]*d for (i,j), d in diff.items()
                                   if w.get((i+1, j+1), 0))
                    # Rounding the direct sum changes it by at most 18 units.
                    # At most four complete stencils survive, each with four
                    # terms and |B| <= 18. Certify the strict inequality on
                    # the original physical weights before recording a failure.
                    if direct != interior:
                        check(abs(direct-interior) > 18 + 4*4*18)
                        CASES['errors if cut boundary omitted'] += 1
                    CASES['clipped mixed identities'] += 1
    check(CASES['clipped arrays with negative drops'] > 0)
    check(CASES['errors if cut boundary omitted'] > 0)


def translated_rails():
    for s, x in product(POWERS, (1, 3, 5, 7, 31)):
        for t in range(15):
            base = vertical(x, t)
            for n in range(1, 13):
                row = [vertical(base, j) for j in range(n)]
                check(all((3*y+1) == 4**j*(3*base+1) for j, y in enumerate(row)))
                # This proves the normalized ordered weight profile is the
                # same for every t, before enclosing the common ratios.
                intervals = [physical(3*base+1, 3*y+1, s) for y in row]
                for end in (0, 1):
                    w = [v[end] for v in intervals]+[0]
                    check(all(a >= b for a, b in zip(w, w[1:])))
                    for r in range(3):
                        f = [3*(y % 3 == r)-1 for y in row]
                        sums = [sum(f[:m]) for m in range(1, n+1)]
                        check(max(map(abs, sums)) <= 2)
                        actual = sum(v*h for v, h in zip(w, f))
                        check(actual == sum((w[i]-w[i+1])*sums[i] for i in range(n)))
                        check(abs(actual) <= 2*(w[0]-(w[n-1] if n % 3 == 0 else 0)))
                        CASES['translated prefix identities'] += 1


def physical_margins():
    # Nonminimal primitive strides exercise the actual unit hypothesis.
    # 3 cannot launch either letter. At least one initial V is then forced.
    for x, m, family in product((3, 5, 7), range(7), range(4)):
        d = max(m, 1)
        letters = tuple((2, 4, 2+(i % 2)*2, 4-(i % 2)*2)[family] for i in range(d))
        sizes = [1]*(d-m)+[2]*m
        strides = [2*3**i for i in range(d, 0, -1)]
        ys = list(cube(x, letters, sizes, strides).values())
        N = 2**m
        z0, z1 = 3*min(ys)+1, 3*max(ys)+1
        check(117*(z1-z0) <= 8*z0)
        check(2*sum(3*y+1 for y in ys) == N*(z0+z1))
        counts = [sum(y % 3 == r for y in ys) for r in range(3)]
        check(wave_square(counts) == 1)
        for s in POWERS:
            lo, hi = [0]*3, [0]*3
            for y in ys:
                a, b = physical(z0, 3*y+1, s)
                lo[y % 3] += a
                hi[y % 3] += b
            if m >= 5:
                check(20*max(hi) < 7*sum(lo))
            else:
                check(20*max(lo) > 7*sum(hi))
            # The physical shift of every colour is less than 1/(6N).
            for a, b, c in zip(lo, hi, counts, strict=True):
                check((6*c-1)*sum(hi) < 6*N*a)
                check(6*N*b < (6*c+1)*sum(lo))
            CASES['physical cube margins'] += 1


def constants():
    # A generic ratio D allows six bits at D=105/104. The sharper physical
    # criterion uses Z1/Z0=r and ((1+r)/2)^s <= 8/5 instead.
    check((1-F(1, 64))/F(39, 40) == F(105, 104))
    for s, z, w, exp, rate in ((POWERS[0], 2037176, 2226676, 1133148, F(5, 24)),
                                (POWERS[1], 1735961, 2287231, 1181360, F(1, 6))):
        a, b = s.numerator, s.denominator
        lo, hi = F(z, 10**6), F(z+1, 10**6)
        check(((1+lo)/2)**a < F(8, 5)**b < ((1+hi)/2)**a)
        # Tighten the coordinate bracket before powering it for weight ratios.
        for _ in range(24):
            mid = (lo+hi)/2
            if ((1+mid)/2)**a < F(8, 5)**b:
                lo = mid
            else:
                hi = mid
        check(F(w, 10**6)**b < lo**a <= hi**a < F(w+1, 10**6)**b)
        x = s/9
        check(F(1, 3)-x == rate)
        term = total = F(1)
        for i in range(1, 12):
            term *= x/i
            total += term
        # The remaining term ratios are at most x/12.
        check(F(exp, 10**6) < total < total+term*x/(12-x) < F(exp+1, 10**6))
        check((1+s*F(8, 117))**b*F(121, 117)**a < F(5, 4)**b)
        CASES['certified exponent comparisons'] += 1


if __name__ == '__main__':
    signed_schedules()
    cut_boxes()
    translated_rails()
    physical_margins()
    constants()
    print('PASS | Book II switch review', dict(CASES))
