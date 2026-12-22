#!/usr/bin/env python3
"""Independent finite checks of orientation, turns, sharp TV prices and moving sectors.

All tests are deterministic. Integer/rational tests are exact, trigonometric
comparisons use explicit tolerances. No asymptotic conclusion rests on samples.
"""
from cmath import exp
from fractions import Fraction as F
from math import (asinh, ceil, comb, cos, gcd, isclose, isqrt, log, pi, prod,
                  sin, sinh, sqrt, tanh)


def primes(n):
    return [p for p in range(2, n+1)
            if all(p % j for j in range(2, isqrt(p)+1))]


def sign(m, u, b):
    # Compute independently by cycle decomposition.
    seen = set()
    cycles = 0
    for root in range(m):
        if root in seen:
            continue
        cycles += 1
        x = root
        while x not in seen:
            seen.add(x)
            x = (u*x+b) % m
        assert x == root
    return (-1)**(m-cycles)


def energy(m, length):
    counts = [0]*m
    for j in range(length):
        counts[j % m] += 1
    return m*sum(c*c for c in counts)  # includes the constant, scaled by length^2


def wave(length, x):
    return sum(exp(2j*pi*t*x) for t in range(length))/length


def orientation_and_energy():
    for q in primes(17):
        squares = {i*i % q for i in range(1, q)}
        for a in range(1, 4):
            for u in range(-4, 8):
                if u % q:
                    for b in (-1, 0, 2):
                        expected = ((1 if u % q in squares else -1)**a if q > 2
                                    else (-1)**(b+(u-1)//2*(a > 1)))
                        assert sign(q**a, u, b) == expected
    for q in (3, 5, 7, 11):
        for r in (3, 7, 13):
            if q != r:
                for a in (1, 2, 3):
                    for c in (1, 2):
                        assert sign(q**a, r**c, 0)*sign(r**c, q**a, 0) == (
                            (-1)**(a*c*((q-1)//2)*((r-1)//2)))
    for d in range(1, 9):
        for r in range(1, 8):
            for length in range(1, 50):
                m, s = divmod(length, r)
                new = energy(d*r, length)
                assert new == r*((r-s)*energy(d, m)+s*energy(d, m+1))
                assert new >= energy(d, length)
    assert F(energy(15, 8)-energy(5, 8), 64) == F(25, 32)
    for r in (1, 3, 6):
        for n in range(r):
            for theta in (0, F(2, 7), sqrt(2)-1):
                y = (theta+n)/r
                for length in (1, 4, 7):
                    parent = abs(wave(length, y))**2
                    for s in (1, 2, 5):
                        total = 0.
                        for m in range(s):
                            z = (y+m)/s
                            child = abs(wave(length*s, z))**2
                            assert abs(child-parent*abs(wave(s, z))**2) < 1e-12
                            total += child
                        assert abs(total-parent) < 1e-12


def correction(t, m, j):
    base, nu = (-2, 2) if m == 2 else (4, 1)
    den = 3**t
    unit = ((1-pow(base, den, 3*den*den))//(3*den)) % den
    return (unit*pow(2*nu, -1, den)*pow(m*m, j, den)) % den


def pure_runs():
    for k in range(1, 11):
        q = 3**k
        tick = {}
        x = 1
        for p in range(q):
            tick[x] = p
            x = (4*x+1) % q
        assert len(tick) == q and x == 1
        for m, launch in ((2, q//2), (4, q)):
            # Every action may lose one trit. Start with twice the depth.
            x = (pow(4, launch+1, 3*q*q)-1)//3
            points = [tick[x % q]]
            for j in range(1, k+1):
                assert (m*x-1) % 3 == 0
                x = (m*x-1)//3
                p = tick[x % q]
                points.append(p)
                r = k-j
                if m == 2:
                    assert (p-points[-2]-(-1)**(j-1)*3**r) % (3**(r+1)) == 0
                    prediction = q//2+2**(j-1)*3**r
                    if 2*j <= k+1 or k <= 2:
                        assert p == prediction
                    elif j == (k+1)//2+1:
                        assert p != prediction
                t = 2*j-k-1
                if 1 <= t <= r:
                    shift = m**j*3**r//(2 if m == 2 else 1)
                    assert (p-launch-shift-3**(k-t)*correction(t, m, j)) % q == 0
            assert len(set(points)) == k+1
            assert (m*x-1) % 3
            if (m, k) == (2, 3):
                assert points == [13, 22, 19, 23]
    # Enumerate conditional lifts, including the initial digit in both parities.
    for t in range(1, 6):
        for d in range(1, 4):
            for n in range(min(9, 3**(t-1))):
                den, count = 3**(t+2*d), 9**d
                grid = sorted(correction(t+2*d, 2, n+h*3**(t-1)+d+3)
                              for h in range(count))
                assert grid == list(range(grid[0], den, 3**t))
                assert sum(2*g < den for g in grid) in (count//2, count//2+1)


def angles():
    for n, expected in ((49, F(1, 3)), (1000, F(69, 187))):
        x = sorted(F(n % q, q) for q in primes(isqrt(n)))
        k = len(x)
        assert max(F(i+1, k)-z for i, z in enumerate(x))-min(
            F(i, k)-z for i, z in enumerate(x)) == expected
    for n in (209, 4096, 10201, 1234567):
        row = primes(isqrt(n))
        for a, b in ((1, 1), (-1, 1), (11, 3)):
            x = b*n-a
            for r in (0, 1, 4, 7, 13, 40):
                d = 2*r+1
                hits = [q for q in row if min(x % q, (-x) % q) <= r]
                assert comb(x+r, d) % prod(q for q in hits if q > d) == 0
                # Both closed interval endpoints must be retained, including R=0.
                for bins in (1, 3, 8, 11):
                    lengths = [F(min(2*r, q), q) for q in row]
                    indices = [min(bins-1, int(u*bins)) for u in lengths]
                    assert indices == sorted(indices, reverse=True)
                    lo = hi = 0
                    for q, j in zip(row, indices):
                        dist = 2*min(x % q, (-x) % q)
                        lo += dist*bins <= q*j
                        hi += dist*bins <= q*(j+1)
                    assert lo <= len(hits) <= hi
                    assert sum(indices) <= bins*sum(lengths) <= sum(indices)+len(row)
    for k in (3, 7, 14):
        for width in range(1, k+1):
            cells = {}
            for h in range(5, 10):
                for ell in range(k, 2*k):
                    cells.setdefault(h*k*k//(ell*width), []).append((h, ell))
            for pairs in cells.values():
                for h, ell in pairs:
                    g = gcd(h, ell)
                    js = [h*y-x*ell for x, y in pairs]
                    assert max(map(abs, js)) < 4*width
                    assert all(j % g == 0 and js.count(j) <= 2*g for j in js)
    assert F(19, 20)-F(17, 18) == F(1, 180)
    assert F(1, 20)-F(1, 24) == F(1, 120)
    assert 1-F(7, 82) == F(75, 82)


def spin(x, q):
    return 0 if x % q == 0 else (1 if x % q <= q//2 else -1)


def energy_saving():
    for q in (3, 5, 11, 19, 61):
        coeff = [abs(sum(spin(y, q)*exp(2j*pi*t*y/q) for y in range(q))/q)**2
                 for t in range(1, q)]
        eig = [(2*sin(pi*t/q))**2 for t in range(1, q)]
        for r in (2, 3, 6, 15, 32, 63, 128):
            saving = 0.
            for ell in range(1, r):
                s = 2*sin(pi*ell/r)
                f = sum(c*z/(z+s*s) for c, z in zip(coeff, eig))
                a = 2*asinh(s/2)
                green = ((8+s*s)/(2*s*sqrt(1+s*s/4)*tanh(q*a/2))
                         - 1 - 4/(s*sinh(q*a/2)))
                assert abs(q*f-green) < 2e-10
                saving += f/(s*r)**2
            # The positive tail after 5000 terms is at most r/(2*pi^3*q*5000^2).
            profile = r/(pi**3*q)*sum(tanh(pi*q*i/(2*r))/i**3 for i in range(1, 5001))
            delta = saving-profile+(r*r-1)/(12*q*r*r)
            assert abs(delta)*q*r/log(2*r) < 1
    for q in range(3, 30, 2):
        for h in range(q):
            g = gcd(h, q)
            for u in range(g):
                assert sum(spin(u+h*i, q) for i in range(q//g)) == spin(u, g)
            if g == 1:
                vals = [0]
                for i in range(q):
                    vals.append(vals[-1]+spin(h*i, q))
                assert (max(vals)-min(vals) == 1) == (min(h, q-h) == q//2)


def primitive(a):
    assert not sum(a)
    out, s = [], 0
    for z in a:
        out.append(s)
        s += z
    return [x-sum(out)/len(a) for x in out]


def mixed():
    rho = 1/(4*cos(pi/5)**2)
    for q in range(3, 30, 2):
        m = q//2
        k = [F(int(i == 0)*q-1, q) for i in range(q)]
        rel = []
        for p in range(1, 7):
            # Two ordinary integrations give the kernel up to sign and shift.
            k = primitive(primitive(k))
            distances = [sum(abs(x-k[i-h]) for i, x in enumerate(k))/4
                         for h in range(1, m+1)]
            c = max(distances)
            assert c == distances[-1]
            if p == 1:
                assert c == F(m*(m+1), 16)+F(ceil(m/2), 8*q)
            x = pi/q
            leading = cos(x/2)**2/(q*sin(x/2))
            err = float(c)*(2*sin(x))**(2*p)/leading-1
            assert abs(err) < 2*rho**p
            rel.append(err/rho**p)
        if q == 5:
            assert max(rel)-min(rel) < 1e-10 and abs(rel[0]) > 0.01


def moving_energy():
    tested = 0
    for m in range(4, 181):
        a = pi/m
        for s in range(2, m//2+1):
            b = s*a
            top = sin(b)/sin(a)
            modes = [abs(sin(k*b)/sin(k*a))/top for k in range(2, m//2+1)]
            other = cos(b)/cos(a)
            if m >= 6:
                other = max(other, abs(4*cos(b)**2-1)/(4*cos(a)**2-1))
            assert abs(max(modes)-other) < 1e-12 and max(modes) < 1
            tested += len(modes)
            if m <= 22:
                for stride in range(1, m):
                    if gcd(stride, m) > 1:
                        continue
                    v = [(i*i+3*i+1) % 11 for i in range(m)]
                    w = [z-sum(v)/m for z in v]
                    out = [sum(w[(i-j*stride) % m] for j in range(s)) for i in range(m)]
                    energy_in = sum(z*z for z in w)
                    energy_first = 2*abs(sum(w[i*stride % m]*exp(2j*pi*i/m)
                                             for i in range(m)))**2/m
                    bound = top**2*(energy_first+other**2*(energy_in-energy_first))
                    assert sum(z*z for z in out) <= bound + 1e-8
    return tested


def square_bands():
    """Moving old axes. The checks are finite identities, not asymptotic fits."""
    pp = primes(8192)
    bands = 0
    for a0 in (32, 64, 128, 256, 512, 1024, 2048, 4096):
        a = sum(p < a0 for p in pp)
        b = sum(p < 2*a0 for p in pp)
        for m in range(1, min(a, b-a, 12)+1):
            gaps = [pp[i]-pp[i-m] for i in range(a,b)]
            assert sum(gaps) == sum(pp[b-m:b])-sum(pp[a-m:a])
            for i,g in enumerate(gaps,a):
                q, p = pp[i], pp[i-m]
                diagram = [F(q*q % r, r) for r in pp[i-m:i]]
                assert min(diagram) > 0
                assert max(diagram) <= F(g*g,p)
                assert max(diagram)**2 <= F(g*g,p)
                for s in {1, (m+1)//2, m}:
                    cap = F((q-pp[i-s])**2,pp[i-s])
                    assert sum(x <= cap for x in diagram) >= s
                    points = sorted(diagram)
                    D = max(F(j+1,m)-x for j,x in enumerate(points))
                    D -= min(F(j,m)-x for j,x in enumerate(points))
                    assert D >= F(s,m)-cap
                bands += 1
    assert (31**2 % 29,31**2 % 23) == (4,18)
    print("New prime squares, terminal bands", bands)


def main():
    square_bands()
    orientation_and_energy()
    pure_runs()
    angles()
    energy_saving()
    mixed()
    print(f"turns ok, {moving_energy():,} off-leading mode checks")


if __name__ == "__main__":
    main()
