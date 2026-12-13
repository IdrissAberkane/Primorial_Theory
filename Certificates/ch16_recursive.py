"""Finite checks for Chapter 16 H. No imported data or floating-point arithmetic."""
from collections import Counter
from itertools import combinations, product
from math import prod


def require(ok):
    if not ok:
        raise ArithmeticError("recursive volume mismatch")


def children(u):
    return [u+1, u+2] + ([] if u % 2 else [u//2])


def addresses():
    checks = 0
    for root, d, m in product(range(1, 10), range(1, 7), range(1, 13)):
        full = [root]
        states = Counter({root % (m << d): 1})
        for i in range(d):
            modulus = m << (d-i-1)
            nex = Counter()
            for u, count in states.items():
                for v in children(u):
                    nex[v % modulus] += count
            states = nex
            full = [v for u in full for v in children(u)]
        require(states == Counter(u % m for u in full))
        require(set(states) == {u % m for u in set(full)})
        checks += 1
    return checks


def minimum(bases, caps, limits, m):
    q = [prod(bases[j:]) // m for j in range(len(bases)+1)]
    count, hit = 1, q[0]
    terms = [hit]
    for b, cap, lim, low in zip(bases, caps, limits, q[1:]):
        remove = min(lim, count*cap)
        count = b*count-remove
        loss = remove*(low+1)
        hit = max(low*count, hit-loss)
        terms = [v-loss for v in terms] + [low*count]
        require(hit == max(terms))
    return count, hit


def prune(parents, b, cap, lim):
    # Enumerate even non-maximal deletions, independently of the recurrence.
    kids = tuple(b*p+j for p in parents for j in range(b))
    for k in range(min(lim, len(kids))+1):
        for killed in combinations(kids, k):
            if all(cnt <= cap for cnt in Counter(x//b for x in killed).values()):
                yield tuple(x for x in kids if x not in killed)


def exhaustive():
    configs = trees = tests = 0
    for bases in [(2, 2), (2, 3), (3, 2), (2, 2, 2), (2, 3, 2), (3, 2, 2)]:
        for caps in product(*(range(b) for b in bases)):
            for limits in product(*(sorted({0, 1, prod(bases[:j+1])})
                                    for j in range(len(bases)))):
                live = {(0,)}
                for b, cap, lim in zip(bases, caps, limits):
                    live = {w for v in live for w in prune(v, b, cap, lim)}
                configs += 1
                trees += len(live)
                for m in range(1, 12):
                    expected = minimum(bases, caps, limits, m)
                    got = min(map(len, live)), min(
                        min((counts[r] for r in range(m)))
                        for counts in (Counter(x % m for x in row) for row in live))
                    require(expected == got)
                    tests += 1
    return configs, trees, tests


def threshold():
    # Separate backward induction. At each parent keep the cheapest b-delta
    # children, using no global restriction or balance assumption.
    tests = 0
    for b in range(2, 22):
        for delta, m in product(range(1, b), range(2, 19)):
            # Observing phase 0 from every root alone could miss the worst case
            # when b and m have a common factor. Test all targets from root 0.
            layers = [[int(u == t) for u in range(m)] for t in range(m)]
            for d in range(1, 6):
                layers = [[sum(sorted(v[(u*b+j) % m] for j in range(b))[:b-delta])
                           for u in range(m)] for v in layers]
                f = min(v[0] for v in layers)
                crit = (delta+1)*m if d == 1 else delta*m+2
                require((f > 0) == (b >= crit))
                require(f == minimum([b]*d, [delta]*d, [b**d]*d, m)[1])
                tests += 1
    return tests


if __name__ == '__main__':
    require(minimum((3,)*4, (1,)*4, (1, 2, 2, 1), 7) == (29, 1))
    require(minimum((3,)*4, (1,)*4, (1, 2, 2, 2), 7) == (28, 0))
    print("PASS | address comparisons", addresses(), "| quota profiles, trees, tests",
          exhaustive(), "| local thresholds", threshold())
