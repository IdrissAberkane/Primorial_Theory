"""Finite checks for Session 028.1. Use integer counts on exact CRT cells."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import prod


def cells(n, d):
    assert n % d == 0
    return [sum(1 << x for x in range(i,n,d)) for i in range(d)]


def tower():
    n = 15
    parts = {d: cells(n,d) for d in (1,3,5,15)}
    predicate = sum(1 << x for x in range(n) if x%3 == 0 or x%5 == 0)
    splits = 0
    for A in range(1 << n):
        # T, scaled by the wheel size, evaluated on every cell.
        T = {d: [d*(A & c).bit_count() for c in cs] for d,cs in parts.items()}
        for d in T:
            assert sum(T[d]) == d*A.bit_count()
        # D, scaled by n cubed, by counting two independent continuations.
        D = {d: (n//d)*sum(2*t*(n-t) for t in T[d]) for d in T}
        for d,e in ((1,3),(3,15),(1,5),(5,15)):
            assert all(sum(T[e][i::d]) == (e//d)*t for i,t in enumerate(T[d]))
            assert D[d]-D[e] == 2*(n//e)*sum(
                (u-T[d][j%d])**2 for j,u in enumerate(T[e]))
            assert all(T[d][j%d] not in (0,n) or u == T[d][j%d]
                       for j,u in enumerate(T[e]))
            splits += 1
        if A == predicate:
            assert [Q(T[d][5%d],n) for d in (1,3,15)] == [Q(7,15),Q(1,5),Q(1)]
            assert [Q(D[d],n**3) for d in (1,3,15)] == [Q(112,225),Q(48,225),0]
    print('Events, refinements, terminal orders |', 1 << n, splits, 2)


def certificates():
    primes=(3,5,7,11,13)
    for k in range(1,len(primes)+1):
        ps=primes[:k]
        n=prod(ps)
        menus=[s for r in range(k+1) for s in combinations(ps,r)]
        unresolved = [0,0]
        for x in range(n):
            # For either infinite disjunction, a finite cell is sufficient
            # exactly when its specified residues include a witness.
            for i,yes in enumerate((True,False)):
                w={q for q in ps if (x%q==0)==yes}
                if not w:
                    unresolved[i] += 1
                    continue
                cheapest=min(prod(s) for s in menus if w.intersection(s))
                assert cheapest == min(w)
        assert unresolved == [prod(p-1 for p in ps),1]
        if k == 3:
            assert unresolved == [48,1]
    print('Certificate minima | five wheels, largest', n, 'unresolved', unresolved)


@lru_cache(None)
def miss(menu,k):
    if not k:
        return Q(1)
    # Every nonzero outcome at q leaves the same product on the unread axes.
    return min(Q(q-1,q)*miss(menu[:i]+menu[i+1:],k-1) for i,q in enumerate(menu))


def adaptive():
    primes=(3,5,7,11,13,17,19,23,29)
    pairs=0
    for n in range(len(primes)+1):
        for menu in combinations(primes,n):
            for k in range(n+1):
                assert miss(menu,k) == prod(Q(q-1,q) for q in menu[:k])
                pairs += 1
    print('Adaptive minimum | menu and budget pairs', pairs)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    tower()
    certificates()
    adaptive()
