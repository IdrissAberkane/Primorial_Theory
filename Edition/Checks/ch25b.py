"""Finite checks for the LATE supplements to CH25. No files are modified."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, exp, factorial, gcd, isqrt, log, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    factors = [p for p in divisors(n) if prime(p)]
    return 0 if any(n % (p*p) == 0 for p in factors) else (-1)**len(factors)


def shell_values(X, thin=False):
    return [2**a * 3**b for a in range(1, 2*X.bit_length()+1)
            for b in range(1, 2*X.bit_length()+1)
            if X < 2**a * 3**b < X*(2 if thin else X)]


def pierpont():
    # The diagonal and off-diagonal contributions use the same normalized tests.
    ps = [5, 7, 11, 13]
    P = prod(ps)
    V = prod(F(q-1, q) for q in ps)
    C = prod(1-F(1, (q-1)**2) for q in ps)
    groups = {}
    factors = {}
    for d in divisors(P):
        G = {1 % d}
        while True:
            new = G | {a*b % d for a in (2, 3) for b in G}
            if new == G:
                break
            G = new
        groups[d] = len(G)
        factors[d] = prod(F(1, q-2) for q in ps if d % q == 0)
        K = isqrt(len(G))+1
        shortest_sq = min(a*a+b*b for a, b in product(range(-K, K+1), repeat=2)
                          if (a or b) and pow(2, a, d)*pow(3, b, d) % d == 1 % d)
        assert shortest_sq <= 2*len(G)
    complete = C*sum(F(factors[d],groups[d]) for d in groups)
    cases = 0
    for X, thin in product((10, 30, 101, 1003), (False, True)):
        sites = shell_values(X, thin)
        H = len(sites)
        assert H
        survivors = [sum(gcd(v+1+t, P) == 1 for v in sites) for t in range(P)]
        assert F(sum(survivors), P) == H*V
        second = F(sum(s*s for s in survivors), P)/(H*V)**2
        residual = F(0)
        for d in groups:
            hits = Counter(v % d for v in sites)
            pd = F(sum(k*(k-1) for k in hits.values()), H**2)
            residual += factors[d]*(pd-F(1, groups[d]))
        assert second - complete == 1/(H*V)+C*residual
        assert second >= complete
        cases += P
    return cases


def conditional_thinning():
    # Compare complete joint laws of a single prime at n sites, with exact
    # enumeration of repeated classes and all independent labelled strikes.
    cases = 0
    for q in (7, 11, 13, 17):
        for n in range(1, 6):
            patterns = list(product(range(2), repeat=n))
            for reps in (list(range(n)), [i//2 for i in range(n)]):
                actual = Counter(tuple(int(a == u) for a in reps) for u in range(q))
                p = F(1, q)
                err = sum(abs(actual[v]*p-p**sum(v)*(1-p)**(n-sum(v))) for v in patterns)/2
                if len(set(reps)) == n:
                    assert err <= F(n*(n-1), q*q)
                else:
                    assert err <= F(2*n, q)
                cases += 1
        for n in range(1, 15):
            p = 1/q
            # The binomial to Poisson log price before discarding the diagonal.
            loss = n*((1-p)*log(1-p)+p)
            for k in range(n+1):
                mass = comb(n, k)*p**k*(1-p)**(n-k)
                loss += mass*sum(log(1-j/n) for j in range(k))
            assert -1e-10 <= loss <= p*p/2+n*p**3+1e-10
    return cases


def constellations():
    tested = 0
    prime_list = [2, 3, 5, 7, 11]
    P = prod(prime_list)
    def density(H):
        return prod(F(q-len({h % q for h in H}), q) for q in prime_list)
    for H in ((0, 6), (0, 2, 6), (0, 12), (0, 4, 10), (0, 8, 12, 14)):
        J = set(range(max(H))) - set(H)
        singles = sum(density(H+(j,)) for j in J)
        doubles = sum(density(H+ij) for ij in combinations(J, 2))
        loss = F(sum(all(gcd(n+h, P)==1 for h in H) and
                     any(gcd(n+j, P)==1 for j in J) for n in range(P)), P)
        assert singles - doubles <= loss <= singles
        assert (loss == 0) == (singles == 0)
        tested += P
    # Count the actual surviving semiprimes in a cube side below the square cutoff.
    for X in (101, 144, 999, 3000):
        z = isqrt(X)//2
        if (z+1)**3 <= X:
            continue
        tests = [n for n in range(z+1, X+1) if prime(n)]
        survivors = [n for n in range(1, X+1) if all(n%p for p in range(2, z+1))]
        assert len(survivors) == 1 + len(tests) + sum(a*b<=X for a in tests for b in tests if a<=b)
    return tested


def signs():
    def bias(A, B):
        counts = Counter(d%A for d in divisors(B))
        masses = Counter()
        for r in range(1, (A+1)//2):
            s = counts[r]+counts[-r%A]
            if s:
                masses[F(abs(counts[r]-counts[-r%A]), s)] += F(s, sum(counts.values()))
        return masses
    laws = [bias(21, 304), bias(7, 342)]
    optimum = {F(0):F(1,3), F(2,7):F(7,15), F(1):F(1,5)}
    def call(law, t):
        return sum(m*max(b-t, 0) for b,m in law.items())
    for i in range(101):
        t = F(i, 100)
        assert call(optimum, t) == max(call(law, t) for law in laws)
    # Construct the two martingale projections explicitly. Split strong
    # outcomes to exactly one and all others to zero for the first projection.
    assert optimum[1] == laws[0][1]
    assert optimum[1] + optimum[F(2,7)] == laws[1][F(1,2)]
    assert optimum[1] + F(2,7)*optimum[F(2,7)] == F(1,2)*laws[1][F(1,2)]
    return 101


def input_menus():
    hits = laws = 0
    for a in (4, 5):
        primes = [p for p in range(2, 450) if prime(p)]
        for ell in primes:
            if a % ell == 0:
                continue
            available = [b for b in divisors(ell+1) if (b+1) % a == 0]
            assert len({-b%ell for b in available}) == len(available)
            for p in primes:
                if p<=max(a, ell) or p%a != 1:
                    continue
                for b in available:
                    if (p+b)%ell:
                        continue
                    x = (p+b)//a
                    t = (ell+1)//b
                    assert F(1,x) + F(1,t*p*x//ell) + F(1,t*p*x) == F(a,p)
                    hits += 1
        ps = [p for p in primes if a%p and p<30]
        labels = {q:{-b%q for b in divisors(q+1) if (b+1)%a==0} for q in ps}
        t = {q:len(labels[q]) for q in ps}
        S = sum(F(t[q], q) for q in ps)
        density = prod(1-F(t[q], q) for q in ps)
        for J in range(0, len(ps)+1, 2):
            approx = sum((-1)**j*prod(F(t[q], q) for q in Fset)
                         for j in range(J+1) for Fset in combinations(ps, j))
            assert 0 <= approx-density <= S**(J+1)/factorial(J+1)
            laws += 1
    return hits, laws


def cube_lifts():
    def distribution(M):
        one = Counter(x**3 % M for x in range(M))
        two = Counter()
        three = Counter()
        for x, y in product(one, repeat=2):
            two[(x+y)%M] += one[x]*one[y]
        for x, y in product(one, two):
            three[(x+y)%M] += one[x]*two[y]
        return three
    laws = [distribution(3**k) for k in range(7)]
    depth_checks = branch_checks = 0
    for k in range(3, 7):
        for N in range(3**k):
            raw = (laws[2][N%9]-27*(N%9==0))*3**(2*k-4)
            if N%27==0:
                raw += 3**6*laws[k-3][N//27]
            assert laws[k][N] == raw
            depth_checks += 1
    extend = Counter()
    for r in product(range(9), repeat=3):
        F0 = sum(x**3 for x in r)
        if any(x%3 for x in r):
            vals = Counter(sum((x+9*d)**3 for x,d in zip(r, t))%81
                           for t in product(range(9),repeat=3))
            assert len(vals)==3 and set(vals.values())=={243}
            assert all((v-F0)%27==0 for v in vals)
            extend[0,F0%27] += 1
            branch_checks += 1
        elif any(r):
            extend[1,F0%243] += 1
    for N in range(3**8):
        n = extend[0,N%27]+extend[1,N%243]+int(N%729==0 and N//729%9 not in (4,5))
        expected = (laws[2][N%9]-27*(N%9==0))//3
        if N%27==0:
            expected += laws[2][(N//27)%9]//27 - (N%243==0)
        expected += int(N%729==0 and N//729%9 not in (4,5))
        assert n==expected and n<=61
        if N in (0, 3):
            assert n == {0:61, 3:9}[N]
    return depth_checks, branch_checks


def poisson_recursion():
    checked = 0
    for m in (0.25, 1, 2, 4, 12):
        p = [exp(-m)*m**i/factorial(i) for i in range(100)]
        for I in range(8):
            h = [int(i%8==I)-sum(p[I::8]) for i in range(100)]
            for j in range(1, 40):
                g = lambda k:-sum(p[x]*h[x] for x in range(k, 100))/(m*p[k-1])
                assert abs(m*g(j+1)-j*g(j)-h[j]) < 1e-8
                assert abs(g(j+1)-g(j)) <= 2/m+1e-8
                checked += 1
    return checked


def matching():
    # Three rows. Repeated phase requests and incompatible requests are both
    # included. The no-cycle lower event is counted by option products.
    cases = ties = 0
    ps = (3, 5, 7)
    for rows in product(((0,0,0),(1,1,1),(2,0,1),(1,3,6)),repeat=3):
        counts = [0]*4
        for state in product(*(range(q) for q in ps)):
            matched = 0
            edges = [[j for j in range(3) if rows[i][j]==state[j]] for i in range(3)]
            for branch in permutations(range(3)):
                matched = max(matched,sum(branch[i] in edges[i] for i in range(3)))
            counts[matched]+=1
            if matched<sum(bool(s) for s in edges):
                ties+=1
        single = 1-prod(1-F(1,q) for q in ps)
        assert counts[3] <= prod(ps)*single**3
        assert sum(counts)==prod(ps)
        for choice in permutations(range(3)):
            arcs = {(i,j) for i in range(3) for j in range(3) if i!=j
                    and rows[i][choice[i]]==rows[j][choice[i]]}
            cyclic = any(all((v[i],v[(i+1)%n]) in arcs for i in range(n))
                         for n in (2,3) for v in permutations(range(3), n))
            occupied = {choice[i]: rows[i][choice[i]] for i in range(3)}
            valid = [other for other in permutations(range(3))
                     if all(occupied[other[i]]==rows[i][other[i]] for i in range(3))]
            assert (len(valid)>1)==cyclic
            cases+=1
    return cases,ties


def lucas_pell():
    tests = composites = 0
    for seq in ("Lucas", "Pell"):
        a, b = (2,1) if seq=="Lucas" else (0,1)
        for p in range(1, 34):
            N = b
            a, b = b, a+(1 if seq=="Lucas" else 2)*b
            if p<=5 or not prime(p):
                continue
            hits = []
            for q in range(2, isqrt(N)+1):
                if N%q or not prime(q):
                    continue
                if seq=="Lucas":
                    assert q%(2*p)==1 and q%5 in (1,4)
                else:
                    assert (q%8,q%p) in ((1,1),(5,p-1))
                hits.append(q)
            assert bool(hits)==(not prime(N))
            tests+=1
            composites+=bool(hits)
    return tests,composites


def triangular_adjustment():
    # Work in positive rationals. A perturbation at the new label must leave
    # exactly the requested multiplicative error, with no inherited drift.
    V = {1:F(1)}
    D = {1:F(1)}
    eps = {1:F(1)}
    b = {1:F(1)}
    for n in range(2, 55):
        ds = divisors(n)
        D[n] = prod(F(2**d-1)**mobius(n//d) for d in ds)
        T = D[n]*prod(eps[d]**mobius(n//d) for d in ds[:-1])
        eps[n] = F(n**3+1, n**3)
        b[n] = T*eps[n]
        V[n] = prod(b[d] for d in ds)
        assert V[n]==(2**n-1)*eps[n]
    labels = [p for p in range(2, 250) if prime(p)]
    integers = [prod(labels[d-2]**(1+(d%3==0)) for d in divisors(n) if d>1)
                for n in range(1, 51)]
    for i,j in product(range(1,51), repeat=2):
        assert gcd(integers[i-1], integers[j-1])==integers[gcd(i,j)-1]
    return len(V)-1, 50**2


if __name__=="__main__":
    for check in (pierpont, conditional_thinning, constellations, signs, input_menus,
                  cube_lifts, poisson_recursion, matching, lucas_pell, triangular_adjustment):
        print(check.__name__, check())
