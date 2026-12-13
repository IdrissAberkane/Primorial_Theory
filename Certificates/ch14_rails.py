"""Exact finite checks for CH14.LEM007 through CH14.COR007, standard library only."""
from fractions import Fraction as F
from collections import Counter
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError('rail certificate failed')


def walk(x, word):
    for letter in word:
        if letter == 'V':
            x = 4*x+1
        else:
            x, remainder = divmod((2 if letter == 'A' else 4)*x-1, 3)
            if remainder:
                return None
    return x


def cycle(y, q, n):
    for _ in range(n):
        yield y % q
        y = 4*y+1


def tv(v):
    return sum(map(abs, v))*F(1, 2)


def flux(q, rho, rails):
    clock = list(cycle(1, q, q))
    check(sorted(clock) == list(range(q)) and next(cycle(walk(1, 'V'*q), q, 1)) == 1)
    p, b = [F(0)]*q, [F(0)]*q
    for start, n, a in rails:
        for j, y in enumerate(cycle(start, q, n)):
            p[clock.index(y)] += a*rho**j
        z = clock.index(start % q)
        b[z] += a
        b[(z+n) % q] -= a*rho**n
    w = sum(p)
    u = [x-w/q for x in p]
    v = [x-(1-rho)*w/q for x in b]
    check(all(u[i]-rho*u[i-1] == v[i] for i in range(q)))
    check(tv(u) <= cap(q, q//2, rho)*tv(v))
    return tv(u)/w


def cap(q, d, r):
    return F(d*(q-d), q) if r == 1 else (1-r**d)*(1-r**(q-d))/((1-r)*(1-r**q))


def test_dipoles(q, r):
    for d in range(1, q):
        if r == 1:
            inv = [int(j < d)-F(d, q) for j in range(q)]
        else:
            inv = [(r**j-r**((j-d) % q))/(1-r**q) for j in range(q)]
        check(sum(inv) == 0 and tv(inv) == cap(q, d, r))
        check((tv(inv) == cap(q, q//2, r)) == (d in (q//2, q//2+1)))
        check(all((inv[j] > 0) == (j < d) and inv[j] for j in range(q)))
        check(all(inv[i]-r*inv[i-1] == int(i == 0)-int(i == d) for i in range(q)))


def autocorrs(q, vectors):
    # Polynomial representing a sum of squared Fourier moduli at primitive tones.
    c = [0]*q
    for v in vectors:
        for x, u in v.items():
            for y, w in v.items():
                c[(x-y) % q] += u*w
    # Reduce modulo the cyclotomic polynomial 1 + z^(q/3) + z^(2q/3).
    l = q//3
    return [c[j]-c[2*l+j % l] for j in range(2*l)]


def compare(lhs, a, rhs, b):
    check(all(x*a == y*b for x, y in zip(lhs, rhs)))


def energy(q, v):
    coarse = Counter()
    for x, m in v.items():
        coarse[x % (q//3)] += m
    return F(q*sum(x*x for x in v.values())-(q//3)*sum(x*x for x in coarse.values()),
             sum(v.values())**2)


def check_lifts(words, weights, j, p):
    """rho=1/p. All comparisons use integer autocorrelations or fractions."""
    q = 3**j
    l = q//3
    k = sum(c != 'V' for c in words[0])
    slots, slopes, tones = [[] for _ in range(q)], [Counter() for _ in range(q)], [Counter() for _ in range(q)]
    original, completed = [Counter() for _ in range(q)], [Counter() for _ in range(q)]
    for w, u in zip(words, weights):
        a = 2**sum(1 if c == 'A' else 2 for c in w)
        b = walk(7, w)
        check(b is not None and sum(c != 'V' for c in w) == k)
        slopes[a % q][b % q] += u
        # Independently enumerate which lift makes C^j legal at each slot.
        for t in range(q):
            x = 7+3**k*(t+(t % 2)*q)
            y = walk(x, w)
            check(y % q == (b+a*t) % q)
            original[t][y % q] += u
            for m, z in enumerate(cycle(y, q, q)):
                completed[t][z] += u*p**(q-1-m)
                if walk(z, 'C'*j) is not None:
                    slots[m].append(t)
        for m, z in enumerate(cycle(b, q, q)):
            target = ((1-(4**m-1)//3)*pow(4**m, -1, q)) % q
            check(slots[m].pop() == (target-b)*pow(a, -1, q) % q and not slots[m])
            if m < l:
                tones[(4**m*a) % q][z] += u*p**(l-1-m)
    compare(autocorrs(q, original), 1, autocorrs(q, slopes), q)
    compare(autocorrs(q, completed), p**(2*l)+p**l+1, autocorrs(q, tones), q*(p**q-1)**2)
    before, after = ([energy(q, v) for v in vs] for vs in (original, completed))
    factor = F((p-1)*(p**(2*l)-1), (p+1)*(p**(2*l)+p**l+1))
    if all(sum(bool(v) for v in slopes[d::3]) <= 1 for d in (1, 2)):
        check(sum(after) == factor*sum(before))
    if words == ('CVC', 'VAVA') and q == 9 and p == 4:
        check(before == [3]*9 and factor == F(819, 1387))
        check(after == [F(3*n, 1387) for n in (765, 693, 999)]*3)
    if q == 3 and p == 4:
        check(factor == F(3, 7))
        if words == ('C', 'VA'):
            check([x/2 for x in before] == [F(1, 4), F(1, 4), 1])


def main():
    check(walk(1, 'VAVC') == 17 and walk(1, 'VAVVA') == 35)
    check(flux(9, F(1), [(1, 4, 1), (17, 5, 1)]) == 0)
    check(flux(9, F(1), [(17, 5, 1), (35, 5, 1)]) == F(4, 9))
    check(flux(9, F(1, 4), [(1, 4, F(1, 4)), (17, 5, F(1, 52))]) > 0)
    for q, rho in product((3, 9, 27, 81), (F(1), F(1, 4), F(3, 5))):
        test_dipoles(q, rho)
        flux(q, rho, [(1, q+1, 5), (17, 2*q-1, 3), (35, q//2, 4)])
    families = [(('C', 'VA'), (1, 1)), (('CVC', 'VAVA'), (1, 1)),
                (('C', 'CV', 'VA', 'VAV', 'CVVV'), (5, 7, 3, 11, 2))]
    for (words, weights), j, p in product(families, (1, 2, 3), (2, 4, 8)):
        check_lifts(words, weights, j, p)
    print('CH14 rails OK | 348 dipoles | 15 rail populations | 27 exact conditional spectra and suffix tests')


if __name__ == '__main__':
    main()
