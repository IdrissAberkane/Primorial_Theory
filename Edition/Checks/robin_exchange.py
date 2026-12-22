"""Robin's two answers and a prime drawn once. Standard library only.

Run with assertions. Check the book's finite examples directly. The support
limits and the strict comparison over every n > 5040 use the written proofs.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


def height(n, q):
    j = 0
    while n % q == 0:
        n //= q
        j += 1
    return j


def price(b):
    return 1-2*b if b <= F(1, 3) else (1-b)**2/(4*b)


def prices():
    # The independent dual witnesses have all coefficients fixed by b.
    # Check the signed laws by their moments and their actual negative parts.
    for i in range(1201):
        b = F(i, 1200)
        z = (1-b)/2
        if b <= F(1, 3):
            law = {0: -z, F(1, 2): 2*(1-b), 1: -(1-3*b)/2}
            assert 2*(1-b)-1 == price(b)
        else:
            star = b/(b+z)
            law = {0: -(z*z/b), star: (b+z)**2/b}
            assert star >= F(1, 2)
            assert 1-2*(b+z)/star+b/star**2 == -price(b)
        assert [sum(t**j*w for t, w in law.items()) for j in range(3)] == [1, b+z, b]
        assert -sum(min(0, w) for w in law.values()) == price(b)
    assert price(F(105, 311)) == F(103**2, 311*105)
    return 1201


def ratio(n):
    return sum((F(1, d)+F(d, n) if d*d < n else F(1, d))
               for d in range(1, isqrt(n)+1) if n % d == 0)


def enumerate_cells(n, ps):
    # When G=gcd(address,M), G divides n iff all caps succeed.
    # Grouping by G costs one gcd per address. No geometric approximation.
    m = n*prod(ps)
    census = Counter(gcd(i, m) for i in range(m))
    assert sum(census.values()) == m
    w = prod(1-F(1, q) for q in ps[1:])
    for g, count in census.items():
        if n % g == 0:
            assert count == m*w/(2*g)
    a = 1-F(1, 2**(height(n, 2)+1))
    R = ratio(n)
    tests = 0
    for use in product((False, True), repeat=len(ps)-1):
        kept = tuple(q for q, yes in zip(ps[1:], use) if yes)
        rs = ratio(prod(q**height(n, q) for q in kept))
        base = Counter()
        for g, count in census.items():
            label = tuple(q for q in kept if g % q == 0)
            base[g & (g-1) == 0, n % g == 0, label] += count
        labels = {s for _, _, s in base}
        for h in (F(1), F(20, 39), F(1, 2), F(1, 3)):
            obs = Counter()
            for (x, y, flag), freq in base.items():
                obs[x, y, flag] += h*freq
                obs[x, False, flag] += (1-h)*freq
            totals = [sum(obs[x, y, flag] for flag in labels)
                      for x, y in ((0, 0), (1, 0), (0, 1), (1, 1))]
            r, joint = h*R/2, h*a
            kept_mass = m-totals[0]
            assert kept_mass == m*w*(1+r-joint)
            assert totals[1:] == [m*w*t for t in (1-joint, r-joint, joint)]
            tv = sum(abs(obs[1, 0, s]-obs[0, 1, s]) for s in labels)/kept_mass
            assert tv == (abs(1-r/rs)+r-r/rs)/(1+r-joint)
            if n == 10080:
                if h == 1:
                    gate = F(10, 11) if ps[-1] == 11 else F(1)
                    assert [700*t/m/gate for t in totals[1:]] == [5, 309, 315]
                    assert 700*totals[0]/m == 700-629*gate
                if h == F(20, 39):
                    assert [311*t/kept_mass for t in totals[1:]] == [103, 103, 105]
                    if kept == (3,):
                        assert tv == F(128, 311)
                        assert obs[0, 1, (3,)]*311 == 64*kept_mass
                    if kept == ps[1:]:
                        assert tv == F(206, 311)
            tests += 1
    return m, tests


def denominators():
    checked = 0
    for exps in product(range(1, 7), repeat=5):
        d = tuple(q**(a+1) for q, a in zip((2, 3, 5, 7, 11), exps))
        assert sum(F(1, x) for x in d).denominator == prod(d)
        checked += 1
    return checked


def swap(q, t, a, b, k):
    old = q**(a+1), t**(b+1)
    new = q**(b+1), t**(a+1)
    def row(pair):
        u, v = pair
        return [v**k*(u-1)**(k-r)+u**k*(v-1)**(k-r) for r in range(k+1)]
    delta = [prod(new)**k*x-prod(old)**k*y for x, y in zip(row(old), row(new))]
    assert delta[-1] > 0
    assert sum(comb(k, r)*x for r, x in enumerate(delta)) == 0
    good = [i for i, x in enumerate(delta) if x < 0]
    assert good == list(range(good[0], good[-1]+1))
    gain = sum(-comb(k, r)*delta[r] for r in good)
    return good, F(gain, (prod(old)*prod(new))**k)


def hidden():
    checked = 0
    for q, t in combinations((2, 3, 5, 7, 11, 13), 2):
        for a, b in combinations(range(1, 7), 2):
            for k in range(1, 25):
                swap(q, t, a, b, k)
                checked += 1
    assert swap(2, 3, 2, 5, 1)[1]/4 == F(3439, 186624)
    hits, cost = swap(2, 3, 2, 5, 32)
    assert hits == [1, 2] and F(18043329, 10**8) < cost/4 < F(18043330, 10**8)
    return checked


def thresholds():
    # Use the outward bounds for the threshold B_7(10080) h from
    # CH27.COR007. Here B_7(10080)=156/175. No float comparisons.
    for end in (450659936895, 450659936905):
        h = F(end, 10**12)*F(175, 156)
        r, a = F(39, 20)*h, F(63, 64)*h
        Z = 1+r-a
        assert F(50554, 100000) < h < F(50556, 100000)
        assert a/Z > F(1, 3) > a/(2-a)
        assert price(a/Z) < price(a/(2-a))
        assert F(95294, 10**7) < (1-r)/Z < F(95295, 10**7)
        assert F(4171829, 10**7) < (1+r-2*r*F(9, 13))/Z < F(4171830, 10**7)
    assert F(2*56, 220)*(1-F(1, 2**14)) > F(1, 2)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    thresholds()
    rows = [enumerate_cells(n, (2, 3, 5, 7, 11)[:m])
            for n, m in ((5040, 4), (8192, 3), (10080, 4), (10080, 5))]
    print('HARM', sum(x for x, _ in rows), 'addresses,', sum(y for _, y in rows),
          'flag and retention tests,', prices(), 'signed laws')
    print('EXCHG', denominators(), 'profiles,', hidden(), 'sorted word intervals')
