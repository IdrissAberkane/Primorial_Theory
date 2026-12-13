"""Finite tests for (49)–(56). Fraction arithmetic unless otherwise stated."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, prod


def subsets(B):
    for k in range(len(B)+1):
        yield from combinations(B, k)


def high_differences():
    cases = 0
    for B in subsets([3, 5, 7, 11, 13]):
        if not B:
            continue
        for L in (1, 5, 12, 24, 39, 64, 87, 100, 156, 513):
            hits = Counter(sum(n % q == 0 for q in B) for n in range(1, L+1))
            pk = Counter()
            partial = []
            for Q in subsets(B):
                m = prod(Q)
                pk[len(Q)] += F(prod(q-1 for q in B if q not in Q), prod(B))
                s = F(sum(gcd(n, m) == 1 for n in range(1, L+1)), L)
                partial.append(abs(s-F(prod(q-1 for q in Q), m)))
            assert sum(pk.values()) == 1
            for k in range(1, len(B)+1):
                if prod(B[:k]) <= L:
                    continue
                assert max(hits) < k
                fd = gd = gap = F(0)
                for i in range(k+1):
                    z = F(i, k)
                    f = sum(v*z**j for j, v in hits.items())/L
                    g = prod(1-(1-z)/q for q in B)
                    assert g == sum(v*z**j for j, v in pk.items())
                    fd += (-1)**(k-i)*comb(k, i)*f
                    gd += (-1)**(k-i)*comb(k, i)*g
                    gap = max(gap, abs(f-g))
                assert fd == 0
                low = F(factorial(k), k**k)*sum(v for j, v in pk.items() if j >= k)
                assert low <= gd <= (2**k)*gap <= (2**k)*max(partial)
                if B == (7, 11, 13) and L == 64 and k == 2:
                    assert gd == F(59, 4004) and gap == F(5, 704)
                cases += 1
    return cases


def stopped():
    """Compare actual labelled distributions with the full bound in (53)."""
    tested = 0
    for a, d, L in product((0, 3, 7), (1, 2, 5, 7), (89, 231, 711, 1300)):
        qs = [q for q in (2, 3, 5, 7, 11, 13) if d % q]
        for cap in (1, 2):
            nu = {q: min(q-1, cap) for q in qs}
            record = lambda n: tuple(n % q if n % q < nu[q] else -1 for q in qs)
            mass = lambda row: F(prod(q-nu[q] if x == -1 else 1 for q, x in zip(qs, row)), prod(qs))
            dist = Counter(record(a+i*d) for i in range(L))
            tv = 1-sum(min(F(v, L), mass(row)) for row, v in dist.items())
            small = prod(q for q in qs if q <= 5)
            top = [q for q in qs if q > 5]
            for B in (3, 6, 12, 24, 60, 100):
                if B*13 > L:
                    continue
                # A coset of step coprime to 'small' has TV at most small/(4N).
                eps = min(F(1), F(small, 4*(L//B)))
                bound = F(0)
                for S in subsets(top):
                    m = prod(S)
                    weight = F(prod(2*nu[q] for q in S), m)
                    if m < B:
                        bound += weight*(eps+F(m, 2*L))
                    elif prod(S[:-1]) < B:
                        assert m < 13*B
                        bound += weight*F(3, 2)
                assert tv <= bound
                for s in (0, 1):
                    assert bound <= (eps+F(2, B**s))*prod(1+F(2*nu[q], q**(1-s)) for q in top)
                tested += 1
    return tested


def reflection():
    n = 0
    for P in (6, 30, 210, 2310, 30030):
        partial = [0]
        for i in range(2*P):
            partial.append(partial[-1]+(gcd(i, P) == 1))
        total = partial[P]
        for L in ({1, 13, 64, 156, 1001, 5005, 10010, 15015} if P > 2310 else range(1, min(P, 55))):
            scores = []
            for a in range(P):
                s = partial[a+L]-partial[a]
                c = partial[a+P]-partial[a+L]
                assert s*P-L*total == -(c*P-(P-L)*total)
                scores.append(s)
                n += 1
            if (P, L) == (30030, 64):
                assert min(scores) == 9 and max(scores) == 16
                assert max(abs(F(s*P, L*total)-1) for s in scores) == F(233, 768)
    return n


if __name__ == '__main__':
    print(f'PASS CH22 G | {high_differences()} difference bounds, {stopped()} labelled cuts, {reflection()} complementary pairs')
