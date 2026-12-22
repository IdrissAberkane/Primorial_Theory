"""Finite tests of the two affine signs on a single common address."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n)+1))


def subsets(Q):
    for k in range(len(Q)+1):
        yield from combinations(Q, k)


def slices(p):
    Y = 1 << p.bit_length()
    plus, minus = ({j for j in range(p) if p < (2*j+1)*Y+s < p*p} for s in (1, -1))
    common = plus & minus
    a, b = min(common), max(common)
    assert common == set(range(a, b+1))
    assert plus-common == ({0} if p == Y-1 else set())
    assert minus-common == ({Y//8} if p == Y//2+1 else set())
    assert min(len(plus), len(minus)) >= p//4
    return Y, plus, minus, a, b


def physical(p):
    """Test actual zero separately, comparing with direct trial division."""
    Y, plus, minus, a, b = slices(p)
    M = prod(q for q in range(3, p+1, 2) if prime(q))
    out = []
    for sign, row in ((1, plus), (-1, minus)):
        terms = [(2*j+1)*Y+sign for j in row]
        accepted = [x for x in terms if gcd(x, M) == 1]
        assert accepted == [x for x in terms if prime(x)]
        out.append(len(accepted))
    return tuple(out)


def full(d, delta, Q):
    H = d * prod(F(q-2, q-1) for q in Q if delta % q)
    return 2*d-H, H


def conditional_square(Q, m, histogram):
    """Expand the centred endpoint square by four disjoint divisor factors."""
    M, units = prod(Q), prod(q-1 for q in Q)
    # Multiply the square by units*M². Multiply the long-divisor main term
    # by units*M. The check therefore needs no floating-point tolerance.
    square = main = 0
    for assignment in product(range(5), repeat=len(Q)):
        factors = [1]*5
        coeff = 1
        for q,j in zip(Q, assignment):
            factors[j] *= q
            if j == 0:
                coeff *= q-3
            if j == 4:
                coeff = -coeff
        if not coeff:
            continue
        _, A, B, D, C = factors
        x, y = A*C, B*C
        left, right = m//x, m//y
        both = sum((i-j) % D == 0 for i in range(x,m+1,x) for j in range(y,m+1,y))
        centred = (M*M*both - m*M*(left*(M//(y*D))+right*(M//(x*D)))
                   + m*m*(M*M//(x*y*D)))
        square += coeff*centred
        if D > m:
            assert both == m//(A*B*C)
            main += coeff*m*(M//(A*B*C))
    assert square == sum(n*(M*k-m*units)**2 for k,n in histogram.items())
    # D uses inclusion q/(q-1)². Its complement numerator is q²−3q+1.
    tail = sum(prod(q if q in A else q*q-3*q+1 for q in Q)
               for A in subsets(Q) if prod(A) > m)
    assert main == m*tail


def one_menu(p, Q):
    Y, plus, minus, a, b = slices(p)
    m, M = b-a+1, prod(Q)
    delta = Y*(m+1)-1
    d = F(prod(q-1 for q in Q), M)
    extra = plus != minus
    eta, H = full(d, delta, Q)
    rho = -1-a-b

    def axis(s):
        return [int(gcd((2*t+1)*Y+s, M) == 1) for t in range(M)]

    f, g = axis(1), axis(-1)
    assert all(f[u] == g[(-1-u) % M] for u in range(M))
    X = [sum(f[(u+j) % M] for j in plus) for u in range(M)]
    Yminus = [sum(g[(u+j) % M] for j in minus) for u in range(M)]
    assert sum(X) == len(plus)*M*d and sum(Yminus) == len(minus)*M*d
    changed = [False]*M
    w = Counter()
    h = 0
    for u in range(M):
        v = (rho-u) % M
        changed[u] = X[u] != Yminus[v] or Yminus[u] != X[v]
        first, last = f[(u+a-1) % M], g[(u+b+1) % M]
        h += first * last
        assert changed[u] == bool(extra and (first or last))
        if extra:
            bit = first if len(plus) > m else last
            k = (X[u] if len(plus) > m else Yminus[u]) - bit
            if bit:
                w[k] += 1
    assert h == M*H and sum(changed) == (M*eta if extra else 0)

    # Count both orientations directly. The second label is determined by the first.
    # Limit large period scans to a sample of proper projections plus the extremes.
    projections = {}
    for R in subsets(Q):
        L = prod(R)
        if M > 16000 and L not in (1, 3, 5, 15, p, M//p, M):
            continue
        if L == M:
            projections[L] = F(sum(changed), M)
        else:
            law, moved = Counter(), Counter()
            for u in range(M):
                key = (u % L, X[u], Yminus[u])
                law[key] += 1
                if changed[u]:
                    moved[key] += 1
            variation = sum(max(0, n-law[(rho-r) % L, j, i])
                            for (r, i, j), n in law.items())
            cancelled = sum(min(n, moved[(rho-r) % L, j, i])
                            for (r, i, j), n in moved.items())
            assert variation == sum(changed)-cancelled
            projections[L] = F(variation, M)
            if L == 1 and p == 5 and M == 15:
                assert law == {(0,1,1):6, (0,0,1):4, (0,0,2):3, (0,1,0):2}

        if extra:
            # Hiding T can lose at most twice the expected number of survivors
            # struck on the long side on retained addresses where its extra passes.
            dr = F(prod(q-1 for q in R), L)
            s = sum((F(1,q) for q in Q if q not in R), F(0))
            long_side = 1 if len(plus) > m else -1
            indices = plus if long_side == 1 else minus
            endpoint = a-1 if long_side == 1 else b+1
            passed = [gcd((2*t+1)*Y+long_side, L) == 1 for t in range(L)]
            raw = sum(sum(passed[(u+j) % L] for j in indices)
                      for u in range(L) if passed[(u+endpoint) % L])
            assert projections[L] >= full(dr, delta, R)[0]-2*s*F(raw, L)
    assert all(v <= z for i,v in projections.items() for j,z in projections.items() if j % i == 0)
    if extra:
        assert sum(w.values()) == M*d
        assert M*projections[1] >= max(w.values()) > 0
        assert projections[1]**2*(1+12*m) >= d*d
        # The conditional endpoint moment uses a consecutive run after a fixed hit.
        direct = Counter(sum(f[(u+j) % M] for j in range(1, m+1)) for u in range(M) if f[u])
        assert w == direct
        conditional_square(Q, m, direct)
        mu = sum(k*n for k,n in w.items())/(M*d)
        assert m*d-1 <= mu <= m*d
        # Include the diagonal and the prime three when checking the expansion.
        second = sum(prod(F(q-3+(i%q == 0)+(j%q == 0)+((i-j)%q == 0)
                            -(i%q == j%q == 0), q-1) for q in Q)
                     for i in range(1,m+1) for j in range(1,m+1))
        assert second*M*d == sum(k*k*n for k,n in w.items())
    else:
        assert all(v == 0 for v in projections.values())
    return d, H, projections


def check():
    primes = [p for p in range(5, 1010, 2) if prime(p)]
    values = {p:physical(p) for p in primes}
    assert [p for p in primes if slices(p)[1] != slices(p)[2]] == [5,7,17,31,127,257]
    assert [values[p] for p in (5,7,11,13,17,23)] == [(0,2),(1,1),(2,2),(2,2),(1,2),(2,3)]
    menus = labels = steps = shifts = 0
    for p in (5,7,11,13,17):
        Q = tuple(q for q in range(3,p+1,2) if prime(q))
        Y, plus, minus, a, b = slices(p)
        delta = Y*(b-a+2)-1
        results = {}
        for A in subsets(Q):
            d,H,dist = one_menu(p,A)
            M = prod(A)
            menus += 1
            labels += len(dist)
            shifts += M
            results[A] = d,H,dist[M]
            for q in A:
                old = tuple(r for r in A if r != q)
                prev, joint, price = results[old]
                if plus != minus:
                    loss = price/q if delta % q == 0 else 2*(prev-joint)/q
                    assert dist[M] == price-loss
                    assert price/prev <= dist[M]/d
                else:
                    assert dist[M] == price == 0
                steps += 1
        if p == 5:
            assert dist == {1:F(1,3),3:F(8,15),5:F(2,5),15:F(8,15)}
        if p == 7:
            assert dist[1] == F(8,21) and dist[105] == F(27,35)
        if p == 17:
            assert dist[1] == F(4076,17017) and dist[prod(Q)] == F(9318,17017)
    print('PASS |',len(primes),'physical slices,',menus,'menus,',shifts,'addresses,',
          labels,'retained label laws and',steps,'prime additions.')


if __name__ == '__main__':
    check()
