"""Independent finite tests for Chapter 22, sections A through H.

Only integer counts and rational arithmetic are used. Run with Python 3.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, gcd, isqrt, prod


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def subsets(items):
    for k in range(len(items)+1):
        yield from combinations(items, k)


def viability():
    """CH22.LEM001 (2a). Test ordered, labelled offsets with replacement."""
    cases = hits = 0
    for primes, cap in [((2,), 10), ((2, 3), 6), ((2, 3, 5), 3)]:
        period = prod(primes)
        allowed = [sum(1 << x for x in range(period) if gcd(x+h, period) == 1)
                   for h in range(period)]
        for r in range(1, cap+1):
            good = 0
            for offsets in product(allowed, repeat=r):
                live = (1 << period)-1
                for starts in offsets:
                    live &= starts
                good += bool(live)
            predicted = prod(sum((-1)**(j+1)*comb(q, j)*(q-j)**r
                                 for j in range(1, q+1)) for q in primes)
            check(good == predicted, 'surviving common start')
            if period == 30 and r == 3:
                check(F(good, period**r) == F(7, 36), 'triple at five')
            hits += good
            cases += period**r
    return cases, hits


def two_ends():
    """CH22.PROP001 (6a). Compare integer coefficients after clearing (z-1)^2."""
    trials = 0
    for m in range(1, 9):
        for word in product((0, 1), repeat=m):
            # For each cyclic start, update the score by appending one new bit.
            hist = []
            joint = []
            scores = [0]*m
            for length in range(2*m+3):
                hist.append(Counter(scores))
                joint.append(Counter(scores[i] for i in range(m)
                                     if word[i-1] and word[(i+length) % m]))
                for i in range(m):
                    scores[i] += word[(i+length) % m]
            for length in range(2*m+1):
                both = joint[length]
                for k in range(length+3):
                    a = hist[length+2][k]-2*hist[length+1][k]+hist[length][k]
                    b = both[k-2]-2*both[k-1]+both[k]
                    check(a == b, 'two endpoint indicators')
                trials += 1
    return trials


def compressed():
    """CH22.THM002 (12a). Recover a set up to translation from a compressed law."""
    laws = classes = divisible = 0
    for q in (2, 3, 5, 7, 11):
        tables = {t: {} for t in range(2, 8)}
        for allowed in subsets(range(q)):
            if not allowed:
                continue
            canon = min(tuple(sorted((x-y) % q for x in allowed)) for y in allowed)
            sums = [int(x in allowed) for x in range(q)]
            for t, table in tables.items():
                sums = [sum(sums[(s-x) % q] for x in allowed) for s in range(q)]
                hist = [sum(sums[(s+t*y) % q] for y in allowed) for s in range(q)]
                total = len(allowed)**(t+1)
                check(sum(hist) == total, 'compressed count')
                law = tuple(F(a, total) for a in hist)
                check(table.setdefault(law, canon) == canon, 'distinct shape')
                laws += 1
                divisible += int(t % q == 0)
        for table in tables.values():
            # A prime orbit has q points except for the full set.
            check(len(table) == 1+(2**q-2)//q, 'translation orbit count')
            classes += len(table)
    return laws, classes, divisible


def divisors(primes):
    """Integer probability numerators for the random divisor, over phi."""
    return [(prod(s), prod(q-2 for q in primes if q not in s))
            for s in subsets(primes)]


def stride_variance():
    """CH22.LEM003 (18a), CH22.PROP003 (22a). Compute the actual second moments."""
    steps = lengths = 0
    for count in range(1, 5):
        primes = (2, 3, 5, 7)[:count]
        period = prod(primes)
        phi = prod(q-1 for q in primes)
        rho = F(phi, period)
        allowed = [int(gcd(a, period) == 1) for a in range(period)]
        base = {}
        # One representative per gcd class, including the stationary progression.
        for frozen in subsets(primes):
            d = prod(frozen)
            moving = [q for q in primes if q not in frozen]
            m = period//d
            active_phi = prod(q-1 for q in moving)
            weights = divisors(moving)
            check(sum(w for _, w in weights) == active_phi, 'divisor mass')
            counts = [0]*period
            for length in range(1, 2*period+2):
                start = ((length-1)*d) % period
                for i in range(period):
                    counts[i] += allowed[(i+start) % period]
                check(sum(counts) == length*phi, 'common mean')
                actual = F(sum(x*x for x in counts), phi)-length**2*rho
                predicted = sum(F(w*(length % D)*(-length % D), D)
                                for D, w in weights)/active_phi
                predicted += length**2*(F(active_phi, m)-rho)
                check(actual == predicted, 'nonunit stride variance')
                if d == 1:
                    base[length] = actual
                optimal = length == 1 or (length == 2 and d % 2 == 1) or d == 1
                check(actual >= base[length] and (actual == base[length]) == optimal,
                      'minimizing strides')
                steps += 1
        weights = divisors(primes)
        peak = F(2**count, 4)
        check(base[period//2] == peak, 'half turn maximum')
        check(sum(base[i] for i in range(1, period+1))/period == (2**count-rho)/6,
              'mean variance')
        for length in range(1, period+1):
            h = length - period//2
            loss = sum(F(w*min(h % D, -h % D)**2, D) for D, w in weights)/phi
            check(peak-base[length] == loss, 'loss from half turn')
            if length % 2 == 0:
                check(loss >= rho and (loss == rho) == (min(h % period, -h % period) == 1),
                      'even length maximum')
            lengths += 1
        if period == 30:
            check(base[15] == 2 and base[14] == F(26, 15), 'example at five')
    return steps, lengths


def shape_distance():
    """CH22.COR002 (16a). Count triples on the complement, then use scaling."""
    pairs = disjoint = 0
    for q in (13, 17, 29, 53, 157):
        taboo = (0, 1, 3)
        r = Counter((x+y-2*z) % q for x, y, z in product(taboo, repeat=3))
        allowed = [x for x in range(q) if x not in taboo]
        sums = Counter((x+y) % q for x in allowed for y in allowed)
        hist = [sum(sums[(s+2*z) % q] for z in allowed) for s in range(q)]
        c, total = q*q-9*q+27, (q-3)**3
        check(hist == [c-r[s] for s in range(q)], 'complement triples')
        w = c-F(24, q-1)   # reference mass at each nonzero s, multiplied by total
        check(hist[0]+(q-1)*w == total, 'reference law')
        chi = sum((h-w)**2 for h in hist[1:])/(w*total)
        check(chi == (62-F(576, q-1))/(total*w), 'shape divergence')
        if q == 13:
            check(chi == F(1, 5500), 'shape divergence at thirteen')
            for eta, n in [(chi, 9208), (F(194, 10**6), 8630)]:
                check((1+eta)**(n-1) < F(16, 3) <= (1+eta)**n, 'sample threshold')
        overlap = 0
        for b in range(1, q):
            if any(r[s] and r[b*s % q] for s in range(1, q)):
                overlap += 1
            else:
                dot = sum(hist[s]*hist[b*s % q] for s in range(1, q))
                check(hist[0]+dot/w <= total, 'disjoint support cross term')
                disjoint += 1
            pairs += 1
        check(overlap <= 144, 'multiplier count')
    return pairs, disjoint


def block_bounds(blocks, length):
    """Truncate the elementary symmetric sums at each block's first omitted term."""
    U, Z, C, A = 1, 0, 1, 0
    for depth, factors in blocks:
        e, h = [1]+[0]*depth, [1]+[0]*depth
        for q, nu in factors:
            for k in range(depth, 0, -1):
                e[k] += e[k-1]*F(nu, q)
                h[k] += h[k-1]*nu
        u = sum((-1)**k*e[k] for k in range(depth))
        c = sum(h[:-1])
        U, Z = U*u, Z*u+U*e[-1]
        C, A = C*c, A*c+C*h[-1]
    return length*(U-Z)-(C-1)-A, length*U+(C-1), C-1, A


