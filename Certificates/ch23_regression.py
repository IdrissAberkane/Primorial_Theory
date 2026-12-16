"""Independent finite checks for Chapter 23 A–H. Python 3, exact arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, gcd, isqrt, prod


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for rest in compositions(n-i, k-1):
                yield (i,)+rest


def precision():
    """CH23.THM001. Full reporting with small mismatch or a zero-yield launch."""
    cases = 0
    for b in [(1, 9, 9), (0, 9, 9)]:
        answers = {x: F(x[0]*b[0]+18*x[1], 2*sum(u*v for u, v in zip(x, b)))
                   for x in compositions(10, 3) if x[1]+x[2] or b[0]}
        for k in range(1, 11):
            gap = max(abs(a-c) for x, a in answers.items() for y, c in answers.items()
                      if sum(abs(i-j) for i, j in zip(x, y)) <= 2*k)
            check(gap == (F(9*k, 10+8*k) if b[0] else 1), 'launch diameter')
            cases += 1
    return cases


def threshold():
    """CH23.COR001. Compare all hidden endpoint choices with sorted thresholds."""
    cases = 0
    for n in range(2, 6):
        for scores in combinations_with_replacement(range(4), n):
            for mass in product((1, 3), repeat=n):
                def mean(bits):
                    weights = [a*(1+i+(i+2)*b) for i, (a, b) in enumerate(zip(mass, bits))]
                    return F(sum(x*y for x, y in zip(scores, weights)), sum(weights))
                all_means = [mean(bits) for bits in product(range(2), repeat=n)]
                low = min(mean([i < k for i in range(n)]) for k in range(n+1))
                high = max(mean([i >= k for i in range(n)]) for k in range(n+1))
                check((low, high) == (min(all_means), max(all_means)), 'threshold choices')
                cases += 1
    return cases


def prefix_energy():
    """CH23.THM002. Exhaust integer weights and bound by two real prefix layers."""
    cases = 0
    for L in range(1, 7):
        D = 3
        for R in range(1, 6):
            limits = {}
            for w in product(range(D+1), repeat=L):
                W = sum(w)
                if not W or sum(max(0, x-y) for x, y in zip(w, (0,)+w)) > D:
                    continue
                if W not in limits:
                    limit = 0
                    for i in range(W//D+1):
                        for j in range((W+D-1)//D, L+1):
                            a = F(j*D-W, j-i) if i < j else D
                            layers = [a*(k < i)+(D-a)*(k < j) for k in range(L)]
                            limit = max(limit, sum(sum(layers[r::R])**2 for r in range(R)))
                    limits[W] = limit
                check(sum(sum(w[r::R])**2 for r in range(R)) <= limits[W], 'folded energy')
                cases += 1
    return cases


def cuts():
    """CH23.PROP002. Compare every sorted partial sum after integer deletions."""
    cases = 0
    for caps in combinations_with_replacement(range(5), 5):
        for kept in product(*(range(c+1) for c in caps)):
            if not sum(kept):
                continue
            low, high = [0]*5, [0]*5
            for _ in range(sum(kept)):
                i = min((i for i in range(5) if low[i] < caps[i]), key=low.__getitem__)
                low[i] += 1
                high[max(i for i in range(5) if high[i] < caps[i])] += 1
            for k in range(1, 6):
                check(sum(sorted(low)[-k:]) <= sum(sorted(kept)[-k:]) <= sum(high[-k:]),
                      'sorted cut masses')
            cases += 1
    return cases


def resolution():
    """CH23.COR002. Compute the exact envelope on every half-integer grid."""
    cases = 0
    for B in range(1, 13):
        for L in range(1, 31):
            flat = F((L % B)*(-L % B), B*L)
            for W in range(1, 2*L+1):
                # Compare with (12) via the successive rising, flat and falling chords.
                x = F(W, 2)
                V = 0
                for h in range(1, B):
                    j = h+B*((L-h)//B)
                    if x <= h:
                        v = F(B-h, B)
                    elif x <= j:
                        v = F(h*(B-h), B)/x
                    else:
                        end = B*min(h, L % B)-h*(L % B)
                        v = ((L-x)*h*(B-h)+(x-j)*end)/(B*x*(L-j))
                    V = max(V, v)
                Z = min(1, (B-1)/x, (L-x)/x)
                check(max(flat, 2*Z/9) <= V <= flat+Z, 'effective resolution')
                cases += 1
    return cases



def divisors(Q):
    return [d for d in range(1, Q+1) if Q % d == 0]


def complete_turns():
    """CH23.PROP003. Compare direct cyclic convolution with projected atom bounds."""
    cases = 0
    for Q, steps in [(8, (1, 2, 4)), (9, (1, 3)), (30, (2, 3, 5))]:
        for nums in product(range(5), repeat=len(steps)):
            law = [1]+[0]*(Q-1)
            for h, n in zip(steps, nums):
                L = Q//gcd(h, Q)
                law = [n*L*law[x]+(4-n)*sum(law[(x-h*i) % Q] for i in range(L))
                       for x in range(Q)]
            total = sum(law)
            tv = F(sum(max(0, Q*x-total) for x in law), Q*total)
            bounds = []
            for d in divisors(Q):
                amount = 0
                for e in divisors(d)[1:]:
                    phi = sum(gcd(i, e) == 1 for i in range(e))
                    amount += phi*prod(F(n, 4) for h, n in zip(steps, nums) if h % e)
                bounds.append(F(amount, d))
            check(tv >= max(bounds) and (Q == 30 or tv == max(bounds)), 'projected bound')
            if Q == 8 and nums == (2, 2, 2):
                check(tv == F(1, 4), 'three binary directions')
            if Q == 30 and len(set(nums)) == 1:
                t = F(nums[0], 4)
                formula = 7+22*t+6*max(2-3*t, 0)+2*max(4-5*t, 0)+max(5-6*t, 0)
                check(tv == t*t*formula/30, 'thirty-cell loss')
            cases += 1
    return cases


def protection():
    """CH23.COR003. Enumerate side lengths for prescribed order-by-order protection."""
    cases = 0
    for Q, steps, demand, optimum in [
        (12, (1, 2, 3), {2: 2, 3: 1, 4: 1, 6: 1, 12: 1}, 24),
        (6, (1, 1), {2: 1, 3: 1, 6: 2}, 36),
    ]:
        volumes = []
        for lengths in product(range(1, Q+1), repeat=len(steps)):
            if all(sum(h % d != 0 and h*L % d == 0 for h, L in zip(steps, lengths)) >= count
                   for d, count in demand.items()):
                volumes.append(prod(lengths))
            cases += 1
        check(min(volumes) == optimum, 'minimum protected volume')
    return cases


def row_extremes():
    """CH23.THM004 and CH23.PROP004. Compare row costs in vote units."""
    cases = 0
    for m in range(2, 6):
        for n in range(1, 11):
            # Sorted rows suffice for these symmetric objectives.
            rows = [r for r in compositions(n, m) if tuple(sorted(r)) == r]
            for a in (n-1, n, n+1, 2*n):
                points = [(F(sum(max(m*x-n, 0) for x in r), m*n),
                           F(sum(max(m*x-a, 0) for x in r), m)) for r in rows]
                for j in range(2*m-1):
                    d = F(j, 2*m)
                    upper = max([0]+[n*min(1, F(k, m)+d)-F(a*k, m) for k in range(1, m+1)])
                    k = 1 if n >= a else min(m-1, (m*(1-d))//1)
                    lower = max(0, n-a, n*d+F((n-a)*k, m))
                    exact = [v for u, v in points if u == d]
                    if exact:
                        check(lower <= min(exact) <= max(exact) <= upper, 'conditional bounds')
                        if n % (2*m) == 0:
                            check(max(exact) == upper, 'conditional maximum')
                    counted = min(v for u, v in points if u >= d)
                    check(0 <= counted-lower <= F(m*m, 4*(m-1)), 'rounding premium')
                    cases += 1
    return cases


def nested():
    """CH23.COR004. Count clipped gcd classes of divisors and uniform residues."""
    cases = 0
    for Q in range(2, 101):
        for B in divisors(Q):
            for m in divisors(Q//B):
                a = Counter(gcd(x, m) for x in divisors(Q//B))
                b = Counter(gcd(x, m) for x in range(m))
                tv = sum(max(0, F(a[d], sum(a.values()))-F(b[d], m)) for d in b)
                exact = m == 1 or (m == 2 and (Q//B) % 4 != 0)
                small = (m in (1, 2, 3, 4, 6, 12) and
                         (m % 2 or (Q//B) % 8) and (m % 3 or (Q//B) % 9))
                check((tv == 0) == exact and (tv <= F(1, 6)) == bool(small), 'nested cutoff')
                check(tv == 0 or tv >= F(1, 6), 'nested gap')
                cases += 1
    return cases



def simultaneous():
    """CH23.THM005. Test the modular obstruction and construct equal moments."""
    for count in range(1, 28):
        # Each residue mod 9 occurs count times. Aggregate locations modulo 3.
        sums = [count*sum(range(r, 9, 3)) % 9 for r in range(3)]
        check((len(set(sums)) == 1) == (9*count % 27 == 0), 'simultaneous volume')
    offsets = [i+10*j for i in range(9) for j in range(3)]
    for q, k in [(3, 2), (9, 1)]:
        for j in range(k+1):
            values = [sum(x**j for x in offsets if x % q == r) for r in range(q)]
            check((len(set(values)) == 1) == (j < k), 'simultaneous moments')
    return len(offsets)


def cap():
    """CH23.PROP005. Enumerate attainable sums in each residue, enforcing distinctness."""
    for R in range(26, 33):
        possible = [{sum(xs) for xs in combinations(range(r, R+1, 9), 3)}
                    for r in range(9)]
        starts = [h for h in range(0, 3*R+1, 3)
                  if all(row & {h, h+3, h+6} for row in possible)]
        check(starts == ([45] if R == 32 else []), 'first feasible offset cap')
    return R


def decode(bits):
    """Auxiliary strings give letters in reverse chronological order."""
    letters = []
    i = 0
    while i < len(bits):
        if bits[i] == 0:
            letters.append('A')
            i += 1
        elif i+1 == len(bits):
            return ['C'+''.join(reversed(letters)), 'V'+''.join(reversed(letters))]
        else:
            letters.append('V' if bits[i+1] else 'C')
            i += 2
    return [''.join(reversed(letters))]


def unfinished():
    """CH23.LEM006. Compare unfinished decoding counts with the polynomial recursion."""
    cases = 0
    previous = Counter()
    for m in range(1, 13):
        actual = Counter()
        for bits in product(range(2), repeat=m):
            words = decode(bits)
            costs = sorted(len(w)-w.count('V') for w in words)
            check(costs == list(range(bits.count(0), bits.count(0)+len(words))), 'word costs')
            if len(words) == 2:
                actual[costs[0]] += 1
            cases += 1
        check(all(actual[j] == comb(m-1, j)-previous[j] for j in range(m)), 'unfinished stage')
        previous = actual
    return cases


def endpoint(u, word):
    for letter in word:
        if letter == 'V':
            u = 4*u-1
        else:
            u, rem = divmod(2*u if letter == 'A' else 4*u-1, 3)
            if rem:
                return None
    return u


def waits():
    """CH23.COR006. Test cyclic gap sums against all starting phases on actual rays."""
    cases = 0
    for m in (1, 2, 3):
        for K in range(m+1):
            Q = 3
            period = 3**K*Q
            times = {(bits, a): set() for bits in product(range(2), repeat=m) for a in range(Q)}
            u = 1
            for t in range(1, period+1):
                u = 4*u-1
                for bits in product(range(2), repeat=m):
                    for word in decode(bits):
                        if len(word)-word.count('V') <= K:
                            y = endpoint(u, word)
                            if y is not None:
                                times[bits, y % Q].add(t)
            for H in range(1, period+2):
                windows = [{1+(h+i) % period for i in range(H)} for h in range(period)]
                misses = [sum(ts.isdisjoint(w) for ts in times.values()) for w in windows]
                predicted = 0
                for ts in times.values():
                    if not ts:
                        predicted += period
                    else:
                        t = sorted(ts)
                        predicted += sum(max(0, b-a-H) for a, b in zip(t, t[1:]+[t[0]+period]))
                check(predicted == sum(misses), 'cyclic missed starts')
                if m == 2 and H == 6 and K in (1, 2):
                    check(misses[0] == {1: 5, 2: 3}[K], 'six waits')
                cases += 1
    return cases



def observations():
    """CH23.LEM007 and CH23.THM007. Compare maximum-label laws and the cutoff CDF."""
    cases = 0
    for p in (11, 13, 17, 19, 23, 29, 31):
        primes = [q for q in range(3, p+1) if all(q % j for j in range(2, isqrt(q)+1))]
        K = len(primes)
        survivors = [n for n in range(p+1, p*p+1) if gcd(n, 2*prod(primes)) == 1]
        rows = Counter(sum(q*q <= n for q in primes) for n in survivors)
        delta = max(abs(F(sum(v for i, v in rows.items() if i < j or (equal and i == j)),
                          len(survivors))-F(j*j, K*K))
                    for j in range(K+1) for equal in (False, True))
        if p == 13:
            check(rows == {1: 3, 2: 6, 3: 15, 4: 9} and delta == F(101, 275), 'cutoff example')
        for k in range(1, 21):
            # There are j^k-(j-1)^k ordered tuples with maximum j.
            terms = []
            for j in range(1, K+1):
                moving = sum((F(v, i**k) for i, v in rows.items() if i >= j), F(0))/len(survivors)
                terms.append((j**k-(j-1)**k)*(moving-F(1, K**k)))
            D = sum(max(0, v) for v in terms)
            check(D == max(sum(terms[:j]) for j in range(K+1)), 'prefix rule')
            if p == 13:
                check((D == 1-F(4, 5)**k) == (k >= 6), 'last label threshold')
                if k == 2:
                    check(D == sum(terms[:3]) == F(2291, 4400), 'two draws')
            lo, hi = max(0, D-delta), D+delta
            if k == 1:
                check(lo <= F(1, 4) <= hi, 'one-draw error')
            elif k == 2:
                # The exponential series gives 8/3 < e < 3.
                check(lo <= F(1, 3) < F(3, 8) <= hi, 'two-draw error')
            else:
                check(lo**(k-2) <= F(4, k*k) <= hi**(k-2), 'uniform label error')
            cases += 1
    return cases


def sectors():
    """CH23.COR007. Separate three prime grids at the two-draw threshold."""
    points = sorted((F(i, q), q) for q in (3, 5, 7, 11, 13) for i in range(1, q))
    keep = [q <= 7 for _, q in points]
    changes = sum(flag != keep[i-1] for i, flag in enumerate(keep))
    check(changes == 20 and len(points) == 34, 'circular sectors')
    fixed = sum(F(1, 5*(q-1)) for _, q in points if q <= 7)
    moving = sum(v*sum(F(1, j*(q-1)) for _, q in points if q <= min(7, prime))**2
                 for j, (prime, v) in enumerate(zip((3, 5, 7, 11), (3, 6, 15, 9)), 1))/33
    check(moving-fixed**2 == F(2291, 4400), 'sector recovery')
    return changes


def marginals():
    """CH23.LEM008. Test the dual slack with exact modulo-two and modulo-three views."""
    cases = 0
    for n in range(6, 61, 6):
        masses = []
        for a, b, c in product(range(n//3+1), repeat=3):
            x = (a, b, c, n//3-a, n//3-b, n//3-c)
            if sum(x[::2]) == n//2:
                check(n//3-x[0] == x[3], 'unobserved joint cell')
                masses.append(x[0])
                cases += 1
        check((min(masses), max(masses)) == (0, n//3), 'marginal envelope')
    return cases


def packets():
    """CH23.THM008 and CH23.PROP008. Compare dual slack and whole-packet losses."""
    cases = 0
    for n in range(1, 61):
        best = 0
        for a, b, c in compositions(n, 3):
            if 2*b > n:
                continue
            total = 2*a+6*b+4*c
            value = F(3*b, total)
            check((F(3, 8)-value)*total == F(3, 4)*(a+c-b+c), 'budget and packet slack')
            best = max(best, value)
            cases += 1
        loss = F(3, 8)-best
        check(loss == (F(3, 8*(2*n-1)) if n % 2 else 0), 'whole packet loss')
    return cases



def shared_launches():
    """CH23.THM006. Compare class extremes and a fine rational grid for one bit."""
    values, vertices = [], []
    for a, b, c in product(range(10, 31), repeat=3):
        if a+b+c != 60:
            continue
        # The three classes have density a/20, b/20, c/20. Only the first allows A.
        share = F(3*a, 3*a+a+b+c)
        error = abs(share-F(1, 2))
        values.append(error)
        if sum(10 < t < 30 for t in (a, b, c)) <= 1:
            vertices.append(error)
    check(max(vertices) == max(values) == F(1, 6), 'shared launch constraint')
    return len(values)


def main():
    suites = [
        ('4a', precision, 'mismatch budgets'),
        ('8a', threshold, 'hidden weight choices'),
        ('12a', prefix_energy, 'folded energies'),
        ('14a', cuts, 'integer cuts'),
        ('16a', resolution, 'length and period combinations'),
        ('22a', complete_turns, 'independent replacement laws'),
        ('24a', protection, 'side length lists'),
        ('28a, 30a', row_extremes, 'conditional row budgets'),
        ('32a', nested, 'nested readings'),
        ('36a', simultaneous, 'locations with two prescribed orders'),
        ('38a', cap, 'minimum endpoint'),
        ('42a', unfinished, 'auxiliary decoding strings'),
        ('44a', shared_launches, 'launch distributions'),
        ('48a', waits, 'waiting horizons'),
        ('50a, 52a', observations, 'cutoffs and draw counts'),
        ('56a', sectors, 'arcs separating the two-draw event'),
        ('58a', marginals, 'tables with exact marginals'),
        ('60a, 62', packets, 'feasible packet allocations'),
    ]
    for labels, test, scope in suites:
        print(f'({labels}) {test()} {scope}')
    print('Chapter 23 finite regression checks passed.')


if __name__ == '__main__':
    main()
