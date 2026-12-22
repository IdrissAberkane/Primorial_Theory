"""Refresh one prime in a successful CRT address.

Group exactly those digits giving identical hit sets and retain their
integer multiplicities. At every successful cell intersect ALL assignments
to find the essential primes. Verify both bounds for EVERY matching which
uses a private prime where one is available. The final pass includes
unsuccessful cells as well, so total variation is computed by summing
absolute differences of the two ordered masses, independently of the
one-sided loss and of the essential-prime count.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


def covers(hits, deleted):
    # Independent augmenting path test after deleting one clock.
    owner = {}
    def place(i, seen):
        for q in hits[i]:
            if q == deleted or q in seen:
                continue
            seen.add(q)
            if q not in owner or place(owner[q], seen):
                owner[q] = i
                return True
        return False
    return all(place(i, set()) for i in range(len(hits)))


def check_bounds(hits, private, matchings, essential):
    multiples = sum(len(own) >= 2 for own in private)
    deficit = len(hits) - len(essential)
    assert multiples <= deficit
    seen = 0
    for assignment in matchings:
        if not all(not own or q in own for q, own in zip(assignment, private)):
            continue
        seen += 1
        used = set(assignment)
        starts = [i for i, row in enumerate(hits) if row - private[i] - used]
        # Private assignments have no outgoing arrows. Each shared
        # assignment can go to any other row hit at that same prime.
        arrows = [{k for k, row in enumerate(hits) if k != i and q in row}
                  for i, q in enumerate(assignment)]
        upper = multiples
        replaceable = {i for i, own in enumerate(private) if len(own) >= 2}
        for r in starts:
            spare = next(iter(hits[r] - private[r] - used))
            reached = {r}
            todo = [[r]]
            while todo:
                path = todo.pop()
                # Actually pass the spare along this simple path.
                alt = list(assignment)
                carry = spare
                for i in path:
                    alt[i], carry = carry, alt[i]
                assert carry == assignment[path[-1]] and carry not in alt
                assert len(set(alt)) == len(hits)
                assert all(q in row for q, row in zip(alt, hits))
                for k in arrows[path[-1]] - reached:
                    reached.add(k)
                    todo.append(path+[k])
            upper += len(reached)
            replaceable.update(reached)
        assert replaceable == {i for i, q in enumerate(assignment) if q not in essential}
        assert deficit == len(replaceable) <= upper
    assert seen
    return seen


def check(rows):
    qs = sorted(set().union(*rows))
    unique = {q for q in qs if sum(q in row for row in rows) == 1}
    pools = [Counter(tuple(i for i, row in enumerate(rows) if row.get(q) == t)
                     for t in range(q)) for q in qs]
    weights, successes = {}, {}
    checked = 0
    for word in product(*pools):
        hits = [set() for _ in rows]
        for q, owners in zip(qs, word):
            for i in owners:
                hits[i].add(q)
        weights[word] = prod(pool[mask] for pool, mask in zip(pools, word))
        assignments = [e for e in product(*hits) if len(set(e)) == len(rows)]
        if not assignments:
            continue
        # Deleting q kills every matching precisely when all use it.
        essential = set.intersection(*(set(e) for e in assignments))
        assert essential == {q for q in qs if not covers(hits, q)}
        checked += check_bounds(hits, [row & unique for row in hits], assignments, essential)
        successes[word] = essential
    assert sum(weights.values()) == prod(qs)
    total = sum(weights[w] for w in successes)
    assert total
    counts, tvs = {}, {}
    for i, q in enumerate(qs):
        both = failed = retained = needed = 0
        for w, weight in weights.items():
            previous = w in successes
            accepted = 0
            for mask, n in pools[i].items():
                new = w[:i] + (mask,) + w[i+1:]
                following = new in successes
                # Multiplicities are unchanged when exchanging the two
                # concrete digits. Either order can lose all its mass.
                both += abs(int(previous) - int(following))*weight*n
                if following:
                    accepted += n
                elif previous:
                    failed += weight*n
            if previous:
                if q in successes[w]:
                    needed += weight
                    retained += weight*accepted
                else:
                    assert accepted == q
        counts[q] = needed
        tvs[q] = Fraction(both, 2*total*q)
        assert tvs[q] == Fraction(failed, total*q)
        assert tvs[q] == Fraction(needed, total) - Fraction(retained, total*q)
    return (len(weights), len(successes), checked), total, counts, tvs


def main():
    stats, total, counts, tv = check([{59:44, 173:127}, {173:66, 257:168}])
    assert total == 487 and counts == {59:428, 173:314, 257:230}
    assert sum(counts.values()) == 972
    assert all(tv[q] == Fraction(n*(q-1), total*q) for q, n in counts.items())
    assert sum(tv.values()) == Fraction(2523611328, 1277497913)
    print('PASS | 173 essential counts, total and summed fresh TV', counts, total, sum(tv.values()))
    graphs = [
        # Compatible triangle.
        [{5:0,13:0,19:0}, {7:0,13:0,17:0}, {11:0,17:0,19:0}],
        # Triangle with a leaf. Every row has two private primes.
        [{2:1,3:1,23:0,31:2}, {5:1,7:1,23:0,29:1},
         {11:1,13:1,29:1,31:2,37:3}, {17:1,19:1,37:3}],
        # The prime 19 can hit three rows at once. The fourth row
        # requests a different digit. The two requests at 23 also differ.
        [{2:1,3:1,19:0,23:0}, {5:1,19:0,29:1},
         {7:1,19:0,31:2}, {11:1,13:1,19:1,23:2,29:1,31:2}],
    ]
    census = [stats] + [check(rows)[0] for rows in graphs]
    assert census == [(12,5,5), (64,39,52), (4096,3004,9522), (2304,1325,2800)]
    print('PASS | all cells, successful cells, private-preferring assignments', census)


if __name__ == '__main__':
    main()
