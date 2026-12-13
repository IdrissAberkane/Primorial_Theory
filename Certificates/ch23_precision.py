"""Chapter 23 A. Exact finite tests for transfer, hidden precision and yields."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm
from random import Random


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def center(x, c):
    return tuple(v-sum(x)*w for v, w in zip(x, c))


def transport():
    rng = Random(23)
    n = 0

    def trial(xx, cc, kk, f):
        # Prescribe all actual populations first. Infer the signed additions.
        additions = [tuple(y-dot(row, x) for y, row in zip(z, mat))
                     for x, z, mat in zip(xx, xx[1:], kk)]
        ss = [center(xx[0], cc[0])]
        for j, mat in enumerate(kk):
            carried = [sum(xx[j])*dot(row, cc[j])+v
                       for row, v in zip(mat, additions[j])]
            ss.append(center(carried, cc[j+1]))
        assert all(sum(s) == 0 for s in ss)
        gg = [f]
        for j in reversed(range(len(kk))):
            g = gg[0]
            m = dot(g, cc[j+1])
            gg.insert(0, tuple(dot(col, [v-m for v in g]) for col in zip(*kk[j])))
        values = [dot(s, g) for s, g in zip(ss, gg)]
        actual = dot(xx[-1], f)-sum(xx[-1])*dot(cc[-1], f)
        bound = 0
        attained = 0
        for g, s in zip(gg, ss):
            half = sum(map(abs, s))*F(1, 2)
            bound += half*(max(g)-min(g))
            i = g.index(max(g))
            j = min((k for k in range(len(g)) if k != i), key=g.__getitem__)
            attained += half*(g[i]-g[j])
        assert sum(values) == actual and abs(actual) <= bound == attained
        return values

    eq = (F(1, 2),)*2
    assert trial([(3, 1), (3, 2)], [eq, eq], [((1, 0), (0, 2))],
                 (1, 0)) == [F(3, 2), -1]
    for depth in range(5):
        for i in range(80):
            dims = [rng.randrange(2, 6) for _ in range(depth+1)]
            xx, cc, kk = [], [], []
            for j, d in enumerate(dims):
                row = [rng.randrange(5) for _ in range(d)]
                if j == depth:
                    row[0] += 1
                elif i % 4 == 0:
                    row = [0]*d
                xx.append(row)
                law = [rng.randrange(1, 6) for _ in range(d)]
                cc.append([F(v, sum(law)) for v in law])
                if j:
                    kk.append([[rng.randrange(4) for _ in range(dims[j-1])]
                               for _ in range(d)])
            trial(xx, cc, kk, [rng.randrange(-5, 6) for _ in xx[-1]])
            n += 1
    return n+1


@lru_cache(None)
def votes(n, m):
    if n == 1:
        return ((m,),)
    return tuple((j,)+r for j in range(m+1) for r in votes(n-1, m-j))


def sparse_bound(a, b, mod, M, t, H, K):
    # Enumerate small supports at fixed mismatch t/M and yield ratio H/K.
    # An interior mismatch requires both types. At most one type splits.
    pairs = [[], []]
    for x, y in product(range(len(b)), repeat=2):
        pairs[x % mod != y % mod].append((K*b[x]-H*b[y], x, y))
    best = None

    def test(data):
        nonlocal best
        if sum(w*v[0] for w, v in data):
            return
        u = sum(w*b[v[1]] for w, v in data)
        z = sum(w*b[v[2]] for w, v in data)
        if not u or not z:
            return
        assert u*K == z*H
        assert sum(w*(v[1] % mod != v[2] % mod) for w, v in data)*M == t*sum(
            w for w, _ in data)
        assert len(data) <= (3 if t else 2)
        val = F(sum(w*a[v[1]] for w, v in data), u)-F(
            sum(w*a[v[2]] for w, v in data), z)
        if best is None or best < val:
            best = val

    for side, r in enumerate([M-t, t]):
        if not r:
            continue
        singles = pairs[1-side] if r < M else [(0, 0, 0)]
        for v in singles:
            for w in pairs[side]:
                test([(r, w)]+([(M-r, v)] if r < M else []))
            for w, z in combinations(pairs[side], 2):
                if w[0] < z[0]:
                    w, z = z, w
                den = w[0]-z[0]
                num = -(M-r)*v[0]-r*z[0]
                if 0 < num < r*den:
                    test([(num, w), (r*den-num, z)]+(
                         [((M-r)*den, v)] if r < M else []))
    assert best is not None
    return best


def compressions():
    M = 4
    comparisons = 0
    for a, b in [((0, 2, 1, 3), (1, 1, 1, 1)),
                 ((9, 0, 1, 0), (9, 1, 1, 9)),
                 ((1, 0, -2, 3), (1, 0, 2, 3)),
                 ((0, 0, 2, 1), (0, 0, 2, 1)),
                 ((1, -3, 1, 0), (1, 3, 1, 0))]:
        for mod in (1, 2, 4):
            rows = [(dot(a, v), dot(b, v), tuple(sum(v[j::mod]) for j in range(mod)))
                    for v in votes(4, M) if dot(v, b) > 0]
            cache = {}
            by_tv = {}
            for (A, u, p), (B, z, q) in product(rows, repeat=2):
                t = sum(max(0, x-y) for x, y in zip(p, q))
                key = (t, u//gcd(u, z), z//gcd(u, z))
                if key not in cache:
                    cache[key] = sparse_bound(a, b, mod, M, *key)
                diff = F(A, u)-F(B, z)
                assert cache[key] >= diff
                by_tv[t] = max(diff, by_tv.get(t, 0))
                comparisons += 1
            if mod == 2 and b == (1, 1, 1, 1):
                assert by_tv == {t: 1+F(t, 2) for t in range(M+1)}
            if mod == 2 and b == (9, 1, 1, 9):
                assert by_tv[0] == F(4, 5)
    return comparisons


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def divide(p, q):
    # Coefficients in increasing order. q is monic.
    r = list(p)
    out = [0]*max(0, len(r)-len(q)+1)
    while len(r) >= len(q):
        k = len(r)-len(q)
        out[k] = r[-1]
        for j, v in enumerate(q):
            r[k+j] -= out[k]*v
        assert r.pop() == 0
    return tuple(out), any(r)


@lru_cache(None)
def cyclotomic(n):
    p = (-1,)+(0,)*(n-1)+(1,)
    for d in divisors(n)[:-1]:
        p, rem = divide(p, cyclotomic(d))
        assert not rem
    return p


def conductor(v):
    # A primitive order d is present iff its cyclotomic polynomial
    # fails to divide the integer coefficient polynomial.
    n = len(v)
    c = lcm(*(d for d in divisors(n) if divide(v, cyclotomic(d))[1]))
    assert c == min(q for q in divisors(n) if v == v[q:]+v[:q])
    return c


def least_modulus(a, b):
    n = len(b)
    Q = 1 if len({F(v, w) for v, w in zip(a, b) if w}) == 1 else lcm(
        conductor(a), conductor(b))
    # Independently group all two-vote inputs by reported histogram.
    for q in divisors(n):
        reports = {}
        for i in range(n):
            for j in range(i+1):
                if b[i]+b[j]:
                    key = tuple(sorted([i % q, j % q]))
                    reports.setdefault(key, set()).add(F(a[i]+a[j], b[i]+b[j]))
        assert all(len(s) == 1 for s in reports.values()) == (q % Q == 0)
    return Q


def conductors():
    trials = 0
    for n in range(1, 6):
        for row in product([(0, 0), (0, 1), (1, 1), (1, 2)], repeat=n):
            a, b = zip(*row)
            if any(b):
                least_modulus(a, b)
                trials += 1
    for n in (6, 8, 9, 10, 12, 15, 18, 24, 30):
        for r, s in product(divisors(n), repeat=2):
            a = tuple(1 if i % r else -1 for i in range(n))
            b = tuple(1+(i % s) for i in range(n))
            least_modulus(a, b)
            trials += 1
    b = tuple(int(i % 3 == 2) for i in range(9))
    a = tuple(b[i]*int(((2*i-1)//3) % 3 == 1) for i in range(9))
    assert conductor(b) == 3 and least_modulus(a, b) == 9
    assert least_modulus((9, 0, 1, 0), (9, 1, 1, 9)) == 4
    return trials+2


def hidden_yields():
    n = 0
    # Square yield contrasts make the optimum rational. Check every
    # conditional choice of the two extremes and every common share.
    for lo, other, r, s in product(range(1, 4), range(1, 4),
                                   range(1, 6), range(1, 6)):
        K = r*r*s*s
        opt = F(other*s, lo*r+other*s)
        peak = F(r*s-1, r*s+1)
        for t in [F(i, 20) for i in range(21)]+[opt]:
            vals = []
            for a, b in product((lo, lo*r*r), (other, other*s*s)):
                vals.append(t*a/(t*a+(1-t)*b))
            gap = max(vals)-min(vals)
            if t < 1:
                z = t*lo/((1-t)*other*s*s)
                assert gap == K*z/(1+K*z)-z/(1+z)
            else:
                assert gap == 0
            assert gap <= peak and (t != opt or gap == peak)
            n += 1
    assert F(9, 10)-F(1, 10) == F(4, 5)
    return n


if __name__ == '__main__':
    print(f'PASS CH23 A | {transport()} signed chains, {compressions()} sparse comparisons, '
          f'{conductors()} least moduli, {hidden_yields()} yield ranges')
