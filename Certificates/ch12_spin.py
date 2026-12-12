"""Exact CRT, bridge, field and parity tests for Chapter 12 (1)–(8)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod


def require(ok):
    if not ok:
        raise ArithmeticError("Chapter 12 spin check failed")


def spin(n, q):
    r = n % q
    return 0 if r == 0 else 1 if 2*r < q else -1


def endpoint(axes):
    row = Counter({0: 1})
    for q in axes:
        a = (q-1)//2
        row = Counter({j: row[j]+a*(row[j-1]+row[j+1])
                       for j in range(min(row)-1, max(row)+2)})
    return row


def choose(n, j):
    return comb(n, j) if 0 <= j <= n else 0


def bridge(m, j, s, h):
    return choose(s, h)*choose(m-s, j-h)


def check_crt(axes):
    patterns = Counter(tuple(spin(5+2*i, q) for q in axes) for i in range(prod(axes)))
    sums = Counter()
    z = 0
    for v in product((-1, 0, 1), repeat=len(axes)):
        weight = prod((q-1)//2 for q, x in zip(axes, v) if x)
        require(patterns[v] == weight)
        sums[sum(v)] += patterns[v]
        z += weight*prod((q+1 if x == 1 else q+2 if x == -1 else 1) for q, x in zip(axes, v))
    require(sums == endpoint(axes))
    require(z == prod(1+((q-1)//2)*(2*q+3) for q in axes))
    return len(patterns), sum(sums.values())


def check_bridge():
    c = 0
    for m in range(1, 12):
        data = Counter()
        pairs = Counter()
        for v in product((-1, 1), repeat=m):
            j = v.count(1)
            prefix = [0]
            for x in v:
                prefix.append(prefix[-1]+x)
            for s in range(m+1):
                data[j, s, (s+prefix[s])//2] += 1
                for t in range(s, m+1):
                    pairs[j, s, t] += prefix[s]*prefix[t]
        for j in range(m+1):
            d = 2*j-m
            mass = comb(m, j)
            for s in range(m+1):
                for h in range(s+1):
                    require(data[j, s, h] == bridge(m, j, s, h))
                for t in range(s, m+1):
                    cov = pairs[j, s, t]*m*m-mass*s*t*d*d
                    require((m-1)*cov == mass*s*(m-t)*(m*m-d*d))
                    c += 1
    return c


def check_parity(axes):
    k = len(axes)
    row = endpoint(axes)
    require(sum((-1 if j % 2 else 1)*w for j, w in row.items())
            == prod(2-q for q in axes))
    modes = {d for d, val in row.items() if val == max(row.values())}
    expected = {0} if k % 2 == 0 else {-1, 0, 1} if axes == (3,) else {-1, 1}
    require(modes == expected)


def main():
    primes = (3, 5, 7, 11, 13, 17)
    cases = [check_crt(axes) for k in range(7) for axes in combinations(primes, k)]
    count = check_bridge()
    require(sum(F(1, q-2) for q in (3, 5, 7, 9, 11))/5 < F(9, 25))
    require(sum(F(1, q) for q in (3, 5, 7, 9, 11))/5 < F(1, 5))
    require(F(5, 4)**3 < F(7, 5)**2)
    require(F(7, 5)*F(9, 8)/2 < 1-F(1, 39)-F(9, 50))
    tests = 0
    for n in range(13):
        for axes in combinations(range(3, 27, 2), n):
            check_parity(axes)
            tests += 1
    for n in range(13, 61):
        check_parity(tuple(range(3, 2*n+2, 2)))
        tests += 1
    print('PASS | CRT divisors, patterns, chronological visits', len(cases),
          sum(i for i, _ in cases), sum(j for _, j in cases))
    print('PASS | bridge pairs, parity polynomials and four rational bounds', count, tests)


if __name__ == '__main__':
    main()
