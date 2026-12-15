"""Chapter 27 X–XIII. Exact finite checks of support and certificates.

All counts use integers or fractions. Products of inspected primes compare
information budgets without rounding logarithms. These checks cover finite
prefixes and examples. The arguments about infinite paths, averages and
asymptotic rates are in the manuscript.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import accumulate, combinations, product
from math import ceil, gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))


P = tuple(p for p in range(3, 1000, 2) if prime(p))
M = tuple(accumulate(P, lambda a, b: a*b, initial=1))
PHI = tuple(accumulate((p-1 for p in P), lambda a, b: a*b, initial=1))
V = tuple(Q(t, m) for t, m in zip(PHI, M, strict=True))
W = tuple(Q(1, m) for m in M)


def groups(n, d):
    assert n%d == 0
    return tuple(tuple(range(i, n, d)) for i in range(d))


def contraction():
    # Exhaust every ordered pair of labelled cells of sizes one, three
    # and five, then every possible four-cell table on the unsplit wheel.
    count = 0
    for n in (1, 3, 5):
        for a, b in product(range(1 << n), repeat=2):
            distance = (a ^ b).bit_count()
            change = abs(a.bit_count()-b.bit_count())
            cancel = min((a & ~b).bit_count(), (b & ~a).bit_count())
            assert distance-change == 2*cancel
            count += 1
    tables = 0
    for i, j, k in combinations(range(18), 3):
        both, left, right, neither = i, j-i-1, k-j-1, 17-k
        assert both+left+right+neither == 15
        assert left+right-abs((both+left)-(both+right)) == 2*min(left, right)
        tables += 1
    a = {x for x in range(15) if x%3 == 0}
    b = {x for x in range(15) if x%5 == 0}
    assert len(a ^ b) == 6
    for d, wanted in ((1, 2), (3, 6), (5, 6), (15, 6)):
        cells = [set(c) for c in groups(15, d)]
        loss = sum(abs(len(a & c)-len(b & c)) for c in cells)
        rebate = sum(2*min(len((a-b) & c), len((b-a) & c)) for c in cells)
        assert loss == wanted == 6-rebate
    print(f"PASS cancellation | {count} labelled pairs and {tables} full-wheel tables")


def finite_tower():
    # The score at each address is scaled by 15. Compare the loss of
    # predicting membership with the count of opposite continuation pairs.
    n = 15
    parts = {d: groups(n, d) for d in (1, 3, 5, n)}
    masks = {d: tuple(sum(1 << x for x in c) for c in cs) for d, cs in parts.items()}
    for d, cs in parts.items():
        assert all({(x+h)%n for h in cs[0]} == set(cs[x%d]) for x in range(n))
    example = sum(1 << x for x in range(n) if x%3 == 0 or x%5 == 0)
    splits = crossings = 0
    for a in range(1 << n):
        size = a.bit_count()
        values = {d: [d*(a & c).bit_count() for c in cs] for d, cs in masks.items()}
        truth = values[n]
        disagreement = {}
        for d, t in values.items():
            assert sum(t) == d*size
            pairs = sum(2*y*(n-y) for y in t)
            disagreement[d] = (n//d)*pairs
            assert disagreement[d] == 2*sum((y-t[x%d])**2 for x, y in enumerate(truth))
        for d, e in ((1, 3), (3, n), (1, 5), (5, n)):
            u, v = values[d], values[e]
            for i, y in enumerate(u):
                children = v[i::d]
                assert sum(children) == len(children)*y
                # A unanimous parent stays unanimous. Otherwise its cell
                # has a continuation of each kind on the terminal wheel.
                if y in (0, n):
                    assert min(children) == y == max(children)
                else:
                    leaves = truth[i::d]
                    assert min(leaves) == 0 and max(leaves) == n
            drop = 2*(n//e)*sum((y-u[i%d])**2 for i, y in enumerate(v))
            assert drop == disagreement[d]-disagreement[e]
            splits += 1
        if a == example:
            assert [Q(values[d][5%d], n) for d in (1, 3, n)] == [Q(7, 15), Q(1, 5), 1]
            assert values[3] == [15, 3, 3]
            assert [Q(disagreement[d], n**3) for d in (1, 3, 5, n)] == [
                Q(112, 225), Q(48, 225), Q(80, 225), 0]
            for d, cs in parts.items():
                pairs = sum(truth[i] != truth[j] for c in cs for i in c for j in c)
                assert disagreement[d] == n*d*pairs
        # First-crossing maximal inequality. For each integer threshold
        # classify the first hit at the root, intermediate cell or leaf.
        # Independently tabulate the running maximum along every address.
        for d in (3, 5):
            peaks = [0]*(n+1)
            for x, y in enumerate(truth):
                peaks[max(size, values[d][x%d], y)] += 1
            crossed = 0
            for z in range(n, 0, -1):
                crossed += peaks[z]
                if z <= size:
                    first = (1 << n)-1
                else:
                    middle = sum(c for c, t in zip(masks[d], values[d]) if t >= z)
                    leaf = a & ~middle
                    assert not (leaf & middle)
                    first = middle | leaf
                assert first.bit_count() == crossed
                assert z*crossed <= n*(a & first).bit_count() <= n*size
                crossings += 1
    print(f"PASS filtration | {1 << n} predicates, {splits} splits, {crossings} maximal checks")


def unresolved():
    # The predicate "D is even" is settled except on the all-zero prefix.
    # From this prefix, either of the next two indices can be made the
    # first nonzero by the two integer extensions below.
    for k in range(6):
        pending = []
        for x in range(M[k]):
            if all(x%q == 0 for q in P[:k]):
                pending.append(x)
        assert pending == [0] and Q(len(pending), M[k]) == W[k]
        for j in (k+1, k+2):
            y = M[j-1]
            assert y%M[k] == 0 and next(i for i, q in enumerate(P, 1) if y%q) == j
    assert (W[2], W[3], W[4]) == (Q(1, 15), Q(1, 105), Q(1, 1155))
    # Integer shadows and a prefix of a different path in the same cell.
    # Extend a prefix by one digit 1, then prescribe two zero digits.
    # Extending with zeros forever would exclude every ordinary integer.
    checked = 0
    for k in range(5):
        m, p, a, b = M[k], *P[k:k+3]
        for x in range(m):
            assert {(x+m*j)%p for j in range(p)} == set(range(p))
            u = x+m*((1-x)*pow(m, -1, p)%p)
            y = u+m*p*((-u)*pow(m*p, -1, a*b)%(a*b))
            assert (y%m, y%p, y%a, y%b) == (x, 1, 0, 0)
            checked += 1
    assert sorted((5+15*j)%7 for j in range(7)) == list(range(7))
    print(f"PASS prefixes | six unresolved levels and {checked} continuation pairs")


def waiting():
    # Bound the truncated expected time by summing integer-wheel tails.
    for i, q in enumerate(P, 1):
        assert q >= i+2
        assert V[i] >= Q(2, i+2)
        assert W[i] <= Q(1, 3**i)
    assert sum(W) < Q(3, 2)
    assert sum(V) >= 2*sum(Q(1, k+2) for k in range(len(V)))
    # On a larger wheel, compare every coarse cell's two accepted fractions
    # to the missed witness counts on the independent remaining primes.
    n = M[5]
    checks = 0
    for k in range(6):
        for c in groups(n, M[k]):
            misses = sum(gcd(x, n) == 1 for x in c), c.count(0)
            assert misses[0] == (PHI[5]//PHI[k] if gcd(c[0], M[k]) == 1 else 0)
            assert misses[1] == (c[0] == 0)
            checks += 1
    print(f"PASS waiting | {len(V)} tail bounds per law and {checks} conditioned cells")


def miss(q, i):
    return Q(q-1, q) if i == 0 else Q(1, q)


@cache
def optimal(menu, remaining, i, hard):
    """Minimize the miss probability by finite backward induction.

    Each failure residue at q leaves the same independent unread array.
    remaining is a number of probes or a cap on the prime product.
    """
    best = Q(1)
    if not remaining:
        return best
    for j, q in enumerate(menu):
        if hard and q > remaining:
            break
        rest = menu[:j]+menu[j+1:]
        if hard:
            limit = remaining//q
            rest = tuple(p for p in rest if p <= limit)
        else:
            limit = remaining-1
        best = min(best, miss(q, i)*optimal(rest, limit, i, hard))
    return best


def inspections():
    total = 0
    for n in range(10):
        for menu in combinations(P[:9], n):
            for r in range(n+1):
                assert optimal(menu, r, 0, False) == prod(miss(q, 0) for q in menu[:r])
                assert optimal(menu, r, 1, False) == Q(1, prod(menu[n-r:]))
                total += 2
    assert [optimal(P[:3], 2, i, False) for i in (0, 1)] == [Q(8, 15), Q(1, 35)]
    print(f"PASS inspections | {total} adaptive comparisons on finite prime menus")


def certificates():
    # For every exact-residue test on the first five odd primes,
    # scan all completions on the wheel to determine every yes cell.
    # A missing witness can be continued by failure at every later prime.
    menu = P[:5]
    n = prod(menu)
    best = [[None]*n, [None]*n]
    tests = 0
    for size in range(len(menu)+1):
        for subset in combinations(menu, size):
            d = prod(subset)
            for c in groups(n, d):
                good = all(gcd(x, n) > 1 for x in c), all(x != 0 for x in c)
                for i, yes in enumerate(good):
                    if yes:
                        for x in c:
                            best[i][x] = min(d, best[i][x] or d)
                tests += 1
    for i in (0, 1):
        expected = [next((p for p in menu if (x%p == 0) == (i == 0)), None)
                    for x in range(n)]
        assert best[i] == expected
        counts = Counter(expected)
        for k in range(len(menu)+1):
            # A strict excess over log2(q_k) excludes witnesses at q_k.
            tail = counts[None]+sum(counts[q] for q in menu[k:])
            assert Q(tail, n) == (V[k] if i == 0 else W[k])
    assert [(best[0][x], best[1][x]) for x in (15, 10)] == [(3, 7), (5, 3)]
    print(f"PASS certificates | {tests} cylinders, two minima on each of {n} addresses")


def budgets():
    # Independent reference by listing the admissible odd squarefree
    # numbers and directly counting invertible and zero classes.
    best = [Q(1), Q(1)]
    k = 0
    for b in range(1, 513):
        if b%2 and all(b%(d*d) for d in range(2, isqrt(b)+1)):
            largest = b
            fractions = (Q(sum(gcd(x, b) == 1 for x in range(b)), b), Q(1, b))
            best = [min(u, v) for u, v in zip(best, fractions, strict=True)]
        if M[k+1] <= b:
            k += 1
        assert best == [V[k], Q(1, largest)]
        menu = tuple(q for q in P if q <= b)
        assert best == [optimal(menu, b, i, True) for i in (0, 1)]
        if b == 30:
            assert (M[k], largest) == (15, 29)
            assert best == [Q(8, 15), Q(1, 29)]
    print("PASS hard budgets | both laws at all 512 integer product caps")


def occupied_prefixes():
    # THM017. At modulus m each occupied cell keeps a positive name x
    # in 1..m. The lifts x+t*m with t>0 give all the other children.
    # Recover the earlier shadows directly from the final integer set.
    profiles = set()

    def extend(names, counts):
        k = len(counts)-1
        m = M[k]
        assert all(1 <= x <= m for x in names)
        assert len(set(names)) == len(names) == counts[k]
        if k == 3:
            assert tuple(len({x%d for x in names}) for d in M[:4]) == counts
            profiles.add(counts)
            return
        fresh = tuple(x+t*m for t in range(1, P[k]) for x in names)
        assert len(fresh) == (P[k]-1)*len(names)
        for extra in range(len(fresh)+1):
            extend(names+fresh[:extra], counts+(len(names)+extra,))

    extend((1,), (1,))
    allowed = {(1, a, b, c) for a in range(1, 4) for b in range(1, 16)
               for c in range(1, 106) if a <= b <= 5*a and b <= c <= 7*b}
    assert profiles == allowed and len(profiles) == 1143

    def rounded(theta):
        return tuple(max(1, ceil(theta*d)) for d in M[:4])

    # Every threshold at these depths is a multiple of 1/105. Check
    # both the endpoints and the interior of every intervening interval.
    for j in range(211):
        theta = Q(j, 210)
        counts = rounded(theta)
        assert counts in profiles
        assert all(0 <= n-theta*d <= 1 for n, d in zip(counts, M[:4], strict=True))
    assert rounded(Q(0)) == (1, 1, 1, 1)
    assert rounded(Q(1, 2)) == (1, 2, 8, 53)
    assert rounded(Q(1)) == (1, 3, 15, 105)
    print(f"PASS integer exceptions | {len(profiles)} profiles through 105, 211 threshold checks")


def bridge():
    # Use the actual pair of stopping indices on all addresses of M_5.
    # Index six denotes a full or empty tail depending on the last bit.
    n = M[5]
    z, d = [], []
    for x in range(n):
        z.append(next((j for j, q in enumerate(P[:5]) if x%q == 0), 5))
        d.append(next((j for j, q in enumerate(P[:5]) if x%q), 5))
    counts = []
    for mask in range(64):
        counts.append(tuple(sum((mask >> j) & 1 for j in indices) for indices in (d, z)))
    for k in range(1, 6):
        diameter = max(abs(a-b) for (x, a), (y, b) in combinations(counts, 2)
                       if abs(x-y)*M[k] <= n)
        waiting_count = sum(j >= k for j in z)
        assert diameter == waiting_count == PHI[k]*(n//M[k])
    assert (V[1], V[3]) == (Q(2, 3), Q(16, 35))
    n = 10080
    divisors = [d for d in range(1, n+1) if n%d == 0]
    b = prod(1-Q(1, p**(a+1)) for p, a in ((2, 5), (3, 2), (5, 1), (7, 1)))
    assert b == Q(156, 175)
    assert len(divisors) == 72 and sum(divisors) == 39312
    assert Q(sum(divisors), n) == 2*b/V[3] == Q(39, 10)
    print("PASS bridge | 2016 unordered code pairs at five scales and 72 divisors of 10080")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    contraction()
    finite_tower()
    unresolved()
    waiting()
    inspections()
    certificates()
    budgets()
    occupied_prefixes()
    bridge()
