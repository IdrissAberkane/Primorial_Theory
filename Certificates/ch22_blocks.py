"""Finite integer and rational checks for Chapter 22, Part D."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, gcd, isqrt, prod


def require(b):
    if not b:
        raise ArithmeticError('relative-sieve certificate')


def elementary(w, m):
    c = [1]+[0]*m
    for x in w:
        for i in range(m, 0, -1):
            c[i] += x*c[i-1]
    return c


def sandwich():
    count = 0
    for depths in ((1, 3, 5), (3, 3, 3), (3, 5, 7)):
        for hits in product(range(10), repeat=3):
            U = [sum((-1)**s*comb(h, s) for s in range(m))
                 for m, h in zip(depths, hits)]
            Z = [comb(h, m) for m, h in zip(depths, hits)]
            gap = sum(z*prod(U[:i]+U[i+1:]) for i, z in enumerate(Z))
            require(prod(U)-gap <= int(not any(hits)) <= prod(U))
            count += 1
    return count


def bound(blocks, depths, menus):
    C, V = 1, 1
    beta = []
    for qs, m in zip(blocks, depths):
        masses = [F(len(menus[q]), q) for q in qs]
        vi = prod(1-x for x in masses)
        V *= vi
        beta.append(F(elementary(masses, m)[-1], vi))
        C *= sum(elementary([len(menus[q]) for q in qs], m))
    W = sum(x*prod(1+y for j, y in enumerate(beta) if j != i)
            for i, x in enumerate(beta))
    return V, C, W


def trees(primes, menu, rows):
    # Recompute the mandatory-hit recursion, comparing event partitions to (28).
    checked = 0
    for k in range(len(primes)+1):
        for D in combinations(primes, k):
            lo = [q for q in primes if not k or q < min(D)]
            selected = [n for n in rows if all(n % q in menu[q] for q in D)]
            actual = sum(all(n % q not in menu[q] for q in lo) for n in selected)
            reference = F(len(rows))*prod(F(len(menu[q]), q) for q in D)
            passing = prod(1-F(len(menu[q]), q) for q in lo)
            require(abs(len(selected)-reference) <= prod(len(menu[q]) for q in D))
            cnt, mass = len(selected), reference
            for q in lo:
                cnt -= sum(n % q in menu[q] and all(n % r not in menu[r] for r in lo if r < q)
                           for n in selected)
                mass -= reference*F(len(menu[q]), q)*prod(
                    1-F(len(menu[r]), r) for r in lo if r < q)
            require(cnt == actual and mass == passing*reference)
            checked += 1
    return checked


def windows():
    inequalities = nodes = slices = 0
    primes = (2, 3, 5, 7, 11)
    for d, shift, hits in product((-6, -1, 0, 1, 3, 5, 7, 11),
                                  ((0,), (0, 2), (0, 6), (0, 2, 4)), (1, 2)):
        menus = {q: {(b-h) % q for b in range(min(q-1, hits)) for h in shift}
                 for q in primes}
        active = [q for q in primes if d % q]
        frozen = [q for q in primes if not d % q]
        if any(len(menus[q]) == q for q in active):
            continue
        limits = [bound((active[:2], active[2:]), (m, n), menus)
                  for m, n in ((1, 1), (3, 1), (1, 3), (3, 3), (3, 5))]
        for a, L in product(range(-4, 8), (1, 3, 17, 64, 101, 240)):
            if any(a % q in menus[q] for q in frozen):
                continue
            rows = [a+d*i for i in range(L)]
            survivors = [n for n in rows if all(n % q not in menus[q] for q in primes)]
            for V, C, W in limits:
                require(abs(len(survivors)-L*V) <= L*V*W+C-1)
                inequalities += 1
            if a == 1 and L == 64:
                nodes += trees(active, menus, rows)
            # Every address leaves one shorter progression for the remaining primes.
            selected = active[:2]
            Q = prod(selected)
            H = prod(q-len(menus[q]) for q in selected)
            remaining = active[2:]
            V2, C2, W2 = bound((remaining,), (3,), menus)
            require(V2*H == V*Q)
            for x in range(Q):
                if any(x % q in menus[q] for q in selected):
                    continue
                addr = [n for n in rows if n % Q == x]
                sub = [n for n in survivors if n % Q == x]
                require(len(addr) in (L//Q, (L+Q-1)//Q))
                require(all(y-x == d*Q for x, y in zip(addr, addr[1:])))
                require(abs(len(sub)-len(addr)*V2) <= len(addr)*V2*W2+C2-1)
                slices += 1
    return inequalities, nodes, slices


def residuals():
    # Normalized log weights in twelfths. Check the step and suffix bounds
    # without using floating-point logarithms. A is a test parameter here.
    count = 0
    weights = (12, 10, 7, 5, 3, 2, 1)
    for A, t, depth in product((2, 3, 4, 5), (1, 2, 3, 4), range(1, len(weights)+1)):
        for D in combinations(weights, depth):
            for budget in (12*A, 12*A+1, 12*(A+2)):
                r, n = budget, 0
                for x in D:
                    require(r >= A*x)
                    r -= x
                    require(A*r >= (A-1)*(r+x))
                    n += int(t*x <= 12)
                    require(2*t*r*A**n >= 12*A*(A-1)**n)
                    count += 1
                    if r < A*x:
                        require(r >= (A-1)*x)
                        break
    return count


def examples():
    primes = [q for q in range(2, 98) if all(q % j for j in range(2, isqrt(q)+1))]
    V, C, W = bound((primes[6:], primes[:6]), (3, 5), {q: {0} for q in primes})
    L = 10**7
    sieve = bytearray([1])*(L+1)
    for q in primes:
        sieve[q::q] = bytes(L//q)
    S = sum(sieve)-1
    require(S == 1203442 and C == 73080 and (2**25-1)/(L*V) > 27)
    require(W < F(28, 1000) and (C-1)/(L*V) < F(6074, 100000))
    require(F(223, 10**6) < S/(L*V)-1 < F(224, 10**6))
    require(sum(gcd(n, 30) == 1 for n in range(1, 141)) == 38)
    require(sum(gcd(n, 210) == 1 for n in range(1, 141)) == 32)
    require([n for n in range(1, 21) if gcd(n, 30) == 1] == [1, 7, 11, 13, 17, 19])
    actual = [n for n in range(1, 65) if gcd(n, 30030) == 1]
    require([n for n in actual if gcd(n+2, 30030) == 1] == [17, 29, 41, 59])
    require([sum(n % 5 == j for n in actual) for j in range(1, 5)] == [4, 3, 3, 3])
    require(prod(F(q-1, q) for q in primes[:6]) == F(192, 1001))
    require(prod(F(q-len({0, 2 % q}), q) for q in primes[:6]) == F(9, 182))
    require(F(9, 182)/F(192, 1001) == F(33, 128))
    return L


if __name__ == '__main__':
    a, b, c = windows()
    print(f'PASS | {sandwich()} alternating brackets, {a} relative bounds, {b} recursive nodes, '
          f'{c} allowed slices, {residuals()} residual steps and a direct sieve on {examples()} integers')
