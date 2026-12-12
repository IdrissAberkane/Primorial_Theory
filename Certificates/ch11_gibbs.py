"""Finite exact checks for the Gibbs equations on ACV budget boxes."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd


def require(ok):
    if not ok:
        raise ArithmeticError('Gibbs calculation disagrees')


def children(x, prune):
    if x % 3 == 2:
        yield 'A', (2*x-1)//3
    if x % 3 == 1 and not (prune and x == 1):
        yield 'C', (4*x-1)//3
    yield 'V', 4*x+1


def box(K, B, prune=True):
    """Enumerate chronological words from positive odd 1."""
    stack = [('', 1, 0, 0, 0)]
    while stack:
        w, x, k, v, c = stack.pop()
        yield w, x, k, v, c
        for t, y in children(x, prune):
            i, j = k+(t != 'V'), v+(t == 'V')
            if i <= K and j <= B:
                stack.append((w+t, y, i, j, c+(t == 'C')))


def by_gap(K, B, prune, sep):
    """Decompose in forced horizontal or vertical runs. Other edge separates runs."""
    # Independent generator below uses half-coordinates and maximal gap slots.
    def step(u):
        if sep == 'V':
            return 'V', 4*u-1
        if u % 3 == 0:
            return 'A', 2*u//3
        if u % 3 == 1 and not (prune and u == 1):
            return 'C', (4*u-1)//3
        return None

    def gaps(u, p, seps, free):
        for d in range(free+1):
            yield p, 2*u-1
            if seps:
                item = step(u)
                if item:
                    yield from gaps(item[1], p+item[0], seps-1, free-d)
            if sep == 'V':
                if u % 3 == 0:
                    u, p = 2*u//3, p+'A'
                elif u % 3 == 1 and not (prune and u == 1):
                    u, p = (4*u-1)//3, p+'C'
                else:
                    return
            else:
                u, p = 4*u-1, p+'V'
    i, j = (K, B) if sep == 'X' else (B, K)
    yield from gaps(1, '', i, j)


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(row)
        for i in sorted(pivots):
            if v[i]:
                z = pivots[i]
                v = [z[i]*a-v[i]*b for a, b in zip(v, z)]
                g = gcd(*v)
                if g:
                    v = [x//g for x in v]
        pivot = next((i for i, t in enumerate(v) if t), None)
        if pivot is not None:
            pivots[pivot] = v
    return len(pivots)


def factors(n):
    z = Counter()
    d = 2
    while d*d <= n:
        while n % d == 0:
            z[d] += 1
            n //= d
        d += 1
    if n > 1:
        z[n] += 1
    return z


def feature_rank(rows):
    # The origin is the empty word. Rational left nullspace vectors
    # annihilate the log column iff they annihilate every valuation column.
    base = [(k, v, c) for w, x, k, v, c in rows]
    fact = [factors(3*x+1) for w, x, k, v, c in rows]
    r = rank(base)
    for p in sorted(set().union(*fact)):
        rv = rank([b+(a[p]-(2 if p == 2 else 0),) for b, a in zip(base, fact)])
        if rv > r:
            return rv
    return r


def predicted(K, B):
    if B == 0:
        return 0
    if K == 0:
        return 1
    if B == 1:
        return 2
    return min(4, K+B-1)


def moments(rows, X, V, C, s):
    weights, features = [], []
    for _, x, k, v, c in rows:
        weights.append(X**k*V**v*C**c / F(3*x+1)**s)
        features.append((k, v, c, factors(3*x+1)[2]))
    total = sum(weights)
    def mean(f):
        return sum(a*f(t) for a, t in zip(weights, features))/total
    mu = [mean(lambda t: t[i]) for i in range(4)]
    cov = []
    for i, j in product(range(4), repeat=2):
        d = mean(lambda t: t[i]*t[j])-mu[i]*mu[j]
        e = sum(a*b*(t[i]-u[i])*(t[j]-u[j])
                for a, t in zip(weights, features)
                for b, u in zip(weights, features))/(2*total**2)
        require(d == e)
        cov.append(d)
    return mu, [cov[i:i+4] for i in (0, 4, 8, 12)]


def check():
    nwords = nranks = nbox = nresp = 0
    for K, B, prune in product(range(9), range(9), (True, False)):
        rows = list(box(K, B, prune))
        addresses = [(w, x) for w, x, k, v, c in rows]
        for sep in ('X', 'V'):
            require(sorted(addresses) == sorted(by_gap(K, B, prune, sep)))
        hist = defaultdict(Counter)
        for w, x, k, v, c in rows:
            hist[(k, v)][x] += 1
        require(sum(h.total() for h in hist.values()) == len(rows))
        if prune:
            require(len(set(x for _, x in addresses)) == len(rows))
            require(feature_rank(rows) == predicted(K, B))
            nranks += 1
        else:
            require(sum(x == 1 for _, x in addresses) == K+1)
        if K <= 4 and B <= 4:
            for a, b, c, s in ((1, 1, 1, 0), (2, 3, 5, 1), (3, 1, 2, 2)):
                moments(rows, F(1, a), F(1, b), F(1, c), s)
                nresp += 16
        nwords += len(rows)
        nbox += 1
    rows = list(box(2, 2))
    mu, cov = moments(rows, F(1), F(1), F(1), 0)
    require([6*u for u in mu[:3]] == [4, 8, 1])
    require([[36*v for v in row[:3]] for row in cov[:3]] ==
            [[20, 10, 8], [10, 20, 4], [8, 4, 5]])
    require(F(34, 52) != F(10, 16))
    require(F(52, 40) != F(340, 256))
    require(F(682, 1024) != F(10, 16))
    print('PASS | ACV boxes, chronological addresses, covariance entries and ranks',
          nbox, nwords, nresp, nranks)


if __name__ == '__main__':
    check()
