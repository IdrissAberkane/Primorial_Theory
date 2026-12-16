"""Finite exact regressions for Chapter 23 O. No asymptotic rate is tested."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, gcd, isqrt, prod


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def splits():
    """CH23.THM031 and THM032. Cancellation and actual prefix weighting."""
    laws = [w for w in product(range(3), repeat=4) if sum(w)]
    for p, q in product(laws, repeat=2):
        signed = tuple(a*sum(q)-b*sum(p) for a, b in zip(p, q))
        def split(a, b):
            return min(abs(a), abs(b)) if a*b < 0 else 0
        inc = split(sum(signed[:2]), sum(signed[2:]))
        for j in (0, 2):
            x, y = sum(p[j:j+2]), sum(q[j:j+2])
            loss = split(*signed[j:j+2])
            check(y*loss <= sum(q)*abs(p[j]*y-q[j]*x), 'prefix weight')
            inc += loss
        check(inc == sum(max(v, 0) for v in signed), '156a')
    return len(laws)**2


def paths():
    """CH23.THM033. Minimum boundary over every lift, including saturated shifts."""
    count = 0
    for q in range(2, 9):
        for a, b in product(range(q), repeat=2):
            dist = {0: 0}
            queue = [0]
            for x in queue:
                for step in (a, -a, b, -b, a-b, b-a):
                    y = (x+step) % q
                    if y not in dist:
                        dist[y] = dist[x]+1
                        queue.append(y)
            for v in range(5):
                def cells():
                    for i in range(v+1):
                        for j in range(v-i+1):
                            yield i, j
                shifts = Counter((i-u, j-t) for i, j in cells() for u, t in cells())
                best = Counter()
                for (i, j), size in shifts.items():
                    h = (a*i+b*j) % q
                    best[h] = max(best[h], size)
                check(all(best[h] == (comb(v-d+2, 2) if d <= v else 0)
                          for h, d in dist.items()), '160a')
                if (q, a, b, v) == (6, 2, 3, 2):
                    check(1-F(sum(best.values()), 36) == F(5, 12), 'wheel')
                count += 1
    return count


def edges():
    """CH23.PROP017. Signed second difference on a clipped lattice."""
    for n in range(1, 41):
        w = {(i, j) for i in range(2*n) for j in range(3*n) if 3*i+2*j < 6*n}
        diff = Counter(w)
        diff.subtract((i+1, j) for i, j in w)
        check(sum(map(abs, diff.values())) == 6*n, 'row loss')
        mixed = diff.copy()
        mixed.subtract({(i, j+1): c for (i, j), c in diff.items()})
        check(sum(map(abs, mixed.values())) == 4*n+2, '162a')
        check((2*n+1)*len(w) > 12*n*n, 'product comparison')
    return n


def corners():
    """CH23.THM034. Count tile corners before any launch test."""
    count = 0
    for side, k, v in product(range(1, 5), range(1, 4), range(16)):
        tiles = Counter(tuple(x//side for x in w)
                        for w in product(range(v+1), repeat=k) if sum(w) <= v)
        def T(a):
            return 0 if a < 0 else comb(a//side+k, k)
        check(len(tiles) == T(v), 'meeting')
        check(sum(x == side**k for x in tiles.values()) == T(v-k*(side-1)), 'full')
        count += 1
    return count


@lru_cache(None)
def log_bounds(x):
    """Enclose ln x for x >= 1 by the odd-power series with geometric tail."""
    check(x >= 1, 'log domain')
    y = (x-1)/(x+1)
    lo = 2*sum(y**k/k for k in range(1, 40, 2))
    return lo, lo + 2*y**41/(41*(1-y*y))


def deficits():
    """CH23.THM035, THM036. All count profiles up to permutation, including zeros."""
    count = 0
    for n in range(1, 6):
        best = {}
        for w in combinations_with_replacement(range(6), n):
            if not sum(w):
                continue
            I, O, mass = min(w), max(w), sum(w)
            if 0 < I < O:
                logs = sum(x*log_bounds(F(x))[1] for x in w)
                entropy_hi = logs/mass-log_bounds(F(mass, n))[0]
                check(8*entropy_hi <= log_bounds(F(O, I))[0]**2, '170a')
            for h in range(1, 6):
                missing = mass*n*(h-1)
                tv = F(missing+sum(abs(x*h*n-mass) for x in w), 2*h*n*mass)
                extra = F(sum(max(0, mass-h*n*x) for x in w), h*n*mass)
                check(tv == 1-F(1, h)+extra, '166a')
                check((not extra) == (h*n*I >= mass), 'floor criterion')
                best[I, O, h] = max(best.get((I, O, h), 0), extra)
                count += 1
        for (I, O, h), actual in best.items():
            optimum = max(F(j, n*h)-F(j*I, j*I+(n-j)*O) for j in range(n))
            check(actual == optimum, '166b discrete sharpness')
            if O > h*I:
                # Rearrange to avoid numerical approximation of the radicals.
                lhs = O+h*I-h*(O-I)*actual
                check(lhs >= 0 and lhs**2 >= 4*h*I*O, '166b continuous')
    return count


def repeated():
    """CH23.COR018. A reused prime only produces constant words."""
    count = 0
    for G in (49, 121, 289, 361, 2025, 8191):
        primes = [q for q in range(2, isqrt(G)+1)
                  if all(q % j for j in range(2, isqrt(q)+1))]
        for b, m in product(range(2, 6), range(2, 5)):
            words = Counter(((G % q)*b//q,)*m for q in primes)
            lost = sum(max(0, x*b**m-len(primes)) for x in words.values())
            check(lost >= (b**m-b)*len(primes), 'reused prime')
            count += 1
    return count


def mirrors():
    """CH23.COR019. Full label collisions by direct inversion and size tests."""
    primes = [q for q in range(2, 257) if all(q % j for j in range(2, isqrt(q)+1))]
    collisions = []
    count = 0
    for p in primes[1:]:
        moduli = [2**q-1 for q in primes if q < p]
        W, N = prod(moduli), 2**p-1
        if p >= 13:
            check(W**2 > N**3, 'product threshold')
        if p > 23:
            continue
        seen = {}
        for x in range(1, isqrt(N)+1):
            if gcd(x, W) > 1:
                continue
            key = tuple(tuple(sorted((x % m, N*pow(x, -1, m) % m))) for m in moduli)
            if key in seen:
                collisions.append((p, seen[key], x))
            seen[key] = x
            count += 1
    check(collisions == [(5, 2, 5)], '171a')
    return count


if __name__ == '__main__':
    for verify in (splits, paths, edges, corners, deficits, repeated, mirrors):
        print('Part O', verify.__name__, verify())
