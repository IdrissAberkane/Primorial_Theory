"""Finite checks for Chapter 23, Part P. Only character sums use floats."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import cos, gcd, isqrt, lcm, prod, sin, sqrt, tau


def primes(p):
    return [q for q in range(2, p+1)
            if all(q % j for j in range(2, isqrt(q)+1))]


def M(q):
    return (1 << q) - 1


def bases(p):
    axes = primes(p)
    return axes, prod(axes), prod(map(M, axes))


def clipping():
    """Intersect two fibres, then clip to inclusive ordinary intervals."""
    tests = incompatible = 0
    for m, n in product(range(1, 13), repeat=2):
        g, D = gcd(m, n), lcm(m, n)
        for a, b in product(range(m), range(n)):
            legal = (b-a) % g == 0
            if legal:
                j = ((b-a)//g * pow(m//g, -1, n//g)) % (n//g)
                c = a + m*j
                assert 0 <= c < D and c % n == b
                inverse = (-c) % D
                assert (inverse % m, inverse % n) == ((-a) % m, (-b) % n)
                for width in range(D):
                    assert (D-width <= c) == (1 <= inverse <= width)
            else:
                incompatible += 1
            for low, high in ((0, 0), (1, D-1), (-13, 5), (11, 42), (D, 3*D)):
                hits = [x for x in range(low, high+1) if x % m == a and x % n == b]
                if not legal:
                    assert hits == []
                else:
                    first = low + (c-low) % D
                    last = high - (high-c) % D
                    assert hits == list(range(first, high+1, D))
                    assert len(hits) == max(0, 1 + (high-first)//D)
                    assert (first > high) == (last < low)
                    assert -last == -high + (-c+high) % D
                    assert first >= low + (a-low) % m
                    assert hits[::-1] == list(range(last, low-1, -D))
                tests += 1
    print("CRT | clips, incompatible residue pairs", tests, incompatible)


def peano(limit=4096):
    """Scale by common denominators so all primitive tests are integral."""
    axes, P, W = bases(isqrt(limit))
    omega = [0]*(limit + isqrt(limit)+1)
    for q in primes(len(omega)-1):
        for i in range(q, len(omega), q):
            omega[i] += 1
    pieces = 0
    for q in axes:
        partial = 0
        for r in range(q+1):
            # Denominator q*M(q), including the closing endpoint r=q.
            assert partial == q*M(r) - r*M(q)
            partial += q*M(r) - (M(q)-q)
            pieces += 1
    total = raw_total = expected = 0
    for n in range(1, limit+1):
        s = mean = defect = inc = raw = raw_mean = raw_defect = 0
        h = isqrt(n)
        for q in axes:
            if q > h:
                break
            v, r = n % q, (n+1) % q
            s += v*(P//q)
            mean += (q-1)*(P//q)
            defect -= r*(q-r)*(P//q)
            inc += P//q - (r == 0)*P
            raw += M(v)*(W//M(q))
            raw_mean += (P//q)*W - P*(W//M(q))
            raw_defect += P*M(r)*(W//M(q)) - (P//q)*r*W
            assert M(v) << (q-v) <= M(q) and (n+q-v) % q == 0
        assert s == expected
        expected = s + inc
        total += 2*s - mean
        raw_total += raw*P - raw_mean
        assert total == defect and raw_total == raw_defect
        assert raw << h <= W*sum(omega[n+d] << (h-d) for d in range(1, h+1))
    assert expected == sum(((limit+1) % q)*(P//q) for q in axes if q*q <= limit+1)
    print("Peano | ordinary and raw prefixes, local raw primitives, moment bounds",
          limit, pieces, limit)
    n = 100000007
    raw_bins, log_bins = [0]*10, [0]*10
    for q in primes(isqrt(n)):
        r = n % q
        raw_bins[10*M(r)//M(q)] += 1
        # log_2(1 + M(q)*u_q(r)) = r, with no numerical logarithms.
        log_bins[10*r//q] += 1
    assert raw_bins == [1225, 1, 1, 1, 1, 0, 0, 0, 0, 0]
    assert log_bins == [123, 102, 122, 124, 115, 146, 110, 142, 122, 123]
    print("CCT | n, raw deciles, log deciles", n, raw_bins, log_bins)


def addresses():
    for p, rank, top in ((5, 18, 25), (7, 113, 95),
                         (11, 1186, 1508), (13, 15092, 12549)):
        axes, P, W = bases(p)
        y = [(pow(2, x, W)-1) % W for x in range(P)]
        assert all(z % M(q) == M(x % q) for x, z in enumerate(y) for q in axes)
        assert len(set(y)) == P
        order = sorted(range(P), key=y.__getitem__)
        assert order[rank] == P-1 and order[-1] == top and 2*y[-1]+1 == W
        if p == 5:
            assert (P, W, y[29], y[25]) == (30, 651, 325, 589)
            assert order == [0,1,2,3,4,5,6,11,14,7,28,12,15,17,19,
                             8,21,24,29,10,13,27,16,18,20,23,9,26,22,25]
        print("Ranks | p, P, W, zero-based rank of P-1, last exponent",
              p, P, W, rank, top)
    fib = [0, 1]
    while len(fib) <= 100:
        fib.append(sum(fib[-2:]))
    assert (fib[29] % 10, fib[59] % 10) == (9, 1)
    phases = 0
    for m in range(3, 21):
        mod, unit = fib[m], fib[m-1]
        assert gcd(unit, mod) == 1
        for i in range(100):
            t, a = divmod(i, m)
            assert all((fib[i+b] - pow(unit, t, mod)*fib[a+b]) % mod == 0
                       for b in (0, 1))
            for j in range(i+1):
                det = fib[i]*fib[j+1] - fib[i+1]*fib[j]
                assert (det % mod == 0) == ((i-j) % m == 0)
                phases += 1
    print("Fibonacci | projective phase pairs", phases)


def patches():
    axes = primes(17)
    cases = flips = 0
    for mask in range(1, 1 << len(axes)):
        face = [q for i, q in enumerate(axes) if mask >> i & 1]
        W, P = prod(map(M, face)), prod(face)
        coeff = [1] + [0]*49
        for q in face:
            for i in range(q, len(coeff)):
                coeff[i] += coeff[i-q]
        series = sum(c << i for i, c in enumerate(coeff))
        for a in range(1, 51):
            B = 1 << a
            t = -pow(W, -1, B) % B
            y = (pow(2, (-a) % P, W)-1) % W
            assert B*(1+y) == 1 + t*W
            assert t == (-1)**(len(face)+1)*series % B
            cases += 1
            if 2 <= a <= max(face):
                for q in axes:
                    if q >= a and q not in face:
                        W1 = W*M(q)
                        z = (pow(2, (-a) % (P*q), W1)-1) % W1
                        assert B*(1+z) == 1 + (B-t)*W1
                        assert (2*y < W) != (2*z < W1)
                        flips += 1
    print("Negative patches | lift and partition identities, face flips", cases, flips)


# Integer phase reductions are exact. All character comparisons are numerical.
EPS = 1e-10


def e(a, m):
    angle = tau*((a % m)/m)
    return complex(cos(angle), sin(angle))


def joint():
    products = differences = triples = hybrid = 0
    loss = 3 - sqrt(5+2*sqrt(2))
    for p in (3, 5, 7, 11):
        axes, P, W = bases(p)
        Y = [pow(2, x, W) for x in range(P)]
        for k, ell in product(range(-3, 4), (0, 1, 2, 3, 7, 21, 31, 127, 651)):
            full = sum(e(k*x*W + ell*y*P, P*W) for x, y in enumerate(Y))/P
            local = 1
            for q in axes:
                m = M(q)
                A = k*pow(P//q, -1, q) % q
                B = ell*pow(W//m, -1, m) % m
                D = q*m
                z = [(A*j*m + B*q*(1 << j)) % D for j in range(q)]
                u = [e(t, D) for t in z]
                mu = sum(u)/q
                local *= mu
                if A:
                    mu2 = sum(v*v for v in u)/q
                    assert abs(mu)**2 + abs(mu2)**2 <= 1+EPS
                    assert abs(mu) <= sqrt(3)/2+EPS
                    hybrid += 1
                if B:
                    witness = False
                    for j in range(q):
                        r = (z[j] - 2*z[(j+1) % q] + z[(j+2) % q]) % D
                        assert r == B*q*(1 << j) % D
                        differences += 1
                        if D <= 4*r <= 3*D:
                            witness = True
                            if q >= 3:
                                v = sum(u[(j+b) % q] for b in range(3))
                                assert abs(v)**2 <= 5+2*sqrt(2)+EPS
                                triples += 1
                    assert witness
                    if q >= 3:
                        assert abs(mu) <= 1-loss/q+EPS
            assert abs(full-local) < EPS
            products += 1
    print("Joint | exact cyclic differences", differences)
    print("Joint (numerical) | products, witness triples, hybrid bounds",
          products, triples, hybrid)


def vertical():
    fibres = points = differences = sums = 0
    for p, j in ((2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (3, 1), (3, 2), (5, 1)):
        _, P, W = bases(p)
        g = gcd(W, P)
        S, L = W*g, W**j//g
        mod, T = W**(j+1), P*L
        c, rem = divmod(M(P), S)
        assert rem == 0 and mod == S*L and gcd(c, L) == 1
        assert pow(2, T, mod) == 1
        roots = [e(t, L) for t in range(L)]
        seen = set()
        for x in range(P):
            F = []
            for t in range(L):
                y = pow(2, x+P*t, mod)
                f, rem = divmod((y-(1 << x)) % mod, S)
                assert rem == 0 and gcd(f, L) == gcd(t, L)
                F.append(f)
                seen.add(y)
            assert sorted(F) == list(range(L))
            fibres += 1
            points += L
            for d in range(L):
                mult = pow(2, P*d, L)
                for t in range(L):
                    assert (F[(t+d) % L] - F[d] - mult*F[t]) % L == 0
                differences += L
            ks = set(range(min(8, L))) | {d for d in range(1, L) if L % d == 0}
            for k in ks:
                G = gcd(k*S, L)
                slope = (1 << x)*c*k
                hs = set(range(min(8, L))) | {(-slope+i) % L for i in (-1, 0, 1, G)}
                for h in hs:
                    avg = sum(roots[(h*t+k*f) % L] for t, f in enumerate(F))/L
                    target = G/L if (h+slope) % G == 0 else 0
                    assert abs(abs(avg)**2 - target) < EPS
                    sums += 1
        assert len(seen) == T
    print("Vertical | fibres, points, exact differences", fibres, points, differences)
    print("Vertical (numerical) | Fourier equalities", sums)


def kl_power(weights, cells):
    """exp(total mass * KL) as a rational against the uniform source."""
    mass = Counter()
    for w, cell in zip(weights, cells):
        mass[cell] += w
    sizes, total = Counter(cells), sum(weights)
    return prod(Fraction(w*len(cells), total*sizes[c])**w
                for c, w in mass.items() if w)


def information():
    _, P, W = bases(5)
    points = list(range(P))
    Y = [(pow(2, x, W)-1) % W for x in points]
    count = 0
    for a, b in product((2, 3, 5, 10), repeat=2):
        A, B = [x*a//P for x in points], [y*b//W for y in Y]
        AB = list(zip(A, B))
        nA, nB, nAB = Counter(A), Counter(B), Counter(AB)
        C, cell = max((Fraction(P*n, nA[i]*nB[j]), (i, j))
                      for (i, j), n in nAB.items())
        for weights in ([1]*P, [int(x < 7) for x in points], [x % 5 for x in points],
                        [int(c == cell) for c in AB]):
            d = kl_power(weights, points)
            da, db, dab = (kl_power(weights, bins) for bins in (A, B, AB))
            assert da <= dab <= d and db <= dab
            assert da*db <= dab*C**sum(weights)
            if all(w == int(c == cell) for w, c in zip(weights, AB)):
                assert da*db == d*C**sum(weights)
            count += 1
    print("Information | exact partition and collision checks", count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to keep the arithmetic checks enabled.")
    clipping()
    peano()
    addresses()
    patches()
    joint()
    vertical()
    information()
