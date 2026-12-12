"""Fixed-pattern ACV partition, conditional cycle permutations and first-trit tests.
All comparisons use integers or fractions. The manuscript proves the limits.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import prod


def check(ok):
    if not ok:
        raise ArithmeticError('Pascal response mismatch')


def clock(x, t):
    return (4**t*(3*x+1)-1)//3


def endpoint(x, pattern, waits):
    for i, t in enumerate(waits):
        x = clock(x, t)
        if i < len(pattern):
            b = 2 if pattern[i] == 'A' else 4
            if (b*x-1) % 3:
                return None
            x = (b*x-1)//3
    return x


def periods(pattern, tail):
    k = len(pattern)
    return [3**i for i in range(k, -tail, -1)]


def low_rows(x, pattern, tail):
    R = periods(pattern, tail)
    return [(a, y) for a in product(*(range(d) for d in R))
            if (y := endpoint(x, pattern, a)) is not None]


def tilt(x, pattern, tail, z):
    """Mean V count and variance with any compulsory V already removed."""
    R = periods(pattern, tail)
    rows = low_rows(x, pattern, tail)
    weights = [(sum(a), z**sum(a)) for a, _ in rows]
    W = sum(p for j, p in weights)
    mean = sum(j*p for j, p in weights)/W
    var = sum((j-mean)**2*p for j, p in weights)/W
    return (W/prod(1-z**d for d in R),
            mean+sum(d*z**d/(1-z**d) for d in R),
            var+sum(d*d*z**d/(1-z**d)**2 for d in R))


def bound(R, q, z):
    return Fraction(q-1, q)*prod(
        1-q*z**((q-1)*d)/sum(z**(d*i) for i in range(q)) for d in R)


def law(x, pattern, tail, q, z):
    R = periods(pattern, tail)
    rows = low_rows(x, pattern, tail)
    w = [0]*q
    den = prod(1-z**(d*q) for d in R)
    for a, _ in rows:
        for j in product(range(q), repeat=len(R)):
            times = [u+d*i for u, d, i in zip(a, R, j)]
            y = endpoint(x, pattern, times)
            w[y % q] += z**sum(times)
    return [v/sum(w) for v in w], sum(w)/den


def variation(p):
    u = Fraction(1, len(p))
    return sum(abs(v-u) for v in p)/2


def ordered():
    rows = lines = tests = tilted = 0
    for x, k, q, tail in product((5, 7, 17), range(1, 4), (3, 9), (0, 1)):
        if k == 3 and q == 9:
            continue
        for pattern in product('AC', repeat=k):
            R = periods(pattern, tail)
            low = low_rows(x, pattern, tail)
            check(len(low) == 3**(k*(k-1)//2))
            B = [2 if h == 'A' else 4 for h in pattern]
            m = len(R)
            poly = Counter()
            for a, y0 in low:
                line = defaultdict(set)
                for j in product(range(q), repeat=m):
                    times = [u+d*i for u, d, i in zip(a, R, j)]
                    y = endpoint(x, pattern, times)
                    check(y is not None)
                    check((y-y0-sum(u*prod(B[i:]) for i, u in enumerate(j))) % 3 == 0)
                    poly[(sum(times), y % q)] += 1
                    for i in range(m):
                        line[(i, j[:i]+j[i+1:])].add(y % q)
                    rows += 1
                check(len(line) == m*q**(m-1))
                check(all(len(s) == q for s in line.values()))
                lines += len(line)
            for z in (Fraction(1, 2), Fraction(4, 5)):
                mass, mu, variance = tilt(x, pattern, tail, z)
                p = [0]*q
                raw = [0]*3
                for (j, b), multiplicity in poly.items():
                    w = z**j * multiplicity
                    p[b] += w
                    for i in range(3):
                        raw[i] += j**i*w
                check(raw[0]/prod(1-z**(q*d) for d in R) == mass)
                check(raw[1]/raw[0]+sum(q*d*z**(q*d)/(1-z**(q*d)) for d in R) == mu)
                check(raw[2]/raw[0]-(raw[1]/raw[0])**2+
                      sum((q*d)**2*z**(q*d)/(1-z**(q*d))**2 for d in R) == variance)
                check(variation([v/raw[0] for v in p]) <= bound(R, q, z))
                tests += 1
            for a, _ in low:
                times = [v+3*d for v, d in zip(a, R)]
                y, power = x, 0
                for i, t in enumerate(times[:k]):
                    y = clock(y, t)
                    power += t
                    check((3*y+1)*2**i >= (3*x+1)*4**power)
                    y = (B[i]*y-1)//3
                    tilted += 1
    return rows, lines, tests, tilted


if __name__ == '__main__':
    print('PASS | lifted rows, permutation lines, moment and TV checks, physical prefixes', *ordered())
