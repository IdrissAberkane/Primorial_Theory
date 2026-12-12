"""CH10. Signed pure launches, inverse lifts and vertical occupancy.
All tests use integers or fractions. No claims about asymptotic independence
are inferred from the finite samples.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod


def check(ok):
    if not ok:
        raise ArithmeticError('Signed occupancy mismatch')


def chronological(root, k):
    """Run V and every legal pure prefix. Keep k extra trits for divisions."""
    q = 3**k
    x = root
    data = [(0, 0, root)]
    for _ in range(q):
        x = (4*x+1) % (q*q)
        factor = (0, 4, 2)[x % 3]
        y = x
        for j in range(1, k+1):
            if (factor*y-1) % 3:
                break
            y = (factor*y-1)//3
            data.append((j, 1 if factor == 4 else -1, y % q))
    check(len(data) == q)
    return data


def orbit(root, s, j, m, length):
    """Geometric progression for 3*x+1, in order of occurrence."""
    d = 3**j
    t = d if root == s else (d-root)//2
    modulus = 3*d*m
    jump = pow(4, d, modulus)
    z = ((3*root+1)*pow(4, t, modulus)) % modulus
    a = (4 if s == 1 else 2)**j
    for _ in range(length):
        u, rem = divmod(z-(3*s+1), 3*d)
        check(rem == 0)
        yield (s+a*u) % m
        z = (z*jump) % modulus


def backward(y, h, m):
    return ((y-(4**h-1)//3)*pow(4**h, -1, m)) % m


def unit(n, l):
    a = 3**(n+1)
    return (pow(4, 3**n, a*3**l)-1)//a


def slope(s, j, y, h, l, d):
    b = 3**l
    a = (4 if s == 1 else 2)**j
    w = backward(y, h, b)
    ak = a*(3*s+1)+3**(j+1)*(w-s)
    return pow(4**h*ak*d, -1, b)


def lifts():
    rows = tests = blocks = cancel = 0
    poles = set()
    for j in range(1, 11):
        for s in (-1, 1):
            a = (4 if s == 1 else 2)**j
            p = s-F(a*(3*s+1), 3**(j+1))
            for h in range(3):
                poles.add(p)
                p = 4*p+1
    check(len(poles) == 60)
    for r in range(2, 9):
        m = 3**r
        for root in (1, -1):
            inv = {}
            for j in range(1, 7):
                for s in (-1, 1):
                    v = [-1]*m
                    for n, y in enumerate(orbit(root, s, j, m, m)):
                        check(v[y] == -1)
                        v[y] = n
                        rows += 1
                    for h in range(3):
                        inv[s, j, h] = [v[backward(y, h, m)] for y in range(m)]
            for l in range(1, r//2+1):
                b, step = 3**l, 3**(r-l)
                d = unit(r-l, l)
                check(all(unit(j+r-l, l) == d for j in range(1, 7)))
                for key, ns in inv.items():
                    s, j, h = key
                    for a in range(step):
                        c = slope(s, j, a, h, l, d)
                        for z in range(b):
                            check((ns[a+z*step]-ns[a]-z*step*c) % m == 0)
                            tests += 1
                modes = [{(-1, 1, 0): 1, (-1, 1, 1): -1},
                         {(-1, 2, 1): 3, (1, 2, 2): -2, (1, 3, 0): 1},
                         {key: (i+1)*(-1)**i for i, key in enumerate(inv)}]
                for mode in modes:
                    for a in range(step):
                        c = sum(w*slope(s, j, a, h, l, d)
                                for (s, j, h), w in mode.items()) % b
                        # The exact phase differences must visit a cyclic subgroup
                        # equally often. A nontrivial subgroup has character sum zero.
                        f = [sum(w*inv[key][a+step*z] for key, w in mode.items())
                             for z in range(b)]
                        g = gcd(b, c)
                        hist = Counter((x-f[0]) % m for x in f)
                        check(hist == {step*i: g for i in range(0, b, g)})
                        blocks += 1
                        cancel += int(c != 0)
    return rows, tests, blocks, cancel


def occupancy():
    labels = laws = cells = shifts = 0
    support = {1: [], -1: []}
    for k in range(1, 11):
        q = 3**k
        for root in (1, -1):
            data = chronological(root, k)
            labels += q
            support[root].append(len({y % q for j, s, y in data}))
            for r in range(1, k+1):
                laws += 1
                m, a = 3**r, k-r
                cells += m
                hist = [0]*m
                early = [0]*m
                for j, s, y in data:
                    hist[y % m] += 1
                    if 1 <= j <= a:
                        early[y % m] += 1
                check(early == [3**a-1]*m)
                residual = [0]*m
                residual[root % m] += 1
                for j in range(a+1, k+1):
                    for s in (-1, 1):
                        hit = set(orbit(root, s, j, m, q//3**j))
                        check(len(hit) == q//3**j)
                        for y in hit:
                            residual[y] += 1
                check(sum(residual) == m)
                check(all(x == z+3**a-1 for x, z in zip(hist, residual)))
                check(2*residual.count(0) == sum(abs(x-3**a) for x in hist))
                var = sum((x-1)**2 for x in residual)
                check(var <= 3*m-3)
                # Compare direct V iteration with sums of inverse-shifted residuals.
                moving = hist[:]
                summed = [0]*m
                red = [0]*m
                for h in range(3):
                    nxt = [0]*m
                    inv = pow(4**h, -1, m)
                    for y in range(m):
                        summed[y] += moving[y]
                        red[y] += residual[((y-(4**h-1)//3)*inv) % m]
                        nxt[(4*y+1) % m] = moving[y]
                    moving = nxt
                    t = h+1
                    # Density relative to Haar is 1+(red/t-1)/3^a.
                    check(all(x == z+t*(3**a-1) for x, z in zip(summed, red)))
                    check(sum(abs(x-t*3**a) for x in summed) ==
                          2*sum(max(t-z, 0) for z in red))
                    check(sum((z-t)**2 for z in red) <= t*t*var)
                    shifts += 1
                # One full vertical period covers every cell from every seed.
                y = 0
                seen = set()
                for _ in range(m):
                    seen.add(y)
                    y = (4*y+1) % m
                check(len(seen) == m and y == 0)
    check(support[1] == [3, 8, 22, 58, 169, 514, 1508, 4504, 13603, 40584])
    check(support[-1] == [3, 7, 18, 56, 161, 493, 1509, 4488, 13474, 40461])
    return labels, laws, cells, shifts


def empty_limit():
    # The discarded Bernoulli probabilities sum to 3^(-36).
    upper = prod((1-F(1, 3**i))**2 for i in range(1, 37))
    lower = upper*(1-F(1, 3**36))
    check(F(31374122317494, 10**14) < lower < upper < F(31374122317495, 10**14))


if __name__ == '__main__':
    print('PASS | inverse rows, shifted lifts, Fourier blocks and cancellations', *lifts())
    print('PASS | signed labels, laws, cells and vertical block averages', *occupancy())
    empty_limit()
    print('PASS | 36 factors and rational bounds on the infinite empty probability')
