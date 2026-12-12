"""CH06. Exact finite tilt comparisons and numerical Hurwitz diagnostics.

All projection, reflection, polynomial and ACV location checks use integer or
rational arithmetic. Only the normalized Fourier magnitudes and quadrature
diagnostics use floating point.
"""
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, prod, sqrt

S = Q(9, 8)
XI = (1, complex(-0.5, sqrt(3)/2), complex(-0.5, -sqrt(3)/2))


def require(ok, *message):
    if not ok:
        raise ArithmeticError(*message)


def projections():
    # Projected signs are x/2; weights are r/4. Clear positive denominators.
    count = tight = 0
    letters = list(product(range(-2, 3), range(1, 5)))
    for n in range(1, 5):
        for row in product(letters, repeat=n):
            c, C = abs(sum(x for x, _ in row)), 2*n
            b, B = abs(sum(x*r for x, r in row)), 2*sum(r for _, r in row)
            p = min(r for _, r in row)
            left = p*(C-c)*(B+b)
            right = 4*(C+c)*(B-b)
            require(left <= right, 'projected odds')
            d, D = 4-p, 4+p
            require(b*(C*D+c*d) <= B*(c*D+C*d), 'fractional form')
            require(b*C*C*D <= B*(c*C*D+(C*C-c*c)*d), 'linear form')
            count += 1
            tight += left == right
    print(f'EXACT | {count} arbitrary projections, {tight} tight odds inequalities')


def norm2(weights, phases):
    mass = [0, 0, 0]
    for w, phase in zip(weights, phases):
        mass[phase % 3] += w
    x, y = mass[0]-mass[2], mass[1]-mass[2]
    return x*x-x*y+y*y


