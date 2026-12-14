"""CH25 VI. Prime lanes, physical witnesses and one common translation.

Small probabilities are counted exactly. The CRT checks concern the specified
finite laws, never the distribution of an infinite sequence of prime values.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH25 witness check failed")


def sieve(n):
    flags = bytearray([1])*(n+1)
    flags[:2] = bytes(2)
    for k in range(2, isqrt(n)+1):
        if flags[k]:
            flags[k*k::k] = bytes((n-k*k)//k+1)
    return [q for q, yes in enumerate(flags) if yes]


def factors(n, primes):
    """Return all prime factors with multiplicity, including the final cofactor."""
    check(1 <= n and n < primes[-1]**2)
    out = []
    for q in primes:
        if q*q > n:
            break
        while n % q == 0:
            out.append(q)
            n //= q
    if n > 1:
        out.append(n)
    return out


def fibonacci(n):
    f = [0, 1]
    while len(f) <= n:
        f.append(f[-1]+f[-2])
    return f


def physical_sequences(primes, f):
    # All small indices, including the lone composite Fibonacci prime index.
    limits = {'M': 41, 'F': 59}
    rows = {'M': [(1 << n)-1 for n in range(42)], 'F': f[:60]}
    check(rows['M'][:6] == [0, 1, 3, 7, 15, 31])
    check(rows['F'][:6] == [0, 1, 1, 2, 3, 5])
    for name, a in rows.items():
        check(all(gcd(x, y) == a[gcd(i, j)] for i, x in enumerate(a)
                  for j, y in enumerate(a)))
        for n in range(1, limits[name]+1):
            ds = factors(a[n], primes)
            check(prod(ds) == a[n])
            check(len(ds) != 1 or n in primes or (name, n) == ('F', 4))
        for q in (2, 3, 5):
            hits = [n for n, x in enumerate(a) if n and x % q == 0]
            check(hits == ([] if not hits else list(range(hits[0], len(a), hits[0]))))
    # A rare unequal pair of Fibonacci floors. No trial list is materialized.
    root = isqrt(f[211])
    check(root % 422 == 0 and (root+1)//422 == 17706841277407300265)
    check((root+1)//422 - (root-1)//422 == 1)
    return rows


def lane(name, p, q):
    return q % (2*p) in ((1,) if name == 'M' else (1, 2*p-1))


def filtered(name, p, q):
    if not lane(name, p, q):
        return False
    if name == 'M':
        return q % 8 in (1, 7)
    return q % 4 == 1 and q % 5 != 0 and ((q % 5 in (1, 4)) == (q % (2*p) == 1))


def check_divisor(name, p, q, seq):
    check(q > 5 and q != p and filtered(name, p, q))
    check(next(n for n, u in enumerate(seq) if n and u % q == 0) == p)
    if name == 'M':
        check(pow(2, p, q) == 1 and pow(2, (q-1)//2, q) == 1)
    else:
        check((seq[p-1]**2 + 1) % q == 0)
        sign = 1 if q % 5 in (1, 4) else -1
        check(pow(5, (q-1)//2, q) == sign % q and (q-sign) % (2*p) == 0)


def trial_menus(primes, rows):
    details = {
        ('M', 11): (2, 1, 1, {23}), ('M', 13): (3, 2, 1, set()),
        ('M', 29): (399, 99, 50, {233, 1103, 2089}),
        ('F', 19): (2, 1, 1, {37}), ('F', 31): (36, 11, 2, {557}),
        ('F', 37): (132, 34, 12, {73, 149, 2221}),
    }
    menus, supports = {}, {}
    trial_count = divisor_count = 0
    for name, a in rows.items():
        earlier = set()
        for p in (q for q in primes if 5 < q < len(a)):
            N = a[p]
            root = isqrt(N)
            slots = set()
            for sign in ((1,) if name == 'M' else (-1, 1)):
                K = (root-sign)//(2*p)
                check((2*p*K+sign)**2 <= N < (2*p*(K+1)+sign)**2)
                for k in range(1, K+1):
                    q = 2*p*k+sign
                    check(q not in slots and q*q <= N)
                    slots.add(q)
            trial_count += len(slots)
            ds = factors(N, primes)
            check(prod(ds) == N and gcd(N, 2*p) == 1)
            check(not earlier.intersection(ds))
            earlier.update(ds)
            for q in set(ds):
                check_divisor(name, p, q, a)
                divisor_count += 1
            base = {q for q in primes if q <= root and lane(name, p, q)}
            check(base == slots.intersection(primes))
            sharp = {q for q in base if filtered(name, p, q)}
            mod = (8 if name == 'M' else 20)*p
            units = [r for r in range(mod) if gcd(r, mod) == 1]
            classes = [r for r in units if filtered(name, p, r)]
            check(len(classes) == (2 if name == 'M' else 4))
            check(len(units) == 2*(p-1)*len(classes))
            check(sharp == {q for q in base if q % mod in classes})
            hits = {q for q in set(ds) if q*q <= N}
            for menu in (base, sharp):
                check({q for q in menu if N % q == 0} == hits)
                check(bool(hits) == (len(ds) > 1))
                check(all(gcd(2*p, q) == 1 for q in menu))
                # Compute the common denominator, mean numerator and hit mass.
                period = prod(menu)
                m = sum(period//q for q in menu)
                h = period-prod(q-1 for q in menu)
                check(0 <= h <= m < period and (h == 0) == (not menu))
                check(not hits or len(hits)*period-m >= period-m)
                if period <= 100000:
                    counts = [sum((N+2*p*t) % q == 0 for q in menu)
                              for t in range(period)]
                    check(sum(counts) == m and period-counts.count(0) == h)
            if (name, p) in details:
                check((len(slots), len(base), len(sharp), hits) == details[name, p])
            menus[name, p] = base, sharp
        supports[name] = earlier
    check(supports['M'] & supports['F'] == {89, 233})
    check(len(supports['M'] | supports['F']) == 35)
    check(menus['M', 11] == ({23}, {23}))
    check(menus['M', 13] == ({53, 79}, {79}))
    check(menus['F', 31][1] == {433, 557})
    check(menus['F', 37][1] == {73, 149, 1481, 1553, 1997, 2221,
                                2293, 3109, 3701, 4217, 4441, 4513})
    return menus, trial_count, divisor_count


def cofactor_targets(primes):
    def phi(n):
        for q in set(factors(n, primes)):
            n = n//q*(q-1)
        return n

    for p, expected in {
        11: (82677, 45360, {23: (4, 4, 89, 89)}, {67, 89}, 1, 22680),
        13: (169239819, 87816960, {53: (17, 5, 443, 2573722685),
                                    79: (9, 3, 235, 4121739493)},
             {131, 157, 209, 235}, 0, 10977120),
    }.items():
        W, size, branches, cofactors, hits, den = expected
        h, N, D = 2*p, (1 << p)-1, 21
        T = (N-1)//h
        axes = [q for q in primes if q < p]
        check(W == prod((1 << q)-1 for q in axes))
        check(all(N % ((1 << q)-1) == (1 << (p % q))-1 for q in axes))
        check(gcd(N, W) == 1 and W % D == 0)
        L = lcm(h, W)
        check(L**2 > N**3 and phi(L)//phi(h) == size)
        A = {a for a in range(h+1, isqrt(N)+1, h) if gcd(a, W) == 1}
        C = {c for c in range(h+1, N//(h+1)+1, h) if c*c >= N and gcd(c, W) == 1}
        check(A == set(branches) and C == cofactors)
        targets = {a*c % L for a, c in product(A, C)}
        check(len(targets) == len(A)*len(C) and len(targets)*den == size)
        check((N in targets) == bool(hits))
        for k in range(1, (isqrt(N)-1)//h+1):
            a = 1+h*k
            if gcd(a, D) != 1:
                check(a not in A and N % a)
                continue
            j = next(i for i in range(k, k+D) if (a*(1+h*i)-N) % D == 0)
            ceiling = (T-k)//a
            c = N*pow(a, -1, L) % L
            check((j, ceiling, 1+h*j, c) == branches[a])
            check((j <= ceiling) == (a*c == N) == (N % a == 0))
            check(a*c == N+L*((-N*pow(L, -1, a)) % a))


def phases(N, step, menu):
    return {q: (-N*pow(step, -1, q)) % q for q in menu}


def two_rows(left, right, avoid=None):
    """Count by CRT. Two occupied rows fail to match only on one shared prime."""
    avoid = avoid or {}
    union = set(left) | set(right)
    size = {q: q-len(avoid.get(q, ())) for q in union}
    check(all(0 < size[q] <= q and 0 not in avoid.get(q, ()) for q in union))
    A, B = [{q: r for q, r in row.items() if r not in avoid.get(q, ())}
            for row in (left, right)]
    degree = {q: len({row[q] for row in (A, B) if q in row}) for q in union}
    total = prod(size.values())
    empty = prod(size[q]-degree[q] for q in union)
    miss = [prod(size[q]-(q in row) for q in union) for row in (A, B)]
    both = total-sum(miss)+empty
    blocked = sum(prod(size[d]-degree[d] for d in union if d != q)
                  for q in set(A) & set(B) if A[q] == B[q])
    distinct = both-blocked
    injections = sum(total//(size[q]*size[r]) for q, r in product(A, B) if q != r)
    check(0 <= distinct <= injections <=
          total*prod(sum(F(1, size[q]) for q in row) for row in (A, B)))
    if prod(union) < 3000000:
        # Independent direct scan on a single period. Excluded phases stay excluded.
        excluded = set()
        for q in avoid:
            for r in avoid[q]:
                excluded.update(range(r, prod(union), q))
        check(prod(union)-len(excluded) == total)
        sets = [{q: set(range(r, prod(union), q)) for q, r in row.items()}
                for row in (left, right)]
        hit = set().union(*sets[0].values()) & set().union(*sets[1].values())
        match = set().union(*(s & t for q, s in sets[0].items()
                              for r, t in sets[1].items() if q != r))
        check((len(hit-excluded), len(match-excluded)) == (both, distinct))
    return total, both, distinct, injections


def split_tests(rows, menus):
    for name, i, j, sharp, q, a, b in [
        ('F', 29, 43, 0, 173, 127, 66), ('M', 23, 31, 0, 1427, 326, 761),
        ('F', 41, 47, 1, 3853, 3508, 1382),
    ]:
        A = phases(rows[name][i], 2*i, menus[name, i][sharp])
        B = phases(rows[name][j], 2*j, menus[name, j][sharp])
        check(set(A) & set(B) == {q} and (A[q], B[q]) == (a, b) and a != b)
        total, both, distinct, _ = two_rows(A, B)
        U, V = [F(prod(r-1 for r in row if r != q), prod(r for r in row if r != q))
                for row in (A, B)]
        independent = (1-U*F(q-1, q))*(1-V*F(q-1, q))
        check(both == distinct and independent-F(both, total) == U*V/q**2)

    f = rows['F']
    A = phases(f[29], 58, (59, 173))
    B = phases(f[43], 86, (173, 257))
    check(A == {59: 44, 173: 127} and B == {173: 66, 257: 168})
    check(two_rows(A, B) == (2623199, 487, 487, 489))
    avoid = {59: {phases(f[43], 86, [59])[59]}, 257: {phases(f[29], 58, [257])[257]}}
    check(avoid == {59: {8}, 257: {160}})
    check(two_rows(A, B, avoid) == (2568704, 485, 485, 487))
    C = phases(f[41], 82, (2789, 3853))
    D = phases(f[47], 94, (3853, 941))
    check(C == {2789: 0, 3853: 3508} and D == {3853: 1382, 941: 450})
    check(two_rows(C, D) == (2789*3853*941, 7581, 7581, 7583))
    # A noncandidate may divide the stride. It excludes nothing here.
    check(37 in menus['F', 19][0] and 37 not in menus['F', 37][0])
    check(all((f[37]+74*t) % 37 for t in range(37)))


def aligned_tests():
    for k in (1, 2):
        check(all(gcd(i**k, j**k) == gcd(i, j)**k for i, j in product(range(64), repeat=2)))
    indices = [5, 7, 11, 13, 17]
    rows = {p: phases(p*p, 1, [p, 3]) for p in indices}
    check(all(rows[p] == {p: 0, 3: 2} for p in indices))
    check(two_rows(rows[5], rows[7]) == (105, 37, 13, 15))
    check(F(37, 105) > (F(1, 5)+F(1, 3))*(F(1, 7)+F(1, 3)))
    count = 0
    for length in range(1, len(indices)+1):
        for ps in combinations(indices, length):
            P = prod(ps)
            hit = match = 0
            for t in range(3*P):
                witnesses = [{q for q in (3, p) if (p*p+t) % q == 0} for p in ps]
                if all(witnesses):
                    hit += 1
                    match += any(len(set(choice)) == length for choice in product(*witnesses))
            check(hit == P+2 and match == 3+sum(p-1 for p in ps))
            count += 1
    return count


def prescribed_patterns(primes):
    """Use one separate prime per divisor. Vary only the three marked exponents."""
    marked = {3: 73, 5: 41, 7: 113}
    check(all(q in primes and q % (8*p) == 1 for p, q in marked.items()))
    supply = (q for q in primes if q not in marked.values())
    base = {d: marked[d] if d in marked else next(supply) for d in range(2, 65)}
    check(len(set(base.values())) == len(base))
    for powers in product((1, 2), repeat=3):
        exponents = dict(zip(marked, powers))
        b = {d: q**exponents.get(d, 1) for d, q in base.items()}
        V = [0]+[prod(b[d] for d in b if n % d == 0) for n in range(1, 65)]
        check(V[1] == 1 and all(gcd(V[m], V[n]) == V[gcd(m, n)]
                                for m, n in product(range(65), repeat=2)))
        check(all((V[p] in primes) == (e == 1) for p, e in exponents.items()))
        check(all(V[n] > b[n] for n in b if n not in primes))
        if powers == (2, 1, 2):
            check((V[3], V[5], V[7]) == (73**2, 41, 113**2))


if __name__ == '__main__':
    primes = sieve(1500000)
    rows = physical_sequences(primes, fibonacci(211))
    menus, trial_count, divisor_count = trial_menus(primes, rows)
    cofactor_targets(primes)
    split_tests(rows, menus)
    aligned = aligned_tests()
    prescribed_patterns(primes)
    print('PASS CH25 VI |', len(menus), 'rows,', trial_count, 'trial slots,',
          divisor_count, 'row-prime incidences, two cofactor targets')
    print('PASS CH25 VI | three complete split pairs, 487 and 485 matches,',
          aligned, 'aligned blocks, eight prescribed prime patterns')
