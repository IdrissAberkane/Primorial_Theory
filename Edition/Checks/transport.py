"""Finite FINOGA checks. Actual word probabilities and signed weights are separate."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod


def law(values):
    counts = Counter(values)
    n = sum(counts.values())
    return {i: F(v, n) for i, v in counts.items()}


def tv(a, b):
    return sum(abs(a.get(j, 0) - b.get(j, 0)) for j in a.keys() | b.keys()) / 2


def variance(a):
    return sum(i*i*v for i, v in a.items()) - sum(i*v for i, v in a.items())**2


def monomial(k, h, j):
    return F(comb(h, j), comb(k, j))


def coefficient(k, h, poly):
    return sum(x*monomial(k, h, i) for i, x in enumerate(poly))


def cost(k, h):
    return F(comb(2*k, 2*h), comb(k, h))


def chebyshev(n):
    left, right = [1], [0, 1]
    for _ in range(n):
        temp = [0]+[2*i for i in right]
        for j, v in enumerate(left):
            temp[j] -= v
        left, right = right, temp
    return left


def aligned_tests():
    # Build t^(j/2) T_(2k-j)(sqrt(t)) in monomial coefficients.
    for k in range(1, 13):
        test = []
        for j in range(k+1):
            raw = [0]*j + chebyshev(2*k-j)
            assert all(x == 0 for x in raw[1::2])
            row = [coefficient(k, h, raw[::2]) for h in range(k+1)]
            for h, value in enumerate(row):
                assert value == (-1)**(k-h)*cost(k, h)*monomial(2*k, 2*h, j)
            test.append(row)
        for a in range(k+1):
            for b in range(a, k+1):
                band = range(a, b+1)
                # Lagrange values at ordinary integer arguments, then forward differences.
                values = [sum((-1)**(k-h)*prod(F(x-2*t, 2*h-2*t) for t in band if t != h)
                              for h in band) for x in range(b-a+1)]
                weights = []
                while values:
                    weights.append(comb(2*k, len(weights))*values[0])
                    values = [v-u for u, v in zip(values, values[1:])]
                for h in band:
                    assert sum(w*test[j][h] for j, w in enumerate(weights)) == cost(k, h)


def insert(k, bit, f):
    # A_(k,bit) acting on power-basis coefficients of a polynomial.
    assert len(f) == k+2
    return [F((k+1-j)*f[j] + bit*(j+1)*f[j+1], k+1) for j in range(k+1)]


def insertion_and_support():
    for k in range(1, 12):
        for j in range(k+2):
            f = [int(i == j) for i in range(k+2)]
            for bit in (0, 1):
                g = insert(k, bit, f)
                for h in range(k+1):
                    assert coefficient(k, h, g) == monomial(k+1, h+bit, j)
        for j in range(k+3):
            f = [int(i == j) for i in range(k+3)]
            assert insert(k, 0, insert(k+1, 1, f)) == insert(k, 1, insert(k+1, 0, f))
        for K in range(k, k+6):
            for h in range(K+1):
                support = {j for j in range(k+1) if comb(h, j)*comb(K-h, k-j)}
                assert support == set(range(max(0, h-K+k), min(h, k)+1))
                if 0 not in support and k not in support:
                    assert K-k == max(support)-min(support)
        for a, b in combinations(range(1, k), 2):
            K, h = k+b-a, b
            assert {j for j in range(k+1) if comb(h, j)*comb(K-h, k-j)} == set(range(a, b+1))


def strict(n):
    return [q for q in range(2, isqrt(n-1)+1) if all(q % j for j in range(2, isqrt(q)+1))]


def answers(n, primes):
    return sum(2*(n % q) < q for q in primes)


def named_and_anonymous():
    primes = [2, 3, 5, 7, 11, 13, 17]
    expected = [
        (210, F(1, 4), F(5, 36), F(181, 54)),
        (2310, F(1), F(1, 9), F(59, 8)),
        (30030, F(1), F(19, 240), F(439, 30))
    ]
    for k in (4, 5, 6):
        old = primes[:k-1]
        p0, p, p1 = primes[k-2:k+1]
        before = range(p0*p0+1, p*p+1)
        after = range(p*p+1, p1*p1+1)
        assert all(strict(n) == old for n in before)
        assert all(strict(n) == primes[:k] for n in after)
        a = law(answers(n, old) for n in before)
        b = law(answers(n, old) for n in after)
        c = law(answers(n, primes[:k]) for n in after)
        d = prod(old)
        named = tv(law(n % d for n in before), law(n % d for n in after))
        row_negative = sum(v*(cost(k, i)-1)/2 for i, v in c.items())
        assert (p*d, named, tv(a, b), row_negative) == expected[k-4]
        if k == 4:
            assert variance(a) == F(11, 16) and variance(b) == F(59, 81)
            assert [a[i]*24 for i in range(4)] == [1, 9, 9, 5]
            assert [b[i]*72 for i in range(4)] == [6, 18, 34, 14]
            assert [c[i]*72 for i in range(5)] == [3, 10, 25, 26, 8]
            nodes = [F(1), F(3, 4), F(1, 4), F(0)]
            left = [F(x, 12) for x in (-1, 8, 8, -3)]
            right = [F(x, 81) for x in (-20, 84, 20, -3)]
            for weights, model in ((left, a), (right, b)):
                for h in range(4):
                    assert sum(w*comb(3, h)*u**h*(1-u)**(3-h)
                               for w, u in zip(weights, nodes)) == model[h]
            delta = [y-x for x, y in zip(left, right)]
            assert [z*324 for z in delta] == [-53, 120, -136, 69]
            assert sum(map(abs, delta)) == -sum((-1)**i*v for i, v in enumerate(delta)) == F(7, 6)


def hits(y, q):
    return (y*y-1) % q == 0


def mixed_cost():
    centres = [36, 90, 120, 210, 246, 456]
    assert not any(hits(y, q) for y, q in product(centres, (2, 3)))
    tests = [5, 7]
    haar, signed, mirrors, exact = F(1), [], [], F(0)
    for j, q in enumerate(tests):
        rho = F(2, q)
        haar *= 1-rho
        weights = [F(0)]*(j+1)
        residues = Counter()
        for y in centres:
            h = sum(hits(y, r) for r in tests[:j])
            if h == 0:
                residues[y % q] += F(1, len(centres))
            weights[h] += (int(hits(y, q))-rho)/len(centres)
        exact += weights[0]/haar
        # For degree zero or one the endpoint masses attain the minimum exactly.
        signed.append(sum(max(0, w) for w in weights)/haar)
        mirrors.append(sum(abs(residues[r]-residues[s]) for r, s in combinations(range(q), 2))/q/haar)
    remaining = [y for y in centres if not any(hits(y, r) for r in tests)]
    assert remaining == [210] and exact == 1-F(1, 6)/haar
    assert sum(signed) == F(13, 9) and sum(mirrors) == F(5, 3)
    assert sum(map(min, signed, mirrors)) == F(5, 6)


if __name__ == '__main__':
    aligned_tests()
    insertion_and_support()
    named_and_anonymous()
    mixed_cost()
    print('PASS | signed row tests, sign alignment, insertion, extension, three menus and mixed costs')
