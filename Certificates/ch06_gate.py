"""CH06. Direct filtering vs all lifted frequencies for a finite input box.

A counter records integer coefficients of powers of an Nth root of unity.
Reduction by the cyclotomic polynomial gives exact comparisons. All sums use
address multiplicity, including integer weights on individual choices.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, gcd


def require(test, *msg):
    if not test:
        raise ArithmeticError(msg)


def divide(a, b):
    """Polynomial division by a monic polynomial. Coefficients start at degree zero."""
    require(b[-1] == 1)
    r = list(a)
    q = [0]*max(0, len(r)-len(b)+1)
    for k in reversed(range(len(q))):
        q[k] = r[k+len(b)-1]
        if q[k]:
            for j, v in enumerate(b):
                r[j+k] -= q[k]*v
    return tuple(q), tuple(r[:len(b)-1])


@lru_cache(maxsize=None)
def phi(n):
    f = (-1,)+(0,)*(n-1)+(1,)
    for d in range(1, n):
        if n % d == 0:
            f, r = divide(f, phi(d))
            require(not any(r))
    return f


def equal(a, b, n):
    diff = [a[j]-b[j] for j in range(n)]
    if not any(diff):
        return True
    return not any(divide(diff, phi(n))[1])


def wave(n, pairs):
    c = Counter()
    for x, weight in pairs:
        c[x % n] += weight
    return c


def convolve(n, a, b):
    return wave(n, ((j+k, u*v) for j, u in a.items() for k, v in b.items()))


def expand(base, axes):
    entries = [(base, 1)]
    for axis in axes:
        entries = [(x+d, a*b) for x, a in entries for d, b in axis]
    return entries


def survivors(inputs, B, D, c):
    answer = []
    for x, weight in inputs:
        y, rem = divmod(B*x-c, D)
        if not rem:
            answer.append((y, weight))
    return answer


def check_box(B, D, Q, c, base, loose, fixed, stats):
    n = D*Q
    require(all(d % D == 0 for axis in fixed for d, _ in axis))
    inputs = expand(base, loose+fixed)
    direct = survivors(inputs, B, D, c)
    core = survivors(expand(base, loose), B, D, c)
    stats["boxes"] += 1
    stats["addresses"] += len(inputs)
    stats["survivors"] += len(direct)
    stats["empty"] += int(not direct)
    stats["shared factors"] += int(gcd(D, Q) != 1)
    for h in range(-1, Q+1):
        actual = wave(n, ((D*h*y, m) for y, m in direct))
        lifted = Counter()
        for v in range(D):
            k = h+v*Q
            raw = wave(n, ((k*(B*x-c), m) for x, m in inputs))
            axis_sum = wave(n, [(k*(B*base-c), 1)])
            for axis in loose+fixed:
                axis_sum = convolve(n, axis_sum, wave(n, ((k*B*d, m) for d, m in axis)))
            require(raw == axis_sum, "mixed product", D, Q, h, v)
            lifted.update(axis_sum)
            stats["lifts"] += 1
        require(equal(lifted, Counter({j: D*m for j, m in actual.items()}), n),
                "projection", B, D, Q, c, h)
        filtered = wave(n, ((D*h*y, m) for y, m in core))
        for axis in fixed:
            filtered = convolve(n, filtered, wave(n, ((h*B*d, m) for d, m in axis)))
        require(actual == filtered, "protected factors", B, D, Q, c, h)
        stats["joint tests"] += 1


def examples():
    binary = [(0, 1), (2, 1)]
    five = [(4*i, 1) for i in range(5)]
    switch = [(0, 1), (60, 1)]
    base = expand(5, [binary, five])
    filtered = survivors(base, 2, 3, 1)
    packet = survivors(expand(5, [binary, five, switch]), 2, 3, 1)
    require(filtered == [(3, 1), (11, 1), (7, 1), (15, 1)])
    require(sorted(y for y, _ in packet) == [3, 7, 11, 15, 43, 47, 51, 55])
    require(wave(3, filtered) == Counter({0: 2, 1: 1, 2: 1}))
    require(wave(3, packet) == Counter({0: 3, 1: 3, 2: 2}))
    for k in (1, 4, 7):
        lifted = wave(9, ((k*(2*x-1), m) for x, m in base))
        require(lifted == Counter(range(9))+Counter({0: 1}))
        require(equal(lifted, Counter({0: 1}), 9))
    # For the three residues, this is the squared norm of a+bζ+cζ².
    def norm2(t):
        a, b, c = (t[j] for j in range(3))
        return a*a+b*b+c*c-a*b-b*c-a*c
    parts = (wave(3, filtered), wave(3, [(0, 1), (40, 1)]), wave(3, packet))
    require([norm2(t) for t in parts] == [1, 1, 1])
    require([sum(t.values()) for t in parts] == [4, 2, 8])
    print("PASS | D=Q=3, filtered 1/4, protected 1/2, conditioned 1/8")


def sixth_moment():
    # 64 cos^6(πk/9) is the Laurent polynomial Σ_j C(6,j)ζ^{(j−3)k},
    # where ζ has order nine. Sum all lifts for h=1,2. For h=0 omit v=0.
    for h, numerator in ((0, 2), (1, 57), (2, 57)):
        value = wave(9, (((j-3)*(h+3*v), comb(6, j))
                         for j in range(7) for v in range(3) if h or v))
        require(equal(value, Counter({0: numerator}), 9))
    # Six independent binary axes and one protected switch.
    free = [[(0, 1), (2**j, 1)] for j in range(1, 7)]
    offsets = [(0, 1), (384, 1)]
    core = survivors(expand(5, free), 2, 3, 1)
    both = survivors(expand(5, free+[offsets]), 2, 3, 1)
    require(wave(3, core) == Counter({0: 8, 1: 7, 2: 7}))
    require(wave(3, both) == Counter({0: 15, 1: 15, 2: 14}))
    print("PASS | sixth moments 57/64 and 2/64, binary example 1/44")


def main():
    examples()
    sixth_moment()
    stats = Counter()
    for D, Q in product((2, 3, 4, 5, 6, 9, 15), (2, 3, 4, 5, 6, 9)):
        B = next(u for u in range(2, 12) if gcd(u, D*Q) == 1)
        for c, base in ((1, 5), (0, 0), (D-1, -3)):
            binary = [(0, 1), (1, 1)]
            triple = [(0, 3), (2, 1), (-2, 2)]
            shield = [(0, 1), (D, 1)]
            other = [(3*D, 2), (-D, 1), (0, 1)]
            for loose, fixed in (([], []), ([binary], [shield]),
                                 ([binary, triple], [shield, other]),
                                 ([binary, binary, triple], []),
                                 ([[(0, 2), (0, 3)]], [other, shield])):
                check_box(B, D, Q, c, base, loose, fixed, stats)
    require(stats["empty"] > 0 and stats["shared factors"] > 0)
    print("PASS | exact cyclotomic suffix projections", dict(stats))


if __name__ == "__main__":
    main()
