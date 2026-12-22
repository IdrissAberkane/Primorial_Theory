"""Exact interval checks for the overlap, averaged and common-window bounds."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def local():
    counts = shifts = 0
    for q in range(2, 8):
        for mask in range((1 << q) - 1):
            t = mask.bit_count()
            for length in range(1, 21):
                hits = [mask >> (i % q) & 1 for i in range(length)]
                r = length % q
                loss = t - sum(hits[:r]) + F(t * r, q)
                assert F(length * t, q) + t - loss == sum(hits)
                counts += 1
                for h in range(1, length + 1):
                    a = length - h + 1
                    total = sum(sum(hits[y:y+a]) for y in range(h))
                    assert q * total <= h * a * t + q * t * min(q, h)
                    shifts += 1
    print('Local turns, smoothed windows', counts, shifts)


def first_sites():
    count = tests = shared = 0
    for clocks in [(2, 3, 5), (4, 5), (3, 7)]:
        for masks in product(*(range((1 << q) - 1) for q in clocks)):
            fees = [m.bit_count() for m in masks]
            R = sum(fees)
            D = sum(F(t, q) for t, q in zip(fees, clocks))
            U = (F(3, 2), 3, F(11, 2), 10)
            weights = [sum(t * min(1, F(u, q)) for t, q in zip(fees, clocks)) for u in U]
            struck = [sum(m >> (n % q) & 1 for m, q in zip(masks, clocks))
                      for n in range(53)]
            for length in range(1, 16):
                union = sum(bool(j) for j in struck[:length])
                J = sum(struck[:length]) - union
                e = sum(t - (m % (1 << (length % q))).bit_count() + F(t * (length % q), q)
                        for q, m, t in zip(clocks, masks, fees))
                assert e + J == length * D + R - union
                count += 1
                for u, weight in zip(U, weights):
                    c = max(0, min(1, F(weight - 1, u)))
                    assert e + J >= c * (weight - 1) - F(c*c*u, 2)
                    tests += 1
                if union < length:
                    continue
                for step in (length, length+1, 2*length+7):
                    if all(struck[step:step+length]):
                        N = step + length
                        T = sum(t for t, q in zip(fees, clocks) if q <= N)
                        assert 2*length <= 2*length*D + R + T
                        c = F(length, N)
                        assert e + J >= c * T - c*c*length/2 - c
                        assert 2*length*(1-D) <= 2*(1-c)*R + c*c*length + 2*c
                        shared += 1
    assert (count, tests) == (30075, 120300)
    print('First intervals, optimal weights, shared voids', count, tests, shared)


def returns():
    def prepare(q, step, m):
        k = next(k for k in range(1, m*m+1)
                 if min(k*step % q, -k*step % q) * m*m <= q)
        assert gcd(k, q) == 1
        return F(k, q), k, q

    trials = points = 0
    for step in (101, 151, 221, 1009, 10007, 2**64+1):
        m, s = 5, 2
        primes = (127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181,
                  191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251)
        entries = sorted(prepare(q, step, m) for q in primes if step % q)
        group = min((entries[i:i+m] for i in range(len(entries)-m+1)),
                    key=lambda g: g[-1][0]-g[0][0])
        for length in (7, 17, 43):
            E = length * (group[-1][0] - group[0][0])
            for w in (F(1, 3), F(4, 5)):
                width = w / m
                pad = F(s, m*m)
                first = [n for n in range(length) if n * group[0][0] % 1 < w - E]
                for n in first:
                    i = next(i for i, (beta, k, q) in enumerate(group)
                             if n * group[0][0] % 1 + n*(beta - group[0][0]) < (i+1)*width)
                    beta, k, q = group[i]
                    assert (n * beta - i * width) % 1 < width
                    for j in range(s):
                        assert ((n+j*step) * beta - i*width + pad) % 1 < width + 2*pad
                        points += 1
                rotations = {F(0)}
                for i, (beta, _, _) in enumerate(group):
                    rotations.update((n*beta - r*width) % 1
                                     for n in range(length) for r in (i, i+1))
                # Left-continuous in the rotation. Integrate over the previous arc.
                total, previous = F(0), max(rotations) - 1
                for theta in sorted(rotations):
                    total += (theta-previous) * sum(
                        any((n*beta - theta - i*width) % 1 < width
                            for i, (beta, _, _) in enumerate(group))
                        for n in range(length))
                    previous = theta
                assert total >= length*(w-E)
                trials += 1
    assert points > 0
    print('Integrated angle experiments, enlarged hits', trials, points)
    menus = [(5, {1, 2}), (31, {0, 2, 3, 4, 5, 7})]
    assert all(any(n % q in T for q, T in menus)
               for start in [0, 31] for n in range(start, start+8))
    assert prod(1-F(len(T), q) for q, T in menus) == F(15, 31)
    assert [sum((n % 4, n % 6) == (x, y) for n in range(15))
            for x in (0, 2) for y in (0, 2)] == [2, 1, 1, 2]


if __name__ == '__main__':
    local()
    first_sites()
    returns()
