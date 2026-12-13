"""Chapter 23 D. Exhaustive checks on affine labels, integer tables and divisors."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import gcd, lcm, prod


def divs(n):
    return [d for d in range(1, n+1) if n % d == 0]


def affine():
    tests = 0
    for Q in range(1, 37):
        for B, C, R in product(divs(Q), repeat=3):
            J = lcm(B, C)
            c = Counter((x % B, x % C, x % R) for x in range(Q))
            pre = Counter((b, t) for b, t, _ in c)
            assert len(pre) == J and set(pre.values()) == {R//gcd(R, J)}
            assert set(c.values()) == {Q//lcm(B, C, R)}
            tests += 1
    return tests


def comp(n, m):
    if m == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in comp(n-i, m-1):
                yield (i,) + tail


def balanced(t, k, w):
    u, v = divmod(t, k)
    return (k-v)*max(0, u-w)+v*max(0, u+1-w)


def check_rows():
    tables = opt = 0
    for m in range(2, 6):
        for n in range(1, 10):
            data = list(comp(n, m))
            tables += len(data)
            for w in [F(1, 3), F(1), F(n, m), F(7, 4), F(3)]:
                # The row reference has total m*w in units of one vote.
                pairs = [(sum(abs(m*x-n) for x in row),
                          sum(max(0, x-w) for x in row)) for row in data]
                for h in range(2*m-1):
                    d = F(h, 2*m)
                    minimum = min(cost for diff, cost in pairs if diff >= n*h)
                    cand = []
                    for k in range(1, m):
                        j = -(-(n*(2*k+h))//(2*m))
                        if j <= n:
                            cand.append(balanced(j, k, w)+balanced(n-j, m-k, w))
                    assert minimum == min(cand)
                    k = 1 if n >= m*w else min(m-1, (2*m-h)//2)
                    bound = max(0, n-m*w, n*d+(n-m*w)*k/m)
                    assert minimum >= bound
                    q = F(k, m)+d
                    row = [n*q/k]*k+[n*(1-q)/(m-k)]*(m-k)
                    assert sum(row) == n
                    assert sum(abs(m*x-n) for x in row) == n*h
                    assert sum(max(0, x-w) for x in row) == bound
                    opt += 1
    for N, rows, goal in [(8, [[1, 1, 0, 0], [5, 1, 0, 0]], F(1, 2)),
                          (16, [[2, 2, 0, 0], [9, 1, 1, 1]], F(7, 16))]:
        assert sum(sum(row) for row in rows) == N
        assert all(sum(abs(4*x-sum(row)) for x in row) >= 4*sum(row) for row in rows)
        assert sum(abs(8*x-N) for row in rows for x in row) == 16*N*goal
    return tables, opt


def val(x, q):
    v = 0
    while x % q == 0:
        v += 1
        x //= q
    return v


def primes(Q):
    return [q for q in range(2, Q+1) if len(divs(q)) == 2]


def nested(Q, B, R):
    coords = []
    for q in primes(Q):
        e = val(R//B, q)
        h = val(Q//B, q)
        if e:
            coords.append([(F(1+(h-e)*(k == e), h+1),
                            F(q-1, q**(k+1)) if k < e else F(1, q**e))
                           for k in range(e+1)])
    return sum(abs(prod(u for u, _ in row)-prod(w for _, w in row))
               for row in product(*coords))/2


def divisor_hist(Q):
    # Count divisors by multiplying actual power lists modulo Q.
    hist = Counter({1: 1})
    for q in primes(Q):
        if Q % q == 0:
            powers = [q**k for k in range(val(Q, q)+1)]
        else:
            powers = [1]
            while powers[-1]*q % Q != 1:
                powers.append(powers[-1]*q % Q)
        out = Counter()
        for x, u in hist.items():
            for y in powers:
                out[x*y % Q] += u
        hist = out
    assert len(hist) == Q
    return hist


def divisor_cases():
    records = branches = 0
    for Q in range(2, 61):
        hist = divisor_hist(Q)
        for R in divs(Q):
            totals = [sum(hist[x] for x in range(r, Q, R)) for r in range(R)]
            for B in divs(R):
                predicted = nested(Q, B, R)
                for b in range(B):
                    row = totals[b::B]
                    n = sum(row)
                    m = len(row)
                    tv = F(sum(abs(m*x-n) for x in row), 2*n*m)
                    assert tv <= predicted
                    if b == 0 or gcd(B, R//B) == 1:
                        assert tv == predicted
                    branches += 1
                records += 1
    assert nested(45, 1, 3) == F(1, 3)
    assert nested(45, 3, 9) == F(1, 6)
    assert nested(45, 3, 45) == F(3, 10)
    return records, branches


if __name__ == '__main__':
    a, b = check_rows()
    r, t = divisor_cases()
    print(f'PASS CH23 D | {affine()} affine label triples, {a} row tables, '
          f'{b} minima, {r} nested quotients, {t} branches')