def primes_to(n):
    return [k for k in range(2, n+1) if all(k % i for i in range(2, isqrt(k)+1))]


def blocks():
    """CH22.LEM004 (26a). All cyclic starts for initial-segment taboo sets."""
    cases = 0
    primes = (2, 3, 5, 7)
    period = prod(primes)
    for sizes in product(*(range(q) for q in primes)):
        factors = list(zip(primes, sizes))
        live = [all(x % q >= nu for q, nu in factors) for x in range(period)]
        for depth in (1, 3):
            for length in (1, 7, 30, 209, 211):
                lo, hi, _, _ = block_bounds([(3, factors[:2]), (depth, factors[2:])], length)
                count = sum((live*2)[:length])
                low = high = count
                for a in range(period):
                    count += live[(a+length) % period]-live[a]
                    low, high = min(low, count), max(high, count)
                check(lo <= low and high <= hi, 'two-sided block bound')
                cases += period
    factors = [(q, 1) for q in primes_to(97)]
    length = 10**7
    lo, hi, C, A = block_bounds([(5, factors[:6]), (3, factors[6:])], length)
    mean = length*prod(F(q-1, q) for q, _ in factors)
    check((C, A) == (10886, 56379), 'block cost')
    check((-(-lo // 1), hi // 1) == (1133402, 1245221), 'integer endpoints')
    check(lo/mean-1 > F(-58, 1000) and hi/mean-1 < F(35, 1000), 'relative error')
    return cases


def lost_shifts():
    """CH22.PROP004 (30a). Assign each loss to its first new obstruction."""
    cases = 0
    for primes in ((2, 3, 5), (2, 3, 5, 7, 11, 13)):
        period = prod(primes)
        units = [a for a in range(period) if gcd(a, period) == 1]
        for h in (range(period) if period == 30 else (2,)):
            before = {q: set(range(1, q)) for q in primes}
            after = {q: before[q]-{-h % q} for q in primes}
            losses = []
            for q in primes:
                losses.append(len(before[q]-after[q]) *
                              prod(len(after[r]) for r in primes if r < q) *
                              prod(len(before[r]) for r in primes if r > q))
            first = {a: next((q for q in primes if (a+h) % q == 0), None)
                     for a in units}
            hist = Counter(first.values())
            check([hist[q] for q in primes] == losses, 'full-period losses')
            check(hist[None] == prod(map(len, after.values())), 'joint density')
            if period == 30030:
                hits = Counter(first[a] for a in units if 1 <= a <= 64)
                check([hits[q] for q in primes] == [0, 6, 2, 1, 0, 0], 'losses through 64')
                check((sum(hits.values()), hits[None]) == (13, 4), 'survivors through 64')
                check(losses == [15*x for x in (0, 192, 48, 24, 12, 9)], 'loss masses')
                check((F(len(units), period), F(hist[None], period)) ==
                      (F(192, 1001), F(9, 182)), 'example densities')
            cases += 1
    return cases



def affine_pairs():
    """CH22.PROP002 (14a). Compare difference lists and check exceptional primes."""
    def differences(B, q):
        hist = Counter((x-y) % q for x in B for y in B)
        return tuple(hist[s] for s in range(q))

    def moments(B):
        return tuple(sum((len(B)*x-sum(B))**j for x in B) for j in (2, 3))

    sizes = 0
    for q, expected in [(2, [1]), (3, [1]), (5, [1, 2]), (7, [1, 3, 4]),
                        (11, [1, 5, 10, 20, 26])]:
        for k, n in enumerate(expected, 1):
            table = {}
            for B in combinations(range(q), k):
                shape = min(tuple(sorted(a*(x-y) % q for x in B))
                            for a in (1, -1) for y in B)
                check(table.setdefault(differences(B, q), shape) == shape,
                      'small prime difference ambiguity')
            check(len(table) == n, 'small prime orbit count')
            sizes += 1
    for q, A, B, values in [
        (13, (0, 1, 2, 3, 6, 10), (0, 1, 2, 4, 5, 8), None),
        (17, (0, 1, 2, 4, 7, 8), (0, 1, 2, 4, 5, 11), ((16, 14), (16, 2))),
        (31, (0, 1, 2, 6, 9, 20), (0, 1, 2, 5, 14, 25), ((22, 27), (22, 9))),
    ]:
        check(differences(A, q) == differences(B, q), 'exceptional prime differences')
        check(all({(a*x+b) % q for x in A} != set(B)
                  for a in range(1, q) for b in range(q)), 'affine inequivalence')
        if values:
            check(tuple(tuple(x % q for x in moments(S)) for S in (A, B)) == values,
                  'centered moments modulo q')
    A, B = (0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)
    for S in (A, B):
        check(sorted(y-x for x, y in combinations(S, 2)) == [*range(1, 14), 16, 17],
              'positive differences')
    check((moments(A), moments(B)) == ((8184, 73104), (8184, -43536)), 'integer moments')
    bad = 8184*(73104**2-43536**2)
    for q in (2, 3, 5, 7, 11, 31):
        while bad % q == 0:
            bad //= q
    check(bad == 1, 'exceptional prime list')
    return sizes


def early_profile():
    """CH22.THM003 (20a). Use all translates, independently of divisor weights."""
    cases = 0
    for p in (2, 3, 5, 7, 11, 13):
        primes = primes_to(p)
        period = prod(primes)
        units = [x for x in range(period) if gcd(x, period) == 1]
        rho = F(len(units), period)
        A = prod(F(q-2, q-1) for q in primes[1:])
        factors = {prod(s): F(1, prod(q-2 for q in s)) for s in subsets(primes[1:])}
        counts = [0]*period
        for length in range(1, 2*p+1):
            for x in units:
                counts[(x-length) % period] += 1
            v = F(sum(x*x for x in counts), length*len(units))-length*rho
            predicted = F(2, length)*sum(
                (length-2*j)*sum(f for n, f in factors.items() if j % n == 0)
                for j in range(1, (length+1)//2))
            check((v-1+length*rho)/A == predicted, 'short profile')
            if p == 7 and length == 4:
                check(v == F(223, 560), 'short profile example')
            cases += 1
    return cases


def marked_factors():
    """CH22.LEM005 (34a). Compare coefficients of formal log primes, with repeats."""
    cases = repeats = 0
    for p, u in ((5, 5), (13, 3)):
        x = p**u
        primes = primes_to(x)
        factors = [[] for _ in range(x+1)]
        for q in primes:
            power = q
            while power <= x:
                for n in range(power, x+1, power):
                    factors[n].append(q)
                power *= q
        rough = {n: a for n, a in enumerate(factors) if a and a[0] > p}
        if p == 13:
            check(sum(len(a) == 2 for a in rough.values()) == 97, 'rough semiprimes')
        for j in range(2, u):
            for bound in (x//2, x):
                for v2 in range(2*u-1):
                    cap = isqrt(p**v2)
                    lhs, rhs = Counter(), Counter()
                    for n, a in rough.items():
                        if n <= bound and len(a) == j:
                            lhs.update(q for q in a if n//q <= cap)
                        if n <= cap and len(a) == j-1:
                            for q in primes:
                                if q*n > bound:
                                    break
                                if q > p:
                                    rhs[q] += 1+a.count(q)
                                    repeats += a.count(q)
                    check(lhs == rhs, 'marked prime occurrences')
                    cases += 1
    check(repeats > 0, 'nontrivial repeated marks')
    return cases


def deletion_laws():
    """CH22.LEM006 (42a). Count over the full product of remaining clocks."""
    cases = 0
    primes = primes_to(13)
    for z in primes[:-1]:
        for p in primes:
            if p <= z:
                continue
            large = [q for q in primes if z < q <= p]
            period = prod(large)
            patterns = Counter(tuple(gcd(a+i, period) == 1 for i in range(z+1))
                               for a in range(period))
            for m in range(z+2):
                predicted = [
                    comb(m, j)*sum((-1)**i*comb(m-j, i)*prod(q-j-i for q in large)
                                   for i in range(m-j+1))
                    for j in range(m+1)]
                for sites in combinations(range(z+1), m):
                    actual = [0]*(m+1)
                    for word, count in patterns.items():
                        actual[sum(word[i] for i in sites)] += count
                    check(actual == predicted, 'joint survivor count')
                    cases += 1
                if (z, p, m) == (3, 5, 2):
                    check(predicted == [0, 2, 3], 'two-candidate deletion')
    return cases


def factorial_bound():
    """CH22.THM006 (44a). Run counts for all nonempty subsets of ten sites."""
    cases = 0
    for period in (6, 30, 210):
        words = [tuple(gcd(a+i, period) == 1 for i in range(10)) for a in range(period)]
        rho = F(sum(w[0] for w in words), period)
        for sites in subsets(range(10)):
            if not sites:
                continue
            runs = sum(i-1 not in sites for i in sites)
            mean = len(sites)*rho
            counts = [sum(w[i] for i in sites) for w in words]
            actual = F(sum(k*(k-1) for k in counts), period)
            check(actual <= mean**2+(runs-1)*mean, 'candidate second factorial moment')
            cases += 1
    return cases


def age_and_residual():
    """CH22.COR006 (48a). Compare the age law with direct empty-window counts."""
    period = 30030
    live = [gcd(a, period) == 1 for a in range(period)]
    units = [a for a in range(period) if live[a]]
    gaps = Counter(b-a for a, b in zip(units, units[1:]+[units[0]+period]))
    joint = Counter()
    for a in range(period):
        age, residual = 0, 1
        while not live[a-age]:
            age += 1
        while not live[(a+residual) % period]:
            residual += 1
        joint[age, residual] += 1
    width = max(gaps)
    check(joint == Counter({(a, g-a): n for g, n in gaps.items() for a in range(g)}),
          'length-biased sampling')
    void = [period]
    counts = [0]*period
    for k in range(2*width):
        for a in units:
            counts[(a-k) % period] += 1
        void.append(counts.count(0))
    for k, j in product(range(width+1), repeat=2):
        tail = sum(n for (a, b), n in joint.items() if a >= k and b > j)
        check(tail == void[k+j], 'joint tail')
    check(void[5] == 7170, 'five empty sites')
    return period, (width+1)**2



def crossings():
    """CH22.PROP007 (54a). Test the stopping rule on both sides of each product."""
    cases = 0
    for primes in ((7, 11, 13), (3, 5, 7, 11, 13)):
        products = {prod(S): S for S in subsets(primes) if S}
        levels = {x for d in products for x in (d, d+1)} | {100}
        denominator = 2*prod(primes)
        costs = {d: 3*2**len(S)*(prod(primes)//d) for d, S in products.items()}
        for B in levels:
            minimal = {d for d, S in products.items() if d >= B and
                       all(d//q < B for q in S)}
            for order in permutations(primes):
                crossing = {prod(S) for S in subsets(order) if S and prod(S[:-1]) < B <= prod(S)}
                check(minimal <= crossing, 'necessary crossings')
                if order == primes[::-1]:
                    check(crossing == minimal, 'descending order')
                if B == 100 and primes == (7, 11, 13) and order == primes:
                    check(crossing == {143, 1001} and minimal == {143}, 'crossing example')
                    check(F(sum(costs[d] for d in crossing-minimal), denominator) == F(12, 1001),
                          'crossing saving')
                cases += 1
    return cases


def empty_cell():
    """CH22.LEM008 (58a). Represent densities with common denominator W."""
    cases = 0
    for primes in subsets((2, 3, 5, 7)):
        if not primes:
            continue
        period = prod(primes)
        units = [a for a in range(period) if gcd(a, period) == 1]
        W = prod(1+(q-1)**3 for q in primes)-1
        masses = [W+1-prod(1+(q-1)**2*(q*(x % q == 0)-1) for q in primes)
                  for x in range(period)]
        check(masses[0] == min(masses) == 0, 'unoccupied origin')
        check(sum(masses) == period*W, 'total mass')
        base = len(units)*W
        errors = [sum(masses[(u-a) % period] for u in units)-base for a in range(period)]
        check(sum(errors) == 0 and W*sum(x*x for x in errors) == period*base**2,
              'sharp mean square')
        if period in (15, 30):
            check(W == {15: 584, 30: 1169}[period], 'empty cell example')
        cases += 1
    return cases


def inverse_kernels():
    """CH22.THM008 (60a). Verify inversion and the median cost on each circle."""
    cases = 0
    for q in primes_to(47):
        for b in range(1, q):
            i = pow(b, -1, q)
            c = (b*i-1)//q
            kernel = [0]*q
            for j in range(q):
                kernel[j*b % q] = (j < i)*b-c
            conv = [sum(kernel[x-v] for v in range(b)) for x in range(q)]
            check(conv == [b]+[0]*(q-1), 'inverse kernel')
            median = sorted(kernel)[q//2]
            cost = sum(abs(a-median) for a in kernel)
            check(cost == b*min(i, q-i), 'inverse median cost')
            if (q, b) == (7, 5):
                check(cost == 15, 'inverse example')
            cases += 1
    return cases


def direction_cost():
    """CH22.PROP008 (62a). Evaluate the order-15 contribution in Q(sqrt(5))."""
    # For L=2 at order five, 4 times the absolute geometric mean is
    # sqrt(5)+1 or sqrt(5)-1. At order three the absolute mean is 1/2.
    # Record 8 times each product as (constant, coefficient of sqrt(5)).
    terms = []
    for k in range(15):
        if gcd(k, 15) == 1:
            check((5*k) % 15 in (5, 10), 'second direction order')
            j = (3*k % 15)//3
            terms.append((1 if j in (1, 4) else -1, 1))
    u, v = map(sum, zip(*terms))
    check((u, v) == (0, 8), 'absolute product sum')
    exact_sq = F(5*v*v, 64*len(terms)**2)
    rms_sq = F(sum(a*a+5*b*b for a, b in terms), 64*len(terms))
    check(sum(a*b for a, b in terms) == 0, 'irrational part of second moment')
    # The two squared options in (62) are (3/8)/3 and 1/(4*(5-sqrt(5))/2).
    older_sq = F(3, 8)/3
    # The other denominator is 10-2*sqrt(5), smaller than 1/older_sq.
    check(older_sq == F(1, 8) and (10-1/older_sq)**2 < 4*5, 'older minimum')
    check(F(5, 64) == exact_sq < rms_sq == F(3, 32) < older_sq,
          'direction comparison')
    return len(terms)


def vote_defect():
    """CH22.COR008 (64a). Compare defects directly for repeated and distinct votes."""
    def defect(n, m):
        d = max(0, m-n, n-m-1)
        return d*(d+1)

    cases = 0
    for primes in ((2,), (2, 3), (2, 3, 5)):
        period = prod(primes)
        phi = prod(q-1 for q in primes)
        rho = F(phi, period)
        weights = [(d, w) for d, w in divisors(primes) if w]
        live = [gcd(a, period) == 1 for a in range(period)]
        for length in range(1, 9):
            m, r = divmod(length*rho, 1)
            minimum = rho*sum(F(w*(length % d)*(-length % d), d) for d, w in weights)/phi
            minimum -= r*(1-r)
            for votes in combinations_with_replacement(range(min(period, 6)), length):
                survivors = [sum(live[(a+x) % period] for x in votes) for a in range(period)]
                actual = F(sum(defect(n, m) for n in survivors), period)
                excess = 0
                for d, w in weights:
                    counts = [0]*d
                    for x in votes:
                        counts[x % d] += 1
                    excess += w*sum(defect(n, length//d) for n in counts)
                check(actual == minimum+F(excess, period), 'defect decomposition')
                if period == 30 and votes == (0, 1, 2, 3):
                    check(actual == minimum == F(4, 15) and max(survivors) == 2 and
                          survivors.count(0) == 4, 'four votes')
                cases += 1
    return cases



def main():
    n, hits = viability()
    print(f'(2a) {hits} viable lists among {n} ordered offset lists')
    print(f'(6a) {two_ends()} polynomial identities')
    laws, orbits, divisible = compressed()
    print(f'(12a) {laws} compressed laws, {orbits} translation classes, {divisible} with q | t')
    print(f'(14a) {affine_pairs()} small-prime sizes and the three exceptional-prime examples')
    pairs, disjoint = shape_distance()
    print(f'(16a) {pairs} multiplier comparisons, {disjoint} disjoint, thresholds 8630 and 9208')
    steps, lengths = stride_variance()
    print(f'(18a) {steps} stride and length pairs')
    print(f'(20a) {early_profile()} short lengths')
    print(f'(22a) {lengths} folded lengths')
    print(f'(26a) {blocks()} block bounds and the integer endpoints through 97')
    print(f'(30a) {lost_shifts()} shift pairs including the losses through 64')
    print(f'(34a) {marked_factors()} formal log-prime identities')
    print(f'(42a) {deletion_laws()} candidate configurations')
    print(f'(44a) {factorial_bound()} factorial moment bounds')
    period, tails = age_and_residual()
    print(f'(48a) {period} ages and residuals, {tails} joint tails')
    print(f'(54a) {crossings()} stopping orders and thresholds')
    print(f'(58a) {empty_cell()} extremal populations')
    print(f'(60a) {inverse_kernels()} inverse kernels')
    print(f'(62a) {direction_cost()} primitive frequencies at order 15')
    print(f'(64a) {vote_defect()} vote multisets')
    print('Chapter 22 finite regression checks passed.')


if __name__ == '__main__':
    main()
