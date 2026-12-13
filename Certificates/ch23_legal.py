"""Finite checks for the legal carrier record, (41)–(48)."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
from functools import lru_cache


@lru_cache(None)
def leaves(m):
    if m <= 0:
        return ('',)
    return tuple(w+a for a in 'ACV' for w in leaves(m-(1 if a == 'A' else 2)))


def execute(u, w):
    for a in w:
        if a == 'V':
            u = 4*u-1
        else:
            u, rem = divmod(2*u if a == 'A' else 4*u-1, 3)
            if rem:
                return None
    return u


def affine(w):
    M, D, d = 1, 1, 0
    for a in w:
        m = 2 if a == 'A' else 4
        M, D, d = M*m, D*(1 if a == 'V' else 3), m*d+(a != 'A')*D
    return M, D, d


def table(widths):
    for words in product(*(leaves(m) for m in widths)):
        bits, cost, prefix, unfinished = [], 0, [], 0
        for word, m in zip(words, widths):
            M, D, d = affine(word)
            assert M in [2**m, 2**(m+1)]
            bits.append((-d*pow(D, -1, 2**m)) % 2**m)
            cost += len(word)-word.count('V')
            prefix.append(cost)
            unfinished += (M > 2**m)
        yield tuple(bits), ''.join(words), tuple(prefix), unfinished


def record_test():
    checks = costs = 0
    for ms in [(m,) for m in range(1, 7)]+[(2, 2), (3, 1), (1, 2, 1), (2, 3)]:
        classes = defaultdict(list)
        for beta, word, pref, d in table(ms):
            M, D, offset = affine(word)
            assert D == 3**pref[-1] and M == 2**(sum(ms)+d)
            classes[beta].append((pref,d))
            for u in range(1, D*3+1):
                y = execute(u,word)
                if y is None:
                    assert (M*u-offset) % D
                else:
                    assert D*y == M*u-offset
                    assert (u - pow(M,-1,D*3)*(offset + D*(y % 3))) % (3*D) == 0
                checks += 1
        assert len(classes) == 2**sum(ms)
        hist = Counter()
        for vals in classes.values():
            j = min(p[-1] for p,d in vals)
            D = vals[0][1]
            assert all(d == D for _,d in vals)
            assert Counter(p[-1] for p,d in vals) == {j+i:comb(D,i) for i in range(D+1)}
            hist[j] += 1
        assert hist == {i:comb(sum(ms),i) for i in range(sum(ms)+1)}
        for caps in product(*(range(1+sum(ms[:i+1])) for i in range(len(ms)))):
            actual = sum(any(all(x <= y for x,y in zip(p,caps)) for p,_ in vals)
                         for vals in classes.values())
            model = sum(all(sum(bits[:sum(ms[:i+1])]) <= c for i,c in enumerate(caps))
                        for bits in product([0,1],repeat=sum(ms)))
            assert actual == model
            costs += 1
    return checks,costs


def budget_test():
    # Exhaust all assignments of half units to records by minimum cost.
    cases = 0
    for m in range(1, 7):
        for k in range(m+1):
            prices = [j for j in range(k+1) for _ in range(comb(m,j))]
            amounts = {0:0}
            for p in prices:
                nxt = {}
                for x,c in amounts.items():
                    for take in (0,1,2):
                        nxt[x+take] = min(nxt.get(x+take,10**9), c+p*take)
                amounts = nxt
            for x,c in amounts.items():
                assert c == sum(sorted(prices+prices)[:x])
                cases += 1
    return cases


def wait_test():
    total = starts = 0
    for ms in [(1,), (2,), (3,), (1,1), (1,2), (2,2)]:
        M = sum(ms)
        Q = 3
        data = list(table(ms))
        s = len(ms)
        cs = next(i for i in range(1,s+1) if 3**(i+s) >= 4**s)
        b = F(comb(M,M//2),2**M)
        for K in range(M+1):
            P = Q*3**K
            direct = [set() for _ in range(P)]
            clock = [set() for _ in range(P)]
            times = {}
            u = 1
            for t in range(P):
                u = (4*u-1) % P
                times[u] = t
            assert len(times) == P
            u = 1
            for t in range(P):
                u = 4*u-1
                for beta,word,cost,d in data:
                    if cost[-1] > K:
                        continue
                    v = execute(u,word)
                    if v is not None:
                        direct[t].add((beta,v%Q))
                        total += 1
            for beta,word,cost,d in data:
                if cost[-1] > K:
                    continue
                m,D,x = affine(word)
                for a in range(Q):
                    residue = (pow(m,-1,D*Q)*(x+D*a)) % (D*Q)
                    for z in range(residue,P,D*Q):
                        clock[times[z]].add((beta,a))
            assert direct == clock
            for H in sorted({1,3,6,9,13,27,P}):
                p = F(sum(comb(M,j) for j in range(M+1) if j>K or 3**j*Q>H),2**M)
                err = []
                for h in range(P):
                    seen = set().union(*(direct[(h+t)%P] for t in range(H)))
                    if ms == (2,) and H==6 and h==0 and K in (1,2):
                        counts = [sum(b0==(i,) for b0,_ in seen) for i in range(4)]
                        assert counts == ([0,2,2,3] if K==1 else [1,2,3,3])
                    e = 1-F(len(seen),2**M*Q)
                    assert 0<=p-e<=(cs+F(3,2))*b+F(2**s,Q)
                    if H>=P:
                        assert e == p
                    err.append(e)
                    starts += 1
                assert p-sum(err)/P <= (cs+F(3,2))*b
    return total,starts


if __name__ == '__main__':
    a,b = record_test()
    c = budget_test()
    d,e = wait_test()
    print(f'PASS CH23 F | {a} launch tests, {b} cumulative caps, {c} budget optima, {d} legal visits, {e} shifted windows')
