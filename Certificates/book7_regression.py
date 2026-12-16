"""Independent finite checks for the short-window formulas in Chapters 20 and 21.

All comparisons use integers or exact fractions. No project imports or data files.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd, lcm, prod


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def subsets(items):
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def conductors():
    # CH20 (10a). Form the primitive squared sum by adding one slot at a
    # time. The coefficient at distance h is a product of the sums over
    # nontrivial local characters, independently of any boundary formula.
    cases = even = 0
    for primes in subsets((2, 3, 5, 7, 11)):
        if not primes:
            continue
        D = prod(primes)
        mu = [(prod(s), (-1)**(len(primes)-len(s))) for s in subsets(primes)]
        phi = prod(q-1 for q in primes)
        energy = past = 0
        for L in range(1, 2*D+2):
            energy += phi + 2*past
            past += prod(q-1 if L % q == 0 else -1 for q in primes)
            j = L % D
            for cut in (j, D-j):
                boundary = sum(sign*(cut % d)*(d-cut % d) for d, sign in mu)
                check(boundary == energy, 'conductor reversal')
            if D % 2 == 0:
                doubled = sum(sign*(d//2)*min(j % d, d-j % d)
                              for d, sign in mu if d % 2 == 0)
                check(doubled == energy, 'doubled conductor')
                even += 1
            cases += 1
    return cases, even


def mirrors():
    # CH20 (18a). Construct the partial reflections by CRT on the actual
    # Legendre window. Each output is lifted to the period starting at p+1.
    cases = 0
    for p in (13, 17, 19, 23):
        odd = tuple(q for q in (3, 5, 7, 11, 13, 17, 19, 23) if q <= p)
        P = 2*prod(odd)
        L = p*p-p
        check(P >= L*L, 'mirror hypothesis')
        c = p*p+p+1
        visits = range(p+1, p*p+1)
        def matched(mod):
            fixed = P//mod
            inv = pow(fixed, -1, mod)
            return {x for x in visits if (x + fixed*((c-2*x)*inv % mod) - p-1) % P < L}
        def count(d):
            return 2*((L+d)//(2*d))
        common = {}
        for s in subsets(odd):
            d = prod(s)
            common[d] = matched(d)
            check(common[d] == matched(P//d), 'complementary mirror')
            check(len(common[d]) == count(d), 'common mass')
        for d, e in combinations_with_replacement(common, 2):
            f = lcm(d, e)
            check(common[d] & common[e] == common[f], 'mirror intersection')
            check(len(common[d] | common[e]) == count(d)+count(e)-count(f),
                  'mirror union')
            cases += 1
    return cases


def edge():
    # CH20 (28a). Integrate the weight c/z² exactly over 36 pieces of
    # width 1/12. Search all 12 sector phases and all 37 stopping points.
    cases = 0
    n = 12
    for r in (F(5, 12), F(3, 7), F(7, 16), F(9, 20), F(10, 21), F(21, 44)):
        c = r*r/(1-2*r)
        check(c >= 1 and c*c+c == (r+c)**2, 'edge parameters')
        for excess in (0, F(1, 5), F(2, 3), 1, 5):
            a = c+excess
            primitive = [c/(a+F(i, n)) for i in range(3*n+1)]
            scale = lcm(*(v.denominator for v in primitive))
            weight = [int((x-y)*scale) for x, y in zip(primitive, primitive[1:])]
            for k in range(n+1):
                t = F(k, n)
                best = 0
                for shift in range(n):
                    value = 0
                    for i, w in enumerate(weight):
                        value += w*(n*((i-shift) % n < k)-k)
                        best = max(value, best)
                maximum = F(best, scale*n)
                check(maximum == c*t*(1-t)/(a*(a+t)), 'band maximum')
                gap = (t-r)**2/(c+t) + t*(1-t)*(a-c)*(a+c+t)/((c+t)*a*(a+t))
                check(1-2*r-maximum == gap, 'band deficit')
                cases += 1
    return cases


def moving_boxes():
    # CH20 (38a). Translate both arcs by the same amount, so the second
    # begins at zero. In units 1/n the pair is ((x+y) mod n, x), with
    # 0 <= x < n and 0 <= y < m. Measure each lifted strip by subtracting
    # four triangular areas. Include every turn, even when m exceeds n.
    n = 16
    cases = 0
    for m in range(2, 3*n+1, 2):
        r = m % n
        best = 0
        for u in range(n+1):
            # Twice the area of x+y < z in the rectangle [0,u] by [0,m].
            def below(z):
                return (max(z, 0)**2 - max(z-u, 0)**2
                        - max(z-m, 0)**2 + max(z-u-m, 0)**2)
            totals = [sum(below(z+k*n) for k in range(-1, m//n+2)) for z in range(2*n)]
            for a in range(n):
                for v in range(n+1):
                    twice_area = totals[a+v]-totals[a]
                    error = abs(n*twice_area-2*m*u*v)
                    best = max(best, error)
                    if u == v == n//2 and a == r//2:
                        check(2*error == n*r*(n-r), 'centred semicircles')
                    cases += 1
        check(2*best == n*r*(n-r), 'moving box maximum')
    return cases


def wedge():
    # CH20 (62a). Count occurrences in the columns of the discarded wedge.
    # After removing zeros, the full discrepancy in count units is the
    # range of the cumulative deviations immediately before and after jumps.
    outcomes = {13: (0, 4), 17: (-7, -2), 29: (0, 7), 53: (23, 35), 97: (67, 88)}
    sweeps = 0
    for p, cuts in outcomes.items():
        for strict, dmax in enumerate(cuts):
            mass = Counter()
            for q in range(3, p+1, 2):
                if q*q+strict <= p+1 or any(q % t == 0 for t in range(3, q, 2)):
                    continue
                for j in range(q):
                    mass[F(j, q)] += (q*q+strict-1-j)//q-(p-j)//q
            total = sum(mass.values())
            ticks = sorted(t for t, h in mass.items() if h)
            A, B = 0, total-mass[0]
            lower = 0
            for t in ticks[1:]:
                A += mass[t]
                lower = max(lower, A/t, B/(1-t))
                B -= mass[t]
            check((total-lower)//1 == dmax, 'wedge threshold')
            for d in {max(0, dmax), max(0, dmax+1)}:
                count = low = high = 0
                for t in ticks:
                    low = min(low, count-(total-d)*t)
                    count += mass[t] - (d if not t else 0)
                    high = max(high, count-(total-d)*t)
                check((high-low == mass[0]-d) == (d <= dmax), 'wedge sweep')
                sweeps += 1
    return len(outcomes)*2, sweeps


def projections():
    # CH21 (4a). Form both TV costs from actual residue histograms.
    cases = 0
    for r in range(1, 14):
        for s in range(2, 12):
            q = r*s
            coarse, fine = [0]*r, [0]*q
            for L in range(1, 2*q+1):
                coarse[L % r] += 1
                fine[L % q] += 1
                top = sum(abs(q*n-L) for n in fine)
                old = s*sum(abs(r*n-L) for n in coarse)
                m, u = divmod(L % q, r)
                gap = ((s-1)*u-m*r)**2 + s*m*(s-1-m)*r*r
                check((s-1)*(top-old) == 2*gap, 'projection gap')
                check((top == old) == (L % q == 0), 'projection equality')
                cases += 1
    return cases


def conductors_by_length():
    # CH21 (16a). Recover primitive energies by subtracting all proper
    # supports. Compare with the formulas for two, three, five and six.
    tested = steps = 0
    for h in (2, 3, 5, 6):
        axes = (2, 3, 5, 7, 11, 13)
        menu = [q for q in axes if h % q]
        for extra in subsets(menu):
            U = prod(extra)
            M = h*U
            factors = tuple(q for q in axes if M % q == 0)
            divisors = sorted(prod(s) for s in subsets(factors))
            for b in range(1, h):
                if gcd(b, h) != 1:
                    continue
                L = b*U
                energy = {}
                score = {}
                chi = lambda a: 1 if a % 5 in (1, 4) else -1
                for D in divisors:
                    j = L % D
                    energy[D] = j*(D-j) - sum(v for d, v in energy.items() if D % d == 0)
                    f = [q for q in extra if D % q == 0]
                    phi = prod(q-1 for q in factors if D % q == 0)
                    score[D] = F(energy[D], phi)
                    if U % D == 0:
                        check(not energy[D], 'complete turns')
                    elif h == 5:
                        expected = (5*prod(q*q-1 for q in f)
                                    - chi(L)*prod(q*q*chi(q)-1 for q in f))
                        check(energy[D] == expected, 'fifth-turn conductor')
                    else:
                        check(score[D] == prod(q+1 for q in f), 'small denominator')
                    tested += 1
                if h == 5:
                    for D in divisors:
                        if D % 5 == 0:
                            for q in extra:
                                if D % q:
                                    check(score[D*q] > score[D], 'fifth-turn extension')
                                    steps += 1
                    check(all(score[M] > score[d] for d in divisors if d < M),
                          'unique maximal conductor')
    return tested, steps


def grid_loss():
    # CH21 (22a). Traverse all cyclic runs of the union grid, including
    # simultaneous jumps at zero. Independently maximize each column over starts.
    cases = attained = 0
    for clocks in ((3, 5), (5, 7), (3, 7, 11), (3, 5, 7, 11)):
        scale = prod(clocks)
        ticks = sorted({j*scale//q for q in clocks for j in range(q)})
        for L in range(1, 36):
            active = [q for q in clocks if L % q]
            peak = sum((L % q)*(q-L % q)*(scale//q) for q in active)
            prices = {}
            for q in active:
                visits = Counter(i % q for i in range(L))
                for k in range(q+1):
                    high = max(sum(visits[(a+t) % q] for t in range(k)) for a in range(q))
                    prices[q, k] = scale*high-L*k*(scale//q)
            exact = False
            best = 0
            for i in range(len(ticks)):
                ks = Counter()
                for j in range(len(ticks)+1):
                    if j:
                        x = ticks[(i+j-1) % len(ticks)]
                        for q in active:
                            ks[q] += x % (scale//q) == 0
                    error = sum(prices[q, ks[q]] for q in active)
                    best = max(best, error)
                    exact |= all(ks[q] == L % q for q in active)
                    loss = 0
                    for q in active:
                        r = L % q
                        loss += ((q-r)*max(0, r-ks[q])+r*max(0, ks[q]-r))*(scale//q)
                    check(peak-error == loss, 'grid loss on one arc')
                    cases += 1
            check(exact == (best == peak), 'simultaneous peak criterion')
            if clocks == (5, 7) and L == 9:
                check((peak, best) == (78, 64), 'two clocks at length nine')
            attained += exact
    return cases, attained


def labels():
    # CH21 (36a). Compare the factored price with direct enumeration of
    # jointly selected positions. Compute the retained tail cost separately.
    def price(blocks, depths, marks):
        partial = top = 1
        tail = F(1)
        for block, m in zip(blocks, depths):
            term = [sum(prod(2*marks[q] for q in s) for s in combinations(block, k))
                    for k in range(m+1)]
            partial *= sum(term[:-1])
            top *= 1+term[-1]
            tail *= 1+sum(prod(F(2*marks[q], q) for q in s) for s in combinations(block, m))
        direct = 0
        for selected in subsets(tuple(marks)):
            if not selected:
                continue
            sizes = [sum(q in selected for q in block) for block in blocks]
            low = all(k < m for k, m in zip(sizes, depths))
            high = all(k in (0, m) for k, m in zip(sizes, depths))
            check(not (low and high), 'support overlap')
            if low or high:
                direct += prod(2*marks[q] for q in selected)
        check(direct == partial+top-2, 'joint block price')
        return direct, tail-1

    primes = (101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157)
    cost, tail = price((primes[:6], primes[6:]), (3, 2), dict.fromkeys(primes, 1))
    check(cost == 10768 and tail+F(cost, 400000) < F(2996, 100000), 'twelve primes')
    blocks = ((5, 7), (11,), (13, 17))
    moduli = (5, 7, 11, 13, 17)
    cases = laws = 0
    for nu in ((1, 1, 1, 1, 1), (2, 0, 3, 1, 1), (0, 7, 0, 1, 0), (0, 0, 0, 0, 0)):
        marks = dict(zip(moduli, nu))
        prices = []
        for depths in product(range(1, 4), range(1, 3), range(1, 4)):
            prices.append(price(blocks, depths, marks))
            cases += 1
        for start, step, L in ((1, 1, 2000), (-11, 3, 189), (31, -2, 3955)):
            histogram = Counter()
            for i in range(L):
                x = start+step*i
                histogram[tuple(x % q if x % q < marks[q] else None for q in moduli)] += 1
            variation = F(0)
            for cell, mass in histogram.items():
                reference = F(prod(q-marks[q] if z is None else 1 for q, z in zip(moduli, cell)),
                              prod(moduli))
                variation += max(0, F(mass, L)-reference)
            for count, remainder in prices:
                check(variation <= remainder+F(count, 2*L), 'labelled TV')
                laws += 1
    return cases+1, laws


def expenditures():
    # CH21 (42a). TV is computed independently as the total positive
    # excess on the observed atoms. The formula uses deficits and the tail.
    def one(a, d, L, K, m):
        R = m//gcd(d, m)
        h = max(0, (L//R).bit_length()-1)
        histogram = Counter()
        for t in range(L):
            y = x = a+2*d*t
            waits = []
            for _ in range(K):
                z, e = 3*x+1, 0
                while z % 2 == 0:
                    e += 1
                    z //= 2
                x = z
                waits.append(e)
            histogram[y % m, tuple(waits)] += 1
        tau = F(sum(comb(h, j) for j in range(K)), 1 << h)
        low, seen = Counter(), Counter()
        tv = high = F(0)
        for (_, g), n in histogram.items():
            e = sum(g)
            modulus = R << e
            tv += max(0, F(n, L)-F(1, modulus))
            if e <= h:
                check(n in (L//modulus, (L+modulus-1)//modulus), 'rounded list')
                seen[e] += 1
                low[e] += n == L//modulus
            else:
                check(n == 1, 'unique tail')
                high += F(1, modulus)
        correction = F(0)
        for e in range(K, h+1):
            check(seen[e] == R*comb(e-1, K-1), 'complete low lists')
            modulus = R << e
            correction += low[e]*F(L % modulus, L*modulus)
        check(tv == tau+correction-high, 'expenditure formula')
        return tv, high

    cases = 0
    for m, d in ((5, 1), (5, 5), (25, 5), (35, 7), (35, 3), (35, -5)):
        for L, K, start in product((1, 3, 5, 9, 15, 16, 23, 35, 40, 65, 159), range(1, 6), (1, 3, 7)):
            a = start-2*min(d, 0)*(L-1)
            tv, high = one(a, d, L, K, m)
            if (m, d, L, K) == (5, 5, 16, 2):
                check(tv == {1: F(27, 128), 3: F(261, 1024), 7: F(3, 16)}[a],
                      'three translations')
                if a == 1:
                    check(high == F(13, 128), 'tail overlap')
            cases += 1
    return cases


def minimax():
    # CH21 (62a). Every cyclic block of k ticks can be placed at any
    # starting tick. Check all k at all steps, including the edge residues.
    cases = optimal = 0
    for q in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for j in range(q):
            L = q+j
            winners = []
            for d in range(1, q):
                values = [0]*q
                for i in range(L):
                    values[i*d % q] += 1
                prefix = [0]
                for hits in values*2:
                    prefix.append(prefix[-1]+hits)
                best = [max(prefix[a+k]-prefix[a] for a in range(q)) for k in range(q+1)]
                ceilings = [(L*k+q-1)//q for k in range(q+1)]
                check(all(z >= target for z, target in zip(best, ceilings)), 'mean ceiling')
                allowed = j in (0, 1, q-1) or L*d % q in (1, q-1)
                check((best == ceilings) == allowed, 'minimax stride')
                if allowed:
                    winners.append(d)
                    optimal += 1
                cases += 1
            if (q, L) == (31, 48):
                check(winners == [11, 20], 'two optimal strides')
    return cases, optimal


if __name__ == '__main__':
    print('CH20 A–D | %d conductors and cuts, including %d even cases.' % conductors())
    print('CH20 C,D | %d mirror pairs, %d band optimizations.' % (mirrors(), edge()))
    print('CH20 E,H | %d moving boxes, %d wedge thresholds, %d sweeps.' % (moving_boxes(), *wedge()))
    print('CH21 A,B | %d projections, %d support scores, %d strict increases.' %
          (projections(), *conductors_by_length()))
    print('CH21 C | %d grid arcs, %d simultaneous peaks among 140 windows.' % grid_loss())
    print('CH21 E,F | %d support prices, %d labelled bounds, %d expenditure laws.' %
          (*labels(), expenditures()))
    print('CH21 H | %d steps at given lengths, %d simultaneous optima.' % minimax())
