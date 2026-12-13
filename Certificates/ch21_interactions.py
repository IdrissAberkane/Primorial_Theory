"""Finite exact checks for Chapter 21, Part E. No asymptotic inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def require(b):
    if not b:
        raise ArithmeticError('labelled window check')


def subsets(a, k=None):
    if k is None:
        k = len(a)
    for i in range(min(k, len(a))+1):
        yield from combinations(a, i)


def schoolbook():
    # Coordinates are either blank (-1), the marked zero, or a further label.
    require(F(sum((n % 3 == 0) != (n % 5 == 0) for n in range(1, 9)), 8) -
            F(6, 15) == -F(1, 40))
    primes = (3, 5, 7)
    events = supports = inequalities = 0
    for marks in ((1, 1, 1), (2, 1, 2), (1, 0, 1)):
        menu = dict(zip(primes, marks))
        for d in (-14, -2, 0, 1, 3, 5, 7, 15):
            active = tuple(q for q in primes if d % q)
            M = prod(active)

            def record(n):
                return tuple((q, n % q) for q in active if n % q < menu[q])

            def score(v):
                return (len(v)**2 + sum(x*q for q, x in v)**2 + 5) % 13

            haar = Counter(record(n) for n in range(M))
            coefs = {v: sum((-1)**(len(v)-len(w))*score(w) for w in subsets(v))
                     for v in haar}
            for v in haar:
                require(score(v) == sum(coefs[w] for w in subsets(v)))
            for a, L in product(range(-4, 9), (1, 2, 4, 7, 21, 33, 99, 105, 121)):
                data = Counter(record(a+d*t) for t in range(L))
                signed = {v: M*data[v]-L*haar[v] for v in haar}
                lhs = sum(score(v)*z for v, z in signed.items())
                pos = sum(max(0, z) for z in signed.values())
                require(2*pos == sum(map(abs, signed.values())))
                rhs = majorant = 0
                for v in haar:
                    R = prod(q for q, _ in v)
                    N = sum(z for w, z in data.items() if set(v) <= set(w))
                    rhs += coefs[v]*(M*N - L*(M//R))
                    j = L % R
                    require(N in (L//R, L//R+bool(j)))
                    if j:
                        majorant += abs(coefs[v])*max(j, R-j)*(M//R)
                    supports += 1
                require(lhs == rhs and abs(lhs) <= majorant)
                events += 1
                for r, s in product((1, 2, 3), repeat=2):
                    C, H = 1, 1
                    for block, m in ((active[:2], r), (active[2:], s)):
                        C *= sum(prod(2*menu[q] for q in w) for w in subsets(block, m))
                        H *= prod(block) + sum(prod(2*menu[q] if q in w else q for q in block)
                                               for w in combinations(block, m))
                    require(2*pos <= 2*L*(H-M) + M*(C-1))
                    inequalities += 1
    return events, supports, inequalities


def truncated():
    # Enumerate coefficients of the actual minus the truncated tensor on h hits.
    count = 0
    for h in range(11):
        for m in range(1, h+3):
            total = Counter()
            for v in subsets(range(h), m-1):
                for w in subsets(v):
                    total[w] += (-1)**(len(v)-len(w))
            b = 2**m * comb(h, m)
            require(sum(map(abs, total.values())) <= 1+b)
            total[tuple(range(h))] -= 1
            require(sum(map(abs, total.values())) <= b)
            count += 1
    return count


def twelve():
    blocks = ((131, 137, 139, 149, 151, 157), (101, 103, 107, 109, 113, 127))
    primes = sum(blocks, ())
    L = 200000
    M = prod(primes)
    data = Counter(tuple(q for q in primes if n % q == 0) for n in range(1, L+1))
    C, H = 1, 1
    for i, block in enumerate(blocks, 2):
        H *= 1+sum(F(2**i, prod(s)) for s in combinations(block, i))
        C *= sum(comb(len(block), k)*2**k for k in range(i+1))
    require(C == 17009 and (3**12-1) > 2*L)
    estimate = H-1+F(C-1, 2*L)
    require(F(4555, 100000) < estimate < F(4556, 100000))
    tv = sum(abs(data[v]*M - L*prod(q-1 for q in primes if q not in v))
             for v in subsets(primes))*F(1, 2*L*M)
    require(F(1862, 10**7) < tv < F(1863, 10**7))
    return len(data)


def costs():
    checks = 0
    for d, j, m in product(range(5, 15), range(1, 17), range(1, 11)):
        x = F(1, d)
        finite = sum((m+i)*x**i for i in range(j))
        tail = x**j*((m+j)/(1-x) + x/(1-x)**2)
        require(finite + tail == m/(1-x) + x/(1-x)**2)
        checks += 1
    p = 2**25
    require(p == 32**5 and 32 == 2**5 and p**2*32**3*2 < p**4)
    return checks


def missing():
    ps = (2, 3, 5, 7, 11, 13, 17, 19, 23)
    tests = 0
    for size in range(2, len(ps)+1):
        primes = ps[:size]
        M = prod(primes)
        for L in (1, 2, 7, 13, 43, 64, 75, 156, 1000):
            if L >= M:
                continue
            data = Counter(tuple(q for q in primes if n % q == 0) for n in range(1, L+1))
            TV = sum(max(0, prod(q-1 for q in primes if q not in v)*L-data[v]*M)
                     for v in subsets(primes))
            require(TV >= L)
            for i in range(size):
                band = primes[i:]
                for k in range(1, len(band)+1):
                    if prod(band[:k]) <= L:
                        continue
                    N = sum(prod(q-1 for q in band if q not in v)
                            for v in subsets(band) if len(v) >= k)
                    require(TV >= L*N*prod(primes[:i]))
                    require(all(len(set(v) & set(band)) < k for v in data))
                    if band == (7, 11, 13) and k == 2 and L == 64:
                        require(F(N, prod(band)) == F(29, 1001))
                    tests += 1
    return tests


if __name__ == '__main__':
    a, b, c = schoolbook()
    print(f'PASS | {a} labelled distributions, {b} prescribed tuples, {c} block bounds, '
          f'{truncated()} truncated tensors, {twelve()} observed patterns in 200000 rows, '
          f'{costs()} depth costs, {missing()} impossible bands')
