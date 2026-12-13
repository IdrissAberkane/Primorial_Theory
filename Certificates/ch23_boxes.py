"""Finite integer and rational checks for the cancellation sets and the cost of protection."""
from math import gcd, prod
from fractions import Fraction as F
from itertools import product


def divisors(Q):
    return [d for d in range(1, Q+1) if Q % d == 0]


def factors(Q):
    n = Q
    for q in range(2, Q+1):
        m = 1
        while n % q == 0:
            n //= q
            m *= q
            yield q, m


def losses(Q, H, L):
    return {d: {i for i, (h, l) in enumerate(zip(H, L)) if h % d and h*l % d == 0}
            for d in divisors(Q)[1:]}


def counts(Q, H, L, S=(), z=None):
    if z is None:
        z = [0]*len(H)
    v = [1]+[0]*(Q-1)
    for i, (h, l) in enumerate(zip(H, L)):
        R = (z[i],) if i in S else range(l)
        w = [0]*Q
        for a, mass in enumerate(v):
            if mass:
                for t in R:
                    w[(a+h*t) % Q] += mass
        v = w
    return v


def subsets(n):
    return [set(i for i, b in enumerate(mask) if b) for mask in product((0, 1), repeat=n)]


def erasures():
    cases = 0
    sets = subsets(3)
    for q in range(2, 14):
        for h in range(q):
            for lengths in product((1, 2, 3, 4), repeat=3):
                H = (1, h, h+2)
                rows = losses(q, H, lengths).values()
                for S in sets:
                    v = counts(q, H, lengths, S)
                    assert (max(v)==min(v)) == all(C-S for C in rows)
                    cases += 1
    # Distinct output integers can change the balance.
    assert counts(2, [1, 1], [2, 2]) == [2, 2]
    assert [x % 2 for x in sorted(set(i+j for i in range(2) for j in range(2)))] == [0, 1, 0]
    return cases


def leading():
    cases = 0
    for q in range(2, 9):
        for h in range(q):
            H = [1, h, h+1]
            for L in product((2, 3), repeat=3):
                for w in ([1, 1, 1], [2, 3, 4]):
                    wt = lambda S: sum(w[i] for i in S)
                    r = min(map(wt, losses(q, H, L).values()))
                    # Clear denominators by the nominal address count times q.
                    for z in product(*(range(l) for l in L)):
                        C = [0]*q
                        for S in subsets(3):
                            if wt(S) != r:
                                continue
                            v = counts(q, H, L, S, z)
                            copies = prod(L[i] for i in S)
                            for a in range(q):
                                C[a] += q*copies*v[a]-prod(L)
                        assert any(C) and sum(C)==0
                        cases += 1
    return cases


def ramanujan(d, a):
    # Subtract exact smaller orders from the sum over all dth roots.
    completed = {}
    for z in divisors(d):
        completed[z] = (z if a % z == 0 else 0)-sum(b for y, b in completed.items() if z % y == 0)
    return completed[d]


def full_turns():
    cases = 0
    for q, H in [(q, [1, 2, 3]) for q in range(2, 13)] + [(30, [2, 3, 5])]:
        L = [q//gcd(q, h) for h in H]
        for z in ([0, 0, 0], [l-1 for l in L], [l//2 for l in L]):
            origin = sum(h*x for h, x in zip(H, z))
            for rates in ([F(i, 12)]*3 for i in range(13)):
                v = [F(0)]*q
                for S in subsets(3):
                    a = counts(q, H, L, S, z)
                    coeff = prod(r if j in S else 1-r for j, r in enumerate(rates))/sum(a)
                    for x, b in enumerate(a):
                        v[x] += coeff*b
                for x in range(q):
                    assert q*v[x]-1 == sum(ramanujan(d, x-origin)*prod(rates[i] for i in C)
                                            for d, C in losses(q, H, L).items())
                    cases += 1
                t = rates[0]
                if q==30 and t<=F(2, 3):
                    assert sum(max(F(0), b-F(1, q)) for b in v) == t*t*(32-12*t)/30
    return cases


def priority(Q, H, s):
    L = [1]*len(H)
    for q, m in factors(Q):
        visible = [j for j, h in enumerate(H) if h % m]
        if len(visible)<s:
            return None
        for j in visible[:s]:
            L[j] *= q
    return L


def spending():
    cases = 0
    for q in [2, 4, 6, 8, 9, 10, 12, 15, 18, 30, 36, 60, 72]:
        for H in product(divisors(q), repeat=3):
            for s in (1, 2, 3):
                L = priority(q, H, s)
                assert (L is not None)==all(sum(h % p != 0 for h in H) >= s for p, _ in factors(q))
                if L:
                    assert prod(L) == q**s
                    for S in subsets(3):
                        if len(S) < s:
                            assert len(set(counts(q, H, L, S))) == 1
                    cases += 1
    assert priority(12, [1, 2, 3], 2)==[12, 6, 2]
    assert priority(30, [2, 3, 5], 2)==[15, 10, 6]
    return cases


def capped():
    cases = 0
    for q in range(2, 12):
        for H in product(range(1, 4), repeat=3):
            for caps in ((4, 2, 5), (2, 4, 4)):
                unrestricted = [None]*4
                reduced = [None]*4
                for L in product(*(range(1, cap+1) for cap in caps)):
                    price = sum(i*(v-1) for i, v in enumerate(L, 1))
                    l = [gcd(v, q//gcd(q, h)) for h, v in zip(H, L)]
                    assert losses(q, H, L)==losses(q, H, l)
                    r = min(map(len, losses(q, H, L).values()))
                    assert prod(L) % (q**r) == 0
                    for s in range(1, r+1):
                        for tab in [unrestricted]+([reduced] if tuple(l)==L else []):
                            if tab[s] is None or price<tab[s]:
                                tab[s] = price
                    cases += 1
                assert unrestricted==reduced
    return cases


if __name__ == '__main__':
    print(f'PASS CH23 C | {erasures()} erasures, {leading()} leading vectors, '
          f'{full_turns()} translated masses, {spending()} optimal boxes, {capped()} capped designs')
