"""CH25 IV. Finite checks for exponential prime families and k-tuples.

All moments below use a specified finite phase space. A translated survivor
need not be a prime. Only the physical rows are compared to a prime sieve.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH25 exponential check failed")


def sieve(n):
    flags = bytearray(b'\x01')*(n+1)
    flags[:2] = b'\x00\x00'
    for k in range(2, isqrt(n)+1):
        if flags[k]:
            flags[k*k::k] = bytes((n-k*k)//k+1)
    return flags


def primes(z):
    return [q for q, yes in enumerate(sieve(z)) if yes]


def order(a, q):
    check(gcd(a, q) == 1)
    return next(i for i in range(1, q+1) if pow(a, i, q) == 1)


def sierpinski():
    k = 271129
    cover = [(3, 2, 1), (5, 4, 0), (7, 3, 2), (13, 12, 6), (17, 8, 6), (241, 24, 10)]
    M = 2*prod(q for q, m, r in cover)
    T = lcm(*(m for q, m, r in cover))
    check((M, T, gcd(k, M)) == (11184810, 24, 1))
    for q, m, r in cover:
        check(sieve(q)[q] and order(2, q) == m and q < 2*k+1)
        check([n for n in range(m) if (k*2**n+1) % q == 0] == [r])
    check(Counter(sum(n % m == r for q, m, r in cover) for n in range(T)) ==
          {1: 16, 2: 8})
    for j in range(3):
        c = k+j*M
        prime = all(c % d for d in range(2, isqrt(c)+1))
        check(prime == (j != 1))
        for n in range(1, T+1):
            N = c*2**n+1
            marked = {q for q, m, r in cover if n % m == r}
            check(marked and marked == {q for q, m, r in cover if N % q == 0 and q < N})
    return T


def proth(flags):
    hist = [{1: 1}, {1: 2, 2: 1}, {0: 2, 1: 30, 2: 57, 3: 16},
            {0: 14, 1: 510, 2: 3321, 3: 6424, 4: 4074, 5: 672}]
    counts = [1, 2, 1, 3, 4, 8, 18, 23, 44, 73, 142, 277]
    trials = 0
    for n, expected in enumerate(counts, 1):
        z = 2**n
        qs = primes(z)[1:]
        P = prod(qs)
        row = [(2*j+1)*z+1 for j in range(z//2)]
        check(all(z < N < z*z and N % 2 for N in row))
        hits = [N for N in row if gcd(N, P) == 1]
        check(hits == [N for N in row if flags[N]] and len(hits) == expected)
        trials += len(row)
        if n <= 4:
            for q in qs:
                root = (-(z+1)*pow(2*z, -1, q)) % q
                check([j for j in range(q) if ((2*j+1)*z+1) % q == 0] == [root])
            law = [sum(gcd(N+2*z*t, P) == 1 for N in row) for t in range(P)]
            check(Counter(law) == hist[n-1] and law[0] == expected)
            check(sum(law) == len(row)*prod(q-1 for q in qs))
    return sum(counts), trials


def mobius(d):
    factors = [q for q in primes(d) if d % q == 0]
    return (-1)**len(factors) if prod(factors) == d else 0


def factors(n, trial):
    """Distinct prime factors. The trial list covers all primes through sqrt(n)."""
    out = []
    for q in trial:
        if q*q > n:
            break
        if n % q == 0:
            out.append(q)
            while n % q == 0:
                n //= q
    if n > 1:
        out.append(n)
    return out


def moments(X, row):
    """Exact common-shift second moment and the squarefree divisor expansion."""
    trial = primes(X)
    qs = trial[2:]
    P = prod(qs)
    H = len(row)
    values = [v for a, b, v in row]
    V = F(prod(q-1 for q in qs), P)
    mu = H*V
    second = H*prod(q-1 for q in qs)
    weights = {1: F(1)}
    collisions = Counter()
    full_sum = truncated = F(0)
    for v, w in combinations(values, 2):
        delta = abs(v-w)
        check(0 < delta < X*X)
        second += 2*prod(q-len({v % q, w % q}) for q in qs)
        axes = [q for q in factors(delta, trial) if q > 3]
        A = prod(F(q-1, q-2) for q in axes)
        full_sum += 2*A
        truncated += 2*prod(F(q-1, q-2) for q in axes if q <= X)
        divisors = [1]
        for q in axes:
            divisors += [d*q for d in divisors]
        for d in divisors:
            if d not in weights:
                weights[d] = F(1, prod(q-2 for q in axes if d % q == 0))
            collisions[d] += 2
        check(sum(weights[d] for d in divisors) == A)
    second = F(second, P)
    C = prod(1-F(1, (q-1)**2) for q in qs)
    check(second == mu+V**2*C*truncated)
    check(mu**2 <= second and truncated <= full_sum)
    check(full_sum == sum(count*weights[d] for d, count in collisions.items()))
    check(truncated == sum(count*weights[d] for d, count in collisions.items() if P % d == 0))

    # Check only d with a nonzero pair contribution. In a fixed b-row any
    # one value modulo d determines the a-coordinate modulo ord_d(2).
    widths = Counter(b for a, b, v in row)
    weighted_order = F(0)
    for d, count in collisions.items():
        # Reduce phi(d) by prime factors, including primes of d above X.
        order_d = prod(q-1 for q in factors(d, trial))
        for p in factors(order_d, trial):
            while order_d % p == 0 and pow(2, order_d//p, d) == 1:
                order_d //= p
        if d > 1:
            check(pow(2, order_d, d) == 1)
            check(all(pow(2, order_d//p, d) != 1 for p in factors(order_d, trial)))
        weighted_order += weights[d]/order_d
        classes = {}
        for a, b, v in row:
            key = b, v % d
            check(classes.setdefault(key, a % order_d) == a % order_d)
        direct = Counter(v % d for v in values)
        check(count == sum(k*(k-1) for k in direct.values()))
        cap = sum((h+order_d-1)//order_d for h in widths.values())
        check(count+H <= H*cap and cap <= F(H, order_d)+len(widths))
    check(full_sum/H**2 <= weighted_order+F(len(widths)-1, H)*sum(weights.values()))
    if X == 10:
        check(C == F(175, 192) and truncated/H**2 == F(449, 480))
        check(full_sum/H**2 == F(2477, 2640))
        check((V, mu, second) == (F(24, 35), F(192, 35), F(218, 7)))
        check(mu**2/second == F(18432, 19075))
        shift_laws(values, qs, mu, second)
    return second/mu**2


def shift_laws(values, qs, mu, second):
    P = prod(qs)
    additive = [sum(gcd(v+1+6*t, P) == 1 for v in values) for t in range(P)]
    check(Counter(additive) == {3: 1, 4: 3, 5: 16, 6: 9, 7: 5, 8: 1})
    check(sum(additive) == P*mu and sum(s*s for s in additive) == P*second)
    L, R = [lcm(*(order(base, q) for q in qs)) for base in (2, 3)]
    check((L, R) == (12, 12))
    exponent = [sum(gcd(v*2**i*3**j+1, P) == 1 for v in values)
                for i, j in product(range(L), range(R))]
    check(Counter(exponent) == {3: 6, 4: 18, 5: 90, 6: 30})
    check(F(sum(exponent), L*R) == 5 and F(sum(s*s for s in exponent), L*R) == F(51, 2))
    check(additive[0] == exponent[0] == 5)


def pierpont(flags):
    examples = [(10, 8, 8, 5, 2), (30, 19, 18, 10, 3),
                (100, 36, 32, 14, 4), (1000, 86, 75, 23, 6)]
    hits = kept = trials = 0
    for X, H, retained, count, thin in examples:
        bound = (X*X).bit_length()
        row = [(a, b, 2**a*3**b) for a, b in product(range(1, bound), repeat=2)
               if X < 2**a*3**b < X*X]
        check(len(row) == len({v for a, b, v in row}) == H)
        check(sum(v < 2*X for a, b, v in row) == thin)
        P = prod(primes(X)[2:])
        keep = []
        direct = []
        for a, b, v in row:
            check(gcd(v+1, 6) == 1 and (gcd(v+1, P) == 1) == bool(flags[v+1]))
            if flags[v+1]:
                direct.append(v+1)
            g = gcd(a, b)
            odd = g//(g & -g)
            if odd == 1:
                keep.append((a, b, v))
            else:
                root = 2**(a//odd)*3**(b//odd)
                check(root**odd == v and 1 < root+1 < v+1 and (v+1) % (root+1) == 0)
        inverted = sum(mobius(d)*sum(a % d == b % d == 0 for a, b, v in row)
                       for d in range(1, bound, 2))
        check(len(keep) == inverted == retained)
        check(direct == [v+1 for a, b, v in keep if flags[v+1]] and len(direct) == count)
        if X == 10:
            check(sorted(direct) == [13, 19, 37, 73, 97])
        for region in (row, keep):
            check(1 < moments(X, region) < F(11, 10))
        hits += count
        kept += retained
        trials += H
    return hits, kept, trials


def windows(word, H):
    P = len(word)
    whole, r = divmod(H, P)
    prefix = [0]
    for x in word+word[:r]:
        prefix.append(prefix[-1]+x)
    return [whole*prefix[P]+prefix[a+r]-prefix[a] for a in range(P)]


def tuples(flags):
    """Fixed offsets share one shift. Free ordered coordinates allow repeats."""
    tests = 0
    for q in primes(13):
        for k in range(1, 5):
            # Anchor the first offset at zero, average over the other offsets.
            passing = sum(q-len({0, *t}) for t in product(range(q), repeat=k-1))
            check(passing == (q-1)**k)
    for z in range(3, 14):
        qs = primes(z)
        P = prod(qs)
        I = range(z+1, z*z+1)
        H = len(I)
        V = F(prod(q-1 for q in qs), P)
        hits = [n for n in I if flags[n]]
        unit = [gcd(n, P) == 1 for n in range(P)]
        free = windows(unit, H)
        check([n for n in I if unit[n % P]] == hits)
        check(sum(free) == P*H*V)
        offsets = (0, 2, 6)
        density = prod(F(q-len({h % q for h in offsets}), q) for q in qs)
        word = [all(unit[(n+h) % P] for h in offsets) for n in range(P)]
        fixed = windows(word, H-6)
        starts = [n for n in I if n+6 <= z*z and all(flags[n+h] for h in offsets)]
        check(len(starts) == fixed[(z+1) % P] and sum(fixed) == P*(H-6)*density)
        if z == 7:
            check(starts == [11, 17, 41] and density == F(4, 105))
            check(Counter(fixed) == {0: 24, 1: 90, 2: 90, 3: 6})
            check(F(sum(s*s for s in free), P) == F(9724, 105))
        if z == 13:
            check(starts == [17, 41, 101, 107] and density == F(64, 3003))
            check(Counter(fixed) == {0: 270, 1: 1602, 2: 6006, 3: 9786,
                                     4: 9078, 5: 3012, 6: 276})
            check(len(hits) == 33 and H*V == F(2304, 77))
            check(F(sum(s*s for s in free), P) == F(2693072, 3003))
        # Convolve independent copies of the one-coordinate phase histogram.
        one = Counter(free)
        law = Counter({1: 1})
        for k in range(1, 5):
            extended = Counter()
            for u, c in law.items():
                for v, d in one.items():
                    extended[u*v] += c*d
            law = extended
            check(sum(law.values()) == P**k)
            mean = F(sum(s*c for s, c in law.items()), P**k)
            check(mean == (H*V)**k)
            count = len(hits)**k
            if z <= 5:
                check(count == sum(all(flags[x] for x in t) for t in product(I, repeat=k)))
            check(count/mean == (len(hits)/(H*V))**k)
            tests += 1
    return tests


if __name__ == '__main__':
    flags = sieve(2**24)
    period = sierpinski()
    ph, pn = proth(flags)
    hits, retained, total = pierpont(flags)
    tests = tuples(flags)
    print(f'PASS CH25 IV | {period} covering classes, {ph}/{pn} Proth, '
          f'{hits}/{total} Pierpont ({retained} retained), 8 moment checks, '
          f'11 constellation laws, {tests} ordered tuple tests')
