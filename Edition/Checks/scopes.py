"""Independent finite checks for SCOPE. Python 3, standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, gcd, isqrt, log, log1p, prod


def prime(n):
    return n > 1 and all(n % t for t in range(2, isqrt(n) + 1))


PRIMES = [n for n in range(2, 502) if prime(n)]


def old(p):
    return [r for r in PRIMES if r <= p]


def distance(n, r):
    return min(n % r, (-n) % r)


def intervals(a):
    assert 0 < a <= F(1, 2)
    if a >= F(1, 3):
        return [(F(0), F(1))]
    m = ceil((1-a)/(2*a))
    return [(F(0), (1+a)/m), (1-a, F(1))] + [
        ((1-a)/j, (1+a)/j) for j in range(2, m)]


def joint(a, b):
    answer = 0.0
    for lo, hi in intervals(a):
        if hi <= 2*b:
            answer += float(hi-lo)
        else:
            answer += float(max(0, 2*b-lo)) + float(2*b)*log(hi/max(lo, 2*b))
    return answer


def alignments():
    radii = [F(1, j) for j in (2, 3, 5, 6, 8, 29)]
    for q in PRIMES[2:35]:
        for r in old(q-1):
            x = F(r, q)
            for a in radii:
                hit = any(lo <= x <= hi for lo, hi in intervals(a))
                assert hit == (distance(q, r) <= a*q)
                assert (distance(q*q, r) <= a*q) == (
                    x*min(F(q*q % r, r), 1-F(q*q % r, r)) <= a)
            shifts = {u for u in range(-r, r+1)
                      if (q+u) % r == 0 and (q*q+u) % r == 0}
            assert bool(shifts) == (-1 in shifts) == ((q-1) % r == 0)
    a = F(1, 5)
    assert sum(hi-lo for lo, hi in intervals(a)) == F(4, 5)
    assert abs(joint(a, a) - 0.4*(1+log(15/8))) < 1e-14
    assert joint(a, a) > 0.8*0.4*(1+log(2.5))
    for j in (11, 80, 999):
        h = F(1, j)
        assert abs(joint(h, h)-4*h) <= 10*h*h


def poll(d, v):
    d, v = float(d), float(v)
    kl = v*log(v/d) if v else 0
    if v < 1:
        kl += (1-v)*(log1p(-v)-log1p(-d))
    x = v/d
    principal = d*(x*log(x)-x+1 if x else 1)
    if v < 1:
        assert (v-d)**2/(2*(1-min(v,d))) <= kl-principal+1e-13
        assert kl-principal <= (v-d)**2/(2*(1-max(v,d))) + 1e-13
    assert -1e-14 <= kl <= v*log(1/d)-log1p(-d)+1e-13
    return kl


def binary():
    for d, v in product(range(1, 50), range(51)):
        poll(F(d, 50), F(v, 50))
    for p in (5, 7, 11):
        rlist = old(p)
        P = prod(rlist)
        for H in ((0,), (0, 2), (0, 6, 12), (0, 30, 60, 90)):
            nu = [len({h % r for h in H}) for r in rlist]
            d = prod(F(r-j, r) for r, j in zip(rlist, nu))
            vals = [all(gcd(n+h, P) == 1 for h in H) for n in range(P)]
            assert d == F(sum(vals), P)
            l = p*p-p-2
            doubled = vals+vals
            totals = [sum(doubled[i:i+l]) for i in range(P)]
            assert sum(totals) == l*sum(vals)
            for count in set(totals):
                poll(d, F(count, l))
    assert poll(1e-100, 1e-50) < 1e-45
    assert 0.97 < poll(1e-100, 1/log(1e100)) < 1


def strict(c, D):
    return gcd((c-1)*(c+1), D) == 1


def density(p):
    return F(prod(r-2 for r in old(p) if r > 3), prod(old(p)))


def centres(p):
    P = prod(old(p))
    return [x for x in range(p+2, p*p) if strict(x, P)]


def mirrors():
    for p, count, hits in ((5,6,6), (7,11,9), (11,25,15),
                           (13,33,14), (17,54,21)):
        P = prod(old(p))
        lo = set(range(2, p*p+1))
        hi = set(range(P-p*p, P-1))
        good = {n for n in lo if gcd(n, P) == 1}
        other = {n for n in hi if gcd(n, P) == 1}
        assert good == {n for n in lo if n > p and prime(n)}
        assert len(good) == count and {P-n for n in good} == other
        assert sum(map(prime, other)) == hits
        if p == 5:
            assert max(hi) < 7**2 and sum(map(prime, hi)) == 7
        if p == 7:
            assert {n for n in other if not prime(n)} == {169, 187}


def length(p):
    return p*p-p-2


def frozen():
    cases = 0
    for p,q in zip(PRIMES[2:17], PRIMES[3:18]):
        P = prod(old(p))
        for D in range(1, p+2):
            if P % D:
                continue
            floor_step = (q-2)*(length(q)//D) - q*ceil(F(length(p), D))
            assert floor_step > 0
            f = sum(strict(x, D) for x in range(D))
            C = {}
            for t in (p, q):
                blocks, rest = divmod(length(t), D)
                C[t] = [f*blocks + sum(strict(t+2+x+u, D)
                                        for x in range(rest)) for u in range(D)]
                assert sum(C[t]) == length(t)*f
                if t <= 11:
                    wheel = prod(old(t))
                    marked = [x for x in range(wheel) if strict(x, wheel)]
                    full = [sum((x-u-t-2) % wheel < length(t) for x in marked)
                            for u in range(wheel)]
                    for u in range(D):
                        assert F(sum(full[u::D]), wheel//D) == (
                            C[t][u] * density(t) / F(f, D))
            assert (q-2)*min(C[q])-q*max(C[p]) >= f*floor_step
            cases += D
    return cases


def physical():
    assert centres(13) == [18,30,42,60,72,102,108,138,150]
    assert 169*density(13) == F(117,14)
    assert length(11)*density(11)-length(7)*density(7) == F(266,77)
    for p, q in zip(PRIMES[2:25], PRIMES[3:26]):
        g = q-p
        delta = density(p)*((g-1)*(2*p+g-2)+F(4,q))
        assert delta == length(q)*density(q)-length(p)*density(p) > 0
        G = [n for n in range(p*p+1,q*q-1) if prime(n) and prime(n+2)]
        if (p,q)==(7,11):
            assert G == [59,71,101,107]
        assert len(centres(q))-len(centres(p)) == len(G)-int(prime(q+2))
        if g == 2:
            assert not prime(q+2)


def marked_changes():
    for p in (5,7,11):
        P = prod(old(p))
        E = {c for c in range(P) if strict(c, P)}
        losses = [sum((c+u) % P not in E for c in E) for u in range(P)]
        smallest = min(losses[1:])
        assert smallest == len(E)//(p-2)
        minimizers = [u for u, b in enumerate(losses) if b == smallest]
        assert len(minimizers) == 2
        assert all(u % (P//p) == 0 and distance(u,p) == 2 for u in minimizers)
        if p == 7:
            assert minimizers == [30,180]
        if p <= 7:
            local = [{c % r for c in E} for r in old(p)]
            options = [list(combinations(range(r), len(e)))
                       for r,e in zip(old(p),local)]
            observed = set()
            for row in product(*options):
                common = prod(len(e.intersection(f)) for e,f in zip(local,row))
                actual = sum(all(c % r in f for r,f in zip(old(p), row)) for c in E)
                assert actual == common
                observed.add(len(E)-actual)
            assert min(observed-{0}) == smallest


if __name__ == '__main__':
    alignments()
    binary()
    mirrors()
    cases = frozen()
    physical()
    marked_changes()
    print('SCOPE checks passed, including', cases, 'fixed phase comparisons.')
