"""CH08. Exact phase counts, overlap classes, first crossings and inverse slope weights."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb


def require(ok):
    if not ok:
        raise ArithmeticError('CH08 dual census disagreement')


def schedules(k, v):
    for slots in combinations_with_replacement(range(k), v):
        waits = Counter(slots)
        yield tuple(waits[j] for j in range(k))


def word(pattern, waits):
    return ''.join('V' * j + a for j, a in zip(waits, pattern))


def cylinder(w):
    # Work backwards on the ternary residues using one fresh trit per X.
    u, h = 0, 1
    for letter in reversed(w):
        if letter != 'V':
            u *= 3
            h *= 3
        u = (u + (letter != 'A')) * pow(2 if letter == 'A' else 4, -1, h) % h
    return u


def follow(u, waits):
    letters = []
    for t in waits:
        for _ in range(t):
            u = 4*u-1
        if u % 3 == 2:
            return None
        if u % 3 == 0:
            letters.append('A')
            u = 2*u//3
        else:
            letters.append('C')
            u = (4*u-1)//3
    return ''.join(letters), u


def schedules_at(k, v):
    return [set(a for a in range(3**k) if follow(a, waits) is not None)
            for waits in schedules(k, v)]


def phase_counts():
    cases = scans = hits = 0
    for k in range(1, 8):
        cumulative = Counter()
        union = set()
        for v in range(6):
            by_cs = Counter()
            support = set()
            for waits in schedules(k, v):
                cases += 1
                seen = {}
                for u in range(3**k):
                    scans += 1
                    result = follow(u, waits)
                    if result is None:
                        continue
                    p, y = result
                    hits += 1
                    require(p not in seen and cylinder(word(p, waits)) == u)
                    seen[p] = u
                    support.add(u)
                    c = p.count('C')
                    by_cs[c] += 1
                    require(follow(u+3**k, waits) == (p, y+2**(k+c+2*v)))
                require(len(seen) == 2**k)
            union |= support
            if v == 1:
                require(union-support == {0})
            if k >= 2 and v >= 2:
                require(union == support)
            if k == 1 and v >= 1:
                require(len(support) == 2 and len(union) == 3)
            cumulative.update(by_cs)
            for c in range(k+1):
                require(by_cs[c] == comb(k+v-1, v)*comb(k, c))
                require(cumulative[c] == comb(k+v, v)*comb(k, c))
    require(schedules_at(2, 2) == [{2,3,6,8}, {1,4,5,8}, {0,3,4,7}])
    print('PASS | exact vs cumulative support across 42 budgets and all two-wait residues')
    print('PASS | dual census', cases, 'schedules,', scans, 'trials,', hits, 'legal pairs')


def one_wait():
    cases = double_hits = 0
    for k in range(1, 13):
        hits = defaultdict(list)
        for i in range(k):
            waits = (0,)*i + (1,) + (0,)*(k-1-i)
            for letters in product('AC', repeat=k):
                p = ''.join(letters)
                w = word(p, waits)
                u = cylinder(w)
                p2, y = follow(u, waits)
                require(p == p2)
                hits[u].append((w, y))
                cases += 1
        expected = set()
        for n in range(k-1):
            for letters in product('AC', repeat=n):
                prefix = ''.join(letters)
                for r in range(1, k-n):
                    s = k-n-r
                    expected.add((prefix+'V'+'A'*r+'C'*s, prefix+'C'+'A'*(r-1)+'V'+'C'*s))
        for paths in hits.values():
            if len(paths) == 1:
                continue
            require(len(paths) == 2)
            (left, z), (right, y) = paths
            require((left, right) in expected and y == 2*z-1)
            expected.remove((left, right))
            double_hits += 1
        require(not expected and len(hits) == (k-1)*2**k+k+1)
        require(k*2**k-len(hits) == 2**k-k-1)
        no_wait = set()
        for letters in product('AC', repeat=k):
            p = ''.join(letters)
            u = cylinder(p)
            no_wait.add(u)
            if 'C' not in p:
                require(u == 0 and not hits.get(u))
                continue
            prefix, _, tail = p.rpartition('C')
            legal = follow(u, (0,)*k)
            require(legal and hits[u] == [(prefix+'VA'+tail, 2*legal[1])])
        require(no_wait-set(hits) == {0} and len(no_wait) == 2**k)
        if k == 3:
            print('EXACT | one V, three X, double hits', {n: v for n, v in hits.items() if len(v) == 2})
    print('PASS | one V through k=12,', cases, 'addresses,', double_hits, 'overlapping pairs')


def crossing(k, cumulative=False):
    require(k >= 2)
    lo, hi = -1, k
    while lo+1 < hi:
        m = (lo+hi)//2
        if 2**k * comb(k+m-1+int(cumulative), m) >= 3**k:
            hi = m
        else:
            lo = m
    return hi


def bounded_log(x, n=96):
    # Positive x >= 1. Integrate the positive geometric series for 2/(1-z²).
    require(x >= 1)
    z = (x-1)/(x+1)
    power = z
    lower = F(0)
    for j in range(n):
        lower += 2*power/(2*j+1)
        power *= z*z
    return lower, lower + 2*power/((2*n+1)*(1-z*z))


def rate(a):
    p, P = bounded_log(1+a)
    q, Q = bounded_log(1/a)
    t, T = bounded_log(F(3, 2))
    return (1+a)*p+a*q-T, (1+a)*P+a*Q-t


def thresholds():
    for k in range(2, 1025):
        for shift in range(2):
            v = crossing(k, bool(shift))
            require(2**k*comb(k+v-2+shift, v-1) < 3**k <= 2**k*comb(k+v-1+shift, v))
    require(crossing(40) == 7)
    a = F(1309867472, 10**10)
    require(rate(a)[1] < 0 < rate(a+F(1, 10**10))[0])
    print('PASS | 2046 exact and cumulative crossings. 0.1309867472 < critical ratio < 0.1309867473')


def bounds(x, scale=10**14):
    # Rational bracket on x^(9/8) from eighth powers.
    lo, hi = 0, 4*scale
    target = x**9 * scale**8
    require(hi**8 > target)
    while lo+1 < hi:
        m = (lo+hi)//2
        if m**8 <= target:
            lo = m
        else:
            hi = m
    return F(lo, scale), F(hi, scale)


def brackets():
    a, A = bounds(F(3, 2))
    c, C = bounds(F(3, 4))
    t, T = bounds(F(1, 4))
    q, Q = (a+c)/3, (A+C)/3
    require(Q+T < 1)
    return [(q, Q), (t, T), (q+t, Q+T), (q/(1-t), Q/(1-T)),
            (t/(1-q), T/(1-Q)), (q/(1-q-t), Q/(1-Q-T))]


def weights():
    for s in (0, 1, 2, 3):
        q = (F(3, 2)**s + F(3, 4)**s)/3
        t = F(1, 4)**s
        for n in range(1, 41):
            mass = F(0)
            for k in range(1, n+1):
                v = n-k
                subtotal = sum(comb(k, c)*F(3**k, 2**(k+c+2*v))**s for c in range(k+1))
                cell = comb(n-1, v)*subtotal/3**k
                require(cell == comb(n-1, v)*q**k*t**v)
                mass += cell
            require(mass == q*(q+t)**(n-1))
            require((mass == q) == (n == 1 or s in (1, 2)))
    for (lo, hi), value in zip(brackets(), [767164410, 210224103, 977388514,
                                             971369744, 902886470, 33928084700]):
        require(value <= 10**9*lo <= 10**9*hi < value+1)
    print('PASS | 3280 inverse multiplier cells, 160 length sums and six rational brackets at 9/8')


if __name__ == '__main__':
    phase_counts()
    one_wait()
    thresholds()
    weights()
