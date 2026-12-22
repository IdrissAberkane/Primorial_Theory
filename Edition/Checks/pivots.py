"""Integer checks for local reflections, arithmetic progressions and four radix digits."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import gcd, prod


def histogram(sites, q):
    out = [0]*q
    for x in sites:
        out[x % q] += 1
    return out


def profile(weights):
    # Return N times the TV distances, where N is the total unnormalized weight.
    q = len(weights)
    values = []
    for t in range(q):
        twice = sum(abs(w-weights[(2*t-x) % q]) for x, w in enumerate(weights))
        assert twice % 2 == 0
        values.append(twice//2)
    return values


def haar_scaled(weights):
    # qN times the total variation distance from Haar.
    q, total = len(weights), sum(weights)
    diff = sum(abs(q*w-total) for w in weights)
    assert diff % 2 == 0
    return diff//2


def circle(u, q):
    return min(u % q, (-u) % q)


def progressions():
    runs = 0
    for q in (3, 5, 7, 11, 13, 17, 19):
        for x0 in range(q):
            for d in range(1, q):
                assert gcd(d, q) == 1
                step = d if d <= q//2 else d-q
                inv = pow(step, -1, q)
                weights = [0]*q
                for length in range(1, 3*q+1):
                    weights[(x0+(length-1)*step) % q] += 1
                    h, r = divmod(length, q)
                    assert weights.count(h+1) == r and weights.count(h) == q-r
                    measured = profile(weights)
                    model = [min(circle(2*(t-x0)*inv-(r-1), q), r, q-r) for t in range(q)]
                    assert measured == model
                    assert sum(measured) == haar_scaled(weights) == r*(q-r)
                    pivots = [t for t, n in enumerate(measured) if n == 0]
                    if r:
                        assert pivots == [(x0+(r-1)*step*pow(2, -1, q)) % q]
                    else:
                        assert pivots == list(range(q))
                    runs += 1
    return runs


def weighted():
    runs = 0
    for q, levels in ((3, 4), (5, 4), (7, 4), (9, 3), (15, 2)):
        pairs = list(combinations(range(q), 2))
        for w in product(range(levels), repeat=q):
            total = sum(w)
            if total == 0:
                continue
            high = [q*v > total for v in w]
            all_pairs = sum(abs(w[x]-w[y]) for x, y in pairs)
            within = sum(abs(w[x]-w[y]) for x, y in pairs if high[x] == high[y])
            assert sum(profile(w)) == all_pairs == haar_scaled(w)+within
            assert haar_scaled(w) <= all_pairs
            assert q*all_pairs <= 2*(q-1)*haar_scaled(w)
            assert (within == 0) == (len(set(w)) <= 2)
            runs += 1
    w = [3, 2, 1, 0, 4]
    assert F(sum(profile(w)), 5*sum(w)) == F(2, 5)
    assert F(haar_scaled(w), 5*sum(w)) == F(3, 10)
    return runs


def cosets():
    counts = [0, 0, 0]  # unit, proper nontrivial coset, singleton
    for D in (3, 5, 7, 9, 15, 21, 25):
        for d in range(D):
            g = gcd(d, D)
            m = D//g
            inv = pow(d//g, -1, m) if m > 1 else 0
            for x0 in range(D):
                weights = [0]*D
                for length in range(1, 2*m+2):
                    weights[(x0+(length-1)*d) % D] += 1
                    r = length % m
                    values = profile(weights)
                    for t, w in enumerate(values):
                        if (t-x0) % g:
                            assert w == length
                        else:
                            z = 2*((t-x0)//g)*inv-(r-1)
                            assert w == min(circle(z, m), r, m-r)
                    assert sum(values) == (D-m)*length+r*(m-r)
                    assert values.count(0) == (1 if r else m)
                    if g > 1:
                        assert haar_scaled(weights) == length*(D-min(length, m))
                    else:
                        assert haar_scaled(weights) == r*(D-r)
                    counts[0 if g == 1 else 1 if m > 1 else 2] += 1
    return counts


def arc_law(D, d, starts, turns):
    # Each tuple is (first residue, remaining length below one full turn).
    assert gcd(d, D) == 1
    arcs = [{(a+d*j) % D for j in range(r)} for a, r in starts]
    weights = [turns+sum(x in arc for arc in arcs) for x in range(D)]
    baseline = sum(r*(D-r) for a, r in starts)
    savings = 0
    for x, y in combinations(range(D), 2):
        xy = sum(x in arc and y not in arc for arc in arcs)
        yx = sum(y in arc and x not in arc for arc in arcs)
        savings += 2*min(xy, yx)
    nested = all(a <= b or b <= a for a, b in combinations(arcs, 2))
    assert (savings == 0) == nested
    assert sum(profile(weights)) == baseline-savings
    endpoints = sorted((a+d*r) % D for a, r in starts)
    assert (len(set(weights)) == 1) == (sorted(a for a, r in starts) == endpoints)
    return baseline, savings


def arcs():
    runs = 0
    for D in (3, 5, 7, 9):
        choices = list(product(range(D), range(D)))
        for d in range(1, D):
            if gcd(d, D) != 1:
                continue
            sizes = (2, 3) if D <= 5 else (2,)
            for k in sizes:
                for starts in combinations_with_replacement(choices, k):
                    arc_law(D, d, starts, 1)
                    runs += 1
    assert arc_law(7, 30, [(78 % 7, 1), (90 % 7, 1)], 0) == (12, 2)
    return runs


def physical():
    # The physical centres are one larger than the starts.
    rows = list(range(73, 91))
    stages = [
        (None, 73, 1, 18, [2, 0, 2, 3, 1, 1, 3], F(2, 21)),
        (2, 74, 2, 9, [2, 2, 2, 2, 1, 0, 1], F(10, 63)),
        (3, 78, 6, 3, [0, 2, 3, 1, 1, 3, 2], F(4, 7)),
        (5, 78, 12, 2, [0, 1, 2, 2, 2, 2, 1], F(5, 7)),
    ]
    for prime, start, step, length, expected, mean in stages:
        if prime is not None:
            rows = [x for x in rows if (x-1) % prime and (x+1) % prime]
        assert rows == [start+step*j for j in range(length)]
        weights = histogram(rows, 7)
        assert profile(weights) == expected
        assert F(sum(expected), 7*length) == F(haar_scaled(weights), 7*length) == mean
    assert rows == [78, 90] and not [x for x in rows if (x*x-1) % 7]
    assert [x % 7 for x in rows] == [1, 6]


def legendre():
    # Keep both endpoints in (7,49], including the last pair 47,49.
    rows = list(range(9,49))
    for q, expected in ((2, 20), (3, 7), (5, 5), (7, 4)):
        rows = [x for x in rows if (x-1)%q and (x+1)%q]
        assert len(rows) == expected
        if q == 5:
            assert rows == [12,18,30,42,48]
            p = profile(histogram(rows,7))
            assert F(p[0],5) == F(2,5) and F(sum(p),35) == F(2,7)
    assert rows == [12,18,30,42]


def cutoffs():
    # Nominal length, actual endpoint interval and the reference with 2 and 3 fixed.
    from math import isqrt

    def prime(n):
        return n > 1 and all(n%d for d in range(2, isqrt(n)+1))

    for p, count in zip((5,7,11,13,17,19,23,29), (2,4,7,9,15,17,21,28), strict=True):
        primes = [q for q in range(2,p+1) if prime(q)]
        modulus = prod(primes)
        density = F(prod(q-2 for q in primes[2:]),modulus)
        nominal = [x for x in range(p*p) if gcd(x*x-1,modulus)==1]
        certified = [x for x in range(p+2,p*p) if prime(x-1) and prime(x+1)]
        assert nominal == [0]+certified and len(certified) == count
        if p == 13:
            assert certified == [18,30,42,60,72,102,108,138,150]
            h6 = sum(x%6==0 for x in range(p+2,p*p))
            assert (modulus,density,h6)==(30030,F(9,182),26)
            assert (p*p*density,(p*p-p-2)*density,6*h6*density)==(F(117,14),F(99,13),F(54,7))

    for n in range(1,151):
        for d in range(1,n+1):
            if n%d:
                continue
            counts = histogram([x for x in range(n) if gcd(n,x)==1], d)
            assert all(y*sum(gcd(b,d)==1 for b in range(d)) == (sum(counts) if gcd(j,d)==1 else 0)
                       for j,y in enumerate(counts))
    for modulus, expected in ((3,{1,2}), (6,{2,4})):
        units = [a for a in range(modulus) if gcd(a,modulus)==1]
        following = units[1:]+[units[0]+modulus]
        assert {b-a for a,b in zip(units,following)} == expected
    cycle = (0,2,4,1,3,5)
    assert sorted(cycle)==list(range(6)) and list(histogram(cycle[:2],2))==[2,0]


def mixed(n, bases):
    out = []
    for q in bases:
        n, r = divmod(n, q)
        out.append(r)
    assert n == 0
    return tuple(out)


def radices():
    bases = (2, 3, 5, 7)
    weights = (1, 2, 6, 30)
    assert weights == tuple(prod(bases[:j]) for j in range(4))
    digits, residues = set(), set()
    for x in range(210):
        a = mixed(x, bases)
        b = tuple(x % q for q in bases)
        digits.add(a)
        residues.add(b)
        assert sum(u*v for u, v in zip(weights, a)) == x
        assert all(b[j] == sum(weights[i]*a[i] for i in range(j+1)) % bases[j]
                   for j in range(4))
    assert digits == residues == set(product(*(range(q) for q in bases)))
    assert mixed(78, bases) == (0, 0, 3, 2)
    assert tuple(78 % q for q in bases) == (0, 0, 3, 1)
    assert mixed(83, bases) == (1, 2, 3, 2) and mixed(84, bases) == (0, 0, 4, 2)
    assert mixed(83, (7, 7, 7))[::-1] == (1, 4, 6)
    assert mixed(84, (7, 7, 7))[::-1] == (1, 5, 0)


if __name__ == '__main__':
    physical()
    legendre()
    cutoffs()
    radices()
    print('Composite and prime moduli, unit/coset/singleton counts', cosets(), 'arc families', arcs())
    print('PASS |', progressions(), 'prime progressions,', weighted(),
          'weighted laws, four physical profiles and 210 mixed-radix addresses')
