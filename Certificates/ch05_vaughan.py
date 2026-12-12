"""CH05. Exact checks for Vaughan's identity, moving strips and finite shifts.

Formal prime-log vectors make the first test independent of floating logarithms.
The other tests compare rational phase labels and pairs of integer coordinates.
Run from the project directory with python3 -B Certificates/ch05_vaughan.py.
"""
from collections import Counter
from fractions import Fraction


def require(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


def factors(n):
    ans = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] = ans.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        ans[n] = 1
    return ans


def mobius(fac):
    if any(v > 1 for v in fac.values()):
        return 0
    return (-1) ** len(fac)


def arithmetic(limit=4096):
    # At every n compare the coefficients of each independent symbol log p.
    logs = [{}] + [factors(n) for n in range(1, limit + 1)]
    lam = [next(iter(row)) if len(row) == 1 else 0 for row in logs]
    mu = [mobius(row) for row in logs]
    div = [[] for _ in range(limit + 1)]
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            div[n].append(d)
    for n in range(1, limit + 1):
        require(sum(mu[d] for d in div[n]) == int(n == 1), 'inverse', n)
        require(Counter(lam[d] for d in div[n] if lam[d]) == logs[n], 'log', n)

    # Repeated, unequal, zero and full cutoffs, including a non-square endpoint.
    cuts = [(0, 0), (0, 2), (2, 0), (1, 1), (2, 2), (3, 5), (4, 4),
            (7, 11), (11, 7), (16, 16), (31, 65), (limit, limit)]
    triples = long_terms = 0
    for U, V in cuts:
        tail = [sum(mu[d] for d in row if d > U) for row in div]
        for n in range(1, limit + 1):
            result = Counter()
            if n <= V and lam[n]:
                result[lam[n]] += 1
            for d in div[n]:
                if d <= U and mu[d]:
                    for p, exponent in logs[n // d].items():
                        result[p] += mu[d] * exponent
                    for e in div[n // d]:
                        if e <= V and lam[e]:
                            require(d*e <= U*V, 'short support', d, e, U, V)
                            result[lam[e]] -= mu[d]
                            triples += 1
                if d > V and lam[d] and tail[n // d]:
                    require(n // d > U, 'long support', n, d, U, V)
                    result[lam[d]] += tail[n // d]
                    long_terms += 1
            cleaned = {p: a for p, a in result.items() if a}
            expected = {lam[n]: 1} if lam[n] else {}
            require(cleaned == expected, 'truncation', U, V, n, cleaned, expected)
    print(f'PASS | {limit} inverse and log pairs, {limit*len(cuts)} truncations, '
          f'{triples} short and {long_terms} long contributions')


def strip(Y, Z, M, N, K, J, H, counts):
    """Both the product cutoff and the endpoints within each dyadic box vary."""
    counts['boxes'] += 1
    live = {(m, k) for m in range(M+1, N+1) for k in range(K+1, J+1)
            if Y < m*k <= Z}
    counts['cells'] += len(live)
    counts['empty boxes'] += int(not live)
    width = J-K
    # Compare coefficients BEFORE evaluating the phases. A key (m,t) means
    # the formal monomial e(t) on row m. A rational t is taken modulo one.
    a = (Y+1)**2 * (1 + Y % 7)
    phases = {(m, k): Fraction(a % (m*k), m*k) for m, k in live}
    direct = Counter()
    by_lag = Counter()
    for m in range(M+1, N+1):
        for u in range(width + H - 1):
            ks = [K+1+u-i for i in range(H) if (m, K+1+u-i) in live]
            for k in ks:
                for j in ks:
                    direct[m, (phases[m, k] - phases[m, j]) % 1] += 1
                    counts['ordered pairs'] += 1
    for d in range(H):
        for k in range(K+1, J+1-d):
            counts['intersections'] += 1
            lo, hi = max(M, Y // k), min(N, Z // (k + d))
            raw = [m for m in range(M+1, N+1) if (m, k) in live and (m, k+d) in live]
            require(raw == list(range(lo+1, hi+1)), 'clipped product', Y, Z, M, N, k, d)
            counts['empty intersections'] += int(not raw)
            for m in raw:
                t = Fraction(-a*d, m*k*(k+d))
                by_lag[m, t % 1] += H-d
                if d:
                    by_lag[m, (-t) % 1] += H-d
    require(direct == by_lag, 'window expansion', Y, Z, M, N, K, J, H)


def strips():
    counts = Counter()
    for i in range(2, 11):
        Y = 2**i
        for Z in sorted({Y+1, Y+Y//3, 2*Y-1, 2*Y}):
            for j in range(i+1):
                M = 2**j
                for l in range(j+1):
                    K = 2**l
                    if 4*M*K <= Y or M*K >= Z:
                        continue
                    N = min(2*M, M + 1 + (Z % M))
                    for top, end in sorted({(2*M, 2*K), (N, K + max(1, K//2))}):
                        strip(Y, Z, M, top, K, end, min(5, end-K), counts)
    print('PASS | dyadic support and rational phase counts', dict(counts))


def squared(x, y):
    return x*x + y*y


def component_pairs():
    """Signed weights test the real projection, including H larger than N."""
    cases = 0
    for N in range(1, 32):
        for H in range(1, 14):
            for seed in range(6):
                a = [(0, 0) if seed == 0 else
                     ((seed*i*i+7) % 13 - 6, (3*i+seed**2) % 11 - 5)
                     for i in range(N)]
                real = sum(x for x, _ in a)
                imag = sum(y for _, y in a)
                dot = [sum(x*v + y*w for (x, y), (v, w) in zip(a, a[d:]))
                       for d in range(H)]
                rhs = H*dot[0] + 2*sum((H-d)*dot[d] for d in range(1, H))
                L = N+H-1
                sx = sy = lhs = 0
                for u in range(L):
                    win = a[max(0, u-H+1):u+1]
                    x = sum(x for x, _ in win)
                    y = sum(y for _, y in win)
                    sx += x
                    sy += y
                    lhs += squared(x, y)
                require((sx, sy) == (H*real, H*imag), 'shift sum', N, H, seed)
                require(lhs == rhs, 'lag energy', N, H, seed)
                require(H**2 * squared(real, imag) <= L * rhs, 'shift bound', N, H, seed)
                cases += 1
    print(f'PASS | {cases} signed two-component finite shift tests')


if __name__ == '__main__':
    arithmetic()
    strips()
    component_pairs()
