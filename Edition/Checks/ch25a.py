"""Independent finite checks for the early prime charts. Python 3.10+."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def primes(n):
    return [p for p in range(2, n+1)
            if all(p % q for q in range(2, p) if q*q <= p)]


def square_counts(m, limit, root):
    """Count low rows with multiplicities, using a bit for each unstruck site."""
    menus = []
    for q in primes(m):
        classes = Counter((-(r*r if root else r)) % q for r in range(q))
        row = [(sum(1 << j for j in range(1, 2*m+1) if j % q == r), k)
               for r, k in classes.items()]
        assert sum(k for mask, k in row) == q
        menus.append(row)
    visited = Counter()
    result = Counter()

    def descend(index, bits, mult):
        visited[index] += 1
        n = bits.bit_count()
        if index == len(menus):
            if n <= limit:
                result[n] += mult
            return
        if n > limit + sum(max((bits & mask).bit_count() for mask, k in row)
                           for row in menus[index:]):
            return
        for mask, k in menus[index]:
            descend(index+1, bits & ~mask, mult*k)

    descend(0, (1 << (2*m+1))-2, 1)
    return list(visited.values()), result


def first_void():
    visits = []
    for m in [1] + primes(43):
        profile, ans = square_counts(m, 0, False)
        assert ans == ({0: 192} if m == 43 else {})
        visits.append(sum(profile))
    assert visits == [1, 1, 1, 3, 3, 3, 9, 9, 9, 67, 9, 67, 251, 1103, 25681]
    profile, ans = square_counts(43, 2, True)
    assert profile == [1, 2, 4, 12, 44, 204, 392, 450, 460, 372, 285, 288,
                       1121, 1386, 2068]
    assert ans == {2: 518144}
    assert prod(primes(43)) == 13082761331670030
    print("Ordinary void first at 43, 192 starts. Square minimum 2, 518144 roots.")


def cover_counts():
    """Enumerate possible rejection masks by coefficient, including inactive masks."""
    qs = [3, 5, 7, 13, 17, 241]
    full = (1 << 24) - 1
    for sign in [1, -1]:
        masks = []
        for q in qs:
            assert pow(2, 24, q) == 1
            by_class = Counter(sum(1 << i for i in range(24)
                                   if (c * (1 << i) + sign) % q == 0)
                               for c in range(1, q))
            masks.append(by_class)
        total = 0
        for a, b, c, d, e, f in product(*masks):
            if (a | b | c | d | e | f) == full:
                choice = (a, b, c, d, e, f)
                assert all(choice)
                for j in range(6):
                    covered = 0
                    for i, mask in enumerate(choice):
                        if i != j:
                            covered |= mask
                    assert covered != full
                total += prod(table[mask] for table, mask in zip(masks, choice))
        assert total == 48
        assert prod(q-1 for q in qs) == total*46080
    print("48 reduced coefficient classes per sign, six indispensable tests.")


def marked_and_capped():
    qs = [2, 3, 5, 7]
    P = prod(qs)
    passed = {i for i in range(P) if gcd(i*(i+2), P) == 1}
    H = 30
    counts = [sum((start+j) % P in passed for j in range(H))
              for start in range(P)]
    marked = Counter(counts[(r-j) % P] for r in passed for j in range(H))
    assert marked == {1: 36, 2: 216, 3: 198}
    assert all(marked[j] == j*c for j, c in Counter(counts).items())
    assert sum(marked.values()) == H*P//14
    # Conditional exponential estimate. t=log(u), raise both sides to b.
    for start in range(6):
        sites = [i for i in range(start, start+40) if i % 6 == 5]
        pi = F(3, 7)
        b = 4
        totals = []
        for x, y in product(range(5), range(7)):
            after = [i for i in sites if (i+x) % 5 not in (0, 3)]
            count = sum((i+y) % 7 not in (0, 5) for i in after)
            assert max(len(sites)-len(after), len(after)-count) <= b
            totals.append(count)
        assert F(sum(totals), 35) == len(sites)*pi
        for u in (F(0), F(1, 3), F(2, 3), F(1), F(3, 2), F(5)):
            lhs = sum(u**j for j in totals) / 35
            assert lhs**b <= (1-pi+pi*u**b)**len(sites)
    # Check every two-point loss law up to these integer scales, also X < b.
    for b in range(1, 5):
        for X in range(1, 10):
            for i, j in combinations(range(min(b, X)+1), 2):
                for r in (F(1, 3), F(1, 2), F(3, 4)):
                    p = 1 - (i*r + j*(1-r))/X
                    for u in (F(0), F(1, 2), F(2)):
                        lhs = r*u**(X-i)+(1-r)*u**(X-j)
                        assert lhs**b <= (1-p+p*u**b)**X
    print("Marked law and capped exponential moments verified exactly.")


def gaps_and_goldbach():
    qs = primes(11)
    P = prod(qs)
    pass_site = [int(gcd(i, P) == 1) for i in range(P)]
    for h in range(2, 15, 2):
        ends = [i for i in range(P) if pass_site[i] and pass_site[(i+h) % P]]
        gaps = [i for i in ends if not any(pass_site[(i+j) % P] for j in range(1, h))]
        assert (len(ends) == len(gaps)) == (h in (2, 4))
        if h == 6:
            assert (len(ends), len(gaps)) == (270, 142)
        # Compare actual full-period counts against direct CRT expansion.
        mass = 0
        for j in range(h//2):
            for offsets in combinations(range(2, h, 2), j):
                mass += (-1)**j * prod(q - len({i % q for i in (0, h, *offsets)})
                                       for q in qs)
        assert mass == len(gaps)
    # Finite Fourier inversion with integer weights using Ramanujan sums.
    for b in range(2, 90):
        N = 2*b
        series = F(0)
        for k in range(len(qs)+1):
            for factors in combinations(qs, k):
                q = prod(factors)
                phi = prod(p-1 for p in factors)
                c = sum(d*(-1)**sum(d % p != 0 for p in factors)
                        for d in range(1, min(q, N)+1) if not q % d and not N % d)
                assert c == prod((p-1 if N % p == 0 else -1) for p in factors)
                series += F(c, phi**2)
        A = prod(F(q-1, q-2) for q in qs if q > 2 and b % q == 0)
        C = prod(1-F(1, (q-1)**2) for q in qs if q > 2)
        assert series == 2*C*A
        r = sum(pass_site[i]*pass_site[(N-i) % P] for i in range(P))
        assert series == F(r*P, sum(pass_site)**2)
    print("Gap losses through h=14 and 88 finite Goldbach singular series verified.")


def proth_and_agreement():
    for z in [2, 4, 8, 16]:
        H = z//2
        qs = primes(z)[1:]
        P = prod(qs)
        mu = H * prod((F(q-1, q) for q in qs), start=F(1))
        obs = Counter(sum(gcd((2*(i+t)+1)*z+1, P) == 1 for i in range(H))
                      for t in range(P))
        var = sum(freq*(n-mu)**2 for n, freq in obs.items()) / P
        mixed = F(0)
        for take in product((False, True), repeat=len(qs)):
            D = prod(q for q, yes in zip(qs, take) if yes)
            r = H % D
            prob = prod(F(1 if yes else q-2, q-1) for q, yes in zip(qs, take))
            mixed += prob*F(r*(D-r), H*D)
        assert var == mixed*mu
        if z == 16:
            assert obs[0] == 14
    # The band argument needs fresh losses bounded by actual disagreements.
    p, Q = 11, 6
    qs = primes(p)
    P = prod(qs)
    hist = Counter()
    for t in range(P):
        disagreed = {i for i in range(p+1, p*p+1)
                     if gcd(i+t, P) != 1 and
                     all((i+t) % q for q in qs if q*q <= i)}
        A = {i for i in range(p+1, Q*Q+1)
             if all((i+t) % q for q in qs if q <= Q)}
        for order in [(7, 11), (11, 7)]:
            E = A
            for q in order:
                E = {i for i in E if (i+t) % q}
            assert A-E <= disagreed
        hist[len(disagreed)] += 1
    assert hist[0] and sum(hist.values()) == P
    print("Proth variance through n=4. Agreement phases at p=11:", hist[0], "/", P)


if __name__ == "__main__":
    first_void()
    cover_counts()
    marked_and_capped()
    gaps_and_goldbach()
    proth_and_agreement()
