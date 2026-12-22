"""Independent finite checks for the fixed-origin order comparisons.

No packet, precomputed data or nonstandard modules are needed.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import factorial, isqrt

SCALE = 10**22


def upper(n, d):
    return -(-n // d)


def log_bounds(r):
    """Outward integer bounds for SCALE times log r, r >= 1."""
    assert r >= 1
    a, b = r.numerator-r.denominator, r.numerator+r.denominator
    an, bn = a, b
    low = high = 0
    for j in range(1, 41, 2):
        numerator, denominator = 2*SCALE*an, j*bn
        low += numerator // denominator
        high += upper(numerator, denominator)
        an *= a*a
        bn *= b*b
    high += upper(2*SCALE*an*b*b, 41*bn*(b*b-a*a))
    return low, high


def upper_integral(start, end, u, bins):
    """Left sums for f_u. Round up each individual term before summing."""
    if start == end:
        return 0
    assert start < end <= 1-2*u <= F(1, 2)
    width = (end-start)/bins
    total = 0
    for i in range(bins):
        t = start+i*width
        price = log_bounds((1-u-t)/u)[1]
        scale = width/(t*(1-t))
        total += upper(price*scale.numerator, scale.denominator)
    return total


def analytic_margins():
    half = F(1, 2)
    margins = [
        ('1/8', '1/3', '0.084'),
        ('0.126', '1/3', '0.07'),
        ('0.13', '1/3', '0.02'),
        ('0.13', '0.30', '0.15'),
        ('0.15', '0.285', '0.018'),
    ]
    for row in margins:
        a, u, target = map(F, row)
        assert F(1, 8) <= a <= F(3, 20) and (1-a)/3 <= u <= F(1, 3)
        main = 2*log_bounds((half-a)*(half-u)/(a*u))[0]
        one = upper_integral(a, u, u, 4096)
        none = upper_integral(u, 1-2*u, u, 4096)
        lower = F(3*main-6*one-4*none, 3*SCALE)
        assert lower > target
        print('a =', a, 'u =', u, 'margin >', (10**8*lower//1)/10**8)


def primes(z):
    return tuple(n for n in range(5, z+1)
                 if all(n % d for d in range(2, isqrt(n)+1)))


def histogram(live, p):
    classes = [0]*p
    for v in live:
        classes[(v-1) % p] += 1
        classes[(v+1) % p] += 1
    return classes


def conflicting_orders():
    """Enumerate all compatible assignments and all permutations exactly."""
    late = primes(29)[1:]
    sites = tuple(v for v in range(666, 810, 6) if (v*v-1) % 5)
    labels = {v: tuple(p for p in late if (v*v-1) % p == 0) for v in sites}
    assert len(sites) == 14 and all(labels.values())
    assert {v:d for v,d in labels.items() if len(d)>1} == {780:(11,19),792:(7,13)}
    assignments = tuple(product(*labels.values()))
    assert len(assignments) == 4

    @lru_cache(None)
    def step(p, seen, sigma):
        live = [v for v,j in zip(sites, sigma) if j not in seen]
        hit = max(histogram(live, p))
        return (hit-sigma.count(p))/max(F(14, 3), F(len(live)))

    @lru_cache(None)
    def single_bound(p, seen):
        later = frozenset(late)-seen-{p}
        mandatory = [v for v, opts in labels.items() if not seen.intersection(opts)]
        optional = [v for v, opts in labels.items()
                    if seen.intersection(opts) and later.intersection(opts)]
        forced = sum(opts == (p,) for opts in labels.values())
        return max((f+j-forced)/max(F(14,3), F(len(mandatory)+j))
                   for f,j in zip(histogram(mandatory,p), histogram(optional,p)))

    strict = 0
    for order in permutations(late):
        seen = frozenset()
        totals = [0]*len(assignments)
        separate = 0
        for p in order:
            scores = [step(p, seen, sigma) for sigma in assignments]
            assert min(scores) >= 0 and max(scores) == single_bound(p,seen)
            totals = [t+s for t,s in zip(totals, scores)]
            separate += max(scores)
            seen = seen | {p}
        joint = max(totals)
        assert joint <= separate
        strict += joint < separate
        if order == late:
            assert totals == [0, F(1,14), F(1,8), F(23,126)]
            assert separate-joint == F(1,72)
    assert strict == 4504 and single_bound.cache_info().currsize == 7*2**6
    print(strict, 'strict gaps among', factorial(len(late)), 'orders')


def actual_stop():
    """The small grid uses its stated entry prime 11 and cutoff at 43."""
    z = 1000
    first = (z+1)//6+1
    last = (z*z-1)//6
    centres = list(range(6*first, 6*last+1, 6))
    H = len(centres)
    menu = primes(z)
    early = [q for q in menu if q <= 11]
    late = [q for q in menu if q > 11]
    survivors = [v for v in centres if all((v*v-1) % p for p in early)]
    R = len(survivors)
    counts = Counter()
    for v in survivors:
        labels = [p for p in late if (v*v-1) % p == 0]
        if len(labels) == 1:
            counts[labels[0]] += 1
    h = sum(counts.values())
    assert (R, h, counts[43]) == (58382,18429,506)
    ceilings = {p: upper(R, p) for p in late}
    A = sum(ceilings.values())
    assert 40000*h >= R
    value = 0
    for y in late:
        value += 2*A*counts[y]-h*ceilings[y]
        if 2*value >= A*h:
            break
    assert y == 43
    n = mass = 0
    for p in reversed([p for p in late if p <= y]):
        n += counts[p]
        mass += ceilings[p]
        assert 2*A*n >= h*mass

    def threshold(p, post):
        # Reduce the logarithm to [1,2] before bounding it.
        k = p.bit_length()-1
        lo, hi = log_bounds(F(p, 1 << k))
        a, b = log_bounds(F(2))
        left, right = H*(lo+k*a), H*(hi+k*b)
        test = post*p*SCALE
        assert test < left or test >= right
        return test < left

    def run(order):
        live = centres
        stop = None
        excess = F(0)
        for q in early+order:
            hist = histogram(live, q)
            if q > 11:
                excess += F(max(hist)-hist[0], len(live))
            live = [v for v in live if (v*v-1) % q]
            if q > 11 and stop is None and threshold(q, len(live)):
                stop = q, len(live)
        assert len(live) == 8134
        return stop, excess

    increasing = run(late)
    rotated = run([p for p in late if p > y]+[p for p in late if p <= y])
    assert increasing[0] is None and rotated[0] == (13,16464)
    assert int(10**6*increasing[1]) == 191992
    assert int(10**6*rotated[1]) == 153708
    print('z = 1000, cut', y, 'crossing', rotated[0], 'T = 8134')


if __name__ == '__main__':
    analytic_margins()
    conflicting_orders()
    actual_stop()