def reflected():
    # A palindromic physical scale with phases reversed by conjugation.
    count = equal = zeros = 0
    for n in range(1, 11):
        for left in product(range(3), repeat=n//2):
            phases = left + (0,)*(n % 2) + tuple(-x for x in reversed(left))
            c = norm2([1]*n, phases)
            for a, b in ((1, 1), (1, 2), (2, 3), (3, 5), (1, 13)):
                r = [a**j * b**(n-1-j) for j in range(n)]
                s, z = sum(r), norm2(r, phases)
                require(2*s <= n*(r[0]+r[-1]), 'reflected mass')
                require(s*s-z >= (n*n-c)*r[0]*r[-1], 'reflected deficit')
                lhs = z*n*n*(r[0]+r[-1])**2
                rhs = s*s*(c*(r[0]+r[-1])**2+(n*n-c)*(r[0]-r[-1])**2)
                require(lhs <= rhs and (n != 2 or lhs == rhs), 'reflected ratio')
                d = Q(r[0]-r[-1], r[0]+r[-1])
                B2, C2 = Q(z, s*s), Q(c, n*n)
                if c:
                    require(4*C2*B2 <= (2*C2+(1-C2)*d*d)**2, 'quadratic')
                else:
                    require(B2 <= d*d, 'zero factor')
                count += 1
                equal += lhs == rhs
                zeros += c == 0
    print(f'EXACT | {count} reflected ternary lists, {equal} equalities, {zeros} zero modes')


def moments(n):
    v = [Q(1)]
    for j in range(n):
        v.append(v[-1]*(S+j))
    return v


def polynomials():
    # Compare multiplication of low-degree polynomials to a subset expansion.
    cases = terms = 0
    for n in range(7):
        rise = moments(2*n)
        for axes in product((0, 1, 2), repeat=n):
            # Labels 0, 1, 2 denote a zero, an unreflected and a reflected
            # ternary factor, with U/Z0 = (j+1)/100.
            coeff = [Q(1)]
            factors = []
            for j, k in enumerate(axes):
                u = Q(j+1, 100)
                c, a, q = ((Q(0), u/2, 1), (Q(1, 2), 3*u/8, 1),
                           (Q(1, 2), 3*u*u/16, 2))[k]
                factors.append(((c, 0), (a, q)))
                nxt = [Q(0)]*(len(coeff)+q)
                for i, x in enumerate(coeff):
                    nxt[i] += c*x
                    nxt[i+q] += a*x
                coeff = nxt
            expanded = sum(x*y for x, y in zip(coeff, rise))
            brute = Q(0)
            for subset in product(*factors):
                brute += prod(a for a, _ in subset)*rise[sum(q for _, q in subset)]
                terms += 1
            require(expanded == brute, 'subset moments')
            cases += 1
    print(f'EXACT | {cases} moment polynomials, {terms} subset terms')


def wait(y, k):
    z = 4**k
    return y*z+(z-1)//3


def packet(pattern, selected):
    # Generate the baseline greedily from 5, then execute each switched
    # address afresh. Multipliers 2 and 4 encode A and C respectively.
    n = len(pattern)
    t = []
    steps = [3**(n-i) if i in selected else 0 for i in range(n)]
    y, pos = 5, 0
    for b, step in zip(pattern, steps):
        w = (b-y) % 3
        z = wait(y, w)
        require((b*z-1) % 3 == 0)
        t.append(pos+w)
        y = wait((b*z-1)//3, step)
        pos += w+step
    T = 2*n+sum(steps)
    values = []
    for mask in range(2**len(selected)):
        y, pos = 5, 0
        for i, b in enumerate(pattern):
            j = t[i]
            if i in selected and mask >> selected.index(i) & 1:
                j += steps[i]
            require(pos <= j <= T)
            z = wait(y, j-pos)
            require((b*z-1) % 3 == 0, 'legality')
            y, pos = (b*z-1)//3, j
        values.append(3*wait(y, T-pos)+1)
    Z = values[0]
    delta = [values[1 << j]-Z for j in range(len(selected))]
    require(all(u > 0 and u % 3 == 0 and u % 9 for u in delta))
    require(491517*sum(delta) <= 32768*Z, 'geometric margin')
    for mask, height in enumerate(values):
        require(height == Z+sum(u for j, u in enumerate(delta) if mask >> j & 1))
    return values, delta


def laplace(axes):
    # Z0=1 after normalization. For s=9/8 the change Z0*t=v^8
    # gives 8 v^8 exp(-v^8) dv. Common constants cancel in the ratio.
    # This Simpson comparison is numerical. No tail estimate is inferred.
    N = 512
    a, b = 0j, 0.
    for i in range(N+1):
        v = 2*i/N
        x = v**8
        w = (1 if i in (0, N) else 2 if i % 2 == 0 else 4) * x * exp(-x)
        aa, bb = complex(w), w
        for axis in axes:
            aa *= sum(XI[h % 3]*exp(-x*u) for u, h in axis)
            bb *= sum(exp(-x*u) for u, _ in axis)
        a += aa
        b += bb
    return a/b


def weighted():
    cubes = vertices = checks = 0
    worst = maximum = 0.
    rise = [float(v) for v in moments(12)]
    for n in range(1, 7):
        for pattern in product((2, 4), repeat=n):
            selections = [tuple(range(n-k, n)) for k in range(1, n+1)]
            if n >= 3:
                selections.append(tuple(range(0, n, 2)))
            for selected in selections:
                values, delta = packet(pattern, selected)
                cubes += 1
                vertices += len(values)
                Z, m = values[0], len(delta)
                axes = [((0, 0), (u/Z, u//3)) for u in delta]
                weights = [(Z/z)**float(S) for z in values]
                denominator = fsum(weights)
                # Compare phases to the all-low endpoint.
                direct = sum(w*XI[((z-Z)//3) % 3] for z, w in zip(values, weights))/denominator
                maximum = max(maximum, abs(direct)*2**m)
                coeff = [1.]
                for u in delta:
                    v = 3*(u/Z)**2/8
                    coeff = [a+v*b for a, b in zip(coeff+[0.], [0.]+coeff)]
                gamma = fsum(a*rise[2*j] for j, a in enumerate(coeff))
                spread = sum(delta)/Z
                h = sqrt(3)*spread/2
                even = ((1+h)**(-float(S))+(1-h)**(-float(S)))/2
                jensen = (1+spread/2)**float(S)
                require(2**m * abs(direct) <= gamma+2e-13)
                require(gamma <= even+2e-13 and even <= jensen+2e-13)
                if n == m and (n <= 3 or len(set(pattern)) == 1):
                    diff = abs(direct-laplace(axes))
                    require(diff < 2e-12, 'Laplace comparison')
                    checks += 1
                    worst = max(worst, diff)
                if n == m == 6 and pattern == (2,)*6:
                    print('FLOAT | AAAAAA from 5, m=6, F, polynomial and Jensen bounds',
                          *(f'{x:.12f}' for x in (abs(direct), gamma/64, jensen/64)))
    print(f'EXACT | {cubes} ACV cubes, {vertices} addresses, all tail margins')
    print(f'FLOAT | {cubes} physical comparisons at s=9/8, largest 2^m F = {maximum:.12f}')
    print(f'FLOAT | {checks} Laplace quadratures, maximum error {worst:.3g}, tolerance 2e-12')


if __name__ == '__main__':
    projections()
    reflected()
    polynomials()
    weighted()
    print('PASS | CH06 finite tilts and weighted numerical checks')
