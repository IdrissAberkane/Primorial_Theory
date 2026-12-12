"""Finite tests for the multidirectional word equation and Figures 8.1–8.2.

Compare direct chronological enumeration with all possible cuts on up to
four letters. Tests use an invented partial action with collisions as well
as the reduced ACV action. All coefficients are integers throughout.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod


def require(test):
    if not test:
        raise ArithmeticError("CH08 direction identity failed")


def path(w, start=1):
    """Trajectory in u with the C loop at 1 removed. Return () on failure."""
    u = start
    out = [u]
    for a in w:
        if a == 'A' and u % 3 == 0:
            u = 2*u//3
        elif a == 'C' and u > 1 and u % 3 == 1:
            u = (4*u-1)//3
        elif a == 'V':
            u = 4*u-1
        else:
            return ()
        out.append(u)
    return tuple(out)


def placements(v):
    for stencil in ('AC', 'CA'):
        for i in range(v+1):
            for j in range(v-i+1):
                k = v-i-j
                w = 'V'*i + stencil[0] + 'V'*j + stencil[1] + 'V'*k
                yield stencil, (i, j, k), w, path(w)


@lru_cache(None)
def weak(n, d):
    """Weak compositions into d slots, including the zero-dimensional case."""
    if d == 0:
        return ((),) if n == 0 else ()
    return tuple((i,)+tail for i in range(n+1) for tail in weak(n-i, d-1))


@lru_cache(None)
def exact(counts):
    """All permutations with given counts, sorted by first letter."""
    if not any(counts):
        return ((),)
    return tuple((i,)+rest for i, n in enumerate(counts) if n
                 for rest in exact(counts[:i]+(n-1,)+counts[i+1:]))


def cuts(counts, mask):
    """Enumerate by the ordered marked letters and unmarked gaps."""
    active = tuple(n if mask >> i & 1 else 0 for i, n in enumerate(counts))
    passive = tuple(n-a for n, a in zip(counts, active))
    for marked in exact(active):
        for other in exact(passive):
            for lengths in weak(len(other), len(marked)+1):
                offset = 0
                w = ()
                for i, n in enumerate(lengths):
                    w += other[offset:offset+n] + marked[i:i+1]
                    offset += n
                yield w


def action(x, a):
    """A four-letter partial action on seven states with integer tolls."""
    if (3*x + a) % 7 == 0:
        return None
    return ((x*(a+1) + a*a + 3) % 7, 1 + (x+a) % 4)


def coefficient(w, x):
    cost = 0
    for a in w:
        t = action(x, a)
        if t is None:
            return None
        x, toll = t
        cost += toll
    return (x, cost, w[-1] if w else -1)


@lru_cache(None)
def transfer(counts, x):
    """First-letter recursion. Keep the final letter even after a collision."""
    if not any(counts):
        return Counter({(x, 0, -1): 1})
    out = Counter()
    for a, n in enumerate(counts):
        if not n:
            continue
        t = action(x, a)
        if t is None:
            continue
        y, toll = t
        for (z, cost, end), weight in transfer(
                counts[:a]+(n-1,)+counts[a+1:], y).items():
            out[z, cost+toll, a if end == -1 else end] += weight
    return out


def census():
    stats = Counter()
    for d, horizon in ((1, 8), (2, 8), (3, 7), (4, 6)):
        direct = defaultdict(list)
        for n in range(horizon+1):
            for w in product(range(d), repeat=n):
                direct[tuple(w.count(i) for i in range(d))].append(w)
        for counts, words in direct.items():
            n = sum(counts)
            stats["budgets"] += 1
            stats["free words"] += len(words)
            target = set(words)
            require(len(target) * prod(factorial(i) for i in counts) == factorial(n))
            require(set(exact(counts)) == target)
            last = Counter(w[-1] for w in words if w)
            for i, count in enumerate(counts):
                require(last[i]*n == count*len(words))
            for mask in range(1 << d):
                rows = list(cuts(counts, mask))
                require(len(rows) == len(words) and set(rows) == target)
                stats["direction cuts"] += 1
                stats["reassemblies"] += len(rows)
            for x in range(7):
                h = Counter(z for w in words if (z := coefficient(w, x)) is not None)
                require(transfer(counts, x) == h)
                stats["transfer rows"] += 1
                stats["legal paths"] += h.total()
                stats["collisions"] += h.total() - len(h)
        # Compare mixed exact/ceiling coefficients with an explicit box sum,
        # then invert every cumulative coordinate by signed differences.
        for mask in range(1 << d):
            zeta = {c: Counter(transfer(c, 1)) for c in direct}
            directions = [i for i in range(d) if mask >> i & 1]
            for i in directions:
                for c in sorted(zeta, key=sum):
                    if c[i]:
                        zeta[c].update(zeta[c[:i]+(c[i]-1,)+c[i+1:]])
            for c, coeff in zeta.items():
                direct_sum = Counter()
                for b in product(*(range(v+1) if i in directions else (v,)
                                   for i, v in enumerate(c))):
                    direct_sum.update(transfer(b, 1))
                require(direct_sum == coeff)
                stats["mixed sections"] += 1
            for i in reversed(directions):
                for c in sorted(zeta, key=sum, reverse=True):
                    if c[i]:
                        zeta[c].subtract(zeta[c[:i]+(c[i]-1,)+c[i+1:]])
            for c in zeta:
                require(zeta[c] == transfer(c, 1))
    print("PASS | exact directional shuffles and mixed budgets", dict(stats))


def acv():
    all_rows = 0
    all_paths = 0
    for v in range(13):
        rows = list(placements(v))
        require(len(rows) == len({w for _, _, w, _ in rows}) == 2*comb(v+2, 2))
        require(sum(not w.endswith('V') for _, _, w, _ in rows) == 2*(v+1))
        reduced = {w: track[-1] for _, _, w, track in rows if track}
        all_rows += len(rows)
        all_paths += len(reduced)
        require(len(set(reduced.values())) == len(reduced))
        if v < 2:
            require(not reduced)
        if v == 2:
            require(reduced == {'VAVC': 9})
        if v == 3:
            require(reduced == {'VAVCV': 35, 'VVVCA': 38})
    require(path('VAVCV') == (1, 3, 2, 7, 9, 35))
    require(path('VVVCA') == (1, 3, 11, 43, 57, 38))
    print("PASS | reduced ACV with one A and one C through twelve V letters",
          all_rows, "placements,", all_paths, "survivors")


if __name__ == '__main__':
    census()
    acv()
