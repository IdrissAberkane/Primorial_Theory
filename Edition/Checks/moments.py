"""Exact checks for the integer-root tests, with no numerical root finder."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod

# Each entry lists the first integers in the adjacent pairs.
NODES = [(), (3,), (3, 7), (3, 6, 11), (3, 6, 10, 14), (3, 6, 9, 13, 18),
         (3, 6, 9, 13, 17, 22), (3, 6, 9, 12, 16, 20, 25),
         (3, 6, 9, 12, 15, 19, 24, 29), (3, 6, 8, 11, 15, 18, 22, 27, 33),
         (3, 5, 8, 11, 14, 18, 22, 26, 31, 37)]
MILLIONTHS = [1000000, 2000000, 3117135, 4143770, 5238078, 6291643,
              7309039, 8337581, 9319684, 10323642, 11349467]


def coefficients(nodes):
    """E[product(h-X)] in increasing powers of the Poisson mean."""
    p = [1]
    for h in nodes:
        p = [(h-j)*c-b for j, (c, b) in enumerate(zip(p+[0], [0]+p))]
    # Independently compute the Newton coefficients by forward differences.
    val = [prod(h-x for h in nodes) for x in range(len(p))]
    for j, c in enumerate(p):
        assert val[0] == factorial(j)*c
        val = [b-a for a, b in zip(val, val[1:])]
    return p


def evaluate(p, x):
    s = 0
    for a in reversed(p):
        s = s*x + a
    return s


def laws():
    certified = 0
    for m, lower in enumerate(NODES):
        nodes = [1] + [j for h in lower for j in (h, h+1)]
        assert sorted(set(nodes)) == nodes and len(nodes) == 2*m+1
        p = coefficients(nodes)
        if m == 2:
            assert p == [672, -672, 306, -82, 13, -1]
        l, h = Q(m+1), Q(2*m+2)
        assert evaluate(p, l) >= 0 > evaluate(p, h)
        if m < 2:
            assert evaluate(p, l) == 0
            h = l
        else:
            for _ in range(160):
                x = (l+h)/2
                if evaluate(p, x) > 0:
                    l = x
                else:
                    h = x
        assert int(l*10**6) == int(h*10**6) == MILLIONTHS[m]
        floors, ceilings = [], []
        for j in nodes:
            others = [u for u in nodes if u != j]
            den = prod(u-j for u in others)
            weight = [Q(c, den) for c in coefficients(others)]
            floors.append(sum(c*(l if c > 0 else h)**i for i, c in enumerate(weight)))
            ceilings.append(sum(c*(h if c > 0 else l)**i for i, c in enumerate(weight)))
            assert floors[-1] >= 0
            certified += 1
        assert sum(floors) <= 1 <= sum(ceilings)
        if m == 1:
            assert floors == [Q(2, 3), 0, Q(1, 3)]
        for k in range(2*m+2):
            phi = [prod(j-t for t in range(k)) for j in nodes]
            assert sum(v*x for v, x in zip(floors, phi)) <= l**k
            assert sum(v*x for v, x in zip(ceilings, phi)) >= h**k
    assert certified == 121


def cubic():
    a = Q(3, 2)
    p = coefficients([1, 3, 4])
    assert evaluate(p, a)/p[0] == Q(5, 32)
    assert sum(a**j/factorial(j) for j in range(4)) > 4
    for R in range(1, 256):
        # Coefficients h[j] of exp(az+2R(exp(az)-1)/a) by differentiation.
        h = [Q(1)]
        for j in range(3):
            h.append((a*h[j]+2*R*sum(h[j-k]*a**k/factorial(k) for k in range(j+1)))/(j+1))
        cost = sum(abs(p[j])*factorial(j)*(h[j]-a**j/factorial(j))/p[0] for j in range(1, 4))
        assert 96*cost == 64*R**3 + 448*R**2 + 804*R
        bound = 10**7*Q(5, 32)-cost
        assert (bound > 0) == (R <= 130)
        if R == 130:
            assert 17877 < bound <= 17878
    for m, n in product(range(16), range(1, 20)):
        a = Q(n, 3)
        w = [a**j/factorial(j) for j in range(m+1)]
        assert sum(((m+1-j)**2-a)*v for j, v in enumerate(w)) == (
            (m+1-a)*sum((m+1-j)*v for j, v in enumerate(w)))


def smooth():
    for clocks, r in [((3, 5), 1), ((3, 5, 7), 2), ((4, 7, 9), 2), ((2, 3, 5, 7), 3)]:
        from itertools import combinations
        counts = [1]
        periods = [prod(group) for group in combinations(clocks, r)]
        for n in periods:
            total, result = 0, []
            for j in range(len(counts)+n-1):
                if j < len(counts):
                    total += counts[j]
                if j >= n:
                    total -= counts[j-n]
                result.append(total)
            counts = result
        assert len(counts) == 1 + sum(n-1 for n in periods)
        for n in periods:
            assert all(sum(counts[j::n])*n == prod(periods) for j in range(n))
        if clocks == (3, 5):
            assert counts == [1, 2, 3, 3, 3, 2, 1]
            assert min(sum(i % 3 != a and i % 5 != b for i in range(7))
                       for a, b in product(range(3), range(5))) == 3


if __name__ == '__main__':
    laws()
    cubic()
    smooth()
    print('PASS | 11 thresholds, 121 weights, cubic costs, diagonal extraction and simultaneous clocks.')
