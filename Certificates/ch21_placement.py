"""CH21 H. Independent complete rotations and exact finite box comparisons."""
from collections import Counter
from fractions import Fraction as F
from cmath import exp, pi
from math import gcd, prod
from itertools import product


def minimax(q):
    checks = 0
    for j in range(q):
        all_max = []
        for d in range(1, q):
            ticks = {d*r % q for r in range(j)}
            maxima = [0]*(q+1)
            for x in range(q):
                n = 0
                for k in range(1, q+1):
                    n += (x+k-1) % q in ticks
                    maxima[k] = max(maxima[k], n)
                    if j*d % q == 1:
                        assert j*k//q <= n <= (j*k+q-1)//q
                    checks += 1
            all_max.append(maxima)
        for k, entries in enumerate(zip(*all_max)):
            assert min(entries) == (j*k+q-1)//q
            if j:
                assert entries[pow(j, -1, q)-1] == min(entries)
    return checks


def prefixes(qs, L):
    n = prod(qs)
    points = sorted({F(r, q) for q in qs for r in range(q)} | {F(1)})
    for a in range(n):
        actual, spread = [], []
        for t in points:
            g = w = 0
            for q in qs:
                k = -(-t.numerator*q//t.denominator)
                g += sum((a+i) % q < k for i in range(L))-F(k*L, q)
                x, y = F(a % q, q), F(L % q, q)
                length = max(F(0), min(t, x+y)-x)+max(F(0), min(t, x+y-1))
                w += q*(length-t*y)
            assert abs(g-w) <= len(qs)
            actual.append(g)
            spread.append(w)
        assert abs((max(actual)-min(actual))-(max(spread)-min(spread))) <= 2*len(qs)
    return n*len(points)


def variance():
    """Integrate the overlap squared on the exact break mesh, without sampling."""
    checks = 0
    for n in range(1, 26):
        for j in range(n+1):
            y = F(j, n)
            d = [F(i, n) for i in range(n+1)]
            for k in range(n+1):
                t = F(k, n)
                def intersect(x):
                    return max(F(0), min(t, x+y)-x)+max(F(0), min(t, x+y-1))-t*y
                a = list(map(intersect, d))
                assert sum(a[:-1]) == 0
                v = sum(x*x+x*z+z*z for x, z in zip(a, a[1:]))/(3*n)
                # Integrate twice the covariance with the triangular weight.
                h, g = min(t, y), max(F(0), t+y-1)
                exact = 2*t*h*y-(t+y)*h*h+2*h**3/3+g**3/3-(t*y)**2
                assert v == exact
                checks += 1
    # After integration in y, the variance is a degree-four polynomial in t.
    for t, goal in [(F(1, 2), F(1, 288)), (F(1, 4), F(1, 512))]:
        assert (t*t/6-t**3/3+t**4/6)/3 == t*t*(1-t)**2/18 == goal
    return checks


def boxes():
    checks = 0
    for m in (6, 10, 15, 21, 30):
        for v1, v2 in ((1, 1), (2, 3), (3, 5), (5, 7), (0, 1)):
            for a, b in ((2, 3), (5, 3), (8, 4), (7, 9)):
                visits = Counter((3+v1*i+v2*j) % m for i, j in product(range(a), range(b)))
                if (m, v1, v2, a, b) == (15, 3, 5, 5, 3):
                    assert len(visits) == 15
                    visits[3] -= 1
                    assert sum(abs(F(v, 14)-F(1, 15)) for v in visits.values()) == F(2, 15)
                    visits[3] += 1
                for D in range(2, m+1):
                    if m % D:
                        continue
                    modes = [h for h in range(1, D) if gcd(h, D) == 1]
                    w = exp(2j*pi/D)
                    measured = [abs(sum(count*w**(h*x % D) for x, count in visits.items()))/(a*b)
                                for h in modes]
                    rms = lambda t: (sum(v*v for v in t)/len(t))**.5
                    per = [[abs(sum(w**(h*v*i % D) for i in range(L)))/L for h in modes]
                           for v, L in ((v1, a), (v2, b))]
                    for k in (0, 1):
                        assert rms(measured) <= rms(per[k])*max(per[1-k])+1e-10
                        checks += 1
    return checks


def moving():
    """Check the cap, the column decomposition, and the ordering inequality."""
    cases = 0
    for p in (5, 11, 23, 31):
        primes = [q for q in range(3, p+1, 2) if all(q % j for j in range(2, q))]
        for start, step, size in product((1, 9, 25, 117, 554), (1, 2, 37, 41), (9, 20, 72)):
            rows = [start+r*step for r in range(size)]
            widths = [sum(n >= q*q for q in primes) for n in rows]
            assert widths == sorted(widths)
            # Opposite ordering, with exact decreasing power weights (reciprocals).
            assert size*sum(F(v, i+1) for i, v in enumerate(widths)) <= (
                sum(widths)*sum(F(1, i+1) for i in range(size)))
            for base in (1, p*p):
                cells = Counter()
                bound = F(0)
                for q in primes:
                    first = max(0, -((start-max(base, q*q))//step))
                    count = max(0, size-first)
                    assert rows[first:] == [n for n in rows if n >= max(base, q*q)]
                    if count:
                        cells.update(F(n % q, q) for n in rows[first:])
                        bound += F(count, q)+F(q, 4)
                total = sum(cells.values())
                assert total == sum(v for n, v in zip(rows, widths) if n >= base)
                pref, hi, lo = 0, F(0), F(0)
                for angle, mult in sorted(cells.items()):
                    lo = min(lo, pref-total*angle)
                    pref += mult
                    hi = max(hi, pref-total*angle)
                assert hi-lo <= bound
                cases += 1
    return cases


if __name__ == "__main__":
    x = sum(minimax(q) for q in (3, 5, 7, 11, 13, 17, 19, 23, 31))
    y = sum(prefixes([3, 5, 7], length) for length in (4, 17, 26, 43))
    print(f"PASS | CH21 H: {x} local arc counts, {y} CRT prefixes, {variance()} exact variances, {boxes()} spectral bounds, {moving()} moving cuts.")
