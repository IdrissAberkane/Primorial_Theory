"""Exact box and fixed-total entropy comparisons for CH10 (29)–(36)."""
from fractions import Fraction as F
from itertools import product
from math import ceil, prod


def require(condition):
    if not condition:
        raise ArithmeticError("Capacity check failed")


def acv(k):
    todo = [(1, 0, 0)]
    rows = [[], [], []]
    while todo:
        x, v, j = todo.pop()
        rows[(x + 1) % 3].append(x)
        if v < 2:
            todo.append((4*x+1, v+1, j))
        if j < k and x % 3 == 2:
            todo.append(((2*x-1)//3, v, j+1))
        if j < k and x % 3 == 1 and x != 1:
            todo.append(((4*x-1)//3, v, j+1))
    require(sum(map(len, rows)) == len(set(sum(rows, []))))
    return tuple(tuple(sorted(row)) for row in rows)


def cells(n, C):
    # Return (exp(T D), T, exp(C_total D_rev)). The reverse exponent is
    # constant across the box. Comparing forward divergences crosses totals.
    T, A = sum(n), sum(C)
    a = A**T * prod(x**x for x in n)
    b = T**T * prod(c**x for c, x in zip(C, n))
    u = T**A * prod(c**c for c in C)
    v = A**A * prod(x**c for c, x in zip(C, n))
    return F(a, b), T, F(u, v)


def le(x, y):
    return x[0]**y[1] <= y[0]**x[1]


def exact_boxes():
    boxes = count = 0
    for C in product(range(2, 7), repeat=3):
        for f in (F(1, 3), F(1, 2), F(2, 3)):
            bounds = [(ceil(c*f), c) for c in C]
            vertices = [cells(n, C) for n in product(*bounds)]
            top = vertices[0]
            for y in vertices:
                if le(top, y):
                    top = y
            rev = max(y[2] for y in vertices)
            for n in product(*(range(l, h+1) for l, h in bounds)):
                x = cells(n, C)
                require(le(x, top) and x[2] <= rev)
                count += 1
            boxes += 1
    return boxes, count


def totals():
    count = cases = 0
    for q in range(2, 6):
        for h in range(2, 7):
            for l in range(1, h):
                top = {}
                for T in range(q*l, q*h+1):
                    j, r = divmod(T-q*l, h-l)
                    row = [h]*j + ([l+r] if r else []) + [l]*(q-j-(r > 0))
                    require(len(row) == q and sum(row) == T)
                    top[T] = prod(x**x for x in row), prod(row), row
                    cases += 1
                for n in product(range(l, h+1), repeat=q):
                    a, b, row = top[sum(n)]
                    x, y = prod(t**t for t in n), prod(n)
                    if sorted(n, reverse=True) == row:
                        require(x == a and y == b)
                    else:
                        require(x < a and y > b)
                    count += 1
    return cases, count


def log_bounds(x, N=9):
    # Integrate 2/(1-u^2) to u=(x-1)/(x+1) and bound the tail geometrically.
    require(x > 0)
    if x < 1:
        lo, hi = log_bounds(1/x, N)
        return -hi, -lo
    u = (x-1)/(x+1)
    lo = 2*sum(u**(2*j+1)/(2*j+1) for j in range(N))
    return lo, lo + 2*u**(2*N+1)/((2*N+1)*(1-u*u))


def rounding():
    l, h = log_bounds(F(3, 2))
    require(F("0.8109295") < 2*l < 2*h < F("0.8109305"))
    require(F("0.8221005") < 1/(3*h) < 1/(3*l) < F("0.8221015"))
    # Phi is decreasing below 1.
    require(F("0.020503") < 2*h-1-log_bounds(2*h)[1])
    require(2*l-1-log_bounds(2*l)[0] < F("0.020504"))


def example():
    rows = [acv(k) for k in range(2, 6)]
    require(rows[0] == ((5, 17), (3, 21), (1, 13)))
    require([set(sum(y, ())) - set(sum(x, ())) for x, y in zip(rows, rows[1:])]
            == [{11}, {7}, {9}])
    counts = [tuple(map(len, row)) for row in rows]
    require(counts == [(2, 2, 2), (3, 2, 2), (3, 2, 3), (3, 3, 3)])
    x, y = (cells(row, (3,)*3) for row in counts[1:3])
    require(x[0] == F(944784, 823543) and y[0] == F(19131876, 16777216))
    require(not le(x, y) and x[2] > y[2])
    inputs = (3,) + (2,)*8
    out = [0]*3
    for u in (0, 3, 6):
        out[2*u//3 % 3] += inputs[u]
    require(tuple(out) == counts[1] and not le(x, cells(inputs, (3,)*9)))
    return rows


if __name__ == "__main__":
    example()
    rounding()
    print("PASS | ACV depths 2 to 5, legal A selection and three rational log enclosures")
    print("PASS | capacity boxes and integer rows", *exact_boxes())
    print("PASS | prescribed totals and integer rows", *totals())
