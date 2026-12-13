"""Exact finite checks of the common envelopes, whole packets and joint exponents."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def observation_prices():
    # One two-sided observation on three cells. Search both primal edges and
    # every breakpoint of the independent, piecewise-linear price function.
    n = 0
    for ref, test, score in product(((1, 1, 1), (2, 1, 0), (1, 2, 3)),
                                    ((0, 1, 2), (2, 1, 2), (-2, 1, 3), (0, 0, 0)),
                                    product(range(-1, 2), repeat=3)):
        def centre(v):
            mean = F(sum(x*y for x, y in zip(v, ref)), sum(ref))
            return [x-mean for x in v]
        b, g = centre(test), centre(score)
        for radius in (0, F(1, 6), F(1, 2), 3):
            values = [g[i] for i in range(3) if abs(b[i]) <= radius]
            prices = {0}
            for i, j in combinations(range(3), 2):
                if b[i] == b[j]:
                    continue
                prices.add((g[i]-g[j])/(b[i]-b[j]))
                for sign in (-1, 1):
                    t = (sign*radius-b[i])/(b[j]-b[i])
                    if 0 <= t <= 1:
                        values.append(g[i]+t*(g[j]-g[i]))
            dual = min(abs(p)*radius+max(x-p*y for x, y in zip(g, b)) for p in prices)
            assert max(values) == dual
            n += 1
    counts = [2, 1, 0, 0, 1, 2]
    for q in (2, 3):
        assert all(sum(counts[r::q]) == 6//q for r in range(q))
    assert F(counts[0], 6)-F(1, 6) == F(1, 6)
    return n


def packet_prices():
    # Costs are signed excesses. The extremal feasible supports are singleton
    # columns or pairs on opposite sides of the common cost constraint.
    n = 0
    for y, row, signs in product(((2, 3, 5), (0, 4, 1), (3, 0, 0)),
                                 ((-1, 0, 1), (-2, 1, 3), (2, -3, 1), (0, 1, -2)),
                                 product((-1, 0, 1), repeat=3)):
        s = [F(v*a, 2) for v, a in zip(y, signs)]
        vertices = [s[i]/y[i] for i in range(3) if row[i] <= 0 and y[i]]
        prices = {F(0)}
        for i, j in combinations(range(3), 2):
            det = row[j]*y[i]-row[i]*y[j]
            if det:
                p = (s[j]*y[i]-s[i]*y[j])/det
                if p >= 0:
                    prices.add(p)
                if row[i]*row[j] < 0:
                    vertices.append((row[j]*s[i]-row[i]*s[j])/det)
        if not vertices:
            continue
        dual = min(max((a-p*b)/v for a, b, v in zip(s, row, y) if v) for p in prices
                   if all(a <= p*b for a, b, v in zip(s, row, y) if not v))
        assert dual == max(vertices)
        n += 1
    for row, value, price in (((-1, 1), F(3, 8), F(3, 4)), ((-2, 6), F(1, 4), F(1, 4))):
        assert [value*v+price*b for v, b in zip((2, 6), row)] == [0, 3]
    return n


def indivisible():
    # A balanced packet of yield A and an all-even packet of yield B.
    # B-packets occupy at most a/d of all inputs. Check both offset signs.
    n = 0
    signs = set()
    for A, B, d in product((2, 4, 6), (2, 3, 6), range(2, 8)):
        for a in range(1, d):
            if gcd(a, d) != 1:
                continue
            h = A+(B-A)*F(a, d)
            R = F(a*B, 2*d)/h
            for N in range(1, 65):
                best = max(F(B*k, 2*(A*(N-k)+B*k)) for k in range(N+1) if d*k <= a*N)
                rem = (a*N) % d
                offset = F((A-B)*rem, d)
                deficit = F(A*B*rem, 2*d)/h
                signs.add((offset > 0)-(offset < 0))
                assert best == R-deficit/(h*N+offset)
                if (A, B, d) == (2, 6, 2):
                    assert best == F(3, 8)-(F(3, 16*N-8) if N % 2 else 0)
                n += 1
    assert signs == {-1, 0, 1}
    return n


def composition():
    # Counts in a column use the common denominator Q/d for averaging modulo d.
    n = 0
    for Q in range(2, 37):
        divs = [d for d in range(1, Q+1) if Q % d == 0]
        for a, b in product(divs, repeat=2):
            cols = []
            for x in range(a):
                counts = [0]*Q
                for y in range(x, Q, a):
                    for z in range(y % b, Q, b):
                        counts[z] += 1
                den = (Q//a)*(Q//b)
                d = gcd(a, b)
                assert [v*Q for v in counts] == [den*d*int((z-x) % d == 0) for z in range(Q)]
                cols.append(counts)
            # Translation invariance reduces all column pairs to comparisons with zero.
            eta = max(F(sum(abs(x-y) for x, y in zip(cols[0], col)), 2*den) for col in cols)
            assert eta == int(d > 1) and eta <= int(a > 1)*int(b > 1)
            if Q == 6 and a == 2 and b in (2, 3):
                tv = F(sum(abs(Q*v-den) for v in cols[0]), 2*Q*den)
                assert tv == (F(1, 2) if b == 2 else 0)
            n += 1
    return n


def joint_order():
    # Compare exact signed moments of translated addresses with side cancellation
    # counts at all orders, including powers, repeated addresses and negative steps.
    n = 0
    for Q in (3, 5, 9, 15):
        for steps, lengths in product(((1, -2, 0), (3, -5, 1), (1, 2, -4), (5, 3, 15)),
                                      product((1, 2, 3, 5, Q), repeat=3)):
            counts = {0: 1}
            for h, length in zip(steps, lengths):
                following = {}
                for x, v in counts.items():
                    for j in range(length):
                        z = x+abs(h)*j
                        following[z] = following.get(z, 0)+v
                counts = following
            for k in range(4):
                moments = [0]*Q
                for x, v in counts.items():
                    moments[x % Q] += v*x**k
                if len(set(moments)) > 1:
                    break
            else:
                raise AssertionError('Moment order exceeds side count')
            r = min(sum(1 for h, length in zip(steps, lengths) if h % d and h*length % d == 0)
                    for d in range(2, Q+1) if Q % d == 0)
            assert k == r
            n += 1
    return n


def mixed_tilt():
    # Physical integer H=t² with even t prime to 3. Check all point replacements
    # at every corner of the triangle of distributions on each side.
    cases = 0
    for a, b in product(range(3), repeat=2):
        centered = [0]*3
        for j in range(3):
            centered[(a+4*j) % 3] -= 2*((a+4*j)-(a+4))
        assert sorted(centered) == [-8, 0, 8]
        for k in range(5, 37):
            t = 2**k
            height = t*t
            assert (height-1) % 6 == 3
            # Integer numerators of the perturbed digit probabilities.
            first = [t-1+3*(i == a) for i in range(3)]
            second = [t**4-1+3*(j == b) for j in range(3)]
            sums = [F(0)]*3
            for i, j in product(range(3), repeat=2):
                offset = i+4*j
                sums[offset % 3] += F(first[i]*second[j], height+6*offset)
            total = sum(sums)
            residual = [t**3*(x/total-F(1, 3)) for x in sums]
            assert max(abs(u-v) for u, v in zip(residual, centered)) <= F(68, t)
            assert abs(sum(map(abs, residual))/2-8) <= F(64, t)
            cases += 1
    return cases


if __name__ == '__main__':
    print(f'PASS CH23 H | {observation_prices()} observation prices, {packet_prices()} packet duals, '
          f'{indivisible()} whole batches, {composition()} kernel products, {joint_order()} joint exponents, {mixed_tilt()} mixed tilts')
