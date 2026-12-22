"""Finite identities for MF.THM018–019, MF.LEM008 and MF.COR008.

The local donors and abstract Bernoulli boards are separate tests.
This does not assume or construct an odd multiperfect number.
"""
from fractions import Fraction as F
from itertools import product
from math import ceil, exp, gcd, isqrt, log, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def rep(p, m):
    return (p**m-1)//(p-1)


def depth(n, q):
    e = 0
    while n % q == 0:
        n //= q
        e += 1
    return e


def rows():
    assert rep(5, 3) == 31
    assert rep(17, 9) == 307*19*1270657
    assert rep(17, 3) == 307 and rep(17**3, 3) == 19*1270657
    for q in (31, 307, 19, 1270657):
        assert prime(q) and q % 3 == 1
    primes = [p for p in range(2, 500) if prime(p)]
    cuts = powers = edges = 0
    for p in primes[1:19]:
        for m in range(2, 46):
            n = rep(p, m)
            orders = [(q, depth(n, q), m//gcd(m, q-1))
                      for q in primes if n % q == 0 and m % q]
            for ell in primes:
                if m % ell:
                    continue
                v = rep(p**(m//ell), ell)
                assert n == rep(p, m//ell)*v
                assert v**ell >= p**((ell-1)*(m-1))
                if n % ell:
                    cuts += 1
                    for q in primes:
                        if v % q == 0:
                            assert q != ell and q % ell == 1
                            assert rep(q, m) % ell == 0
                a = ell
                while m % a == 0:
                    shortened = rep(p, m//a)
                    part = 1
                    for q, e, t in orders:
                        if t % a == 0:
                            edges += 1
                            assert depth(shortened, q) == e
                            part *= q**e
                    assert shortened % part == 0 and shortened**a <= n
                    powers += 1
                    a *= ell
    return cuts, powers, edges


def board(rates):
    return [(bits, prod(a if z else 1-a for z, a in zip(bits, rates)))
            for bits in product((0, 1), repeat=len(rates))]


def moment(data, weights, h):
    return sum(mass*sum(w*i for w, i in zip(weights, bits))**h
               for bits, mass in data)


def dual():
    # The tilted density and the conjugate power cancel in exact rationals.
    tested = 0
    for a, b in product((F(1, 7), F(1, 4), F(1, 2), F(4, 5), F(1)), repeat=2):
        data = board((a, b))
        t = b*(1-a)/(a+b-2*a*b) if a*b < 1 else F(1, 2)
        w = (t, 1-t)
        u = moment(data, w, 2)
        for j in range(31):
            x = F(j, 30)
            assert moment(data, (x, 1-x), 2)-u == (a+b-2*a*b)*(x-t)**2
        if a == F(1, 2) and b == F(1, 4):
            assert (t, u, u/moment(data, w, 1)) == (F(1, 4), F(7, 32), F(7, 10))
        for h in range(2, 10 if a == b else 3):
            z = moment(data, w, h-1)
            u = moment(data, w, h)
            tilted = [(bits, mass*(bits[0]*t+bits[1]*(1-t))**(h-1)/z)
                      for bits, mass in data]
            means = [sum(bits[i]*mass for bits, mass in tilted) for i in range(2)]
            assert sum(v for _, v in tilted) == 1 and min(means) == u/z
            assert all(means[i] == u/z for i in range(2) if w[i])
            assert min(means)**h * z**h / u**(h-1) == u
            assert u >= a*b
            tested += 1
    return tested


def horizons():
    tested = 0
    for rates in product((.005, .125, .5, .99, 1.), repeat=3):
        data = board(rates)
        vals = [-log(a) for a in rates]
        J, s = sum(vals), len(vals)
        for K in (3.4, 5., 8., 13., 23., 50., 100.):
            D = min(J, K)
            t = K+s*log(K/s)
            w = [((a*D/J if J else 0)+(t-D)/s)/t for a in vals]
            assert min(w) > 0 and abs(sum(w)-1) < 1e-12
            m = moment(data, w, ceil(K))
            gap = max(0, K+log(m))-max(0, K-J)
            assert -1e-10 <= gap <= s*s/K*(1+.5*log(K/s)**2)+1e-10
            if J:
                w = [a/J for a in vals]
                for h in (1, 2, ceil(K), ceil(K+s*log(s))):
                    z = moment(data, w, h)
                    assert z >= exp(-J)-1e-12
                    assert log(z) <= -h*(1+log(J/h))+sum(log(2-a) for a in rates)+1e-10
            tested += 1
    # Boundary expansion at gamma=1, c=1/2, in the continuous variable v.
    for j in range(1, 31):
        v = F(1, j+1)
        assert v**3*F(2, 3) == 1-(1-v)*(1+v+v*v+v**3/3)-v**4/3
    return tested


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    print('PASS cuts, shortened rows, paid edges', *rows())
    print('PASS dual optima', dual(), 'finite horizons', horizons())
