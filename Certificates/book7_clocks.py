"""Finite checks for the window and clock comparisons in Chapters 20 and 21.

Use Python 3 with assertions enabled. Both normalized errors and moments are
computed exactly. The translation experiment moves the input integer and
keeps the mask assigned to its original position.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, groupby, product
from math import gcd, isqrt, prod


def translated_runs():
    """CH20.LEM001. Compare actual counts on the same CRT projection."""
    def check(count, length, shift):
        q = len(count)
        error = sum(abs(c-count[i-shift % q]) for i, c in enumerate(count))
        assert error == 2*min(shift % q, -shift % q, length % q, -length % q)
        return F(error, 2*length)

    tested = 0
    for q in range(1, 31):
        count = [0]*q
        for length in range(1, 2*q+2):
            count[(length-1) % q] += 1
            for shift in range(-q, q+1):
                check(count, length, shift)
                tested += 1
    distances = []
    for q in (13, 91, 30030):
        count = [0]*q
        for n in range(14, 170):
            count[n % q] += 1
        distances.append(check(count, 156, 156))
    assert distances == [0, F(1, 6), 1]
    print('CH20.LEM001 |', tested, 'shift comparisons. Adjacent runs at 13 give 0, 1/6 and 1.')


def endpoints():
    """CH20.LEM006. Compare survival by trial masks with prime and square counts."""
    limit = 80
    prime = [False, False] + [True]*(limit**2-1)
    for q in range(2, limit+1):
        if prime[q]:
            for n in range(q*q, limit**2+1, q):
                prime[n] = False
    pi = [0]
    for n in range(1, limit**2+1):
        pi.append(pi[-1]+prime[n])
    wheels = [1]
    for q in range(1, limit+1):
        wheels.append(wheels[-1]*(q if prime[q] else 1))
    tested = 0
    for p in range(2, limit+1):
        fixed = moving = strict = 0
        # The lower endpoint contributes no observation.
        for n in range(p+1, p*p+1):
            fixed += gcd(n, wheels[p]) == 1
            moving += gcd(n, wheels[isqrt(n)]) == 1
            strict += gcd(n, wheels[isqrt(n-1)]) == 1
            assert fixed == moving == pi[n]-pi[p]
            assert strict-moving == pi[isqrt(n)]-pi[isqrt(p)]
            tested += 1
        assert gcd(p*p, wheels[p]) > 1
        assert (gcd(p*p, wheels[isqrt(p*p-1)]) == 1) == prime[p]
        upper = isqrt(p**3)
        assert upper**2 <= p**3 < (upper+1)**2
        assert sum(gcd(n, wheels[p]) == 1 for n in range(p+1, upper+1)) == pi[upper]-pi[p]
    print('CH20.LEM006 |', tested, 'prefixes through cutoff 80. Both square conventions and floor at exponent 3/2.')


def census():
    """CH20.LEM006. Test the fixed and both moving masks on a full set of starts."""
    primes = (2, 3, 5, 7, 11, 13)
    period = prod(primes)
    rows = range(14, 170)
    menus = [
        [period for n in rows],
        [prod(q for q in primes if q*q <= n) for n in rows],
        [prod(q for q in primes if q*q < n) for n in rows]
    ]
    histograms = [
        dict(enumerate((28, 420, 3032, 7744, 9208, 6704, 2546, 348), 26)),
        dict(enumerate((6, 306, 3262, 8875, 11409, 5323, 849), 33)),
        dict(enumerate((208, 2652, 7774, 11856, 6448, 1092), 34))
    ]
    target_means = [F(2304, 77), F(110179, 3003), F(2836, 77)]
    target_vars = [F(338320, 231231), F(45945118, 45090045), F(17896, 17787)]
    scores = []
    for index, menu in enumerate(menus):
        score = [0]*period
        # On each consecutive stretch with a common menu, slide one address at a time.
        for modulus, group in groupby(zip(rows, menu), key=lambda pair: pair[1]):
            positions = [n for n, _ in group]
            lo, hi = positions[0], positions[-1]+1
            assert len(positions) == hi-lo
            x = sum(gcd(n, modulus) == 1 for n in positions)
            for a in range(period):
                score[a] += x
                x += (gcd(hi+a, modulus) == 1)-(gcd(lo+a, modulus) == 1)
        assert Counter(score) == histograms[index]
        assert score[0] == (33, 33, 37)[index]
        assert F(sum(score), period) == target_means[index]
        scores.append(score)

    # Inclusive survival contains fixed survival at each translated address.
    diff = [y-x for x, y in zip(scores[0], scores[1])]
    histogram = (1, 5, 32, 176, 861, 3140, 7801, 9834, 6117, 1740, 304, 19)
    assert Counter(diff) == dict(enumerate(histogram))
    assert [a for a, z in enumerate(diff) if z == 0] == [0]
    assert [a for a, z in enumerate(scores[1]) if z == 33] == [
        0, 3354, 5668, 11544, 13858, 21840
    ]
    mean_diff = F(sum(diff), period)
    var_diff = F(sum(z*z for z in diff), period)-mean_diff**2
    assert mean_diff == target_means[1]-target_means[0] == F(20323, 3003)
    assert var_diff == target_vars[0]+target_vars[1]-2*F(108137, 231231)
    assert var_diff == F(69744088, 45090045)

    # Reconstruct the entire difference, one prime at a time. At each row
    # only its least disqualifying prime can contribute to the difference.
    costs = [0]
    for q, expected in zip(primes, (2, 6, 9, 10, 3, 1)):
        m = len(costs)
        new = [0]*(m*q)
        for a, old in enumerate(costs):
            added = [0]*q
            for n in range(14, q*q):
                if gcd(n+a, m) == 1:
                    added[-n % q] += 1
            for t in range(a, m*q, m):
                new[t] = old+added[t % q]
        assert new.count(0) == expected
        costs = new
    assert costs == diff

    # Count the allowed translations locally at each prime, including
    # unequal row masks and the diagonal. Each product counts CRT addresses.
    for i, j in ((0, 0), (1, 1), (2, 2), (0, 1)):
        joint = 0
        for n, u in zip(rows, menus[i]):
            for m, v in zip(rows, menus[j]):
                allowed = 1
                for q in primes:
                    a, b = u % q == 0, v % q == 0
                    allowed *= q-a-b+(a and b and (n-m) % q == 0)
                joint += allowed
        assert joint == sum(x*y for x, y in zip(scores[i], scores[j]))
        cov = F(joint, period)-target_means[i]*target_means[j]
        assert cov == (target_vars[i] if i == j else F(108137, 231231))
    print('CH20.LEM006 | 30,030 translations per mask and four CRT second moments.')
    print('Fixed maximum and inclusive minimum both 33. Only shift zero has equal counts.')


def independence():
    """CH21.LEM001. Test the product law on the whole observed table."""
    tested = 0
    for r, h in product(range(1, 14), repeat=2):
        row, col = [0]*r, [0]*h
        cells = [[0]*h for _ in range(r)]
        for t in range(2*r*h+1):
            row[t % r] += 1
            col[t % h] += 1
            cells[t % r][t % h] += 1
            length = t+1
            actual = all(length*cells[i][j] == x*y
                         for i, x in enumerate(row) for j, y in enumerate(col))
            criterion = (min(r, h, length) == 1 or
                         (gcd(r, h) == 1 and length % (r*h) == 0))
            assert actual == criterion
            tested += 1
    print('CH21.LEM001 |', tested, 'exact independence tests including singleton and nonunit cases.')


def menus():
    """CH21.LEM005. Check signed inclusion and exclusion with clipped remainders."""
    primes = (2, 3, 5)
    period = prod(primes)
    tested = terms = 0
    # A translated menu at unit stride is another menu in this enumeration.
    for masks in product(*(range(1 << q) for q in primes)):
        marked = {q: {i for i in range(q) if mask & (1 << i)}
                  for q, mask in zip(primes, masks) if mask}
        full = prod(q-len(marked.get(q, ())) for q in primes)
        count = [0]
        for n in range(2*period+1):
            count.append(count[-1]+all(n % q not in s for q, s in marked.items()))
        assert full == count[period]
        exact, lower, upper = ([0]*len(count) for _ in range(3))
        for size in range(1, len(marked)+1):
            for subset in combinations(marked, size):
                q = prod(subset)
                c = prod(len(marked[p]) for p in subset)
                sign = (-1)**size
                prefix = [0]
                for n in range(q):
                    prefix.append(prefix[-1]+all(n % p in marked[p] for p in subset))
                assert prefix[-1] == c
                for length in range(1, len(count)):
                    j = length % q
                    lo, hi = max(0, j+c-q), min(j, c)
                    assert lo <= prefix[j] <= hi
                    if sign < 0:
                        lo, hi = hi, lo
                    # Work in units of one vote divided by the full period.
                    factor = sign*(period//q)
                    exact[length] += factor*(q*prefix[j]-j*c)
                    lower[length] += factor*(q*lo-j*c)
                    upper[length] += factor*(q*hi-j*c)
                    terms += 1
        active = prod(marked)
        for length in range(1, len(count)):
            error = period*count[length]-length*full
            assert error == exact[length] and lower[length] <= error <= upper[length]
            j = length % active
            assert abs(error) <= (period//active)*j*(active-j)
            if full == 0:
                assert count[length] == 0
            tested += 1
    print('CH21.LEM005 |', tested, 'menu windows and', terms, 'signed subset bounds.')


def launch_slices():
    """CH21.PROP006. Intersect an arithmetic direction with a numerical slice."""
    q = 27
    assert pow(4, 9, 109) == 108 and pow(4, 6, 109) == 63
    assert next(t for t in range(1, 109) if pow(4, t, 109) == 1) == 18

    def endpoint(k, j):
        t = (3**k-1)//2 + 3**k*j
        # Start at 1. Keep one extra divisor of three for each legal A.
        x = (pow(4, t+1, 3**(k+1)*109*q)-1)//3
        for _ in range(k):
            assert x % 3 == 2
            x = (2*x-1)//3
        return x % 109, x % q

    tested = empty = 0
    for k, period in enumerate((18, 6, 2)):
        reps = [endpoint(k, j)[0] for j in range(period)]
        assert len(set(reps)) == period
        assert reps[0] == (1, 3, 42)[k]
        for h in (1, 2, 3, 4, 5, 6, 9, 18):
            g = gcd(h, period)
            step = h*period//g
            locked = gcd(q, step)
            cells = q//locked
            if h in (1, 3):
                assert cells == {1: (3, 9, 27), 3: (3, 9, 9)}[h][k]
            values = [endpoint(k, j) for j in range(step*(2*cells+1))]
            for r, j0 in product(range(h), range(period)):
                selected = [(j, values[j][1]) for j in range(r, len(values), h)
                            if values[j][0] == reps[j0]]
                assert bool(selected) == ((j0-r) % g == 0)
                if not selected:
                    empty += 1
                    continue
                indices, residues = zip(*selected)
                assert indices == tuple(range(indices[0], len(values), step))
                assert len(indices) == 2*cells+1
                base = residues[0] % locked
                assert sorted(residues[:cells]) == list(range(base, q, locked))
                assert residues[:-cells] == residues[cells:]
                tested += 1
    assert 3*145+1 == 4*109
    print('CH21.PROP006 |', tested, 'occupied and', empty, 'empty intersections at modulus 109 with 27 ternary cells.')


def labelled_packets():
    """CH21.COR006. Minimize labelled TV over integer cell allocations."""
    weights = (2, 2, 2, 1, 1, 1, 1, 1, 1)  # twelfths of the total mass

    def cycle(n):
        return [n//3+(i < n % 3) for i in range(3)]

    def tv(total, leaf_counts):
        cells = [x for n in leaf_counts for x in cycle(n)]
        return F(sum(abs(12*x-total*w) for x, w in zip(cells, weights)), 24*total)

    tested = 0
    for total in range(1, 65):
        counts = [total*w//12 for w in weights]
        order = sorted(range(9), key=lambda i: -(total*weights[i] % 12))
        for i in order[:total-sum(counts)]:
            counts[i] += 1
        by_leaf = tuple(sum(counts[i:i+3]) for i in (0, 3, 6))
        assert sum(by_leaf) == total
        assert counts == [x for n in by_leaf for x in cycle(n)]
        # Independent check. After a given number of cells, keep the exact
        # least sum of absolute errors for each possible number of votes.
        best = [0]+[100*total]*total
        for w in weights:
            best = [min(best[k-x]+abs(12*x-total*w) for x in range(k+1))
                    for k in range(total+1)]
        assert tv(total, by_leaf) == F(best[total], 24*total)
        if total == 16:
            assert by_leaf == (9, 4, 3) and tv(total, by_leaf) == F(5, 48)
            assert tv(total, (8, 4, 4)) == F(1, 8)
        tested += 1
    print('CH21.COR006 |', tested, 'optimal labelled allocations. At 16 votes the optimum is 5/48.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions for this certificate.')
    translated_runs()
    endpoints()
    census()
    independence()
    menus()
    launch_slices()
    labelled_packets()
