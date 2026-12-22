"""Small independent checks for CH13. Use Python 3.9+ with assertions enabled."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def push(g, u):
    v = [0] * len(u)
    for i, t in enumerate(g):
        v[t] += u[i]
    return tuple(v)


def defect(g, u):
    return tuple(a-b for a, b in zip(push(g, u), u))


def total(*vectors):
    return tuple(map(sum, zip(*vectors)))


def partial_words():
    # State 2 is a common absorbing failure. Count first hits from each site.
    maps = [pair+(2,) for pair in product(range(3), repeat=2)]
    cases = 0
    for h, g, k in product(maps, repeat=3):
        gh = tuple(g[i] for i in h)
        kg = tuple(k[i] for i in g)
        kgh = tuple(k[i] for i in gh)
        for a, b in product(range(3), repeat=2):
            u = (a,b,0)
            first = (defect(h,u), defect(g,push(h,u)), defect(k,push(gh,u)))
            last = (push(kg,defect(h,u)), push(k,defect(g,u)), defect(k,u))
            assert total(*first) == total(*last) == defect(kgh,u)
            assert [v[2] for v in first] == [
                sum(u[i] for i in (0,1) if first_hit(i,(h,g,k)) == j)
                for j in range(3)]
            bh, bg = defect(h,u), defect(g,u)
            slack = sum(map(abs,bh))+sum(map(abs,bg))-sum(map(abs,defect(gh,u)))
            common = 0
            for y in range(3):
                pieces = [bh[i] for i in range(3) if g[i] == y]+[bg[y]]
                common += min(sum(max(t,0) for t in pieces), sum(max(-t,0) for t in pieces))
            assert slack == 2*common
            cases += 1
    u, h, g = (1,0,0), (1,0,2), (2,1,2)
    assert (push(g,defect(h,u))[2],defect(g,u)[2]) == (-1,1)
    return cases


def first_hit(i, word):
    for j,g in enumerate(word):
        i = g[i]
        if i == 2:
            return j


def directed_cuts(n, bound):
    # Enumerate every digraph without loops. Loops change no reachability cut.
    vertices = range(n)
    pairs = [(x,y) for x in vertices for y in vertices if x != y]
    masses = []
    for beta in product(range(-bound,bound+1),repeat=n):
        if sum(beta):
            continue
        src = [x for x in vertices for _ in range(-beta[x])]
        dst = [x for x in vertices for _ in range(beta[x])]
        masses.append((beta,src,dst))
    cases = 0
    for graph in range(1 << len(pairs)):
        edges = [e for j,e in enumerate(pairs) if graph >> j & 1]
        reach = [{v} for v in vertices]
        for x,y in edges:
            reach[x].add(y)
        for y in vertices:
            for x in vertices:
                if y in reach[x]:
                    reach[x].update(reach[y])
        cuts = [X for X in product((0,1),repeat=n) if all(X[x]<=X[y] for x,y in edges)]
        for beta,src,dst in masses:
            deficiency = max(-sum(b*t for b,t in zip(beta,X)) for X in cuts)
            # All possible occupied demand slots after each supply unit.
            matched = {0}
            for x in src:
                matched |= {mask | (1 << j) for mask in matched
                            for j,y in enumerate(dst) if y in reach[x] and not (mask >> j & 1)}
            assert len(src)-max(bin(mask).count("1") for mask in matched) == deficiency
            cases += 1
    return cases


def contrast(prefix, a, h):
    return 2*prefix[a+h]-prefix[a]-prefix[a+2*h]


def adjacent(primes, offset):
    M, phi = prod(primes), prod(p-1 for p in primes)
    prefix = [0]
    for i in range(3*M):
        prefix.append(prefix[-1]+(gcd(i-offset,M)==1))
    # Integer multiplicities for the divisor law, denominator phi.
    law = {1:1}
    for p in primes:
        law = {D*t:n*u for D,n in law.items() for t,u in ((1,p-2),(p,1)) if u}
    assert sum(law.values()) == phi and sum(D*n for D,n in law.items()) == phi*2**len(primes)
    peak, where = -1, []
    for h in range(M):
        obs = sum(contrast(prefix,a,h)**2 for a in range(M))
        assert obs == 2*sum(n*min(h%D,D-h%D) for D,n in law.items())
        if obs > peak:
            peak, where = obs, []
        if obs == peak:
            where.append(h)
    assert peak == phi*(2**len(primes)-(M%2))
    assert where == sorted({M//2,(M+1)//2})
    return M*M


def lifted_windows(primes, p):
    M = prod(primes)
    assert p > 2*M and all(p%q for q in range(2,p))
    cases = 0
    prefix = [0]
    for n in range(3*p*M):
        prefix.append(prefix[-1]+(gcd(n,p*M)==1))
    for h in range(1,M):
        L = M*((p*h)//M)
        for a in range(M):
            old = sum((gcd(a+i,M)==1)-(gcd(a+h+i,M)==1) for i in range(h))
            assert (L+p-1)//p == h and (2*L+p-1)//p == 2*h
            assert contrast(prefix,p*a,L) == -old
            cases += 1
    return cases


def counterexamples():
    M = 510510
    h = M//2
    phi = 92160
    assert (sum(gcd(i,h)==1 for i in range(0,809,2)),
            sum(gcd(i,h)==1 for i in range(1,809,2))) == (150,142)
    S = sum(gcd(i,M)==1 for i in range(809,809+h))
    assert (S,phi-S) == (46088,46072) and 2*S-phi > 2*7
    M,p,a = 9699690,23,1050594
    phi = prod(q-1 for q in (2,3,5,7,11,13,17,19))
    cuts = [(a+j*M+p-1)//p for j in range(3)]
    assert cuts == [45678,467404,889130]
    losses = [sum(gcd(i,M)==1 for i in range(x,y)) for x,y in zip(cuts,cuts[1:])]
    assert losses == [72114,72134]
    assert [phi-t for t in losses] == [1586766,1586746]
    assert losses[1]-losses[0] > 2*9
    return 2


def forward_matrix(q):
    # Compute supports by the literal odd-coordinate waits, never modular inverse rows.
    rows = [[] for _ in range(q)]
    for x in range(q):
        u = x if x%2 else x+q
        for j in range(3):
            y = (pow(4,j*q,9*q)*(3*u+1)-1)//3 % (3*q)
            if y%3:
                b = 4 if y%3 == 1 else 2
                rows[((b*y-1)//3)%q].append(x)
    return rows


def amplification(r):
    q = 3**r
    one = forward_matrix(q)
    rows = [[x] for x in range(q)]
    cases = 0
    for h in range(1,r+1):
        rows = [sorted(x for i in row for x in rows[i]) for row in one]
        s = 3**(r-h)
        c = F(2,3)**h
        B = c+(1-c)*s
        assert rows == rows[:s]*(3**h) and all(len(row) == 2**h for row in rows)
        active = {x for row in rows for x in row}
        assert len(active) == s*2**h == q*c
        # The candidate maximizer is constant on one contributing block plus every inactive site.
        parent = set(rows[0]) | (set(range(q))-active)
        probes = [tuple(int(i in parent) for i in range(q))]
        if r == 2:
            probes += list(product(range(3), repeat=q))
        for t in probes:
            n = sum(t)
            v = [sum(t[i] for i in row) for row in rows[:s]]
            m = sum(v)
            if not m:
                continue
            # Energies of normalized masses. Denominators n^2 and m^2.
            ei = q*sum(a*a for a in t)-n*n
            eo = s*sum(a*a for a in v)-m*m
            if s==1:
                assert eo == 0
            elif ei:
                left = eo*n*n*c.numerator*B.denominator
                right = ei*m*m*B.numerator*c.denominator
                assert left <= right
                exact = (sum(x>0 for x in v)==1 and
                         len({t[i] for i in range(q) if i not in active or i in rows[v.index(m)]})==1)
                assert (left==right) == exact
                if t is probes[0]:
                    assert exact
            cases += 1
    return cases


def depth(x):
    k = 0
    for _ in range(100):
        if x == 1:
            return k
        if x%8==5:
            x = (x-1)//4
        else:
            x = (3*x+1)//(2 if x%4==3 else 4)
            k += 1
    raise AssertionError("initial odd did not reach 1")


def exponents():
    values = [depth(i) for i in range(1,121,2)]
    assert max(values) == values[48] == 42
    bases = [F(1,4), F(376,250), F(376,484)]
    for n, limits, margin in [(9,(211000,1583000,753000), F(1,100)),
                              (14,(89000,2043000,643000), F(1,100)),
                              (15,(74326,2149512,622863), F(1,1000))]:
        rho,u,v = [F(t,10**6) for t in limits]
        assert all(base**n < cap**8 for base,cap in zip(bases,(rho,u,v)))
        assert 1-rho-(u+v)/3 > margin
    return len(values)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to keep the checks enabled")
    print("partial words", partial_words())
    print("directed cuts", directed_cuts(3,3)+directed_cuts(4,1))
    print("adjacent windows", sum(adjacent(P,u) for P in [
        (2,), (3,), (2,3,5), (3,5,7), (2,3,5,7), (5,7)] for u in (0,2)))
    print("lifted windows", sum(lifted_windows(P,p) for P,p in [
        ((2,3),13), ((3,5),31), ((2,3,5),61)]))
    print("counterexamples",counterexamples())
    print("amplification",sum(amplification(r) for r in range(1,6)))
    print("depths and three endpoint comparisons",exponents())
