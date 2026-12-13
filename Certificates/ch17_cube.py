"""Recompute the translation game from integer histograms, without complex arithmetic."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd


def require(b):
    if not b:
        raise AssertionError("Chapter 17 cube identity failed")


def shifted(h, u):
    return [h[(i-u) % len(h)] for i in range(len(h))]


def apply(h, dirs):
    for u in dirs:
        h = [x+y for x, y in zip(h, shifted(h, u))]
    return h


def energy(h):
    return F(len(h)*sum(x*x for x in h), sum(h)**2)-1


def classes(h):
    result = {}
    for d in range(2, len(h)+1):
        if len(h) % d == 0:
            e = energy([sum(h[i::d]) for i in range(d)])
            result[d] = e-sum(v for i, v in result.items() if d % i == 0)
    require(min(result.values()) >= 0)
    return result


def trajectories():
    n = 0
    for q in range(2, 17):
        units = [u for u in range(q) if gcd(u, q) == 1]
        point = [1]+[0]*(q-1)
        phi = classes(point)
        for h in ([3]+[1]*(q-1), [i % 5 for i in range(q)], [i*i % 7 for i in range(q)]):
            base = classes(h)
            for dirs in combinations_with_replacement(range(q//2+1), 2):
                packet = classes(apply(point, dirs))
                total = {i: F(0) for i in phi}
                for u in units:
                    res = classes(apply(h, [u*t for t in dirs]))
                    for i in phi:
                        total[i] += res[i]
                for i in phi:
                    require(total[i]*phi[i] == len(units)*packet[i]*base[i])
                    n += 1
    return n


def prime_game():
    tests = 0
    floors = 0
    for p in (2, 3, 5, 7, 11, 13, 17):
        for k in range(1, 7):
            m = 2**k
            r = m % p
            best = F(r*(p-r), m*m*(p-1))
            for h in ([1]+[0]*(p-1), [i*i % 7 for i in range(p)], [i % 3 for i in range(p)]):
                choices = [energy(apply(h, [u*2**i for i in range(k)])) for u in range(1, p)]
                require(sum(choices) == (p-1)*best*energy(h))
                require(min(choices) <= best*energy(h))
                tests += 1
            if k <= 4:
                for dirs in combinations_with_replacement(range(p//2+1), k):
                    val = energy(apply([1]+[0]*(p-1), dirs))
                    require(val >= (p-1)*best)
                    floors += 1
    return tests, floors


def six():
    n = 0
    up = 0
    for k in range(1, 10):
        m, t = 2**k, 4**k
        packet = [3*m, m-2, 0, m-2, 0, m-2]
        s = 2/(F(t)+1)
        costs = [F(x, 2*(m-1)**2) for x in [2, t, t]]
        require(list(classes(packet).values()) == costs)
        best = [1]+[2]*(k-1), [3]+[2]*(k-1), [2]*k
        for dirs in combinations_with_replacement(range(6), k):
            coeff = list(classes(apply([1]+[0]*5, dirs)).values())
            ratios = [coeff[0]*t, coeff[1]*t/2, coeff[2]*t/2]
            require(any(all(v >= u for v, u in zip(ratios, row))
                        for row in ((0, 1, 3), (0, 4, 0), (t, 1, 1))))
            require(energy(apply(packet, dirs)) >= s*energy(packet))
            n += 1
        for h in list(product(range(3), repeat=6))+[packet]:
            if not any(h):
                continue
            h = list(h)
            a, b, c = [energy(apply(h, dirs)) for dirs in best]
            require(2*(t-1)*a+(t-1)*b+6*c == 6*energy(h))
            require(min(a,b,c) <= s*energy(h))
            up += 1
        require(all(energy(apply(packet, dirs)) == s*energy(packet) for dirs in best))
    return n, up


if __name__ == '__main__':
    a = trajectories()
    b, c = prime_game()
    d, e = six()
    print(f'CH17 cube OK | {a} exact-order averages, {b} prime dilations, '
          f'{c} prime lower bounds, {d} six-cell designs, {e} six-cell input tests')
