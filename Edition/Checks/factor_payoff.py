"""Finite audit of the exchangeable factor payoffs, with no floating point.

The geometric strip and the arithmetic examples are tested separately.
Only the written proof gives uniform estimates for growing prime cutoffs.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, isqrt

LETTERS = (0, 1, 2)
WORDS = tuple(product(LETTERS, repeat=3))


def counts(n):
    return n // 3, (n + 1) // 3, (n + 2) // 3


def construction(n):
    """Exact coefficients of the balanced three-, two- and one-letter laws."""
    a, b, c = counts(n)
    C = n*n//4
    g = Q(a*b*c, comb(n, 3))
    r = Q(sum(comb(j, 2)*(n-j) for j in (a, b, c)), comb(n, 3))
    theta = Q(3*C, n*(n-1))
    u, v = 1/g, r/(g*theta)
    w = 1-u+v
    assert min(u, v, w) >= 0
    assert u*g == 1 and u*r == v*theta
    assert u*(1-g-r)-v*(1-theta)+w == 0
    x = Q(1, a) + Q(1, b) + Q(1, c)
    lam = n*x-3
    assert lam == 6+(0 if n%3 == 0 else Q(2, a*(a+1)))
    assert 2*r/g == (n-2)*x-3
    assert u+v+w == 1+Q(2*(n-1), C)*((n-2)*lam/6-1)
    assert Q(2, 9) <= g <= 1 and 1 <= u+v+w <= 9
    return u, v, w


def law(sizes):
    """Count all ordered triples of distinct *positions* at fixed multiplicities."""
    n = sum(sizes)
    total = 6*n*(n-1)*(n-2)
    result = Counter()
    for assignment in permutations(sizes):
        for i, j, k in WORDS:
            result[i, j, k] += (assignment[i]*(assignment[j]-(i == j)) *
                                (assignment[k]-(i == k)-(j == k)))
    assert sum(result.values()) == total and min(result.values()) >= 0
    return {entry: Q(value, total) for entry, value in result.items()}


def identities():
    for n in range(3, 1001):
        u, v, w = construction(n)
        if n <= 50:
            three = law(counts(n))
            two = law((n//2, (n+1)//2, 0))
            one = law((n, 0, 0))
            for z in WORDS:
                assert u*three[z]-v*two[z]+w*one[z] == Q(len(set(z)) == 3, 6)
    pol = Counter()
    for k in (1, 2, 3):
        for subset in combinations(LETTERS, k):
            for entry in product(subset, repeat=3):
                pol[entry] += (-1)**(3-k)
    assert all(pol[z] == int(len(set(z)) == 3) for z in WORDS)
    assert 27+3*8+3 == 9*6
    assert sum(construction(4)) == 3 and sum(construction(5)) == Q(13, 3)


def census(alphabet, close, good, nmax):
    stats = {}
    for triple in combinations_with_replacement(alphabet, 3):
        linked = sum(close(x, y) for x, y in combinations(triple, 2))
        stats[triple] = good(*triple) and not linked, linked in (1, 2), 3-linked
    trials = 0
    for n in range(3, nmax+1):
        a, b, c = counts(n)
        C = n*n//4
        lam_num = n*(a*b+b*c+c*a)-3*a*b*c
        lam_den = a*b*c
        attained = [False]*3
        for line in combinations_with_replacement(alphabet, n):
            trials += 1
            G = B = D = 0
            for z in combinations(line, 3):
                g, mixed, far = stats[z]
                G += g
                B += mixed
                D += far
            # D counts far pairs n-2 times. Calculate T independently.
            s = [sum(close(i, j) for j in line) for i in line]
            T = sum(v*(n-v) for v in s)
            assert D%(n-2) == 0 and T == 2*B + 2*(D//(n-2))
            assert 0 <= G <= a*b*c
            defect = T*lam_den - G*lam_num
            assert 0 <= defect <= n*C*lam_den
            assert 0 <= T-6*G <= n**3//4
            attained[0] |= G == a*b*c
            attained[1] |= defect == 0 and G > 0
            attained[2] |= defect == n*C*lam_den
        assert all(attained)
    return trials


def arithmetic():
    # Physical centres at p = 97, epsilon = 1/100. With R and P empty,
    # factor both endpoints by integer trial division, then impose the filter.
    p = 97
    X = p*p
    def factors(n):
        seq = []
        for j in range(2, isqrt(n)+1):
            while n%j == 0:
                n //= j
                seq.append(j)
        if n > 1:
            seq.append(n)
        return tuple(seq)
    def close(a, b):
        return 4*max(a, b) <= 5*min(a, b)
    def strip(a, b, c):
        return 4*X <= 5*a*b*c <= 5*X
    selected = []
    for y in range(p+2, X):
        if factors(y-1) != (y-1,):
            continue
        row = factors(y+1)
        if len(set(row)) != len(row) or len(row) != 3 or row[-1] > p:
            continue
        if row[0]**25 <= X**6 or row[1]**25 <= X**7:
            continue
        if strip(*row) and not any(close(a, b) for a, b in combinations(row, 2)):
            selected.append(row)
    assert sorted(selected) == [(11,17,43),(11,23,31),(13,17,41),(13,19,37),(13,23,29)]
    letters = sorted(set().union(*selected))
    assert len(letters) == 10
    return census(letters, close, strip, 9)


if __name__ == '__main__':
    identities()
    numerical = census(range(9), lambda x,y: abs(x-y) <= 1,
                       lambda x,y,z: 11 <= x+y+z <= 12, 9)
    physical = arithmetic()
    print("PASS |", numerical, "integer log lists,", physical,
          "prime lists at 97, both payoff extrema, 998 lengths and 48 full signed identities.")
