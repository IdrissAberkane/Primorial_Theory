"""CH25 II. Integer and rational tests for paired prime windows.

All starts in a translated row share one shift. The test corpus is finite.
No analytic estimate or prime conjecture is inferred from these counts.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH25 paired-window check failed")


def sieve(n):
    flags = bytearray(b'\x01')*(n+1)
    flags[:2] = b'\x00\x00'
    for k in range(2, isqrt(n)+1):
        if flags[k]:
            flags[k*k::k] = bytes((n-k*k)//k+1)
    return flags


def primes(z):
    return [q for q, yes in enumerate(sieve(z)) if yes]


def windows(word, H):
    """Cyclic counts at every start, allowing H=0 and repeated periods."""
    P = len(word)
    k, r = divmod(H, P)
    prefix = [0]
    for x in word+word[:r]:
        prefix.append(prefix[-1]+x)
    base = k*prefix[P]
    return [base+prefix[x+r]-prefix[x] for x in range(P)]


def goldbach():
    isprime = sieve(4000)
    pairs = 0
    core_sum = edge_sum = 0
    reference = F(0)
    for b in range(2, 2001):
        z = isqrt(2*b-1)+1
        check((z-1)**2 < 2*b <= z*z and z <= b)
        H = b-z
        qs = primes(z)
        P = prod(qs)
        core = {d for d in range(H) if gcd(b*b-d*d, P) == 1}
        edges = {b-q for q in qs if q <= b and isprime[2*b-q]}
        direct = {b-p for p in range(2, b+1) if isprime[p] and isprime[2*b-p]}
        check(not (core & edges) and core | edges == direct)
        check((0 in direct) == bool(isprime[b]))
        V = prod(F(q-len({b % q, -b % q}), q) for q in qs)
        twin = prod(F(q-len({0, -2 % q}), q) for q in qs)
        boost = prod(F(q-1, q-2) for q in qs if q > 2 and b % q == 0)
        check(V == twin*boost)
        if b <= 1000:
            core_sum += len(core)
            edge_sum += len(edges)
            reference += H*V
            # Independently list odd square-free divisors with all primes <= z.
            expanded = F(0)
            for d in range(1, b+1, 2):
                if b % d:
                    continue
                factors = [q for q in qs if d % q == 0]
                if prod(factors) == d:
                    expanded += F(1, prod(q-2 for q in factors))
            check(boost == expanded)
        if b == 2:
            check(H == 0 and not core and edges == {0})
        if b == 4:
            check(H == 1 and not core and edges == {1})
        if b == 15:
            check((z, H, P, core, edges) == (6, 9, 30, {2, 4, 8}, set()))
            check(V == F(4, 15) and H*V == F(12, 5))
            law = windows([gcd(b*b-d*d, P) == 1 for d in range(P)], H)
            check(Counter(law) == {1: 2, 2: 15, 3: 12, 4: 1})
        pairs += b-1

    # Count unordered pairs once, allowing p=q. No midpoint loop or sieve row.
    qs = primes(2000)
    core_count = edge_count = 0
    for i, p in enumerate(qs):
        for q in qs[i:]:
            if p+q > 2000:
                break
            if (p+q) % 2:
                continue
            if (p-1)**2 >= p+q:  # exactly p > ceil(sqrt(p+q))
                core_count += 1
            else:
                edge_count += 1
    check((core_sum, edge_sum) == (core_count, edge_count) == (23942, 2609))
    check(reference == F(282070353965961295921, 13082761331670030))
    ratio = (core_sum+edge_sum)/reference
    check(F(1231467, 10**6) < ratio < F(1231468, 10**6))

    # Uniform barycentres with the same cutoff for every b, including b = 0.
    # Average the densities, then count the passing (b,d) directly for P<=210.
    for z in (2, 3, 5, 7, 11, 13):
        qs = primes(z)
        P = prod(qs)
        count = sum(prod(q-len({b % q, -b % q}) for q in qs) for b in range(P))
        check(F(count, P*P) == 2*prod(F(q-1, q)**2 for q in qs))
        if P <= 210:
            check(count == sum(gcd(b*b-d*d, P) == 1
                               for b in range(P) for d in range(P)))
    return pairs


def sophie():
    limit = 80
    isprime = sieve(limit**2)
    trials = 0
    for z in range(3, limit+1):
        top = (z*z-1)//2
        qs = primes(z)
        P = prod(qs)
        for n in range(z+1, top+1):
            check((gcd(n*(2*n+1), P) == 1) == bool(isprime[n] and isprime[2*n+1]))
            trials += 1
        if z == 7:
            check([n for n in range(8, top+1) if gcd(n*(2*n+1), P) == 1] == [11, 23])
    # Each sufficiently large successful n is in the physical row z=n-1.
    for n in range(5, limit+2):
        z = n-1
        check(z < n <= (z*z-1)//2)
        check((gcd(n*(2*n+1), prod(primes(z))) == 1)
              == bool(isprime[n] and isprime[2*n+1]))

    for z in (2, 3, 5, 7, 11, 13):
        qs = primes(z)
        P = prod(qs)
        v = 4+P//2
        twin = [gcd(n*(n+2), P) == 1 for n in range(P)]
        germain = [gcd(n*(2*n+1), P) == 1 for n in range(P)]
        check(gcd(v, P) == 1 and all(v % q == 4 % q for q in qs if q > 2))
        check(germain == [twin[v*n % P] for n in range(P)])
        check(sum(germain) == sum(twin) == prod(q-len({0, -2 % q}) for q in qs))
        if z == 7:
            check([n for n in range(P) if germain[n]]
                  == [11, 23, 29, 41, 53, 71, 83, 89, 113, 131, 149, 173, 179, 191, 209])
            laws = [(Counter(windows(germain, H)), Counter(windows(twin, H)))
                    for H in range(1, 41)]
            check(all(a == b for a, b in laws[:12]))
            check(laws[12][0][0] == 42 and laws[12][1][0] == 44)
            check(laws[16] == ({0: 18, 1: 129, 2: 63}, {0: 28, 1: 109, 2: 73}))
            check(windows(germain, 17) ==
                  [sum(twin[(x*v+j*v) % P] for j in range(17)) for x in range(P)])
    return trials


def ie_count(h, qs):
    # A bad interior event is an additional surviving position.
    total = 0
    for mask in range(1 << (h-1)):
        positions = [0, h]+[j for j in range(1, h) if mask & (1 << (j-1))]
        count = prod(q-len({j % q for j in positions}) for q in qs)
        total += (-1)**(len(positions)-2)*count
    return total


def all_gaps():
    """Compare the full gap test with the subset blocked by an earlier cutoff."""
    phases = 0
    flags = sieve(13**2)
    for h in (2, 4, 6, 8):
        earlier = []
        for z in (2, 3, 5, 7, 11, 13):
            qs = primes(z)
            P = prod(qs)
            unit = [gcd(n, P) == 1 for n in range(P)]
            endpoints = [u and unit[(x+h) % P] for x, u in enumerate(unit)]
            check(sum(endpoints) == prod(q-len({0, -h % q}) for q in qs))
            gap = [passed and not any(unit[(x+j) % P] for j in range(1, h))
                   for x, passed in enumerate(endpoints)]
            check(sum(gap) == ie_count(h, qs))
            for n in range(z+1, z*z-h+1):
                check(gap[n % P] == bool(flags[n] and flags[n+h]
                                        and not any(flags[n+1:n+h])))
            if h == 6 and z == 11:
                triples = [{x for x in range(P) if endpoints[x] and unit[(x+j) % P]}
                           for j in (2, 4)]
                check(not triples[0] & triples[1])
                check((sum(endpoints), *map(len, triples), sum(gap)) == (270, 64, 64, 142))
            for B, prior in earlier:
                blocked = [ok and prior[x % len(prior)] for x, ok in enumerate(endpoints)]
                factor = prod(q-len({0, -h % q}) for q in qs if q > B)
                check(sum(blocked) == sum(prior)*factor)
                for H in (1, 6, 17, max(0, z*z-z-h)):
                    lower, full = windows(blocked, H), windows(gap, H)
                    check(sum(lower) == H*sum(prior)*factor)
                    check(all(a <= b for a, b in zip(lower, full)))
                    phases += P
            earlier.append((z, gap))
    return phases


def construct_lane(h):
    # One distinct blocking prime per interior, then two free primes.
    chosen = [q for q in primes(50) if q > h][:h+1]
    walls, s, t = chosen[:-2], chosen[-2], chosen[-1]
    W = prod(primes(t))//(s*t)
    residues = {q: -j % q for j, q in enumerate(walls, 1)}
    for q in primes(h):
        residues[q] = next(k for k in range(q) if k*(k+h) % q)
    check(prod(residues) == W)
    c = sum(r*(W//q)*pow(W//q, -1, q) for q, r in residues.items()) % W
    check(gcd(c*(c+h), W) == 1 and all(c % q == r for q, r in residues.items()))
    return c, W, walls, s, t


def lane_cutoff(h, c, W, walls, s, t, z):
    check(z >= max(s, t) and len(walls) == h-1)
    lo, hi = (z-c)//W+1, (z*z-h-c)//W
    H = hi-lo+1
    check(c+W*(lo-1) <= z < c+W*lo)
    check(c+W*hi <= z*z-h < c+W*(hi+1))
    check(abs(H*W-(z*z-z-h)) < W)
    qs = primes(z)
    active = [q for q in qs if W % q]
    check(active[:2] == [s, t])

    def prime(n):
        for q in qs:
            if q*q > n:
                return True
            if n % q == 0:
                return False
        return True  # n <= z^2 and all primes through z have been tested

    hits = []
    for k in range(lo, hi+1):
        n = c+W*k
        check(z < n <= z*z-h and gcd(n*(n+h), W) == 1)
        for j, r in enumerate(walls, 1):
            check(W % r == 0 and (n+j) % r == 0 and r < n+j)
        passed = all((n*(n+h)) % q for q in active)
        check(passed == (prime(n) and prime(n+h) and not any(prime(n+j) for j in range(1, h))))
        if passed:
            hits.append(k)
    if z <= 500:
        active_V = prod(F(q-len({0, -h % q}), q) for q in active)
        check(active_V == prod(F(q-2, q) for q in active))
        if z == 17:
            check(H == 1 and H*active_V == F(165, 221))
        if z == 100:
            check(H == 4 and F(131060, 100000) < H*active_V < F(131061, 100000))
        if z == 500:
            check(H == 108 and F(195979, 10000) < H*active_V < F(195980, 10000))
    return hits


def lanes():
    cases = 0
    for h in (2, 4, 6, 8):
        c, W, walls, s, t = construct_lane(h)
        # Compare actual counts on the two freed axes with their product law.
        check(sum(gcd((c+W*k)*(c+W*k+h), s*t) == 1 for k in range(s*t)) == (s-2)*(t-2))
        lane_cutoff(h, c, W, walls, s, t, max(t, isqrt(9*W+h)+1))
        cases += 1
    W = prod(primes(17))//(13*17)
    check(W == 2310)
    def special(z):
        return lane_cutoff(6, 73, W, [2, 5, 2, 7, 2], 13, 17, z)
    check(special(17) == [0] and special(100) == [1])
    hits = special(500)
    check(hits == [1, 12, 13, 19, 20, 26, 35, 47, 51, 52, 53,
                   57, 58, 61, 66, 69, 70, 72, 77, 84, 95])
    check(sum(k <= 100 for k in hits) == 21)
    return cases+3


if __name__ == '__main__':
    print(f'PASS CH25 II | {goldbach()} Goldbach candidates, {sophie()} Sophie candidates, '
          f'{all_gaps()} blocked phase comparisons, {lanes()} lane rows')
