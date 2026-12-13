"""Finite integer and rational checks for CH21.D. No asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod


def check(ok):
    if not ok:
        raise ValueError('CH21.D check failed')


def primes(p):
    return [q for q in range(2, p+1) if all(q % i for i in range(2, isqrt(q)+1))]


def bands():
    qs = primes(31)[1:]
    P, K = prod(qs), len(qs)
    hits = full = runs = 0
    check(sum(abs(q-r) <= 2 for q in qs for r in qs) == 20)
    for t in range(186):
        scores = []
        for i in range(K):
            for j in range(i+1, K+1):
                ticks = sorted((t % q)*(P//q) for q in qs[i:j])
                k = len(ticks)
                # Compare the largest positive sector excess by wrapping arcs
                # with the vertical range of the empirical counting function.
                top = max((v-u+1)*P-k*(ticks[v % k]+P*(v//k)-ticks[u])
                          for u in range(k) for v in range(u, u+k))
                g = [a*P-k*x for a, x in enumerate(ticks)]
                check(top == P+max(g)-min(g))
                scores.append(top)
                if i == 0 and j == K:
                    whole = top
                runs += 1
        hits += (2*max(scores) >= K*P)
        full += (2*whole >= K*P)
        if t == 1:
            check(F(whole, K*P) == F(227, 310))
            check(F(max(scores), K*P) == F(1161, 1550))
    check((full, hits) == (11, 12))
    return runs


def sieve():
    # Build weights on the square-free support and compute the entire quadratic form.
    cases = 0
    for s in range(1, 25):
        for z in (5, 11, 25, 50, 81):
            B = 2*s
            ps = primes(z)
            dlist = {d: [r for r in ps if d % r == 0] for d in range(1, z+1)
                     if gcd(d, B) == 1 and all(d % (r*r) for r in ps)}
            f = {d: F(prod(r-2 for r in rs), 2**len(rs)) for d, rs in dlist.items()}
            g = {d: F(2**len(rs), d) for d, rs in dlist.items()}
            G = sum(1/x for x in f.values())
            y = {d: (-1)**len(dlist[d])/(G*f[d]) for d in f}
            w = {u: sum((-1)**len(dlist[v//u])*y[v] for v in f if v % u == 0)/g[u]
                 for u in f}
            check(w[1] == 1 and all(abs(w[d]) <= d for d in f))
            check(sum(w[u]*w[v]*g[u]*g[v]/g[gcd(u,v)] for u in f for v in f) == 1/G)
            check(sum(F(1, n) for n in range(1, isqrt(z)+1) if gcd(n, B)==1)**2 <= G)
            moduli = {lcm(d,e) for d in f for e in f}
            for m in moduli:
                check(sum(x*(x+s) % m == 0 for x in range(m))
                      == 2**sum(m % r == 0 for r in ps))
            cases += 1
    return cases


def clocks():
    gap_checks = 0
    for p in (13, 17, 23, 31, 47, 71, 97, 113):
        qs = primes(p)[1:]
        P = prod(qs)
        for b in (2, 3, 5, 6, 10, 30):
            L = b*p
            us = {q: pow(b, -1, q) if b % q else 1 for q in qs}
            d = sum(us[q]*(P//q)*pow(P//q, -1, q) for q in qs) % P
            check(gcd(d,P)==1)
            freq = defaultdict(list)
            for q in qs:
                u = us[q]
                check(d % q == u)
                if 2*q <= p:
                    continue
                A = (b*u-1)//q
                check(0 <= A < b and gcd(A,b)==1 and b*u == 1+A*q)
                freq[A].append(F(u,q))
            for group in freq.values():
                for x in group:
                    for y in group:
                        q,r = x.denominator,y.denominator
                        check(b*q*r*(x-y)==r-q and L*abs(x-y)<=1)
                        gap_checks += 1
            if (p,b) == (31,6):
                check(freq == {1:[F(3,17),F(4,23),F(5,29)], 5:[F(16,19),F(26,31)]})
                check(max(freq[1])-min(freq[1])==F(2,493))
                check(sum(len(group)**2 for group in freq.values())==13)
    return gap_checks


def kernels():
    # Compare Laurent coefficients modulo each period after evaluation on
    # a formal root of unity. This is stronger than comparing complex sums.
    count = 0
    for n in range(1, 26):
        for q in primes(17)[1:]:
            for r in primes(17)[1:]:
                v = q*r
                for d in (1, 2, 5, 19):
                    h = d*(r-q)
                    direct = Counter(((i-j)*h) % v for i in range(n) for j in range(n))
                    triangle = Counter()
                    for t in range(1-n,n):
                        triangle[(h*t) % v] += n-abs(t)
                    check(direct == triangle and sum(direct.values())==n*n)
                    count += 1
    return count


if __name__ == '__main__':
    print(f'CH21.D: {bands()} band maxima, {sieve()} sieve forms, '
          f'{clocks()} grouped pairs, {kernels()} triangular kernels')
