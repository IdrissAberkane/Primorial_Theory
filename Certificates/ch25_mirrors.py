"""CH25 V. Exact finite checks for divisor signs and translated cube shells."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, gcd, isqrt, lcm, log2, prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH25 mirror or cube check failed")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def divisors(n, power=1):
    """Expand the prime-exponent box for n**power."""
    ds = [1]
    d = 2
    while d*d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            ds = [b*d**i for b in ds for i in range(power*e+1)]
        d += 1
    if n > 1:
        ds = [b*n**i for b in ds for i in range(power+1)]
    return ds


def row(a, n, x):
    r = F(a, n) - F(1, x)
    return r.numerator, r.denominator


def histogram(A, B):
    return Counter(d % A for d in divisors(B))


def mirror(A, B):
    """Opposite divisor pairs with multiplicities vs actual ordered fractions."""
    boxes = {}
    for d in divisors(B):
        boxes.setdefault(d % A, []).append(d)
    pairs = Counter()
    for r, left in boxes.items():
        for u, v in product(left, boxes.get(-r % A, [])):
            t = (u+v)//A
            y, z = t*(B//v), t*(B//u)
            check(y*z*A == (y+z)*B and y > 0 and z > 0)
            pairs[y, z] += 1
    for (y, z), m in pairs.items():
        g = gcd(y, z)
        u, v = y//g, z//g
        check(B % (u*v) == 0 and (u+v) % A == 0)
        check(m == len(divisors(B//(u*v))))
    return pairs


def direct(A, B):
    # Scan the smaller second denominator independently, then restore order.
    result = set()
    for y in range(B//A+1, 2*B//A+1):
        z, remainder = divmod(B*y, A*y-B)
        if not remainder:
            result.update(((y, z), (z, y)))
    return result


def fractions():
    rows = hits = ordered = labels = small = 0
    examples = {(4, 73): ([20, 21, 22], 7), (5, 61): ([14, 15, 18, 23, 26], 6)}
    for a, n in product((4, 5), range(2, 201)):
        solved, triples = [], set()
        for x in range(n//a+1, 3*n//a+1):
            A, B = row(a, n, x)
            pairs = mirror(A, B)
            check(set(pairs) == direct(A, B))
            check({A*y-B for y, z in pairs} ==
                  {d for d in divisors(B, 2) if (d+B) % A == 0})
            h = histogram(A, B)
            T = sum(h.values())
            check(sum(pairs.values()) == sum(c*h[-r % A] for r, c in h.items()))
            overlap = sum(min(c, h[-r % A]) for r, c in h.items())
            # 2^(T D_2(mu || bar mu)) = num / den, including empty partners.
            num = prod((2*c)**c for c in h.values())
            den = prod((c+h[-r % A])**c for r, c in h.items())
            check(den <= num <= (1 << T)*den)
            check((not pairs) == (overlap == 0) == (num == (1 << T)*den))
            check((num == den) == (overlap == T))
            check(A > 2 or (pairs and num == den))
            if pairs and A > 2:
                # Both shortfalls from one are at least 2/T.
                check(overlap >= 2 and num <= (1 << (T-2))*den)
            if pairs:
                solved.append(x)
            for y, z in pairs:
                check(a*x*y*z == n*(x*y + x*z + y*z))
                triples.add(tuple(sorted((x, y, z))))
            rows += 1
            hits += bool(pairs)
            ordered += len(pairs)
            labels += sum(pairs.values())
            small += A <= 2
        check(solved)
        if (a, n) in examples:
            check((solved, len(triples)) == examples[a, n])
    check((rows, hits, small) == (18090, 8911, 1451))
    return rows, hits, ordered, labels


def examples():
    # Histogram in increasing unit order, ordered witnesses, solutions,
    # one witness and its triple, TV against uniform and sign cost in bits.
    cases = [
        (4, 73, 20, 7, 1460, [2]*6, 24, 8, (2, 5), (292, 730), F(0), 0.0),
        (5, 61, 14, 9, 854, [1, 1, 1, 2, 2, 1], 10, 6, (2, 7), (122, 427),
         F(1, 6), 0.061278124459132804),
        (4, 29, 11, 15, 319, [1, 0, 1, 0, 0, 1, 0, 1], 4, 2, (1, 29),
         (22, 638), F(1, 2), 0.0),
    ]
    for a, n, x, A, B, counts, labeled, distinct, (u, v), yz, tv, cost in cases:
        check(row(a, n, x) == (A, B))
        h, pairs = histogram(A, B), mirror(A, B)
        G = [i for i in range(A) if gcd(i, A) == 1]
        T = sum(h.values())
        check([h[i] for i in G] == counts)
        check((sum(pairs.values()), len(pairs)) == (labeled, distinct))
        check((u+v) % A == B % u == B % v == 0)
        check((B//v*((u+v)//A), B//u*((u+v)//A)) == yz and yz in pairs)
        check(sum(abs(F(h[i], T)-F(1, len(G))) for i in G) == 2*tv)
        orientation = sum(c*log2(2*c/(c+h[-r % A])) for r, c in h.items())/T
        check(abs(orientation-cost) < 1e-14)
        if n == 29:
            check(len(G) == 2*T and set(h.values()) == {1})
    for a, n, x, A, B in ((4, 73, 19, 3, 1387), (5, 61, 13, 4, 793)):
        check(row(a, n, x) == (A, B) and histogram(A, B) == {1: 4})


def crt_flips():
    for a, n, starts, moduli, size in (
            (4, 73, (19, 23, 24), (3, 19, 23), 36),
            (5, 61, (13, 16, 20), (4, 19, 39), 70)):
        M = prod(moduli)
        basis = [M//m * pow(M//m, -1, m) for m in moduli]
        supports = []
        for x, m in zip(starts, moduli):
            A, B = row(a, n, x)
            check(A == m and not mirror(A, B))
            supports.append(list(histogram(A, B)))

        def lift(values):
            return sum(c*r for c, r in zip(basis, values)) % M

        S = {lift(t) for t in product(*supports)}
        check(len(S) == size)
        orbit = set()
        for signs in product((1, -1), repeat=3):
            u = lift(signs)
            image = {u*r % M for r in S}
            check(u*u % M == 1 and len(image) == size and orbit.isdisjoint(image))
            orbit.update(image)
        check(len(orbit) == 8*size)


def ranks(moduli):
    """Connected sign constraints, and optimum after dropping rows."""
    edges = {m: {n for n in moduli if m != n and gcd(m, n) > 2} for m in moduli}
    unseen = set(moduli)
    components = 0
    while unseen:
        todo = [unseen.pop()]
        components += 1
        while todo:
            fresh = edges[todo.pop()] & unseen
            unseen.difference_update(fresh)
            todo.extend(fresh)

    @lru_cache(None)
    def optimum(S):
        if not S:
            return 0
        v = max(S, key=lambda m: len(edges[m] & S))
        if not (edges[v] & S):
            return len(S)
        tail = S-{v}
        return max(optimum(tail), 1+optimum(tail-edges[v]))

    return components, optimum(frozenset(moduli))


def sign_axes():
    for m, n in combinations(range(3, 31), 2):
        flips = {u for u in range(lcm(m, n)) if u % m in (1, m-1)
                 and u % n in (1, n-1)}
        check(len(flips) == (4 if gcd(m, n) <= 2 else 2))
        if (m, n) == (4, 6):
            check(flips == {1, 5, 7, 11})
    cases = [(4, 13, (5, 5), (4, 4)), (4, 29, (6, 8), (7, 8)),
             (4, 73, (14, 18), (14, 18)), (5, 11, (4, 4), (1, 1)),
             (5, 31, (6, 7), (6, 7)), (5, 61, (8, 12), (7, 11))]
    observed = {}
    for a in (4, 5):
        for p in range(a+1, 102, a):
            if not prime(p):
                continue
            moduli = list(range(a-1, 2*p+1, a))
            observed[a, p] = ranks(moduli)
            # Compare the exact graph maximum with the progression formula.
            basis = [m for m in moduli if prime(m)]
            if a == 5:
                basis += [2*q for q in range(2, p+1, 5) if prime(q)]
                basis += [q*q for q in range(3, isqrt(2*p)+1, 5) if prime(q)]
                check(4 in basis)
            check(set(basis) <= set(moduli) and len(basis) == observed[a, p][1])
            check(all(gcd(m, n) <= 2 for m, n in combinations(basis, 2)))
    for a, p, all_ranks, failed_ranks in cases:
        failed = [m for m in range(a-1, 2*p+1, a) if not mirror(*row(a, p, (p+m)//a))]
        check(observed[a, p] == all_ranks and ranks(failed) == failed_ranks)
    return len(observed), len(cases)


def input_menus():
    P = [p for p in range(2, 801) if prime(p)]
    count = witnesses = 0
    chosen = {73: [], 97: []}
    for a in (4, 5):
        survival = F(1)
        for q in P:
            if a % q == 0:
                continue
            ds = [m for m in divisors(q+1) if (m+1) % a == 0]
            tests = {-m % q for m in ds}
            check(len(tests) == len(ds) and 0 not in tests)
            if q <= 29:
                survival *= F(q-1-len(ds), q-1)
            for p in P:
                if p <= max(q, a) or p % a != 1:
                    continue
                count += len(ds)
                for m in ds:
                    if (p+m) % q:
                        continue
                    x = (p+m)//a
                    check(p < a*x <= 3*p and row(a, p, x) == (m, p*x))
                    check(x % q == 0 and (1+q) % m == 0 and mirror(m, p*x))
                    if a == 4 and p in chosen:
                        chosen[p].append((q, m))
                    witnesses += 1
        check(survival == (F(1053, 2048) if a == 4 else F(425, 1536)))
        for p in P:
            if p <= a:
                continue
            x = p//a+1
            if not mirror(*row(a, p, x)):
                check(p % (a*(a-1)) == 1)
                check(all(q % (a-1) == 1 for q in P if p*x % q == 0))
        for m in range(5, 14):
            L = lcm(*range(1, m+1))
            p = m*L+1
            while not prime(p):
                p += a
            moduli = [i*L-1 for i in range(1, m+1)]
            check(all(row(a, p, (p+d)//a) == (d, p*((p+d)//a)) for d in moduli))
            check(all(gcd(d, e) == 1 for d, e in combinations(moduli, 2)))
    for j in range(1, 101):
        check(comb(2*j, j) % (lcm(*range(1, 2*j+1))//lcm(*range(1, j+1))) == 0)
    check((count, witnesses) == (10797, 131))
    check(chosen == {73: [], 97: [(5, 3), (13, 7)]})
    return count, witnesses


def cubic_characters(q):
    """Integer coefficient check of cubic multiplicities and Gauss norms."""
    roots = Counter(pow(t, 3, q) for t in range(q))
    if q % 3 == 2:
        check(len(roots) == q)
        return
    g = next(a for a in range(2, q) if len({pow(a, t, q) for t in range(q-1)}) == q-1)
    exponent = {pow(g, t, q): t % 3 for t in range(q-1)}
    for t, e in exponent.items():
        check(roots[t] == (3 if e == 0 else 0))
    # For every r != 0 the coefficient of exp(2 pi i r/q) in |G|² is
    # (k-1)+k*w+k*w²=-1, where w is a primitive cube root of unity.
    k = (q-1)//3
    for power in (1, 2):
        for r in range(1, q):
            weights = Counter(power*(exponent[(x+r) % q]-exponent[x]) % 3
                              for x in range(1, q) if (x+r) % q)
            check([weights[i] for i in range(3)] == [k-1, k, k])


def eliminate(q, N, h):
    # Permute the two equations identically to put a nonzero shift last.
    u, v, w = h
    if not w:
        u, v, w = (w, v, u) if u else (u, w, v)
    a, inv = -w, pow(3*w, -1, q)
    b2 = -(u+v)*pow(w, -1, q) % q
    slope = 1 if (4-b2**3) % q else -1
    check(((1+slope**3)**2-b2**3) % q != 0)
    fibres = Counter((z*z-a*z) % q for z in range(q))
    lifts = 0
    exceptional = set()
    for t in range(q):
        roots = 0
        for x in range(q):
            y = (slope*x+t) % q
            b = -((x+u)**3-x**3+(y+v)**3-y**3+w**3)*inv % q
            A = (a*a+b) % q
            C = (x**3+y**3-N+a*b) % q
            if (C*C+a*A*C-b*A*A) % q:
                continue
            roots += 1
            if A:
                z = -C*pow(A, -1, q) % q
                check((z*z-a*z-b) % q == 0)
                lifts += 1
            else:
                check(not C and fibres[b] <= 2)
                exceptional.add(fibres[b])
                lifts += fibres[b]
        check(roots <= 6)
    return lifts, exceptional


def surfaces():
    tests = eliminations = 0
    exceptions = set()
    for q, size, maximum in [(5, 25, 12), (7, 27, 9), (13, 135, 27),
                             (19, 297, 36), (31, 864, 69)]:
        cubic_characters(q)
        classes = [[] for _ in range(q)]
        for x, y, z in product(range(q), repeat=3):
            classes[(x**3+y**3+z**3) % q].append((x, y, z))
        check(all((len(S)-q*q)**2 <= 64*q**3 for S in classes))
        check(len(classes[3]) == size)
        # Difference histogram counts every translate intersection at once.
        # Include the singular target N=0 as well as N=3.
        for N in (0, 3):
            S = classes[N]
            joint = [0]*(q**3)
            for x, y, z in S:
                for i, j, k in S:
                    joint[((x-i) % q*q + (y-j) % q)*q + (z-k) % q] += 1
            check(joint[0] == len(S) and sum(joint) == len(S)**2)
            check(max(joint[1:]) <= 12*q)
            if N == 3:
                check(max(joint[1:]) == maximum)
            tests += q**3-1
            for h in product(range(q), repeat=3):
                if not any(h) or (q > 13 and max(h) > 1):
                    continue
                count, deg = eliminate(q, N, h)
                i, j, k = h
                check(count == joint[(i*q+j)*q+k])
                exceptions.update(deg)
                eliminations += 1
    check(exceptions == {0, 2})
    return tests, eliminations


def shell_trials():
    mod9 = Counter((i**3+j**3+k**3) % 9 for i, j, k in product(range(9), repeat=3))
    check([mod9[t] for t in range(9)] == [189, 162, 81, 27, 0, 0, 27, 81, 162])
    # For N=3, all admissible classes are exactly x=y=z=1 modulo three.
    cases = [(1, 5, 1, 1, 1), (2, 37, 0, 7, 0), (4, 257, 0, 19, 0),
             (8, 2053, 7, 189, 3), (16, 16411, 19, 1115, 0),
             (32, 131101, 316, 9317, 0), (64, 1048583, 3032, 68859, 0)]
    previous = 0
    for B, q, single, total, hits in cases:
        check(previous < 4*B**3 < q < 8*B**3 and prime(q))
        check(not any(prime(r) for r in range(4*B**3+1, q)))
        previous = q
        coords = [i for i in range(-B, B+1) if i % 3 == 1]
        sites = [(i, j, k) for i, j, k in product(coords, repeat=3)
                 if 2*max(abs(i), abs(j), abs(k)) > B]
        selected = [(i, j, k) for i, j, k in sites if i % 9 == j % 9 == k % 9 == 1]
        check((len(selected), len(sites)) == (single, total))
        errors = [i**3+j**3+k**3-3 for i, j, k in sites]
        check(errors.count(0) == hits and all((e % q == 0) == (e == 0) for e in errors))
        if B <= 8:
            roots = Counter(pow(t, 3, q) for t in range(q))
            area = sum(h*j*roots[(3-u-v) % q] for u, h in roots.items()
                       for v, j in roots.items())
            check(area == {1: 25, 2: 1269, 4: 66049, 8: 4208733}[B])
        if B <= 2:
            # At the two smallest heights enumerate every additive phase.
            hist = Counter(sum(((x+i)**3+(y+j)**3+(z+k)**3-3) % q == 0
                               for i, j, k in sites)
                           for x, y, z in product(range(q), repeat=3))
            check(sum(hist.values()) == q**3)
            check(sum(s*f for s, f in hist.items()) == total*area)
            check(hist == ({0: 100, 1: 25} if B == 1 else
                           {0: 42631, 1: 7167, 2: 852, 4: 3}))
    # The common address fixed at zero modulo nine gives every pair of
    # early prime phases once per coordinate over this joint period.
    check(len({(9*j % 5, 9*j % 37) for j in range(5*37)}) == 5*37)
    families = permuted = 0
    for c, B in product(range(-16, 17), (2, 4, 8, 16, 32, 64)):
        if B <= abs(c):
            continue
        triples = [(t, -t, c) for t in range(-B, B+1) if 2*abs(t) > B]
        check(len(triples) == B)
        check(all(x**3+y**3+z**3 == c**3 and 2*max(map(abs, (x, y, z))) > B
                  for x, y, z in triples))
        families += 1
        if B >= 4 and B > 2*abs(c):
            full = {xyz for point in triples for xyz in permutations(point)}
            check(len(full) == 3*B)
            check(all(2*abs(x) > B for x, y, z in full if z == c))
            permuted += 1
    return len(cases), families, permuted


def translated_lines():
    # Test the entire affine line over the field, then all its permutations.
    for q, expected in ((5, {0: 60, 1: 20, 2: 40, 5: 5}),
                        (7, {0: 49, 1: 63, 2: 210, 7: 21})):
        for c in (0, 1):
            line = [(t, -t, c) for t in range(q)]
            lines = {xyz for point in line for xyz in permutations(point)}
            hist = Counter()
            for u, v, w in product(range(q), repeat=3):
                def passes(x, y, z):
                    return ((x+u)**3+(y+v)**3+(z+w)**3-c**3) % q == 0

                hits = sum(passes(*point) for point in line)
                hist[hits] += 1
                check((hits == q) == ((u+v) % q == ((c+w)**3-c**3) % q == 0))
                check(all(passes(*point) for point in lines) == (u == v == w == 0))
            check(hist[q] == q*(gcd(3, q-1) if c else 1))
            if c:
                check(hist == expected)


if __name__ == '__main__':
    rows, hits, ordered, labels = fractions()
    examples()
    crt_flips()
    axes, failed = sign_axes()
    count, witnesses = input_menus()
    tests, eliminations = surfaces()
    shells, families, permuted = shell_trials()
    translated_lines()
    print(f'PASS CH25 V | {hits}/{rows} mirror rows, {ordered} ordered solutions, '
          f'{labels} divisor witnesses, {axes} rank formulas, {failed} failure ranks, '
          f'{count} menu entries and {witnesses} hits')
    print(f'PASS CH25 V | {tests} nonzero shifts, {eliminations} eliminations, '
          f'{shells} dyadic shells, {families} cube-family counts, '
          f'{permuted} permutation counts, 4 finite-field line laws')
