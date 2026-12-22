"""Independent checks for CH18. Python standard library only. No file I/O.

Run with python3 -B ch18.py. Arithmetic is exact except the final trigonometric
comparison, which explicitly uses a numerical tolerance.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm, pi, prod, sin
from cmath import exp


def primes(x):
    return [q for q in range(2, x+1) if all(q % d for d in range(2, isqrt(q)+1))]


def scalar_void():
    # Exhaust all deficit choices on the denominator grid, independently of
    # the proposed optimizing walk. The extremal witness lies on that grid.
    tests = 0
    for m in range(1, 6):
        for bits in product(range(2), repeat=m):
            for den in range(2, 6):
                for num in range(1, den):
                    low = max([0] + [(j-i)*num - (j-i-sum(bits[i:j]))*den
                                     for i in range(m) for j in range(i+1, m+1)])
                    def price(increments):
                        p = [0]
                        for step in increments:
                            p.append(p[-1] + step)
                        return max(p)-min(p)
                    choices = [[num] if t else range(num-den, num+1) for t in bits]
                    assert low == min(map(price, product(*choices)))
                    tests += 1
    print("PASS scalar void optima", tests)


def moebius_phi(n):
    mu, phi = 1, n
    for p in primes(n):
        if n % p == 0:
            mu = -mu if n % (p*p) else 0
            phi = phi // p * (p-1)
    return mu, phi


def quadratic_sieve():
    # Use small cutoffs directly. Check both the quadratic coefficient and
    # the complete finite inequality, with the full rounding allowance.
    checks = progressions = 0
    for D in (1, 3, 5, 11, 17, 26, 40):
        arith = {d: moebius_phi(d) for d in range(1, D+1)}
        for b in range(1, 18):
            ds = [d for d in arith if arith[d][0] and gcd(d, b) == 1]
            G = sum(F(1, arith[d][1]) for d in ds)
            assert G >= F(moebius_phi(b)[1], b)*sum(F(1, i) for i in arith)
            y = {r: F(*arith[r])/G for r in ds}
            la = {d: d*sum(arith[r//d][0]*y[r] for r in ds if r % d == 0)
                  for d in ds}
            assert la[1] == 1 and all(abs(la[d]) <= d for d in ds)
            assert all(y[r] == sum(la[d]/d for d in ds if d % r == 0)
                       for r in ds)
            assert sum(la[d]*la[e]/lcm(d, e) for d in ds for e in ds) == 1/G
            checks += 1
            ps = set(primes(205))
            for v in range(b):
                if gcd(v, b) != 1:
                    continue
                js = [n for n in range(92, 206) if n % b == v]
                bound = sum(sum(la[d] for d in ds if n % d == 0)**2 for n in js)
                assert len(ps.intersection(js)) <= bound
                assert abs(bound - F(114, b)/G) <= sum(map(abs, la.values()))**2
                progressions += 1
    print("PASS quadratic sieve weights and progressions", checks, progressions)


def angle_trace(hist):
    total = sum(hist.values())
    run = 0
    vals = [0]
    for x, amount in sorted(hist.items()):
        vals.extend((run-total*x, run+amount-total*x))
        run += amount
    return max(vals)-min(vals)


def row_cap(n, strict):
    qs = primes(isqrt(n-strict))[1:]
    return max(angle_trace(Counter(F(n % q, q) for q in qs[i:j]))
               for i in range(len(qs)) for j in range(i+1, len(qs)+1))


def spin(n, q):
    r = n % q
    return (r > 0) - 2*(2*r > q)


def height(n, q):
    r = n % q
    return min(r, q-r) - (0 < 2*r < q)


def window(N, L, strict):
    b = N+L
    qs = primes(isqrt(b-1-strict))[1:]
    old = [q for q in qs if q*q+strict <= N]
    Q = qs[-1]
    T = sum(q for q in qs if q not in old)
    hist = Counter()
    direct = primitive = 0
    for q in qs:
        a = max(N, q*q+strict)
        primitive += height(b, q)-height(a, q)
        for t in range(q):
            count = (b-1-t)//q - (a-1-t)//q
            if count:
                hist[F(t, q)] += count
                direct += count*spin(t, q)
    assert direct == primitive
    M, Z = sum(hist.values()), hist[0]
    assert 2*sum(x*j for x, j in hist.items())+Z <= 2*M
    assert sum(((1-x) if x else 0)*j for x, j in hist.items()) == (
        M-Z-sum(x*j for x, j in hist.items()))
    left = 0
    upper = M
    for t, j in sorted(hist.items()):
        if t:
            upper = min(upper, M-(left+j)/t, M-(M-Z-left)/(1-t))
            left += j
    assert (upper >= 0) == (angle_trace(hist) == Z)
    assert upper < Z
    if N == L == 100:
        assert (M, Z, direct, upper) == (410-2*strict, 78-2*strict, 8,
                                          F(55-4*strict, 2))
    # In the proof via grid loss, the least bound divided by ell is at a reset.
    # Between resets its derivative is nonnegative, with either constant error.
    H = row_cap(N, strict)+row_cap(b, strict)
    cuts = {F(1, Q)} | {F(r, q) for q in old for r in range(1, q)}
    def safe(ell):
        delta = sum((q*ell % 1)/q for q in old)
        if N >= 26 and Q > 15:
            assert delta-ell*(1-ell)/4 >= ell/60
        return (L*delta - (F(T, 2)+Q*H)*ell*(1-ell) - 3*len(qs))/ell
    certificate = min(map(safe, cuts))
    assert upper >= certificate
    if N == L == 10000:
        assert H == F(32927, 6059)+F(10223, 1261)
        assert (M, Z, direct) == (291711-9*strict, 13504-9*strict, 171)
        assert upper == F(39193-54*strict, 6)
        assert certificate // 1 == 5701
        counts = {q:b-max(N,q*q+strict) for q in qs}
        W = sum(F(x,q) for q,x in counts.items())
        eps = len(qs)
        cut_weights = [(q,F(b%q,q)) for q in qs]+[(-q,F(N%q,q)) for q in old]
        def norm(t):
            c = sum(w*(min(t,x)-t*x) for w,x in cut_weights)
            return abs(c)/(t*(1-t))
        star,place = max((norm(t),t) for _,t in cut_weights if t)
        def improved(rate):
            vals=[]
            for q in qs:
                for r in range(1,q):
                    ell=F(r,q)
                    delta=sum(F(Nq*(u*r%q),u*q) for u,Nq in counts.items())
                    vals.append(((delta+Z-W-eps)/ell-rate*(1-ell),ell))
            return min(vals)
        one=improved(F(T,2)+Q*H)[0]
        two,t=improved(star)
        assert one//1==6153-13*strict
        assert certificate<=one<=two<=upper
        assert two//1 == 6447-10*strict
        if not strict:
            assert (star,place)==(F(20227,28), F(112,113))
            assert t==F(6,7)
        print("Endpoint bounds",one//1,two//1,"at",t,"norm",star,"at",place)
    return (M, Z, direct, upper, certificate)


def moving_windows():
    tests = 0
    for N in (26, 49, 100, 169, 290, 400, 512, 980, 1024, 2401):
        for L in (1, 2, N//3, N):
            for s in (0, 1):
                window(N, L, s)
                tests += 1
    for N in (100, 625, 1156, 2500):
        for s in (0, 1):
            weights = {n: (3, -1, 0, 2)[4*(n-N)//N] for n in range(N, 2*N)}
            qs = primes(isqrt(2*N-1-s))[1:]
            total = sum(c*spin(n, q) for n, c in weights.items()
                        for q in qs if q*q+s <= n)
            edges = sum((weights.get(n-1, 0)-weights.get(n, 0))*height(n, q)
                        for n in range(N, 2*N+1) for q in qs if q*q+s < n)
            assert total == edges
    print("PASS angular windows and signed-weight primitives", tests, 8)
    for s in (0, 1):
        M, Z, spin_sum, upper, cert = window(10000, 10000, s)
        print("N=L=10000 strict", s, "M Z spin", M, Z, spin_sum,
              "exact safe bound", upper, "certified floor", cert//1)


def transposition_moment():
    # Conditional expectations for every pair of swaps, enumerated on
    # injections of the relevant two, three or four positions only.
    tests = cross = 0
    for b in range(2, 7):
        for k in range(1, b):
            g = [[F(((2*i+1)*(x+2)+i) % 7-3, 3) for x in range(b)]
                 for i in range(k)]
            u = max(abs(sum(row)/b) for row in g)
            assert u <= 1
            avg = sum(prod(g[i][x] for i, x in enumerate(p))
                      for p in permutations(range(b), k))/prod(range(b-k+1, b+1))
            swaps = list(product(range(k), range(k, b)))
            m = len(swaps)
            second = F(m)
            for (i, j), (a, c) in combinations(swaps, 2):
                terms = [(i, j), (i, c)] if i == a else [
                    (i, j), (i, i), (a, c), (a, a)]
                labels = sorted({q for _, q in terms})
                assert len(set(terms)) == len(terms)
                def expectation(samples, size):
                    result = 0
                    for sample in samples:
                        values = dict(zip(labels, sample))
                        result += prod(g[t][values[q]] for t, q in terms)
                    return result/size
                r = len(labels)
                wr = expectation(product(range(b), repeat=r), b**r)
                wo = expectation(permutations(range(b), r), prod(range(b-r+1, b+1)))
                assert abs(wr) <= u*u and abs(wr-wo) <= F(12, b)
                second += 2*wo
                cross += 1
            assert avg*avg <= second/m**2 <= u*u+(1-u*u)/m+F(12, b)
            tests += 1
    for b in (8, 24, 50, 100):
        signs = [1, -1]*(b//2)
        assert abs(prod(signs)) == 1
        assert sum(prod(signs)*x for x in signs) == 0
    assert F(1, 9999)+F(12, 10000) < F(37, 1000)**2
    print("PASS real contractions and distinct swap pairs", tests, cross)

def all_tick_intervals(ticks):
    # Enumerate both one-sided readings of a possible endpoint. A reading
    # (x,+1) comes immediately after x, (x,0) at x.
    stops = sorted([(x, side) for x in set(ticks) | {0} for side in (0, 1)]
                   + [(1, 0)])
    lengths = {}
    for i, (x, u) in enumerate(stops):
        for y, v in stops[i:]:
            mask = sum((1 << j) for j, t in enumerate(ticks)
                       if (x, u) <= (t, 0) < (y, v))
            prev = lengths.get(mask, (1, 0))
            lengths[mask] = min(prev[0], y-x), max(prev[1], y-x)
    return lengths.items()


def face_deletions(points):
    m = len(points)
    z = sum(1 << i for i, pair in enumerate(points) if 0 in pair)
    boxes = {}
    for (a, (x, y)), (b, (u, v)) in product(*map(all_tick_intervals, zip(*points))):
        key = a & b
        lo, hi = boxes.get(key, (1, 0))
        boxes[key] = min(lo, x*u), max(hi, y*v)
    direct, criterion = [True]*m, [True]*m
    for keep in range(1, 1 << m):
        size = keep.bit_count()
        err = max(max((key & keep).bit_count()-size*lo,
                      size*hi-(key & keep).bit_count())
                  for key, (lo, hi) in boxes.items())
        assert err >= (z & keep).bit_count()
        direct[m-size] &= err == (z & keep).bit_count()
    for key, (lo, hi) in boxes.items():
        for sig, v in ((1, lo), (-1, hi)):
            w = sorted([((z >> i) & 1)-sig*((key >> i) & 1)
                        for i in range(m)], reverse=True)
            for d in range(m):
                excess = sig*(key.bit_count()-(m-d)*v)+sum(w[:d])
                criterion[d] &= excess <= z.bit_count()
    assert direct == criterion
    return direct, len(boxes), (1 << m)-1


def digit_tests():
    grid = list(product([F(x, 3) for x in range(3)], repeat=2))
    pools = [grid, grid[:6], grid[2:8], [grid[0]]*4,
             [grid[0], grid[1], grid[2], grid[2], grid[-1]],
             grid[::2] + [(F(2, 5), F(1, 5)), (0, F(4, 5))]]
    totals = [face_deletions(p) for p in pools]
    assert totals[0][0] == [True]+[False]*8
    assert totals[3][0] == [True]*4
    lines = [tail for a in range(3) for tail in product(range(3), repeat=2-a)]
    assert sum(0 in tail for tail in lines) == 6 and len(lines) == 13
    print("PASS pooled digit boxes and all nonempty remainders",
          sum(x[1] for x in totals), sum(x[2] for x in totals))



def empty_products():
    # Product arcs of fixed sizes on coprime clocks have their translates
    # parametrized jointly by the one starting residue modulo the product.
    qs = [3, 5, 7]
    Q = prod(qs)
    windows = empty = 0
    for hs in product(*(range(1, q+1) for q in qs)):
        good = prod(hs)
        costs = [1+q-h for q, h in zip(qs, hs)]
        C = min(prod(costs)-1, prod(min(h, t) for h, t in zip(hs, costs)))
        vals = [int(all(n % q < h for q, h in zip(qs, hs))) for n in range(Q)]
        assert sum(vals) == good
        prefixes = [0]
        for x in vals*2:
            prefixes.append(prefixes[-1]+x)
        parts = [(0, Q)]
        tree = F(0)
        while parts:
            nodes = [(a, (a+b)//2, b) for a, b in parts if b-a > 1]
            if not nodes:
                break
            tree += 2*max(abs(prefixes[m]-prefixes[a] -
                                F((m-a)*(prefixes[b]-prefixes[a]), b-a))
                          for a, m, b in nodes)
            parts = [piece for a, m, b in nodes for piece in ((a, m), (m, b))]
        for start in range(Q):
            for length in range(1, Q+1):
                count = prefixes[start+length] - prefixes[start]
                loss = abs(count*Q-length*good)
                assert loss < C*Q if C else loss == 0
                assert loss*tree.denominator <= Q*tree.numerator
                if count == 0:
                    assert length <= Q-good and loss == length*good
                    empty += 1
                windows += 1
    assert [n for n in range(67, 71) if n % 5 < 2 and n % 7] == []
    print("PASS product-sector intervals and observed voids", windows, empty)


def wave_tests():
    tests = 0
    for q in primes(37)[1:]:
        def truth(L):
            waves = [abs(sum(exp(2j*pi*(j*h % q)/q) for j in range(L)))/L
                     for h in range(1, q)]
            eta = sin(pi*(L % q)/q)/(L*sin(pi/q))
            assert abs(eta-max(waves)) < 1e-12
            assert abs(eta-waves[0]) < 1e-12
            return waves
        for L in range(1, 2*q+1):
            values = truth(L), truth(L+1), truth(2*L+1)
            packet = [prod(v) for v in zip(*values)]
            assert abs(max(packet)-packet[0]) < 1e-12
            assert (max(packet) < 1e-12) == (L*(L+1)*(2*L+1) % q == 0)
            tests += 1
    print("PASS unequal-width packets, numerical tolerance 1e-12", tests)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    scalar_void()
    quadratic_sieve()
    moving_windows()
    transposition_moment()
    digit_tests()
    empty_products()
    wave_tests()
