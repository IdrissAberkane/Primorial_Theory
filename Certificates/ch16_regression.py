"""Finite comparisons for CH16 C, D, G, H. Use integer counts or exact fractions."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd, prod


def require(test):
    if not test:
        raise ArithmeticError('CH16 regression check failed')


def lifts():
    # (18a). All 1..3 labelled starts up to permutation, q <= 8,
    # every step (including zero), lengths 1 through two turns plus one.
    cases = 0
    for q in range(1, 9):
        for h in range(q):
            g = gcd(h, q)
            r = q//g
            for T in (1, 2, 3):
                for starts in combinations_with_replacement(range(q), T):
                    N = [sum(x % g == z for x in starts) for z in range(g)]
                    n = [0]*q
                    for L in range(1, 2*r+2):
                        for x in starts:
                            n[(x+h*(L-1)) % q] += 1
                        require([sum(n[z::g]) for z in range(g)] == [L*v for v in N])
                        # All four terms scaled by 2*q*T*L.
                        upper = sum(abs(q*v-T*L) for v in n)
                        lower = r*L*sum(abs(g*v-T) for v in N)
                        error = g*sum(abs(r*v-L*N[y % g]) for y, v in enumerate(n))
                        s = L % r
                        require(0 <= upper-lower <= error <= 2*g*T*s*(r-s))
                        if T == 1:
                            require(error == 2*g*s*(r-s))
                        cases += 1
    return cases


def counts(q, steps, lengths):
    n = [0]*q
    for address in product(*(range(L) for L in lengths)):
        n[sum(h*x for h, x in zip(steps, address)) % q] += 1
    return n


def paths(q, steps, limits, ratios):
    # All strict reduction paths, including those stopping above one.
    moved = False
    for i, h in enumerate(steps):
        g = gcd(q, h)
        r = q//g
        if 1 < r <= limits[i]:
            moved = True
            yield from paths(g, steps, limits, ratios[:i]+(r,)+ratios[i+1:])
    if not moved:
        yield q, ratios


def designs():
    # (22a), (23a). All steps at Q <= 8 for the indicated dimension/caps.
    # Compare complete feasible length sets, independently of any cost function.
    cuts = designs = 0
    for Q in range(1, 9):
        for caps in ((), (6, 5), (2, 3, 3)):
            for steps in product(range(Q), repeat=len(caps)):
                one = (1,)*len(caps)
                uniform = set()
                for L in product(*(range(1, c+1) for c in caps)):
                    n = counts(Q, steps, L)
                    if min(n) == max(n):
                        uniform.add(L)
                    # Compare all maximal descents on this box, keeping only
                    # complete turns. A partial turn may stop a path early.
                    def terminals(q, R):
                        options = [(i, gcd(q, h)) for i, h in enumerate(steps)
                                   if h % q and L[i] % (q//gcd(q, h)) == 0]
                        if not options:
                            yield q, R
                        for i, p in options:
                            yield from terminals(p, R[:i]+(q//p,)+R[i+1:])
                    for p, R in terminals(Q, one):
                        rest = counts(p, steps, [l if r == 1 else 1 for l, r in zip(L, R)])
                        A = prod(l//r for l, r in zip(L, R) if r > 1)
                        for k in range(max(n)+2):
                            require(sum(v >= k for v in n) ==
                                    Q//p*sum(v >= (k+A-1)//A for v in rest))
                            cuts += 1
                plans = set()
                for q, R in paths(Q, steps, caps, one):
                    if q == 1:
                        for b in product(*(range(1, c//r+1) for c, r in zip(caps, R))):
                            plans.add((tuple(x*r for x, r in zip(b, R)), prod(b)))
                for K in (1, 2, 3, 4):
                    require({l for l in uniform if prod(l) >= Q*K} ==
                            {l for l, votes in plans if votes >= K})
                    designs += 1
    return cuts, designs


def windows():
    # (28a), (30a). All multisets of m <= 6 starts on M <= 7 phases.
    # Directly count each window and independently compute gap deficits.
    cases = 0
    for M, m in product(range(1, 8), range(1, 7)):
        profiles = {tuple(((i+1)*m+b)//M-(i*m+b)//M for i in range(M))
                    for b in range(M)}
        require(len(profiles) == M//gcd(M, m))
        c = next(iter(profiles))
        require(profiles == {c[i:]+c[:i] for i in range(M)})
        for x in combinations_with_replacement(range(M), m):
            hits = [0]*M
            distances = [[x[(i+k) % m]+M*((i+k)//m)-x[i] for i in range(m)]
                         for k in range(3*m+2)]
            optimal = True
            for L in range(2*M+2):
                if L:
                    for z in x:
                        hits[(z+L-1) % M] += 1
                for b in {0, max(hits), max(0, max(hits)-1)}:
                    require((max(hits) <= b) == (L <= min(distances[b])))
                if L:
                    a, r = divmod(m*L, M)
                    D = [sum(max(0, d-L) for d in distances[k]) for k in (a, a+1)]
                    norm = sum(abs(M*v-m*L) for v in hits)
                    require(norm == 2*((M-r)*D[0]+r*D[1]))
                    require(norm >= 2*r*(M-r))
                    optimal &= norm == 2*r*(M-r)
                cases += 1
            require(optimal == (tuple(x.count(i) for i in range(M)) in profiles))
    return cases


def pairs():
    # (32a). All multisets of <= 6 unit steps up to individual signs,
    # 2 <= Q <= 16. Compute support directly by binary subset sums.
    cases = 0
    for Q in range(2, 17):
        units = [u for u in range(1, Q//2+1) if gcd(u, Q) == 1]
        for N in range(7):
            for steps in combinations_with_replacement(units, N):
                J = max(steps.count(u) for u in units)
                P = min(N//2, N-J)
                size = len({sum(s) % Q for k in range(N+1) for s in combinations(steps, k)})
                bound = min(Q, 1+N+P)
                require(size >= bound)
                if Q >= 5 and Q % 2 and set(steps) <= {1, 2}:
                    if steps.count(1) >= steps.count(2):
                        require(size == bound)
                cases += 1
    return cases


def pools():
    # (49)-(50). Nonempty binary input profiles on legal indices. Enumerate
    # all nonempty multisets of <= 3 offsets for q <= 5, all multipliers mod q.
    cases = 0
    for q in range(1, 6):
        for M in range(1, q+1):
            g = gcd(M, q)
            m = q//g
            for H in product(range(2), repeat=m):
                if not any(H):
                    continue
                single = [(M*j) % q for j in range(m) if H[j]]
                require((len(single) == m) == (min(H) == max(H)))
                for k in (1, 2, 3):
                    for W in combinations_with_replacement(range(q), k):
                        pool = [(s+w) % q for s in single for w in W]
                        n = [pool.count(y) for y in range(q)]
                        offsets = [sum(w % g == j for w in W) for j in range(g)]
                        if min(H) == max(H):
                            require((min(n) == max(n)) == (min(offsets) == max(offsets)))
                        cases += 1
    return cases


def packets():
    # (51)-(52). All binary selections on q <= 4, every step and width
    # 1..q+1. Split into cosets, compare exact sums of feasible intervals
    # to global enumeration for three quota choices per phase.
    cases = 0
    for q in range(1, 5):
        for h, b in product(range(q), range(1, q+2)):
            g = gcd(q, h)
            classes = [tuple((a+h*i) % q for i in range(q//g)) for a in range(g)]
            options = []
            for starts in product(range(2), repeat=q):
                n = [0]*q
                for s in range(q):
                    if starts[s]:
                        for j in range(b):
                            n[(s+h*j) % q] += 1
                options.append((sum(starts), n))
            for bounds in product(((0, 0), (0, 1), (1, b)), repeat=q):
                exact = {k for k, n in options if all(l <= v <= u
                         for v, (l, u) in zip(n, bounds))}
                low = high = 0
                for cells in classes:
                    m = len(cells)
                    local = {sum(x) for x in product(range(2), repeat=m)
                             if all(bounds[y][0] <= sum(x[(i-j) % m] for j in range(b))
                                    <= bounds[y][1] for i, y in enumerate(cells))}
                    if not local:
                        low, high = 1, 0
                        break
                    low += min(local)
                    high += max(local)
                require(exact == set(range(low, high+1)))
                cases += 1
    return cases


def rounding():
    # (51). Half-integral potentials with binary capacities, q <= 5.
    # The two equiprobable rounding outcomes recover each expected load.
    cases = 0
    for q in range(1, 6):
        for x in product(range(3), repeat=q):
            if sum(x) % 2:
                continue
            p = [sum(x[:i]) for i in range(q+1)]
            rounded = [[(v+t)//2-(u+t)//2 for u, v in zip(p, p[1:])] for t in (0, 1)]
            for y in rounded:
                require(min(y) >= 0 and max(y) <= 1 and 2*sum(y) == sum(x))
            for b in range(1, 2*q+1):
                for i in range(q):
                    target, a, c = [sum(w[(i-j) % q] for j in range(b))
                                    for w in (x, *rounded)]
                    require(a+c == target and abs(a-c) <= 1)
                    cases += 1
    return cases


def repeats():
    # (53)-(54). Every prefix of three copies, q <= 12, 1 <= b <= 2q,
    # including zero supply. Exact extremal loads test both constant bounds.
    cases = 0
    for q in range(1, 13):
        for b in range(1, 2*q+1):
            m = q//gcd(q, b)
            order = [(b*j+j//m) % q for j in range(q)]
            require(sorted(order) == list(range(q)))
            n = [0]*q
            for N in range(3*q+1):
                if N:
                    for j in range(b):
                        n[(order[(N-1) % q]+j) % q] += 1
                for d in range(1, q+1):
                    if q % d == 0:
                        v = [sum(n[i::d]) for i in range(d)]
                        require((min(v), max(v)) == (b*N//d, (b*N+d-1)//d))
                        cases += 1
    return cases


def waits():
    # (56a). Grow the entire odd-coordinate exchange family one V at a
    # time. At each possible wait, test the filter, then run CVC directly.
    cases = 0
    for q in (3, 9, 27, 81):
        parents = []
        before_A = 5
        for T in range(27*(q-1)+5):
            if T % 3 == 0:
                require(before_A % 3 == 2)
                parents.append((2*before_A-1)//3)
            starts = {}
            for j, x in enumerate(parents):
                if x % 9 == 7:
                    v = 4*((4*x-1)//3)+1
                    require(v % 3 == 1)
                    out = (4*v-1)//3
                    starts[((out+1)//2) % q] = j
            require((len(starts) == q) == (T == 27*(q-1)+4))
            before_A = 4*before_A+1
            parents = [4*x+1 for x in parents]
            cases += 1
        if q == 9:
            require([starts[i] for i in range(0, 9, 2)] == [54, 72, 9, 27, 45])
    return cases


def reports():
    # (57). p is the least domain period for x divisible by p. For
    # 1 <= a,e <= 3 and p <= 4, test compatible maps x -> a*x/e.
    # Check every pair of labels, including an empty domain.
    cases = 0
    maps = [None]+[(a, e, p) for a, e, p in product(range(1, 4), range(1, 4), range(1, 5))
                   if a*p % e == 0]
    for m in range(1, 6):
        for labels in combinations_with_replacement(maps, 2):
            valid = [item for item in labels if item]
            # Build the reports on a common period known directly:
            # every e and p divides 12, hence 12*m preserves every label.
            row = [tuple((a*x//e) % m if x % p == 0 else None for a, e, p in valid)
                   for x in range(12*m)]
            period = next(t for t in range(1, len(row)+1) if row == row[t:]+row[:t])
            expected = 1
            for a, e, p in valid:
                for t in (p, e*m//gcd(a, e*m)):
                    expected = expected*t//gcd(expected, t)
            require(period == expected)
            cases += 1
    return cases


def intervals(bases, caps, loads, fixed=None):
    # (60a). Keep child labels. At each level enumerate the surviving
    # tuples, grouped by the exact number of deletions under each prefix.
    cases = 0

    def level(i, parents, low, high):
        nonlocal cases
        if i == len(bases):
            return
        b, cap = bases[i], caps[i]
        attainable = {}
        for active in parents:
            children = tuple(b*p+j for p in active for j in range(b))
            sizes = (fixed[i],) if fixed is not None else range(cap*len(active)+1)
            for cuts in sizes:
                for removed in combinations(children, cuts):
                    if any(sum(x//b == p for x in removed) > cap for p in active):
                        continue
                    live = tuple(x for x in children if x not in removed)
                    attainable.setdefault(cuts, set()).add(live)
        if fixed is not None:
            require(set(attainable) == {fixed[i]})
        for R, rows in attainable.items():
            n = len(next(iter(rows)))
            q = min(loads[i+1])
            lower = max(q*n, low-(q+1)*R)
            upper = min((q+1)*n, high-q*R)
            actual = {sum(loads[i+1][j] for j in row) for row in rows}
            require(actual == set(range(lower, upper+1)))
            if fixed is not None:
                require((lower, upper) == ((7, 8), (4, 6), (2, 6), (1, 6))[i])
            level(i+1, rows, lower, upper)
            cases += 1

    level(0, {(0,)}, loads[0][0], loads[0][0])
    return cases


def trees():
    # All terminal events with adjacent loads at each level, all local
    # caps and all admissible fixed cut counts on these five tree shapes.
    cases = 0
    for bases in ((1, 3), (2, 2), (2, 3), (3, 2), (2, 2, 2)):
        for event in product(range(2), repeat=prod(bases)):
            loads = [event]
            for b in reversed(bases):
                v = loads[0]
                loads.insert(0, [sum(v[j:j+b]) for j in range(0, len(v), b)])
            if all(max(v)-min(v) <= 1 for v in loads):
                for caps in product(*(range(b+1) for b in bases)):
                    cases += intervals(bases, caps, loads)
    # Worked example: all cut choices at exactly (1,2,2,1) deletions.
    loads = [[sum(x % 7 == 6 for x in range(i*k, (i+1)*k))
              for i in range(81//k)] for k in (81, 27, 9, 3, 1)]
    return cases + intervals((3,)*4, (1,)*4, loads, (1, 2, 2, 1))


def digits():
    # (64a). Compute the independent optimum by keeping the least costly
    # children in each subtree for every root residue and terminal phase.
    # Compare with base-b long division, including terminating expansions.
    cases = 0
    for m, b in product(range(2, 11), range(2, 11)):
        for delta in range(1, b):
            A = b-delta
            best = [[int(x == t) for x in range(m)] for t in range(m)]
            rem, part, peak = 1, Fraction(0), Fraction(0)
            for d in range(1, 9):
                best = [[sum(sorted(row[(b*x+j) % m] for j in range(b))[:A])
                         for x in range(m)] for row in best]
                digit, rem = divmod(b*rem, m)
                part += Fraction(digit-delta, A**d)
                peak = max(peak, part)
                for x in range(m):
                    F = min(row[x] for row in best)
                    require(F == peak*A**d)
                    if (m, b, delta) == (5, 7, 1):
                        require(F == (0, 1, 10, 63, 378, 2269, 13618, 81711)[d-1])
                    cases += 1
    return cases


if __name__ == '__main__':
    cuts, minima = designs()
    print('CH16 C OK |', lifts(), 'lifts,', cuts, 'thresholds,', minima, 'design sets')
    print('CH16 D OK |', windows(), 'windows,', pairs(), 'unit multisets')
    print('CH16 G OK |', pools(), 'pools,', packets(), 'quotas,', rounding(),
          'roundings,', repeats(), 'divisor loads,', waits(), 'waits')
    print('CH16 H OK |', reports(), 'periods,', trees(), 'cut intervals,', digits(),
          'digit comparisons')
