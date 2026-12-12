"""CH06. Exact prefix errors, sharp period constants and mixed boundary terms.

The count vectors below are multiplied by q. Their positive part sums to q
times the unnormalized total variation, since every vector sums to zero.
Python 3 standard library only. No floating-point comparisons.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import prod


def require(test, *data):
    if not test:
        raise ArithmeticError(data)


def tv(v):
    require(sum(v) == 0)
    return sum(x for x in v if x > 0)


def prefixes(q, word):
    counts = [0]*q
    out = []
    for m, r in enumerate(word, 1):
        counts[r] += 1
        out.append(tuple(q*x - m for x in counts))
    return out


def weighted(q, word, a):
    mass = [0]*q
    for r, w in zip(word, a, strict=True):
        mass[r] += w
    W = sum(a)
    return tuple(q*x - W for x in mass)


def check_monotone():
    cases = Counter()
    for q, limit in [(2, 8), (3, 5)]:
        for n in range(1, limit+1):
            weights = list(combinations_with_replacement(range(3, -1, -1), n))
            for word in product(range(q), repeat=n):
                rows = prefixes(q, word)
                B = max(map(tv, rows))
                m = next(j+1 for j, v in enumerate(rows) if tv(v) == B)
                step = (1,)*m + (0,)*(n-m)
                require(tv(weighted(q, word, step)) == B)
                cases['sharp steps'] += 1
                for a in weights:
                    delta = [x-y for x, y in zip(a, a[1:] + (0,), strict=True)]
                    require(min(delta) >= 0 and sum(delta) == a[0])
                    actual = weighted(q, word, a)
                    lifted = tuple(sum(d*x for d, x in zip(delta, col, strict=True))
                                   for col in zip(*rows, strict=True))
                    require(actual == lifted and tv(actual) <= a[0]*B, word, a)
                    cases['weighted words'] += 1
    print('PASS | exact Abel transfer', dict(cases))


def check_periods():
    cases = Counter()
    # Enumerate each labelled word with k copies per symbol exactly once.
    def balanced(counts):
        if not any(counts):
            yield ()
        else:
            for i, count in enumerate(counts):
                if count:
                    counts[i] -= 1
                    for rest in balanced(counts):
                        yield (i,) + rest
                    counts[i] += 1

    for q, limit in [(2, 5), (3, 3), (4, 2), (5, 1)]:
        for k in range(1, limit+1):
            best_tv = best_cell = 0
            for period in balanced([k]*q):
                cases['periods'] += 1
                for m, row in enumerate(prefixes(q, period * 2 + period[:1]), 1):
                    cases['prefixes'] += 1
                    a = tv(row)
                    b = max(map(abs, row))
                    require(a <= k*(q*q//4) and b <= k*(q-1))
                    if k == 1:
                        require(a == (m % q)*(q - m % q))
                    best_tv, best_cell = max(a, best_tv), max(b, best_cell)
                    if b > q:
                        cases['errors above one'] += 1
            require(best_tv == k*(q*q//4) and best_cell == k*(q-1))
            cases['sharp period classes'] += 1

    # Exhaust individual set sizes and every feasible hit count.
    for q in range(1, 13):
        for k in range(1, 7):
            for t in range(q+1):
                for h, misses in product(range(k*t+1), range(k*(q-t)+1)):
                    r = h + misses
                    require(abs(q*h-r*t) <= k*t*(q-t) <= k*(q*q//4))
                    cases['partial set counts'] += 1

    clump = (0,)*4 + (1,)*4
    require(weighted(2, clump, (1,)*4 + (0,)*4) == (4, -4))
    print('PASS | balanced-period correction', dict(cases))
    print('EXACT | 00001111 with 11110000 has zero mass 4, target 2, error 2')


def sites(ds):
    return list(product(*(range(n) for n in ds)))


def leq(i, j):
    return all(x <= y for x, y in zip(i, j, strict=True))


def precompute(ds):
    cells = sites(ds)
    boxes = {i: [j for j in cells if leq(j, i)] for i in cells}
    stencils = {}
    for i in cells:
        stencils[i] = [(j, (-1)**(sum(j)-sum(i))) for j in cells
                       if all(y-x in (0, 1) for x, y in zip(i, j, strict=True))]
    return cells, boxes, stencils


def mixed(w, stencils):
    # Direct inclusion-exclusion, omitting each point outside the upper boundary.
    return {i: sum(s*w[j] for j, s in terms) for i, terms in stencils.items()}


def check_boxes():
    cases = Counter()

    def compare(f, w, B, drop):
        actual = sum(f[i]*w[i] for i in f)
        identity = sum(B[i]*drop[i] for i in f)
        variation = sum(abs(B[i])*abs(drop[i]) for i in f)
        require(actual == identity and abs(actual) <= variation)
        origin = (0,)*len(next(iter(f)))
        require(sum(drop.values()) == w[origin])
        if min(drop.values()) >= 0:
            require(abs(actual) <= w[origin]*max(map(abs, B.values())))
            cases['positive mixed arrays'] += 1

    cells, boxes, stencils = precompute((2, 2))
    for fvals in product((-1, 0, 1), repeat=4):
        f = dict(zip(cells, fvals, strict=True))
        B = {i: sum(f[j] for j in js) for i, js in boxes.items()}
        for wvals in product((-1, 0, 1, 2), repeat=4):
            w = dict(zip(cells, wvals, strict=True))
            compare(f, w, B, mixed(w, stencils))
            cases['signed squares'] += 1
    elbow = dict(zip(cells, (1, 1, 1, 0), strict=True))
    require(tuple(mixed(elbow, stencils).values()) == (-1, 1, 1, 0))
    hilbert = dict(zip(cells, (6, 3, 3, 2), strict=True))
    require(mixed(hilbert, stencils)[0, 0] == 2)

    # Include the scalar box, unit sides and genuine interactions of orders 2–5.
    shapes = [()] + [(n,) for n in (1, 2, 3, 8)]
    shapes += list(product(range(1, 4), repeat=2))
    shapes += list(product(range(1, 4), repeat=3)) + [(2, 3, 2, 3), (2,)*5]
    for ds in shapes:
        cells, boxes, stencils = precompute(ds)
        origin = (0,)*len(ds)
        # Existence of every extremizing corner.
        f = {i: (sum((j+1)*v for j, v in enumerate(i))**2 + 3) % 13 - 6 for i in cells}
        B = {i: sum(f[j] for j in js) for i, js in boxes.items()}
        for corner in cells:
            w = {i: int(leq(i, corner)) for i in cells}
            drop = mixed(w, stencils)
            require(all(drop[i] == int(i == corner) for i in cells))
            require(sum(f[i]*w[i] for i in cells) == B[corner])
            compare(f, w, B, drop)
            cases['rectangular steps'] += 1
        for increment in (1, 2, 4):
            for power in (1, 2):
                w = {i: Fraction(1, (4 + increment*sum((j+1)*v for j, v in enumerate(i)))**power)
                     for i in cells}
                drop = mixed(w, stencils)
                require(min(drop.values()) > 0)
                compare(f, w, B, drop)
                cases['reciprocal boxes'] += 1
                # A product test with zero sum in every direction.
                factors = [[1]*(n-1)+[1-n] for n in ds]
                test = {i: prod(a[v] for a, v in zip(factors, i, strict=True)) for i in cells}
                p = {i: sum(test[j] for j in js) for i, js in boxes.items()}
                for i in cells:
                    require(p[i] == prod(sum(a[:v+1]) for a, v in zip(factors, i, strict=True)))
                    if any(v+1 == n for v, n in zip(i, ds, strict=True)):
                        require(p[i] == 0)
                        cases['zero terminal faces'] += 1
                compare(test, w, p, drop)
                require(w[origin] > 0)
                cases['product boxes'] += 1
    print('PASS | mixed boundaries', dict(cases))
    print('EXACT | elbow mixed difference −1 and reciprocal checker sum 2')


if __name__ == '__main__':
    check_monotone()
    check_periods()
    check_boxes()
