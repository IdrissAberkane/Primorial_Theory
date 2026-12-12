#!/usr/bin/env python3
"""Finite checks for CH01. Run with python3 -B Certificates/ch01.py.

All equalities use integers or fractions. Masses are integer multiples of a
common unit. Entropies are checked after multiplying by total mass and
exponentiating. Fourier coefficients are unnormalized and evaluated exactly
in Z[z]/Phi_N(z). No floating-point tolerance or third-party library is used.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, prod


def require(test, *context):
    if not test:
        raise ArithmeticError(context)


def counts(samples, modulus):
    result = [0] * modulus
    for x, weight in samples:
        result[x % modulus] += weight
    return tuple(result)


def square(v):
    return sum(x * x for x in v)


def delta(v, u):
    return tuple(x - y for x, y in zip(v, u, strict=True))


def push(v, g):
    return counts(((g(x), w) for x, w in enumerate(v)), len(v))


def defect(v, g):
    return delta(push(v, g), v)


def split(coarse, fine, tag):
    """Signed inputs are allowed. Detail is scaled by r to avoid fractions."""
    q, n = len(coarse), len(fine)
    r = n // q
    detail = tuple(r * w - coarse[x % q] for x, w in enumerate(fine))
    for a, parent in enumerate(coarse):
        children, errors = fine[a::q], detail[a::q]
        require(sum(children) == parent and sum(errors) == 0, tag, a, 'pushforward')
        require(r*r*square(children) == r*parent**2 + square(errors),
                tag, a, 'local squares')
    require(r*r*square(fine) == r*square(coarse) + square(detail), tag, 'squares')
    require(sum(map(abs, coarse)) <= sum(map(abs, fine)), tag, 'variation')
    return detail


def exp_entropy(v):
    """exp(sum(v) * Shannon(v/sum(v))). Empty fibres contribute one."""
    w = sum(v)
    return Fraction(w**w, prod(x**x for x in v if x))


def check_entropy(coarse, fine):
    q, r, w = len(coarse), len(fine)//len(coarse), sum(fine)
    conditional = Fraction(1)
    for a, parent in enumerate(coarse):
        children = fine[a::q]
        term = prod(Fraction(parent, x)**x for x in children if x)
        require(1 <= term <= r**parent, children, 'conditional entropy bounds')
        require((term == 1) == (sum(x > 0 for x in children) <= 1), children, 'minimum')
        require((term == r**parent) == (len(set(children)) == 1), children, 'maximum')
        conditional *= term
    h0, h1 = exp_entropy(coarse), exp_entropy(fine)
    require(h1 == h0 * conditional, fine, 'entropy chain')
    require((q*r)**w / h1 == q**w / h0 * (r**w / conditional), fine, 'KL chain')


# Polynomials are in increasing order of degree. The divisor is monic.
def divide(poly, divisor):
    k = len(divisor) - 1
    rem = list(poly)
    quot = [0] * (len(poly) - k)
    for i in reversed(range(len(quot))):
        quot[i] = rem[i + k]
        if quot[i]:
            for j, b in enumerate(divisor):
                rem[i + j] -= quot[i] * b
    return tuple(quot), tuple(rem[:k])


@lru_cache(None)
def phi(n):
    f = (-1,) + (0,)*(n-1) + (1,)
    for d in range(1, n):
        if n % d == 0:
            f, rem = divide(f, phi(d))
            require(not any(rem), n, d, 'cyclotomic division')
    return f


def fourier(v, h, n):
    """Evaluate the h-th coefficient on len(v) cells in the common N-th roots."""
    step = h * (n // len(v))
    coeff = [0] * n
    for i, weight in enumerate(v):
        coeff[i * step % n] += weight
    return divide(coeff, phi(n))[1]


def add(vectors):
    return tuple(map(sum, zip(*vectors, strict=True)))


@lru_cache(maxsize=2048)
def powers(v, n):
    """Squared moduli by direct products of a character and its conjugate."""
    m = len(v)
    pairs = [0] * m
    for i, x in enumerate(v):
        for j, y in enumerate(v):
            pairs[(i-j) % m] += x*y
    return tuple(fourier(pairs, h, n) for h in range(m))


def check_spectrum(coarse, fine, interval_length):
    q, n, w = len(coarse), len(fine), sum(fine)
    r = n // q
    old, new = powers(coarse, n), powers(fine, n)
    zeros = (0,) * (len(phi(n))-2)
    require(new[0] == (w*w,) + zeros, fine, 'zero frequency')
    for v, energy in ((coarse, old), (fine, new)):
        require(add(energy) == (len(v)*square(v),) + zeros, v, 'Parseval')
    # Pullback by reduction n -> q gives multiples of r, even when r divides q.
    for h in range(q):
        require(fourier(fine, r*h, n) == fourier(coarse, h, n), fine, h, 'pullback')
    fresh = add(new[h] for h in range(n) if h % r)
    require(fresh == (n*square(fine)-q*square(coarse),) + zeros, fine, 'new energy')

    # Restrict instead to r Z/n Z. Extensions of h on this subgroup are
    # h + ell*q. The fibre j uses the quotient index (x-j)/r, not x modulo q.
    fibres = [powers(fine[j::r], n) for j in range(r)]
    branches = []
    for h in range(q):
        branch = add(new[h::q])
        branches.append(branch[0] if not any(branch[1:]) else branch)
        rhs = add(row[h] for row in fibres)
        require(branch == tuple(r*x for x in rhs), fine, h, 'restriction branch')
        if interval_length is not None:
            m, s = divmod(interval_length, r)
            # M or M+1 consecutive terms on the quotient. A translation
            # changes the phase but leaves each squared modulus unchanged.
            short, long = (powers(counts(((i, 1) for i in range(t)), q), n)[h]
                           for t in (m, m+1))
            require(branch == tuple(r*((r-s)*x+s*y) for x, y in zip(short, long)),
                    fine, h, 'interval branch')
    return tuple(branches)


def check(samples, q, r, interval_length=None):
    """Verify one fixed population observed first modulo q, then modulo n=qr."""
    n = q*r
    coarse, fine = counts(samples, q), counts(samples, n)
    w = sum(fine)
    require(w > 0 and all(m >= 0 for _, m in samples), samples, 'weights')
    detail = split(coarse, fine, 'mass')
    # n times the centered fine counts and q times the centered parent counts.
    b0, b1 = (tuple(len(v)*x - w for x in v) for v in (coarse, fine))
    require(sum(b0) == sum(b1) == 0, fine, 'total charge')
    inherited = tuple(r*x for x in b0)
    local = split(inherited, b1, 'charge')
    require(local == tuple(n*x for x in detail), fine, 'charge decomposition')
    energy0, energy1 = q*square(coarse)-w*w, n*square(fine)-w*w
    require(r*(energy1-energy0) == q*square(detail), fine, 'energy increment')
    check_entropy(coarse, fine)
    # Both maps commute with the projection to the parent quotient.
    g = lambda x: 1-x
    h = lambda x: x+1
    for p in (g, h):
        b = split(defect(coarse, p), defect(fine, p), 'symmetry')
        require(b == defect(detail, p), fine, 'transported detail')
    require(defect(fine, lambda x: g(h(x))) ==
            add((push(defect(fine, h), g), defect(fine, g))), fine, 'cocycle')
    branches = check_spectrum(coarse, fine, interval_length)
    return coarse, fine, Fraction(energy0, w*w), Fraction(energy1, w*w), branches


def check_ap(a, d, length, q, r):
    """A progression visits a coset of size N/gcd(N,d), including for d=0."""
    samples = [(a+d*i, 1) for i in range(length)]
    coarse, fine, *_ = check(samples, q, r, length if d == 1 else None)
    for v in (coarse, fine):
        n = len(v)
        g = gcd(d, n)
        period = n//g
        m, j = divmod(length, period)
        coset = [x for i, x in enumerate(v) if (i-a) % g == 0]
        require(sorted(coset) == [m]*(period-j)+[m+1]*j, samples, n, 'coset')
        require(sum(abs(period*x-length) for x in coset) == 2*j*(period-j),
                samples, n, 'coset TV')
        tv = Fraction(sum(abs(n*x-length) for x in v), 2*n*length)
        expected = (Fraction(j*(n-j), length*n) if g == 1
                    else 1-Fraction(min(length, period), n))
        require(tv == expected, samples, n, 'ambient TV')
        end = counts([(a+d*length, 1), (a, -1)], n)
        require(defect(v, lambda x: x+d) == end, samples, n, 'two endpoints')
    t = (q*r//gcd(q*r, d)) // (q//gcd(q, d))
    for i, mass in enumerate(coarse):
        s = mass % t
        observed = r*square(fine[i::q])-mass**2
        require(t*observed == r*s*(t-s)+(r-t)*mass**2, samples, i, 'local AP defect')


def check_box(a, steps, lengths, q, r):
    n = q*r
    def box(sides):
        return [(a + sum(h*t for h, t in zip(steps, ts)), 1)
                for ts in product(*(range(l) for l in sides))]
    samples = box(lengths)
    result = check(samples, q, r)
    fine = result[1]
    # The product of the directional polynomials modulo z^n-1 checks the
    # Fourier product simultaneously at all n frequencies, with multiplicity.
    factors = counts([(a, 1)], n)
    for i, (h, length) in enumerate(zip(steps, lengths)):
        factors = counts(((x+h*t, w) for x, w in enumerate(factors)
                          for t in range(length)), n)
        bottom = box(lengths[:i]+(1,)+lengths[i+1:])
        faces = [(x+length*h, 1) for x, _ in bottom] + [(x, -1) for x, _ in bottom]
        require(defect(fine, lambda x: x+h) == counts(faces, n), samples, i, 'box faces')
    require(factors == fine and sum(fine) == prod(lengths), samples, 'box product')
    return result


def check_square(q, r, s, d, length):
    """Test both equality criteria for a unit-step interval on a divisor square."""
    n = q*r*s
    require(r != s and gcd(r, s) == gcd(d, n) == 1, q, r, s, d)
    samples = [(d*t, 1) for t in range(length)]
    levels = (q, q*r, q*s, n)
    cells = tuple(counts(samples, m) for m in levels)
    e0, er, es, ers = (len(v)*square(v)-length**2 for v in cells)
    h0, hr, hs, hrs = map(exp_entropy, cells)
    mixed = ers-er-es+e0
    ratio = hr*hs/(hrs*h0)   # exp(length * conditional mutual information)
    require(mixed >= 0 and (mixed == 0) == (length % n == 0),
            levels, d, length, 'mixed energy')
    require(ratio >= 1 and (ratio == 1) == (length <= q or length % n == 0),
            levels, d, length, 'conditional independence')
    return Fraction(mixed, length**2), ratio


def main():
    examples = [(5, 2, 2, (3, 2), (2, 1, 1, 1)),
                (7, 3, 2, (3, 2, 2), (2, 1, 1, 1, 1, 1)),
                (7, 3, 3, (3, 2, 2), (1, 1, 1, 1, 1, 1, 1, 0, 0))]
    for length, q, r, old, new in examples:
        coarse, fine, e0, e1, branch = check([(x, 1) for x in range(length)], q, r, length)
        require((coarse, fine) == (old, new), fine, 'worked interval')
        print(f'[0,{length}) {q}->{q*r}  {coarse} -> {fine}  energy {e0} -> {e1}'
              f'  branches {branch}/{length**2}')
    weighted = 0
    for q, r, bound in ((1, 2, 3), (2, 2, 3), (2, 3, 3), (3, 2, 3), (3, 3, 2)):
        for v in product(range(bound), repeat=q*r):
            if any(v):
                check(list(enumerate(v)), q, r)
                weighted += 1
    boxes = [(0, (1, 2), (3, 2)), (-3, (2, 3), (3, 2)), (4, (-2, 0, 3), (2, 3, 4))]
    refinements = ((1, 2), (2, 2), (2, 3), (3, 2), (3, 3), (4, 3), (6, 2), (5, 2))
    progressions = 0
    for q, r in refinements:
        n = q*r
        for d in range(-1, n):
            for length in range(1, 2*n+2):
                check_ap(-3, d, length, q, r)
                progressions += 1
        for a, steps, lengths in boxes:
            result = check_box(a, steps, lengths, q, r)
            if a == 0 and n == 6 and q == 3:
                require(result[1] == (1, 1, 2, 1, 1, 0), result, 'collision at 2')
                print(f'i+2j  3->6  {result[0]} -> {result[1]}  energy {result[2]} -> {result[3]}')
    squares = 0
    for q, r, s in ((1, 2, 3), (2, 2, 3), (3, 2, 3), (6, 2, 3), (2, 3, 5), (5, 2, 5)):
        n = q*r*s
        for d in range(1, n):
            if gcd(d, n) != 1:
                continue
            for length in range(1, 2*n+2):
                mixed, ratio = check_square(q, r, s, d, length)
                squares += 1
                if (q, r, s, d, length) == (3, 2, 3, 1, 7):
                    require((mixed, ratio) == (Fraction(60, 49), 108), 'worked square')
                    print(f'[0,7) 3->6,9->18  mixed energy {mixed}'
                          f'  conditional mutual information log({ratio})/7')
    print(f'PASS | {len(examples)} intervals, {weighted} weight vectors, '
          f'{progressions} progressions, {len(boxes)*len(refinements)} box refinements, '
          f'{squares} divisor squares')


if __name__ == '__main__':
    main()
