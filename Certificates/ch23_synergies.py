"""Finite certificates for the weighted tree, shift, wait and mirror laws.

Run with Python 3.9+. Only integer and rational arithmetic is used. Log sums
are compared by exponentiating after clearing denominators. Square roots
are collected by square-free part and compared by certified enclosures.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod


@lru_cache(None)
def radical(n):
    """Return a,b with sqrt(n)=a*sqrt(b), b square-free (or 1 for 0)."""
    if not n:
        return 0, 1
    a = isqrt(n)
    while n % (a*a):
        a -= 1
    return a, n//(a*a)


def sign(terms):
    # Terms are (integer coefficient, integer radicand).
    coeff = Counter()
    for c, n in terms:
        a, b = radical(n)
        coeff[b] += c*a
    if not any(coeff.values()):
        return 0
    scale = 1 << 64
    low = high = 0
    for b, c in coeff.items():
        v = isqrt(b*scale**2)
        low += c*v + min(c, 0)
        high += c*v + max(c, 0)
    assert low > 0 or high < 0
    return 1 if low > 0 else -1


def trees():
    # An unbalanced partition tree. Both laws may vanish on whole subtrees.
    paths = ('0', '10', '110', '111', '20', '21')
    nodes = sorted({s[:i] for s in paths for i in range(len(s))})
    children = {s: {t[:len(s)+1] for t in paths if t.startswith(s)} for s in nodes}
    laws = [(0, 1, 0, 3, 5, 0), (1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 2, 1)]
    laws += [x for x in product(range(2), repeat=len(paths)) if any(x)]
    tables = [{s: sum(w for w, t in zip(law, paths) if t.startswith(s))
               for s in nodes + list(paths)} for law in laws]
    for p, q in product(tables, repeat=2):
        # Common denominators sqrt(P*Q) for affinity, 2*P*Q for TV.
        gap = {s: abs(p[s]*q['']-q[s]*p['']) for s in p}
        tv, loss = 0, []
        for s in nodes:
            inc = sum(gap[t] for t in children[s])-gap[s]
            assert inc >= 0
            tv += inc
            # Multiply the conditional affinity through by sqrt(p_s*q_s).
            if p[s]*q[s]:
                step = [(1, p[s]*q[s])] + [(-1, p[t]*q[t]) for t in children[s]]
                assert sign(step) >= 0
                loss += step
        assert tv == sum(gap[s] for s in paths)
        assert not sign(loss + [(-1, p['']*q[''])] + [(1, p[s]*q[s]) for s in paths])
    print("tree pairs", len(tables)**2)


def cycles():
    count = 0
    for r in range(2, 9):
        # r times Hellinger constant on a uniform arc of t sites.
        def h(t, m):
            return [(m*t*r, 1), (-m*t, t*r)]
        ht = 1
        for t in range(2, r):
            if sign(h(t, 1) + h(ht, -1)) > 0:
                ht = t
        kl = max(F(r, t)**t for t in range(1, r))
        sharp = [False]*3
        for w in product(range(3), repeat=r):
            n = sum(w)
            if n == 0:
                continue
            m = sum(max(0, x-w[i-1]) for i, x in enumerate(w))
            tv = m*(r*r//4)-sum(max(0, r*x-n) for x in w)
            he = sign(h(ht, m) + [(-r*n, 1)] + [(1, x*n*r) for x in w])
            dk = kl**m - F(prod((r*x)**x for x in w), n**n)
            assert min(tv, he, dk) >= 0
            if m and w == (1,)*n+(0,)*(r-n):
                for i, gap in enumerate((tv, he, dk)):
                    sharp[i] |= gap == 0
            count += 1
        assert all(sharp)
    print("cyclic laws", count)


def variation(counter, support):
    n = sum(counter.values())
    return sum(abs(counter[x]*len(support)-n) for x in support) / F(2*n*len(support))


def simplex(d, v):
    if not d:
        yield (v,)
        return
    for a in range(v+1):
        for rest in simplex(d-1, v-a):
            yield (a,)+rest


def routes():
    count = 0
    for d, v in product(range(1, 4), range(6)):
        points = list(simplex(d, v))
        n = len(points)
        assert n == comb(d+v, d)
        # Overlap for all displacements with nonzero intersection.
        overlaps = Counter(tuple(a-b for a, b in zip(x, y))
                           for x in points for y in points)
        for i in range(d):
            step = tuple(int(i == j) for j in range(d))+(-1,)
            assert F(n-overlaps[step], n) == F(d, v+d)
        for q in range(2, 10):
            for b in [(1,)*d+(2,), tuple(range(d+1)), (2, 4, 3, 0)[:d+1],
                      tuple(3**i for i in range(d+1))]:
                g, price = q, F(0)
                for x in b[:-1]:
                    old, g = g, gcd(g, x-b[-1])
                    r = old//g
                    price += F(r*r//4, r)
                def image(t):
                    return sum(x*y for x, y in zip(b, t)) % q
                best = Counter()
                for delta, size in overlaps.items():
                    z = image(delta)
                    best[z] = max(best[z], size)
                shifts = range(0, q, g)
                mean = 1-F(sum(best[z] for z in shifts), n*len(shifts))
                coset = [(v*b[-1]+z) % q for z in shifts]
                tv = variation(Counter(map(image, points)), coset)
                assert tv <= mean <= F(d, v+d)*price
                count += 1
    print("affine simplex routes", count)


def triangles():
    # Represent sixth roots as x+y*z where z=exp(i*pi/3), z^2=z-1.
    roots = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
    for n in range(1, 51):
        c = Counter((3*i+2*j) % 6 for i in range(2*n)
                    for j in range((6*n-3*i+1)//2))
        assert variation(c, range(6)) == F(5, 6*(3*n+2))
        a, b = [sum(c[j]*axis[j] for j in range(6)) for axis in zip(*roots)]
        assert (a*a+a*b+b*b)*(3*n+2)**2 == sum(c.values())**2
    print("triangles", n)


def sectors():
    def apply(chosen, through):
        # Scale the product of operators by the common full denominator.
        values = data.copy()
        for i, size in enumerate(sizes):
            if i >= through:
                values = {x: size*v for x, v in values.items()}
                continue
            totals = Counter()
            for x, v in values.items():
                totals[x[:i]+x[i+1:]] += v
            for x, v in values.items():
                a = totals[x[:i]+x[i+1:]]
                values[x] = size*v-a if i in chosen else a
        out.update(values)

    checks = 0
    for sizes in ((2, 3, 5), (2, 3, 5, 7)):
        r = len(sizes)
        grid = list(product(*(range(n) for n in sizes)))
        for power in (1, 2, 3):
            data = {x: (i**power+3*i) % 17 for i, x in enumerate(grid)}
            for k in range(1, r+1):
                out = Counter()
                for j in range(k, r+1):
                    for S in combinations(range(r), j):
                        apply(S, r)
                tail, out = out, Counter()
                for T in combinations(range(r), k):
                    apply(T, 1+max(T))
                assert tail == out
                checks += 1
    print("first-k sector identities", checks)


def waits():
    def run(B, stages, v, box, broken=False):
        def advance(x, t):
            return B**t*x-(B**t-1)//(B-1)
        raw, comp = Counter(), Counter()
        Q0 = stages[0][-1]
        tau = {advance(0, t) % Q0: t for t in range(Q0)}
        assert len(tau) == Q0
        for row in box:
            x, left, a, b = 2, v, [], []
            for t, (M, D, d, Q) in zip(row, stages):
                left -= t
                assert left >= 0 and gcd(M, D*Q) == 1
                assert (gcd(M-D-(B-1)*d, Q) != 1) == broken
                x, rem = divmod(M*advance(x, t)-d, D)
                if rem:
                    break
                a.append(x % Q)
                b.append(advance(x, left) % Q)
            else:
                raw[tuple(a)] += 1
                comp[tuple(b)] += 1
                assert b[-1] == advance(x, v-sum(row)) % Q
                if all(q == Q0 for _, _, _, q in stages):
                    jump = sum(tau[(D*y+d)*pow(M, -1, Q0) % Q0]-tau[y]
                               for y, (M, D, d, q) in zip(a, stages))
                    assert tau[b[-1]] == (v+tau[2 % Q0]-jump) % Q0
        return raw, comp

    A = (2, 3, 0, 3)
    examples = [(4, [A, A], 26), (16, [A, (2, 5, 0, 5)], 120),
                (16, [(8, 3, 0, 5)], 40)]
    tiles = 0
    for B, stages, v in examples:
        broken = len(stages) == 1
        ref = Counter(product(*(range(Q) for M, D, d, Q in stages)))
        for start in range(6):
            box = product(*(range(start, start+D*Q) for M, D, d, Q in stages))
            raw, comp = run(B, stages, v, box, broken)
            assert raw == ref
            if broken:
                assert len(comp) == 1 and sum(comp.values()) == 5
            else:
                assert comp == ref
            tiles += 1
    raw, comp = run(4, [A, A], 26, ((i, j) for i in range(27) for j in range(27-i)))
    assert [raw[t] for t in sorted(raw)] == [6]*3+[4]*3+[3]*3 and comp == raw
    print("wait tiles", tiles, "triangle legal", sum(raw.values()),
          "raw", [raw[t] for t in sorted(raw)], "compensated", [comp[t] for t in sorted(comp)])


def codes():
    seen, axes = set(), 0
    for length in range(1, 8):
        for word in product('ACV', repeat=length):
            m, d, D = 1, 0, 1
            for letter in word:
                b = 2 if letter == 'A' else 4
                m, d, D = b*m, b*d+D*(letter != 'A'), D*(1 if letter == 'V' else 3)
            e = m.bit_length()-1
            beta = (-d*pow(D, -1, m)) % m
            G = (1 << e)+beta
            assert G not in seen and G.bit_length() == e+1
            seen.add(G)
            u = G
            for letter in reversed(word):
                assert ('A' if u % 2 == 0 else 'C' if u % 4 == 1 else 'V') == letter
                u = (u*(1 if letter == 'V' else 3)+(letter != 'A'))//(2 if letter == 'A' else 4)
            assert m*u == D*G+d
            for j in (0, 1, 7):
                x = u+j*D
                for letter in word:
                    x, rem = divmod(2*x if letter == 'A' else 4*x-1,
                                    1 if letter == 'V' else 3)
                    assert rem == 0
                assert x == G+j*m and x % m == beta
            for q in (2, 3, 5, 7, 11):
                M = (1 << q)-1
                assert (G-beta-1) % M == (1 << (e % q))-1
                tick = (pow(2, G, M)-1) % M
                assert tick == (1 << (G % q))-1
                assert (tick+1).bit_length()-1 == G % q
                axes += 1
    print("ACV codes", len(seen), "prime relabellings", axes)


def log_identity(terms):
    """Test sum c log2(x)=0 exactly with rational c,x and x>0."""
    den = lcm(*(c.denominator for c, x in terms))
    assert prod(F(x)**int(c*den) for c, x in terms) == 1


def tilts():
    prices = (F(1, 2), F(1, 8))
    count = 0
    for factor in (F(1, 2), F(1), F(2), F(4)):
        z = [1-u+u*factor for u in prices]
        hits = [factor*u/v for u, v in zip(prices, z)]
        mean = sum(hits)/2
        if factor == 2:
            assert mean == F(4, 9)
        for rho in (F(1, 2), F(1, 3)):
            # Split every (fibre,hit) into two sites, second case nonuniform.
            full, binary, residual = [], [], []
            for p, u in zip(hits, prices):
                for a, b in ((p, u), (1-p, 1-u)):
                    binary.append((a/2, a/b))
                    for s in (rho, 1-rho):
                        full.append((a*s/2, 2*s*a/b))
                        residual.append((-a*s/2, 2*s))
            log_identity(full + residual + [(-c, x) for c, x in binary])
            log_identity(binary + [(-mean, factor)] + [(F(1, 2), v) for v in z])
            count += 1
    print("conditional entropy decompositions", count)


def mirrors():
    total = images = 0
    for p in (13, 17, 19, 23):
        N = (1 << p)-1
        qs = [q for q in range(2, p) if all(q % k for k in range(2, isqrt(q)+1))]
        ms = [(1 << q)-1 for q in qs]
        W = prod(ms)
        assert W**2 >= N**3
        limit = max(i for i in range(len(qs)+1) if sum(qs[:i]) < p+1)
        atoms, den = [], 0
        for x in range(1, isqrt(N)+1):
            if gcd(x, W) != 1:
                continue
            fixed = [q for q, m in zip(qs, ms) if (N-x*x) % m == 0]
            D = prod((1 << q)-1 for q in fixed)
            assert (N-x*x) % D == 0 and D < N and sum(fixed) < p+1
            if x > 1 and N % x == 0:
                assert (N//x-x) % D == 0 and D*2*p < N
            s = len(qs)-len(fixed)
            assert s >= len(qs)-limit
            orbit, L = [0], 1
            for m in ms:
                vals = {x % m, N*pow(x, -1, m) % m}
                inv = pow(L, -1, m)
                orbit = [a+L*((b-a)*inv % m) for a in orbit for b in vals]
                L *= m
            assert len(set(orbit)) == 1 << s
            assert [a for a in orbit if a <= isqrt(N)] == [x]
            # Distinct early representatives force disjoint orbits.
            w = x % 7+1
            den += w
            atoms.append((w, len(orbit), s))
            images += len(orbit)
            total += 1
        # The orbit-averaged probability of x is its old weight / orbit size.
        assert sum(F(w, den*k) for w, k, s in atoms) <= F(1, 1 << (len(qs)-limit))
        log_identity([(F(w, den), k) for w, k, s in atoms] +
                     [(-F(sum(w*s for w, k, s in atoms), den), 2)])
    print("early units", total, "mirror representatives", images)


def heterogeneous_waits():
    """Check two raw readings and the final V reading at varying precisions."""
    # Letters are (M, D, d) for (M*u-d)/D. Include a clock letter (c=0)
    # and shared prime factors between nonzero c and the final modulus.
    families = (
        (4, ((2, 3, 0), (4, 3, 1), (4, 1, 1)), (1, 3, 9)),
        (13, ((13, 3, 0), (13, 1, 1), (13, 2, 0), (5, 3, 1), (13, 4, 1)),
         (1, 2, 3, 4, 6, 8, 9, 12)),
    )
    boxes = paths = 0
    for B, letters, moduli in families:
        for first, second in product(letters, repeat=2):
            M1, D1, d1 = first
            M2, D2, d2 = second
            c1, c2 = (M-D-(B-1)*d for M, D, d in (first, second))
            for Q1, Q2, Q0 in product(moduli, repeat=3):
                R1 = lcm(Q1, Q0//gcd(Q0, c1))
                R2 = lcm(Q2, Q0//gcd(Q0, c2))
                L1, L2 = D1*R1, D2*R2
                if L1*L2 > 5000:
                    continue
                h = gcd(Q0, c1*Q1, c2*Q2)
                v = L1+L2-2
                # Enumerate actual integer paths from 1, including all
                # failed launches, before applying any predicted constraint.
                powers = [B**t for t in range(v+1)]
                offsets = [(p-1)//(B-1) for p in powers]
                counts = Counter()
                for t in range(L1):
                    u, rem = divmod(M1*(powers[t]-offsets[t])-d1, D1)
                    if rem:
                        continue
                    for s in range(L2):
                        y, rem = divmod(M2*(powers[s]*u-offsets[s])-d2, D2)
                        if rem:
                            continue
                        z = powers[v-t-s]*y-offsets[v-t-s]
                        counts[u % Q1, y % Q2, z % Q0] += 1

                # Predict the allowed coset from the raw readings alone.
                tau, x = {}, 0
                for t in range(h):
                    tau[x] = t
                    x = (B*x-1) % h
                assert len(tau) == h
                def jumps(M, D, d, Q):
                    inv = pow(M, -1, h)
                    return [tau[(D*a+d)*inv % h]-tau[a % h] for a in range(Q)]
                f1, f2 = jumps(*first, Q1), jumps(*second, Q2)
                size = Q0*Q1*Q2//h
                assert len(counts) == size
                for (i, j, z), n in counts.items():
                    assert tau[z % h] == (v+tau[1 % h]-f1[i]-f2[j]) % h
                    assert n*size == R1*R2
                boxes += 1
                paths += sum(counts.values())
    assert (boxes, paths) == (12624, 1041123)
    print("heterogeneous wait boxes", boxes, "legal paths", paths)


if __name__ == '__main__':
    for check in (trees, cycles, routes, triangles, sectors, waits, codes, tilts, mirrors):
        check()
    heterogeneous_waits()
