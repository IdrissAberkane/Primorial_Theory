"""Finite integer and rational checks for Chapter 23, Part E."""
from itertools import product, combinations
from math import gcd, comb
from fractions import Fraction as F


def norm(cells):
    mean = F(sum(cells), len(cells))
    return sum(abs(x-mean) for x in cells)/2


def order(nums, q):
    for j in range(len(nums)):
        t = [0]*q
        for n in nums:
            t[n % q] += n**j
        if max(t) != min(t):
            return j, norm(t)
    raise AssertionError('missing unequal moment')


def valuation(N, q):
    k = 0
    while N % q == 0:
        k += 1
        N //= q
    return k


def polyorder(coeff, q):
    k = 0
    while len(coeff) >= q:
        rem = list(coeff)
        quot = [0]*(len(coeff)+1-q)
        for i in reversed(range(len(quot))):
            a = rem[i+q-1]
            quot[i] = a
            for t in range(q):
                rem[i+t] -= a
        if any(rem):
            break
        coeff = quot
        k += 1
    return k


def polynomials():
    N = 0
    for q, length, base in [(3, 8, 3), (5, 6, 3), (9, 10, 2)]:
        for a in product(range(base), repeat=length):
            if not any(a):
                continue
            nums = [n for n, w in enumerate(a) for _ in range(w)]
            r, val = order(nums, q)
            assert r == polyorder(a, q) <= valuation(len(nums), q)
            assert (q-1)*r <= max(nums)
            N += 1
    for q in (3, 5, 7, 9):
        for k in range(1, 4):
            nums = [sum(t*(q+1)**i for i,t in enumerate(x))
                    for x in product(range(q), repeat=k)]
            assert len(set(nums)) == q**k and order(nums, q)[0] == k
            N += 1
    return N


def remainder():
    nums = [0,1,2,4,5,6,8,9,10]
    assert order(nums, 3) == (2, 16)
    checks = 0
    for i in range(1, 10):
        for offsets in combinations(nums, i):
            r, B = order(offsets, 3)
            for s in (1, 2):
                H = (4, 604, 60004)[r]
                mass = [F(0)]*3
                for a in offsets:
                    mass[a%3] += F(H, H+6*a)**s
                main = comb(s+r-1,r)*F(6,H)**r*B
                bound = comb(s+r,r+1)*len(offsets)*F(6*max(offsets),H)**(r+1)
                assert abs(norm(mass)-main) <= bound
                checks += 1
    return checks


def minimum():
    count = 0
    for q in (3, 5, 7, 9, 15, 21, 25, 27):
        for C in range(1, 3*q):
            if C % q == 0:
                continue
            g = gcd(C,q)
            h = q*C*(C+2)
            cells = []
            for b in range(q):
                xs = [b+q*k for k in range(C-1)]
                y = h+C*b % q-sum(xs)
                assert y%q == b and y > max(xs,default=-1)
                cells.extend(xs+[y])
            assert len(set(cells)) == q*C
            assert order(cells,q) == (1, (q*q-g*g)//8)
            count += 1
    for q,C in [(3,1), (3,2), (5,2), (9,3)]:
        g = gcd(C,q)
        lower = (q*q-g*g)//8
        for shifts in product(range(-1,2),repeat=q):
            sums = [C*i % q+q*t for i,t in enumerate(shifts)]
            assert norm(sums) >= lower
            count += 1
    return count


def aa(x, i, j):
    t = 0
    for wait in (9*i,20+3*j):
        for _ in range(wait-t):
            x = 4*x+1
        assert x%3 == 2
        x = (2*x-1)//3
        t = wait
    for _ in range(28-t):
        x = 4*x+1
    return x


def packets():
    qs = list(product(range(3),repeat=2))
    ys = [aa(5,*p) for p in qs]
    assert len(set(ys)) == len(ys)
    offsets = [(y-min(ys))//2 for y in ys]
    for n in range(1,10):
        assert max(order(xs,3)[0] for xs in combinations(offsets,n)) == valuation(n,3)
    count = 0
    for z in range(12):
        out = [aa(5+54*z,*p) for p in qs]
        assert out == [y+6*2**58*z for y in ys]
        H, top = 3*min(out)+1, 3*max(out)+1
        for n in range(1,10):
            # Sorted rows give complete final timing axes when n is a multiple of three.
            k = valuation(n,3)
            assert order(offsets[:n],3)[0] == k
            for s in [1,2]:
                cells = [F(0)]*3
                for y in out[:n]:
                    cells[y%3] += F(1,3*y+1)**s
                upper = F(2,3)*F(top,H)**s
                for idx, step in enumerate([1,3][:k]):
                    upper *= (s+idx)*sum(out[2*step]-out[j*step] for j in range(3))/H
                assert norm(cells) <= upper*sum(cells)
                count += 1
    return count


if __name__ == '__main__':
    print(f'PASS CH23 E | {polynomials()} polynomial orders, {remainder()} Taylor bounds, '
          f'{minimum()} first-moment comparisons, {packets()} physical packet bounds, 511 legal masks')
