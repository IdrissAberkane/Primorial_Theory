"""Finite bridge identities, independent parent digits, and bounded ACV loss."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def require(ok):
    if not ok:
        raise ArithmeticError('Gauge comparison failed')


def bridges():
    v = range(3)
    p = (F(2), F(5), F(1, 3))
    w = ((2, 1, 3), (4, 2, 1), (2, 5, 3))
    g = (F(1), F(2), F(3))
    h, k = g, tuple(p[i]*g[i] for i in v)
    total = checks = 0
    for n in range(1, 8):
        t = [sum(w[i][j]*h[j] for j in v) for i in v]
        s = [sum(w[i][j]*p[i]/p[j]*k[j] for j in v) for i in v]
        for i, j in product(v, repeat=2):
            require(t[i]*p[i] == s[i])
            require(w[i][j]*h[j]/t[i] == w[i][j]*p[i]/p[j]*k[j]/s[i])
            checks += 1
        for seq in product(v, repeat=n+1):
            a, b = 1, F(1)
            for i, j in zip(seq, seq[1:]):
                a *= w[i][j]
                b *= w[i][j]*p[i]/p[j]
            require(a*p[seq[0]] == b*p[seq[-1]])
            total += 1
        h, k = t, s
    # All pairwise equal-length return tests through length 3, on a binary
    # graph with loops and integer increments. Four entries in row-major order.
    tests = accepted = 0
    for a,b,c,d in product(range(-3,4), repeat=4):
        t2 = {2*a, b+c}
        t3 = {3*a, a+b+c, b+d+c}
        ok = len(t2) == len(t3) == 1
        require(ok == (a == d and b+c == 2*a))
        tests += 1
        accepted += int(ok)
    print('PASS | gauge paths, transitions, return-price arrays, flat arrays',
          total, checks, tests, accepted)


def parent(u):
    if u % 2 == 0:
        return 3*u//2, 3, 2
    if u % 4 == 1:
        return (3*u+1)//4, 3, 4
    return (u+1)//4, 1, 4


def blocks():
    inputs = rows = 0
    for j in range(18):
        n = 1 << j
        m = j//2
        counts = Counter()
        for u in range(n, 2*n):
            z, a, d, code = u, 1, 1, 0
            for _ in range(m):
                z, b, e = parent(z)
                a *= b
                d *= e
                code = 3*code + (0 if e == 2 else 1 if b == 3 else 2)
            require(0 <= 3*(d*z-a*u) <= a*(4**m-1))
            require(3*d*z <= 7*n*a)
            counts[code] += 1
        require(len(counts) == 3**m)
        for word in product(range(3), repeat=m):
            code = 0
            for c in word:
                code = 3*code+c
            require(counts[code] == n//(2**(2*m-word.count(0))))
        inputs += n
        rows += len(counts)
    require([parent(parent(u)[0])[0] for u in range(16, 32)] ==
            [36,10,7,4,45,24,25,9,54,5,10,2,63,33,34,12])
    print('PASS | half-coordinates and complete inverse cylinders', inputs, rows)


def paths():
    visits = comparisons = 0
    for start in range(1, 20):
        stack = [((start,), 1, 1, F(1))]
        while stack:
            path, a, b, loss = stack.pop()
            u = path[-1]
            visits += 1
            require(loss*(6*start-2)*a == b*(6*u-2))
            bands = Counter(v.bit_length()-1 for v in path)
            for j, count in bands.items():
                m = j//2
                require(4*(count-m)*10000**m <= 7*(1 << j)*9692**m)
                require(len({path[i-m] for i in range(m,len(path))
                             if path[i].bit_length() == j+1}) >= count-m)
                comparisons += 1
            if len(path) >= (18 if start == 1 else 12):
                continue
            stack.append((path+(4*u-1,), 4*a, b, loss))
            if u % 3 != 2:
                x = 2 if u % 3 == 0 else 4
                v = (x*u-(u % 3))//3
                if v not in path:
                    require(parent(v)[0] == u)
                    stack.append((path+(v,), a*x, 3*b,
                                  loss*F(6*u-3, 6*u-2)))
    print('PASS | simple ACV paths and dyadic occupancy tests', visits, comparisons)


def constants():
    r = F(9692, 10000)
    require(F(12248,10000)**2 > F(3,2) and F(8661,10000)**2 > F(3,4))
    require(((2*12248+8661+5000)*F(1,40000))**2 < F(954,1000)**2 < r**3)
    require(F(21,4) < F(7,4)**3 and r**50 < F(21,100))
    t = F(694,1000)
    require(1+t+t*t/2+t**3/6+t**4/24 > 2)
    require(202*100 < 2**100 and 100*2**100 < 17*(6*2**100-3))
    require(F(102,9)*t + F(17,100)*(F(1,100)+F(7,2)*F(21,100)/(1-r)) < 12)
    print('PASS | strict moment, geometric tail and logarithmic loss constants')


if __name__ == '__main__':
    bridges()
    blocks()
    paths()
    constants()
