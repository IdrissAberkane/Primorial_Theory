"""Exact address tests for two simultaneous twin voids, with chosen prime readings."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, prod


PRIMES = (2, 3, 5, 7)
P = prod(PRIMES)


def target():
    """Compute the 12 successes from both physical windows before using CRT."""
    passes = {n for n in range(P) if gcd(n*n - 1, P) == 1}
    good = [u for u in range(P) if all((t + u + shift) % P not in passes
            for t in range(73, 91) for shift in (0, 6))]
    assert good == list(range(6)) + list(range(36, 42))
    return good


def recursion(order, charged, event):
    """The recursion on the whole wheel, with a policy giving its value."""
    choices = {}

    def visit(prefix):
        if len(prefix) == len(order):
            return F(prefix in event)
        q = order[len(prefix)]
        values = [visit(prefix + (i,)) for i in range(q)]
        if q in charged:
            return sum(values) / q
        choices[prefix] = values.index(max(values))
        return max(values)

    value = visit(())
    # Under the policy every word of charged letters has one complete path.
    words = [()]
    for q in order:
        words = [w + (i,) for w in words
                 for i in (range(q) if q in charged else [choices[w]])]
    assert len(words) == prod(charged)
    assert F(sum(w in event for w in words), len(words)) == value
    # Enforce success while retaining every already viable paid answer.
    # An uncharged answer follows the original policy at the edited prefix.
    viable = {w[:i] for w in words if w in event for i in range(len(order)+1)}
    for w in words:
        h = ()
        edits = 0
        for i, q in enumerate(order):
            y = w[i] if q in charged else choices[h]
            if h + (y,) not in viable:
                assert q in charged
                y = next(t for t in range(q) if h + (t,) in viable)
                edits += 1
            h += (y,)
        assert h in event and (edits == 0) == (w in event)
    return value, words


def compatible(order, charged, leaves):
    """Independent optimization on just the successful paths.

    At the first disagreement, a deterministic free action would have to
    give two answers on the same prefix. A family without such a conflict
    can be implemented by taking its common free answers on used prefixes.
    """
    conflicts = [0] * len(leaves)
    for i, j in combinations(range(len(leaves)), 2):
        k = next(k for k in range(len(order)) if leaves[i][k] != leaves[j][k])
        if order[k] not in charged:
            conflicts[i] |= 1 << j
            conflicts[j] |= 1 << i
    # Delete one leaf, then compare with retaining it and deleting its conflicts.
    def largest(mask):
        if not mask:
            return 0
        bit = mask & -mask
        rest = mask - bit
        return max(largest(rest), 1 + largest(rest & ~conflicts[bit.bit_length()-1]))

    return F(largest((1 << len(leaves)) - 1), prod(charged))


def tilt(order, charged, event, words, p, a):
    """Check the charged entropy by multiplying the conditional likelihood ratios.

    Under the optimizing policy Q has conditional mass one on each used
    free transition. For each leaf carrying positive tilted probability,
    its charged likelihood ratio must be the binary one for that outcome.
    """
    factors = {True: a / p, False: (1 - a) / (1 - p)}
    mass = Counter()
    for w in words:
        weight = factors[w in event] / len(words)
        for k in range(5):
            mass[w[:k]] += weight
    assert mass[()] == 1
    assert sum(mass[w] for w in words if w in event) == a
    for w in words:
        if not mass[w]:
            continue
        ratio = F(1)
        for k, q in enumerate(order):
            prob = mass[w[:k+1]] / mass[w[:k]]
            if q in charged:
                ratio *= q * prob
            else:
                assert prob == 1
        assert ratio == factors[w in event]


def causal(order, charged, event):
    """Minimum mean number of paid changes when each answer is final on reading."""
    def cost(prefix, leaves):
        if len(prefix) == len(order):
            return F(0)
        q = order[len(prefix)]
        tails = {}
        for y in {w[len(prefix)] for w in leaves}:
            tails[y] = cost(prefix + (y,), [w for w in leaves if w[len(prefix)] == y])
        if q not in charged:
            return min(tails.values())
        return sum(min(v + (x != y) for y, v in tails.items()) for x in range(q)) / q
    return cost((), event)


def policies(good):
    seen = tilts = 0
    values, costs = {}, {}
    for order in permutations(PRIMES):
        leaves = [tuple(u % q for q in order) for u in good]
        event = set(leaves)
        for bits in product(range(2), repeat=4):
            charged = tuple(q for q, b in zip(PRIMES, bits) if b)
            value, words = recursion(order, charged, event)
            assert value == compatible(order, charged, leaves)
            values[order, charged] = value
            costs[order, charged] = causal(order, charged, event)
            seen += 1
            if value < 1:
                for a in ((1 + value) / 2, F(1)):
                    tilt(order, charged, event, words, value, a)
                    tilts += 1
    assert seen == 24*16
    assert [values[PRIMES, j] for j in ((), (5,), (7,), (5, 7), PRIMES)] == [
        1, F(2, 5), F(1, 7), F(2, 35), F(2, 35)]
    # A paid move before a free choice lets the free choice depend on its answer.
    for (order, charged), value in values.items():
        for j in range(len(order)-1):
            if order[j] not in charged and order[j+1] in charged:
                swapped = order[:j] + (order[j+1], order[j]) + order[j+2:]
                assert values[swapped,charged] >= value
                assert costs[swapped,charged] <= costs[order,charged]
        assert 1-value <= costs[order,charged] <= len(charged)*(1-value)
    assert values[(5,7,2,3), (5,7)] == F(7,35)
    assert costs[PRIMES, (5,7)] == F(51,35)
    assert costs[(5,7,2,3), (5,7)] == F(28,35)
    return seen, tilts


def changes(good):
    """Minimum number of changed late primes, with or without a fixed early pair."""
    free = Counter()
    fixed = Counter()
    assert {v % 35 for v in good} == set(range(7))
    for u in range(P):
        distances = {v: sum(u % q != v % q for q in (5, 7)) for v in good}
        free[min(distances.values())] += 1
        fixed[u % 6, min(cost for v, cost in distances.items() if u % 6 == v % 6)] += 1
    assert free == {0: 42, 1: 168}
    assert F(sum(k*c for k,c in free.items()), P) == F(28,35)
    assert F(sum(k*c for (r,k),c in fixed.items()), P) == F(48,35)
    assert all([fixed[r,k] for k in range(3)] == [2, 18, 15] for r in range(6))
    assert [sum(fixed[r,k] for r in range(6)) for k in range(3)] == [12, 108, 90]


def swaps(good):
    """Couple a forcing prior to Haar along conditional readings.

    The fresh reply in the swap test is independent. The corresponding
    reply in this coupling is maximally matched instead.
    """
    def compare(prior, choose):
        tv, defect = Counter(), Counter()
        actual, haar = Counter(), Counter()
        paid = F(0)

        def visit(answers, remaining, rows, others, mass):
            nonlocal paid
            if not remaining:
                x, = rows
                y, = others
                actual[x] += mass
                haar[y] += mass
                paid += mass * sum(F(1,q) for q in (5,7) if (x-y) % q)
                return
            q = choose(answers, remaining)
            left = [r for r in remaining if r != q]
            by_x = [[u for u in rows if u % q == a] for a in range(q)]
            by_y = [[u for u in others if u % q == a] for a in range(q)]
            weights = [sum((prior[x] for x in group), F(0)) for group in by_x]
            mu = [w / sum(weights) for w in weights]
            ref = F(1,q)
            d = sum(abs(v-ref) for v in mu) / 2
            s = sum(abs(u-v) for u in mu for v in mu) / (2*q)
            assert d <= s <= 2*d
            tv[q] += mass*d
            defect[q] += mass*s
            for i, u in enumerate(mu):
                if not u:
                    continue
                new = answers + [i]
                visit(new, left, by_x[i], by_y[i], mass * min(u,ref))
                if u > ref:
                    for j,v in enumerate(mu):
                        if v < ref:
                            visit(new, left, by_x[i], by_y[j], mass * (u-ref)*(ref-v)/d)

        visit([], list(PRIMES), list(prior), list(range(P)), F(1))
        assert actual == prior and all(haar[u] == F(1,P) for u in range(P))
        assert paid == tv[5]/5 + tv[7]/7
        assert paid >= F(4,35)
        return defect

    uniform = {v:F(1,len(good)) for v in good}
    for path in permutations(PRIMES):
        compare(uniform, lambda h, left: path[len(h)])
    compare(uniform, lambda h, left: left[(1+sum(h)) % len(left)])
    # Give each residue at five equal mass and divide it among its possible
    # completions at seven. Choose the first compatible full address thereafter.
    targets = sorted({v%35 for v in good})
    special = {min(v for v in good if v%35 == t):
               F(1,5*sum(u%5 == t%5 for u in targets)) for t in targets}
    sharp = compare(special, lambda h, left: [5,7,2,3][len(h)])
    assert sharp[5] == 0 and sharp[7] == F(4,5)
    assert sharp[5]/5 + sharp[7]/7 == F(4,35)


if __name__ == '__main__':
    good = target()
    changes(good)
    swaps(good)
    seen, tilts = policies(good)
    print(f"PASS | {seen} clock orders and charged sets for probability and causal cost,"
          f" {tilts} exact tilts,"
          f" {P} minimum-change tests with free and fixed early residues.")
    print("PASS | 26 sequential couplings, adaptive readings, sharp reciprocal swap sum 4/35.")
