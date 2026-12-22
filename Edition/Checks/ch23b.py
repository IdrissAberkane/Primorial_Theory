"""Finite witnesses for PUBLIC. The tests do not certify asymptotic claims."""

from cmath import exp
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, gcd, isqrt, lcm, log2, pi, prod, sin, sqrt


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def schedule():
    # Test the run recurrence and separation at large and small precisions.
    trials = 0
    for A, T, tiled in product(range(1, 6), [128, 256, 511, 1024, 4096], [False, True]):
        L = 2 ** T
        n = T ** (A + 1) if tiled else 1
        Q = isqrt(L // n)
        runs = n
        while Q >= T ** (A + 3):
            assert runs * Q ** 2 <= 100 * L
            x = (Q - 1).bit_length()
            runs += 10 * x * L // Q
            nxt = isqrt(Q // x)
            assert 4 * nxt < Q and nxt ** 2 * x <= Q
            Q = nxt
            trials += 1
    return trials


def floors_and_escape():
    locations = masks = splits = 0
    for M in range(1, 12):
        for s in range(1, M + 1):
            values = []
            for chosen in combinations(range(M), s):
                f = [M * sum(x < j for x in chosen) - j * s for j in range(M + 1)]
                values.append(max(f) - min(f))
                locations += 1
            assert min(values) == M - gcd(M, s)
        if M == 1:
            continue
        for d in range(1, M + 1):
            if M % d:
                continue
            t = M // d
            for H in range(1, M):
                # Compare independently with every possible subset.
                v, r = divmod(H, d)
                keys = {}
                for mask in range(1, 2 ** M):
                    k = [sum((mask >> z) & 1 for z in range(i, M, d)) for i in range(d)]
                    h = (mask & ((1 << H) - 1)).bit_count()
                    key = (h, sum(k) - h)
                    # x^x products compare x log x sums with exact integers.
                    val = (sum(x*x for x in k), prod(x**x for x in k))
                    keys.setdefault(key, []).append(val)
                    masks += 1
                for (h, j), values in keys.items():
                    def counts(n, a, x, y):
                        return [min(a, max(x-a*i, 0)) +
                                min(t-a, max(y-(t-a)*i, 0)) for i in range(n)]
                    candidates = []
                    for x in range(min(h, r*(v+1))+1):
                        for y in range(min(j, r*(t-v-1))+1):
                            if h-x > (d-r)*v or j-y > (d-r)*(t-v):
                                continue
                            k = counts(r, v+1, x, y) + counts(d-r, v, h-x, j-y)
                            candidates.append((sum(x*x for x in k), prod(x**x for x in k)))
                    for side in [0, 1]:
                        assert max(z[side] for z in values) == max(z[side] for z in candidates)
                    splits += 1
    # Inversion of the two energy shares at a grid of unit vectors.
    for i, j in product(range(101), repeat=2):
        x, y = i / 100, j / 100
        R = min(1, sqrt(x*y) + sqrt((1-x)*(1-y)))
        assert max(0, R*sqrt(x) - sqrt((1-R*R)*(1-x)))**2 <= y+1e-12
    return locations, masks, splits


def gaps():
    total = 0
    for M in range(2, 11):
        for g in range(1, M):
            c = [0, 0]
            direct = 0
            for bits in product(range(2), repeat=M):
                # Geometric covering, checked against marked starts of empty runs.
                cover = any(not any((bits+bits)[i:i+g]) for i in range(M))
                starts = [i for i in range(M) if bits[i] and not any((bits+bits)[i+1:i+1+g])]
                assert cover == (not any(bits) or bool(starts))
                direct += 3**sum(bits)
                if cover:
                    c[0] += 1
                    c[1] += 3**sum(bits)
                total += 1
            assert direct == 4**M
            assert c[1]*2**M <= c[0]*4**M
            for v, prob in [(F(1, 2), F(c[0], 2**M)), (F(3, 4), F(c[1], 4**M))]:
                a = M*v*(1-v)**g
                assert (1-v)**M+a-a*a/2 <= prob <= (1-v)**M+a
    assert 1 + 30*2**5 == 961
    assert 1 + 30*3*4**5 == 92161
    return total


def overlap():
    total = repetitions = 0
    for p in (13, 17, 19, 23, 31):
        primes = [q for q in range(2, p) if prime(q)]
        K = (isqrt(2**p-1)-1)//(2*p)
        if K == 0:
            continue
        for d in range(1, 5):
            for face in combinations(primes, d):
                D = prod(2**q-1 for q in face)
                R = D//gcd(D, 2*p)
                a = Counter((1+2*p*k) % D for k in range(1, K+1))
                r = K % R
                for ref in (D, R):
                    left = sum(min(ref*v, K) for v in a.values())
                    right = (K*R-r*(R-r)) if ref == R else min(K, R)*K
                    assert left == right
                total += 1
    # Harmonic separation in a list for a moment test, using smaller analogue
    # parameters with ratio > 2 times the sum of absolute coefficients.
    periods = [2**q-1 for q in (11, 17, 23, 29)]
    for coeff in product(range(-4, 5), repeat=4):
        if not any(coeff):
            continue
        first = next(m for m, k in zip(periods, coeff) if k)
        angle = sum(F(k, m) for m, k in zip(periods, coeff))
        assert F(1, 2*first) <= abs(angle) <= F(16, first)
        repetitions += 1
    return total, repetitions


def two_reports():
    # Compare literal integer paths to the gcd recursion, including c=0.
    tests = visits = 0
    for B, D, mods, alphabet in [(4, 3, (1, 3, 9), (2, 4, 13)),
                                 (13, 3, (1, 2, 4, 8), (1, 5, 13))]:
        for Q1, Q2, H1, H2 in product(mods, repeat=4):
            for M1, M2 in product(alphabet, repeat=2):
                H = lcm(H1, H2)
                sides = []
                index = 1
                a = H
                for M, Q, h in ((M1, Q1, H1), (M2, Q2, H2)):
                    # W_i(u)=M_i u/3, B=13 can include factors of two.
                    c = M-D
                    b = gcd(a, c*Q)
                    index *= gcd(b, h)
                    a = lcm(b, h)
                    sides.append(D*lcm(Q, H//gcd(H, c)))
                v = sum(sides)-2
                def V(u, t):
                    return B**t*u-(B**t-1)//(B-1)
                law = Counter()
                for s in range(sides[0]):
                    x, rest = divmod(M1*V(2, s), D)
                    if rest:
                        continue
                    for t in range(sides[1]):
                        y, rest = divmod(M2*V(x, t), D)
                        if rest:
                            continue
                        law[x%Q1, y%Q2, V(x, v-s)%H1, V(y, v-s-t)%H2] += 1
                assert len(law)*index == Q1*Q2*H1*H2
                assert len(set(law.values())) == 1
                assert sum(law.values())*D**2 == prod(sides)
                tests += 1
                visits += sum(law.values())
    return tests, visits


def range_price():
    # Adaptive two-step laws with b=3 and all probabilities on a twelfth grid.
    choices = [x for x in product(range(2, 7), repeat=3) if sum(x)==12]
    best = [0]*9
    tests = 0
    for top, left, mid, right in product(choices, repeat=4):
        x = sorted((a*b for a, child in zip(top, (left, mid, right)) for b in child), reverse=True)
        for k in range(9):
            best[k] = max(best[k], sum(x[:k+1]))
        tests += 1
    model = sorted([a*b for a, b in product((6, 4, 2), repeat=2)], reverse=True)
    assert best == [sum(model[:k+1]) for k in range(9)]
    assert F(best[2], 144) == F(7, 12) and F(best[2], 144)-F(1, 3) == F(1, 4)
    return tests


def moments():
    tests = 0
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        M = 2**q-1
        assert sum(2**j-1 for j in range(q)) == M-q
        assert sum((2**j-1)**2 for j in range(q)) == (4**q-1)//3 - 2*M + q
        tests += 1
    for d in range(1, 5):
        for qs in product((2, 3, 5, 7), repeat=d):
            mu = prod(F(sum((2**j-1)**qs.count(q) for j in range(q)), q) for q in set(qs))
            assert 210*mu == sum(prod(2**(n%q)-1 for q in qs) for n in range(210))
            tests += 1
    return tests


def harmonics():
    trials = 0
    for q in (2, 3, 5, 7, 11, 13):
        M = 2**q-1
        units = [exp(2j*pi*t/M) for t in range(M)]
        tones = [[exp(2j*pi*j*a/q) for j in range(q)] for a in range(1, q)]
        bound = sin(pi/3)/(q*sin(pi/(3*q)))
        for k in range(1, M):
            z = [units[(k << j) % M] for j in range(q)]
            m = sum(z)/q
            assert abs(m-m*m) <= 1-abs(m)**2+1e-12
            ds = [min((k << j)%M, M-((k << j)%M)) for j in range(q)]
            j = ds.index(min(ds))
            assert ds[j-1]*2 == M-ds[j]
            lower = sum(1-cos(2*pi*(1-ds[j]/M)/2**i) for i in range(1, q+1))
            assert q*(1-m.real)+1e-12 >= lower
            for tone in tones:
                assert abs(sum(a*b for a, b in zip(tone, z)))/q <= bound+1e-12
                trials += 1
    return trials


def vertical():
    checks = 0
    for primes in ((2, 3), (2, 3, 5), (2, 3, 5, 7)):
        P = prod(primes)
        W = prod(2**q-1 for q in primes)
        g = gcd(P, W)
        for j in (1, 2, 3):
            L = W**j//g
            b = {q:(2**q-1)**j//gcd(g, (2**q-1)**j) for q in primes}
            assert prod(b.values()) == L
            dsum = 0
            for d in range(1, min(5000, L)+1):
                if L%d:
                    continue
                missing = [q for q in primes if gcd(2**q-1, L//d)==1]
                assert missing == [q for q in primes if d%b[q]==0]
                dsum += prod(missing)/d**1.5
                checks += 1
            assert dsum <= 3*prod(1+(q-1)/b[q]**1.5 for q in primes)
    return checks


def nesting():
    # Verify the four-mass ratio and chain on an ordinary arithmetic lap.
    z = [(pow(2, n, 651)-1)%651 for n in range(30)]
    assert z[29] == 325
    ticks = sorted(z)
    maxcov = max(abs(sum(1 for x in z[:i] if x < a) * 30 - i*j)
                 for i in range(31) for j, a in enumerate(ticks+[651]))
    checks = 0
    for i, j in product(range(1, 30), repeat=2):
        ratio = F(sum(x<ticks[j] for x in z[:i])*30, i*j)
        assert abs(ratio-1) <= F(maxcov, i*j)
        checks += 1
    # Test a two-stage tree with a smaller dependence correction than the
    # product bound by choosing a perturbed 4 by 4 rational reference.
    def divergence(a, b):
        return sum(x*log2(x*sum(b)/(y*sum(a))) for x, y in zip(a, b) if x)/sum(a)
    for k in range(1, 13):
        cells = list(product(range(4), repeat=2))
        ref = {(x,y):100+(-1)**(x+y)*k for x,y in cells}
        nu = {(x,y):1+(x+3*y*k)%11 for x,y in cells}
        price = charge = 0
        for s in (1,2):
            for i,j in product(range(s), repeat=2):
                parent = [(x,y) for x,y in cells if x*s//4==i and y*s//4==j]
                def counts(w):
                    return [sum(w[x,y] for x,y in parent if (x*s//2%2,y*s//2%2)==idx)
                            for idx in cells if max(idx)<2]
                joint = counts(nu)
                base = counts(ref)
                def marg(a):
                    return [a[0]+a[1], a[2]+a[3]], [a[0]+a[2], a[1]+a[3]]
                a, b = marg(joint)
                c, d = marg(base)
                weight = sum(joint)/sum(nu.values())
                price += weight*(divergence(a,c)+divergence(b,d)+divergence(joint,[x*y for x in a for y in b]))
                delta = k*(2*s)**2/1600
                charge += weight*2*log2((1+delta)/(1-delta))
                checks += 1
        assert price <= divergence(list(nu.values()), list(ref.values()))+charge+1e-12
    return checks


if __name__ == "__main__":
    for check in (schedule, floors_and_escape, gaps, overlap, two_reports,
                  range_price, moments, harmonics, vertical, nesting):
        print(check.__name__, check())
