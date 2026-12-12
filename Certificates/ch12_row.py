"""Finite integer and rational checks for Chapter 12, (41)-(48)."""
from collections import Counter
from fractions import Fraction
from itertools import accumulate, product
from math import comb, isqrt, prod


def require(ok, msg='row check'):
    if not ok:
        raise ArithmeticError(msg)


def primes(cutoff):
    return [q for q in range(3, cutoff+1, 2)
            if all(q % p for p in range(3, isqrt(q)+1, 2))]


def signs(n, row):
    return [0 if n % q == 0 else (1 if 2*(n % q) < q else -1) for q in row]


def equal_bands(xs, b):
    return [xs[i*len(xs)//b:(i+1)*len(xs)//b] for i in range(b)]


def band_stats(bands):
    return [(sum(map(abs, band)), sum(band)) for band in bands]


def class_count(stats):
    return prod(comb(m, (m+d)//2) for m, d in stats)


def profiles(xs, masks):
    blocks = [[]]
    for i, x in enumerate(xs):
        if i and masks >> (i-1) & 1:
            blocks.append([])
        blocks[-1].append(x)
    return blocks


def variation(xs, budget):
    """For each allowed run count, maximize the signed reading ending on ±."""
    pos, neg = [0]*budget, [0]*budget
    for x in xs:
        a = [pos[0]+x]
        b = [neg[0]-x]
        for j in range(1, budget):
            a.append(max(pos[j], neg[j-1])+x)
            b.append(max(neg[j], pos[j-1])-x)
        pos, neg = a, b
    return [max(i, j) for i, j in zip(pos, neg)]


def exact_type_tests():
    checked = 0
    for m in range(1, 97):
        for p in range(m+1):
            d = abs(2*p-m)
            W = comb(m, p)
            # exp(m I) = (2p)^p (2m-2p)^(m-p) / m^m, including both endpoints.
            top = (2*p)**p*(2*m-2*p)**(m-p)
            bot = m**m
            require(top*W <= 2**m * bot <= (m+1)*top*W)
            require(d*d <= m*d and W <= 2**(m-1))
            checked += 1
    return checked


def exact_masks():
    ntable = 0
    nrows = 0
    for primeset in (primes(7), primes(11), primes(13)):
        P = prod(primeset)
        for mask in range(1 << (len(primeset)-1)):
            def key(x):
                s = signs(x, primeset)
                return (tuple(q for q, a in zip(primeset, s) if not a),
                        tuple(band_stats(profiles(s, mask))))
            actual = Counter(key(x) for x in range(P))
            for (zeros, stats), count in actual.items():
                m = sum(r for r, _ in stats)
                G = prod((q-1)//2 for q in primeset if q not in zeros)
                require(class_count(stats)*G == count)
                require(Fraction(count, P) == Fraction(class_count(stats), 2**m)
                        * Fraction(1, prod(zeros))
                        * prod(Fraction(q-1, q) for q in primeset if q not in zeros))
            ntable += len(actual)
            nrows += P
    return ntable, nrows


def exact_controls():
    tests = 0
    for m in range(1, 9):
        for xs in product((1, -1), repeat=m):
            seen = [0]*m
            for mask in range(1 << (m-1)):
                stats = band_stats(profiles(xs, mask))
                value = sum(abs(d) for n, d in stats)
                squared = sum(Fraction(d*d, n) for n, d in stats)
                require(value*value <= m*squared and squared <= value)
                seen[len(stats)-1] = max(seen[len(stats)-1], value)
                tests += 1
            require(variation(xs, m) == list(accumulate(seen, max)))
    return tests


def example():
    row = primes(10000)
    xs = signs(100000001, row)
    require(len(xs) == 1228 and [q for q, s in zip(row, xs) if not s] == [17])
    prefix = list(accumulate(xs, initial=0))
    require((min(prefix), max(prefix), prefix[-1]) == (-59, 5, -51))
    stats = band_stats(equal_bands(xs, 4))
    require(stats == [(306, -6), (307, -19), (307, -13), (307, -13)])
    W = class_count(stats)
    require(2**1207 < W < 2**1208)
    require(sum(xs) == -51 and len([t for t in xs if t>0]) == 588)
    V = sum(comb(1227, j) for j in range(460))
    require(2*10**8*10**4*V < W <= 2*10**8*10**4*(V+comb(1227, 460)))
    require(3**17 < 2*10**8 < 3**18)
    return xs, W


if __name__ == '__main__':
    print('PASS | exact local entropy and cardinality comparisons', exact_type_tests())
    print('PASS | CRT classes and all period visits', *exact_masks())
    print('PASS | adaptive partitions against signed controls', exact_controls())
    xs, W = example()
    print('PASS | 1228 prime spins, 4 bands, class exponent', W.bit_length()-1,
          'and radius 459')
