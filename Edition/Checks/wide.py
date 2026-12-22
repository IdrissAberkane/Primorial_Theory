"""Exact integer checks for sparse interpolation and the centred derivative method."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, lcm, prod


def choose(n, j):
    return comb(n, j) if 0 <= j <= n else 0


def multiply_by_linear(poly, root):
    out = [0]*(len(poly)+1)
    for i, a in enumerate(poly):
        out[i] -= root*a
        out[i+1] += a
    return out


def evaluate(poly, x):
    return sum(a*x**i for i, a in enumerate(poly))


def centred_polynomial(k, support):
    # Lagrange coefficients, cleared using a common positive denominator.
    nodes = [2*h for h in support]
    denominators = [prod(x-y for y in nodes if y != x) for x in nodes]
    scale = lcm(*map(abs, denominators))
    weights = [(-1)**(k-h)*(scale//d) for h, d in zip(support, denominators)]
    q = [0]*len(nodes)
    for z, weight in zip(nodes, weights):
        term = [weight]
        for y in nodes:
            if y != z:
                term = multiply_by_linear(term, y-k)
        q = [u+v for u, v in zip(q, term)]
    assert all(evaluate(q, 2*h-k) == scale*(-1)**(k-h) for h in support)
    return nodes, weights, scale, q


def sparse_prefixes(k, support, nodes, weights, scale):
    d = len(support)-1
    bound = max(nodes[-1], 2*k-nodes[0])
    interior = d <= min(nodes[0], 2*k-nodes[-1])
    radii2 = [z*z+(2*k-z)**2 for z in nodes]
    radius2 = max(radii2[0], radii2[-1])
    assert max(radii2) == radius2 <= 2*bound**2
    # Totals are over individual words. No further prefix multiplicity is due.
    totals = [0]*(d+1)
    refined = 0
    for word in product((0, 1), repeat=d):
        prefix, draw = 0, []
        for i, bit in enumerate(word):
            draw.append((2*k-i)*bit+prefix)
            prefix += bit
        value = 0
        for ell, weight in enumerate(weights):
            roots = nodes[:ell]+nodes[ell+1:]
            factors = [x-z for x, z in zip(draw, roots)]
            assert all(abs(v) <= bound for v in factors)
            if interior:
                assert all(abs(v) <= (2*k-z if bit else z)
                           for v, z, bit in zip(factors, roots, word))
                refined += 1
            value += weight*prod(factors)
        assert abs(value)*factorial(d) <= scale*bound**d
        totals[prefix] += value
    return totals, refined


def derivatives(k, a, b):
    # The jth complex derivative at t=a²/(a²+b²) is returned scaled
    # by 2^j (a²+b²)^k. Multiply 2k factors by the product rule.
    series = [(1, 0)]+[(0, 0)]*k
    for _ in range(2*k):
        out = []
        for j in range(k+1):
            re = im = 0
            for i in range(j+1):
                u, v = series[i]
                w = b*(-1)**(j-i)
                re += comb(j, i)*(u*a-v*w)
                im += comb(j, i)*(v*a+u*w)
            out.append((re, im))
        series = out
    return [re for re, im in series]


def all_supports():
    nsets = nrefined = nprices = 0
    for k in range(1, 9):
        probes = [(a, k-a, derivatives(k, a, k-a)) for a in range(k+1)]
        for d in range(k+1):
            for support in combinations(range(k+1), d+1):
                nsets += 1
                nodes, weights, scale, q = centred_polynomial(k, support)
                sums, refined = sparse_prefixes(k, support, nodes, weights, scale)
                nrefined += refined
                # Conditional expectation for every population of 2k bits.
                for x in range(2*k+1):
                    assert sum(s*choose(2*k-d, x-j) for j, s in enumerate(sums)) == (
                        comb(2*k, x)*evaluate(q, x-k))
                # Degree-k coefficients multiplied by scale and by binom(k,h).
                coeff = [(-1)**(k-h)*comb(2*k, 2*h)*evaluate(q, 2*h-k) for h in range(k+1)]
                for h in support:
                    assert coeff[h] == scale*comb(2*k, 2*h)
                    nprices += 1
                # Independent derivative readout on k+1 distinct rational arguments.
                for a, b, values in probes:
                    derivative = sum(c*values[j]*2**(d-j) for j, c in enumerate(q))
                    bernstein = sum(v*a**(2*h)*b**(2*(k-h)) for h, v in enumerate(coeff))
                    assert derivative == 2**d * bernstein
    assert nsets == 1012
    return nsets, nrefined, nprices


def example():
    # Fixed prime list on the physical Legendre interval, in increasing order.
    primes = (2, 3, 5, 7, 11, 13, 17, 19)
    rows = (30, 31, 32)
    assert all(19 < n <= 19**2 for n in rows)
    words = [''.join(str(int(2*(n % q) < q)) for q in primes) for n in rows]
    assert words == ['11110100', '01110100', '10100100']
    hvals = [w.count('1') for w in words]
    assert hvals == [5, 4, 3]

    # Degree elevation from T_r(2t-1) to the Bernstein basis of degree eight.
    def coeff(r, h):
        return F(sum((-1)**(r-j)*comb(2*r, 2*j)*choose(8-r, h-j)
                     for j in range(r+1)), comb(8, h))

    nodes, weights, scale, q = centred_polynomial(8, (3, 4, 5))
    assert [F(c, scale) for c in q] == [1, 0, F(-1, 2)]
    ordinary = [coeff(8, h) for h in range(9)]
    corrected = [-coeff(8, h)-30*coeff(6, h) for h in range(9)]
    for h in range(9):
        assert corrected[h] == ordinary[h]*(1-F((2*h-8)**2, 2))
    assert ordinary[3:6] == [-143, F(1287, 7), -143]
    assert corrected[3:6] == [143, F(1287, 7), 143]
    assert min(corrected[3:6])/31 == F(143, 31) > 4
    def price(v):
        return sum(w*v[h] for w, h in zip((9, 14, 9), hvals))/F(32)
    assert price(ordinary) == 0
    assert price(corrected) == F(1287, 8)
    assert price(corrected)/31 == F(1287, 248) > 5


def constants():
    # Rational log, entropy and rate bounds. These do not locate the CCT threshold.
    low = sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(4))
    high = low+F(2, 9*3**9)/(1-F(1, 9))
    assert F('.6931') < low < high < F('.6932')
    assert 2-2*low < F('.615') and F(5, 2)-3*high > F('.420')
    for i in range(1, 101):
        a = F(1, i)
        b = F(2, 2*i+1)
        c = F(1, i+1)
        d = F(2, 2*i+3)
        assert (a-b)/(a-c) == F(i+1, 2*i+1)
        assert (c-d)/(b-d) == F(2*i+1, 4*i+4)

    def exp_sum(x, n):
        return sum(x**j/factorial(j) for j in range(n+1))

    width, radius, centre = F('.195'), F('.23'), F('.035')
    assert F('.6931') - radius**2/(2*(1-radius**2)) > F('.665')
    assert 2*(1+radius**2) < F('1.46')**2
    assert F('1.46')/width < F('7.5') < exp_sum(F(2), 7)*F('1.02')
    assert width*F('3.02') < F('.589') and F('.665')-F('.589') > F(3, 40)
    assert 2*F('1.23')**2 < (9*width)**2 and 9 < exp_sum(F('2.2'), 9)
    assert F('.665')-width*F('3.2') > F('.04')
    penalty = width*(centre+(centre**2+width**2/3)/2)
    assert penalty == F('.00818025') < F('.0082')
    assert 1/width < exp_sum(F('1.64'), 6)
    assert F('.665') - width*F('2.64') - F('.0082') == F('.142') > F(7, 50)
    # Check every omitted-node numerator exactly on the rounded full band.
    for k in range(1, 1001):
        xs = [2*h-k for h in range((42*k+99)//100, (123*k)//200+1)]
        s, ss = sum(xs), sum(x*x for x in xs)
        for x in xs:
            assert (2*k*abs(s-x)+ss-x*x)*10000 <= (82*k+20000)*2*k*k


if __name__ == '__main__':
    example()
    constants()
    sets, factors, prices = all_supports()
    print('PASS |', sets, 'supports,', factors, 'refined numerator checks,', prices,
          'aligned prices, centred derivatives, exact example and rational rate bounds')
