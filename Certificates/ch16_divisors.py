"""Chapter 16 F. Exact divisor histograms, covering and attained TV minima."""
from collections import Counter
from fractions import Fraction
from math import gcd, prod


def check(ok):
    if not ok:
        raise ArithmeticError('divisor volume mismatch')


def divisors(n):
    return [i for i in range(1, n+1) if n % i == 0]


def factors(n):
    d = 2
    while d*d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                e += 1
                n //= d
            yield d, e
        d += 1
    if n > 1:
        yield n, 1


def units(q):
    return [u for u in range(q) if gcd(u, q) == 1]


def tv(hist, q):
    n = sum(hist.values())
    return Fraction(sum(abs(q*hist[x]-n) for x in range(q)), 2*n*q)


def best(q):
    tau = len(divisors(q))
    return sum(abs(Fraction(1, tau)-Fraction(len(units(q//d)), q))
               for d in divisors(q))/2


def test_small():
    total = covers = 0
    for Q in range(1, 37):
        for B in (1, 6, 14):
            g = gcd(B, Q)
            q, b = Q//g, B//g
            U = units(q)
            floor = best(q)
            for D in range(1, 241):
                total += 1
                # Direct integer divisors, before any reduction.
                observed = Counter((B*t) % Q for t in divisors(D))
                # Build the independent external histogram and the gcd strata.
                inner = prod(p**j for p, j in factors(D) if q % p == 0)
                V = Counter(t % q for t in divisors(D//inner))
                H = Counter()
                for s in divisors(inner):
                    d = gcd(s, q)
                    m = q//d
                    for y in units(m):
                        H[g*d*y] += sum(V[u] for u in U if b*(s//d)*u % m == y)
                check(observed == H)
                actual = min(observed[g*x] for x in range(q))
                check(actual == (min(V[u] for u in U) if D % q == 0 else 0))
                if actual:
                    covers += 1
                    check(len(divisors(D)) >= len(divisors(q))*len(U)*actual)
                    check(tv(Counter({x//g: z for x, z in observed.items()}), q) >= floor)
    return total, covers


def test_attainment(q):
    # Independent convolution. Use all prime factors of positive unit representatives.
    P = sorted({p for u in units(q) for p, _ in factors(u)})
    H = Counter({1: 1})
    for p in P:
        x = p % q
        cycle = [1]
        while x != 1:
            cycle.append(x)
            x = x*p % q
        K = Counter()
        for u, n in H.items():
            for a in cycle:
                K[u*a % q] += n
        H = K
    check(sorted(H) == units(q) and len(set(H.values())) == 1)
    K = Counter()
    for u, n in H.items():
        for d in divisors(q):
            K[u*d % q] += n
    check(len(K) == q and tv(K, q) == best(q))
    check((tv(K, q) == 0) == (q == 2))


if __name__ == '__main__':
    total, covers = test_small()
    for q in range(2, 65):
        test_attainment(q)
    D = 15*2*19*29
    H = Counter(t % 15 for t in divisors(D))
    check([H[x] for x in range(15)] == [8, 1, 1, 2, 1, 4, 2, 1, 1, 2, 4, 1, 2, 1, 1])
    check(tv(H, 15) == best(15) == Fraction(3, 10))
    print(f'PASS | {total} divisor intervals, {covers} full reduced covers, 63 TV minimizers and the Boolean optimum mod 15')
