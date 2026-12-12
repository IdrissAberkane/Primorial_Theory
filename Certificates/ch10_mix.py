"""Exact finite tests for CH10 (13)–(20), using integer mass and prime exponents."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import lcm


def check(ok):
    if not ok:
        raise ValueError('Phase averaging certificate failed')


def move(p, k):
    return tuple(sum(a*b for a, b in zip(p, col)) for col in zip(*k))


@lru_cache(maxsize=None)
def factors(n):
    check(n > 0)
    result = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            power = 0
            while n % d == 0:
                n //= d
                power += 1
            result.append((d, power))
        d += 1
    if n > 1:
        result.append((n, 1))
    return tuple(result)


def logsum(weights, num, den):
    """Coefficients of log primes in sum weights[j] log(num[j]/den[j])."""
    check(len(weights) == len(num) == len(den))
    out = Counter()
    for w, a, b in zip(weights, num, den):
        if w:
            for d, e in factors(a):
                out[d] += w*e
            for d, e in factors(b):
                out[d] -= w*e
    return {d: e for d, e in out.items() if e}


def backward(p, ref, k):
    """Use a common denominator for p, ref and a second one for K."""
    d = sum(k[0])
    check(sum(p) == sum(ref) and all(sum(row) == d for row in k))
    r, u = move(p, k), move(ref, k)
    joint = [(a*v, b*v, c, e) for a, b, row in zip(p, ref, k)
             for v, c, e in zip(row, r, u) if a*v]
    # The joint log divergence minus the output divergence minus the
    # weighted backward divergence vanishes coefficient by coefficient.
    check(not logsum([d*a for a in p] + [-x for x in r] + [-a for a, b, c, e in joint],
                     list(p) + list(r) + [a*e for a, b, c, e in joint],
                     list(ref) + list(u) + [b*c for a, b, c, e in joint]))
    loss = logsum([a for a, b, c, e in joint], [a*e for a, b, c, e in joint],
                  [b*c for a, b, c, e in joint])
    equal = all(a*e == b*c for a, b, c, e in joint)
    check((not loss) == equal)
    return loss


def examples():
    # Modulo six, ordered by parity and then by ternary coordinate.
    cells = (0, 4, 2, 3, 1, 5)
    obs = (0, 0, 2, 1, 1, 5)
    p = tuple(obs.count(x) for x in cells)
    ref = (1,)*6
    parity = tuple((1-x % 2, x % 2) for x in cells)
    check(move(p, parity) == (3, 3))
    check(backward(p, ref, parity) == {2: 4})
    kernel = tuple(tuple(sum((x+4*j) % 6 == y for j in range(3))
                         for y in cells) for x in cells)
    r = move(p, kernel)
    check(r == (3,)*6 and backward(p, ref, kernel) == {2: 12})
    check(logsum(p, tuple(3*x for x in p), r) == {2: 4})
    # Flip a bit. The discrepancy between entropy production and the
    # divergence from input to output equals log(3)/4.
    check(logsum((1, -1), (3, 1), (2, 2)) == {3: 1})
    check(backward((2, 2), (3, 1), ((3, 1), (3, 1))) == {2: 16, 3: -8})
    check([{i*pow(2, j, 7) % 7 for j in range(3)} for i in [0, 1, 3]] ==
          [{0}, {1, 2, 4}, {3, 5, 6}])


def partitions(pi, d):
    """The five explicit partitions of a three-point space."""
    constructions = set()
    for labels in ((0, 1, 2), (0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 0, 0)):
        rows = []
        for tag in labels:
            w = tuple(m if t == tag else 0 for t, m in zip(labels, pi))
            check(all(d*x % sum(w) == 0 for x in w))
            rows.append(tuple(d*x//sum(w) for x in w))
        constructions.add(tuple(rows))
    check(len(constructions) == 5)
    return constructions


def stationary(pi, d):
    """Enumerate all matrices on the grid satisfying pi K = pi."""
    rows = [(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)]
    for x, y in product(rows, repeat=2):
        residual = [d*a-pi[0]*b-pi[1]*c for a, b, c in zip(pi, x, y)]
        if all(a >= 0 and a % pi[2] == 0 for a in residual):
            yield x, y, tuple(a//pi[2] for a in residual)


def grid(pi, d):
    block = partitions(pi, d)
    scale = lcm(*pi)
    found = set()
    count = moments = inputs = failures = 0
    for k in stationary(pi, d):
        check(move(pi, k) == tuple(d*x for x in pi))
        count += 1
        # The jth normalized column is proportional to K_ij/pi_j.
        m = len({tuple(a*scale//w for a in col) for col, w in zip(zip(*k), pi)})
        all_moments, all_exact = True, True
        for t in range(m+1):
            h = (1, t, -1-t)
            hk = move(h, k)
            # Scale a_j by d and z_j by d*scale/sum(pi).
            slopes = tuple(v*scale//w for v, w in zip(hk, pi))
            delta = tuple(d*a-b for a, b in zip(h, hk))
            for power in range(m):
                value = sum(a*z**power for a, z in zip(delta, slopes))
                all_moments &= value == 0
                moments += 1
            # Separately verify (19) by prime factorization at positive inputs.
            ref = tuple(192*x//sum(pi) for x in pi)
            p = tuple(x+3*y for x, y in zip(ref, h))
            check(all(x > 0 for x in p))
            r = move(p, k)
            mismatch = logsum(tuple(d*x-y for x, y in zip(p, r)), r,
                              tuple(d*x for x in ref))
            all_exact &= not mismatch
            failures += int(bool(mismatch))
            inputs += 1
        if all_moments:
            found.add(k)
        check(all_moments == (k in block) == all_exact)
        if k in block:
            backward(p, ref, k)
    check(found == block)
    return count, moments, inputs, failures, len(found)


if __name__ == '__main__':
    examples()
    data = [grid((1, 1, 1), 6), grid((1, 1, 2), 12)]
    check(data == [(406, 4700, 1595, 1519, 5), (1505, 17810, 5978, 5796, 5)])
    print('PASS | stationary kernels, moments, rational inputs, nonzero residuals and resets',
          *[sum(t) for t in zip(*data)])
