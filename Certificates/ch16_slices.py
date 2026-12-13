"""Finite integer checks of affine fibres and the sharp cost of a hole, CH16 E."""
from itertools import product
from math import gcd


def require(ok):
    if not ok:
        raise ArithmeticError("affine slice check failed")


def census(q, lengths, A, h):
    n = [[0]*q for _ in range(q)]
    for v in product(*(range(k) for k in lengths)):
        b = sum(a*t for a, t in zip(A, v)) % q
        x = sum(c*t for c, t in zip(h, v)) % q
        n[b][x] += 1
    return n


def balanced(n, k):
    d, r = divmod(n, k)
    return k*d*d + r*(2*d+1)


def excess(n, m):
    return sum(sum(x*x for x in row)-balanced(sum(row), m) for row in n)


def verify():
    complete = partial = costs = 0
    for q in range(1, 8):
        for a, b, h, k in product(range(q), repeat=4):
            d = gcd(a, b, q)
            D = gcd(a*k-b*h, q*a, q*b, q*h, q*k, q*q)
            require(D % d == 0)
            g = D//d
            m = q//g
            n = census(q, (q, q), (a, b), (h, k))
            for i, row in enumerate(n):
                if i % d:
                    require(sum(row) == 0)
                    continue
                x0 = next(x for x, v in enumerate(row) if v)
                require(row == [D if (x-x0) % g == 0 else 0 for x in range(q)])
            complete += 1
            if q > 5:
                continue
            for L, M in product(range(1, q+1), repeat=2):
                n = census(q, (L, M), (a, b), (h, k))
                exact = all(sum(v*v for v in row)*m == sum(row)**2 for row in n)
                def vanishes(t, size):
                    return t % q != 0 and t*size % q == 0
                spectral = all(vanishes(u*a+j*h, L) or vanishes(u*b+j*k, M)
                               for j in range(q) if j % m for u in range(q))
                require(exact == spectral)
                for row in n:
                    count = sum(row)
                    if count:
                        used = sum(x > 0 for x in row)
                        require(used <= m and sum(x*x for x in row) >= balanced(count, used))
                partial += 1
    for m in range(2, 7):
        for row in product(range(5), repeat=m):
            n, holes = sum(row), row.count(0)
            if n < m:
                continue
            cost = balanced(n, m-1)-balanced(n, m)
            require(cost >= 2)
            require(sum(x*x for x in row) - balanced(n, m) >=
                    balanced(n, m-holes)-balanced(n, m) >= cost*(holes > 0))
            costs += 1
    n = census(5, (3, 3, 4), (1, 0, 1), (0, 1, 2))
    require(n == [[1, 2, 2, 1, 0], [1, 1, 2, 1, 1], [2, 2, 2, 1, 2],
                  [1, 2, 2, 2, 2], [1, 2, 1, 1, 1]])
    require(excess(n, 5) == min(balanced(sum(v), 4)-balanced(sum(v), 5) for v in n) == 2)
    require(sum(5*sum(x*x for x in row)-sum(row)**2 for row in n) == 30)
    require(all(min(row) for row in census(5, (4, 3, 4), (1, 0, 1), (0, 1, 2))))
    print(f"PASS | {complete} complete maps, {partial} finite boxes, {costs} integer rows and the five-cell example")


if __name__ == "__main__":
    verify()
