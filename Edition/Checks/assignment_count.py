"""Count every matching, including choices between private hits.

Each row has one or two private primes. Each shared prime belongs to two
rows, with at most one prime per pair. Fix the rows with a private hit
and require no redundant shared hits anywhere. A successful shift then
needs all its hit shared primes on the remaining rows. Compare two counts.

* Enumerate the actual CRT cells, grouping residues with the same set of
  hits. Count all injections directly. Joining the uncovered rows at a
  shared hit counts h by the number of cycles in an undirected graph.
* Choose a private option or an oriented shared request in each row.
  Exclude repeats. Divide by two per directed cycle. Multiply the resulting
  polynomial in h by the generating functions of private doubles j,
  conditionally on the private status pattern. Compare every coefficient
  and check that every cell has exactly 2**(h+j) assignments.

Replacing the number of misses at each unchosen shared prime by the
number of allowed residues gives the auxiliary law, unnormalized. We
check its coefficients too. The first moment over all assignments with
redundancy allowed is computed again by counting all injections.
The products need not give independence when the private status pattern
is forgotten. These tests make no assumption on a limiting distribution.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import prod


def injections(options, used=frozenset()):
    if not options:
        return 1
    return sum(injections(options[1:], used.union((q,)))
               for q in options[0] if q not in used)


def cycles_in_cell(missing, live):
    # A matched component is a tree with one singleton hit, or a
    # connected graph with one cycle and no singleton. Count surplus
    # edges without first orienting a matching.
    root = {i: i for i in missing}
    h = 0
    for hit in live.values():
        ends = [i for i in hit if i in missing]
        assert ends
        if len(ends) == 1:
            continue
        a, b = map(root.get, ends)
        if a == b:
            h += 1
        else:
            for i in root:
                if root[i] == b:
                    root[i] = a
    return h


def directed_cycles(rows, picks):
    outgoing = {}
    for i, q in enumerate(picks):
        if q is None:
            continue
        for j, row in enumerate(rows):
            if j != i and row.get(q) == rows[i][q]:
                outgoing[i] = j
    done = set()
    h = 0
    for i in outgoing:
        path = []
        while i in outgoing and i not in done:
            if i in path:
                assert len(path) - path.index(i) >= 3
                h += 1
                break
            path.append(i)
            i = outgoing[i]
        done.update(path)
    return h


def direct(rows, pools, private, shared, size, misses):
    # Each entry in a pool gives a tuple of rows hit and its number
    # of allowed residues. Count the private part of each address.
    by_need = defaultdict(list)
    for pattern in product(*(pools[q].items() for q in private)):
        options = [[] for _ in rows]
        for q, (hit, _) in zip(private, pattern):
            for i in hit:
                options[i].append(q)
        need = tuple(i for i, opts in enumerate(options) if not opts)
        doubles = sum(len(opts) == 2 for opts in options)
        by_need[len(need)].append((options, need, doubles, prod(c for _, c in pattern)))

    clean, auxiliary = Counter(), Counter()
    cells = 0
    ways = Counter()
    for pattern in product(*(pools[q].items() for q in shared)):
        live = {q: hit for q, (hit, _) in zip(shared, pattern) if hit}
        dead = shared.difference(live)
        idle = prod(misses[q] for q in dead)
        assert idle == prod(c for hit, c in pattern if not hit)
        assert all(c == 1 for hit, c in pattern if hit)
        for opts, missing, j, count in by_need[len(live)]:
            all_opts = [priv + [q for q, hit in live.items() if i in hit]
                        for i, priv in enumerate(opts)]
            n = injections(sorted(all_opts, key=len))
            if not n:
                continue
            h = cycles_in_cell(missing, live)
            assert n == 2**(h+j)
            clean[missing, h, j] += count * idle
            auxiliary[missing, h, j] += count * prod(size[q] for q in dead)
            ways[n] += count * idle
            cells += 1
    return clean, auxiliary, ways, cells


def double_polynomial(singles, doubles):
    # Multiply the exact conditional Bernoulli generating functions.
    poly = [Fraction(1)]
    for s, d in zip(singles, doubles):
        t = Fraction(d, s + d)
        poly = [a*(1-t) + b*t for a, b in zip(poly+[0], [0]+poly)]
    assert sum(poly) == 1
    return poly


def factor(rows, bans, private, shared, size, misses):
    singles, doubles, none = [], [], []
    for row in rows:
        own = private.intersection(row)
        assert 1 <= len(own) <= 2 and all(row[q] not in bans.get(q, ()) for q in own)
        zero = prod(size[q]-1 for q in own)
        two = int(len(own) == 2)
        singles.append(prod(size[q] for q in own)-zero-two)
        doubles.append(two)
        none.append(zero)

    choices = [[None]+[q for q in row if q in shared and row[q] not in bans.get(q, ())]
               for row in rows]
    clean, auxiliary = Counter(), Counter()
    pgf = {}
    for picks in product(*choices):
        need = tuple(i for i, q in enumerate(picks) if q is not None)
        chosen = {picks[i] for i in need}
        if len(chosen) != len(need):
            continue
        paid = [i for i, q in enumerate(picks) if q is None]
        if need not in pgf:
            pgf[need] = double_polynomial([singles[i] for i in paid], [doubles[i] for i in paid])
        h = directed_cycles(rows, picks)
        count = prod(none[i] for i in need) * prod(singles[i]+doubles[i] for i in paid)
        weight = Fraction(count, 2**h)
        dead = shared.difference(chosen)
        for j, p in enumerate(pgf[need]):
            if p:
                clean[need, h, j] += weight*p * prod(misses[q] for q in dead)
                auxiliary[need, h, j] += weight*p * prod(size[q] for q in dead)
    return clean, auxiliary


def first_moment(rows, bans, private, size, auxiliary):
    # Number of pairs (address, assignment), including redundant hits.
    # An assignment prescribes one residue per selected prime.
    expected = 0
    options = [[q for q in row if row[q] not in bans.get(q, ())] for row in rows]
    for picks in product(*options):
        if len(set(picks)) == len(rows):
            expected += prod(size[q] for q in set(size).difference(picks))

    # Undo the orientation divisor, choose one private witness on
    # every private row, then free the unused private digits on
    # every row assigned a shared prime. Each of these rows originally
    # had to miss all its private tests in the auxiliary experiment.
    free = [prod(Fraction(size[q], size[q]-1) for q in private.intersection(row))
            for row in rows]
    actual = sum(v * 2**(h+j) * prod(free[i] for i in need)
                 for (need, h, j), v in auxiliary.items())
    assert actual == expected


def check(own, edges, bans):
    rows = [{q: 1 for q in qs} for qs in own]
    private = set().union(*rows)
    shared = set()
    pairs = set()
    for q, i, j, first, second in edges:
        assert i < j and (i,j) not in pairs and q not in private.union(shared)
        pairs.add((i,j))
        rows[i][q], rows[j][q] = first, second
        shared.add(q)
    pools = {}
    for q in private.union(shared):
        pools[q] = Counter(tuple(i for i, row in enumerate(rows) if row.get(q) == a)
                           for a in range(q) if a not in bans.get(q, ()))
    size = {q: sum(p.values()) for q, p in pools.items()}
    misses = {q: pools[q][()] for q in shared}
    clean, auxiliary, ways, cells = direct(rows, pools, private, shared, size, misses)
    c, a = factor(rows, bans, private, shared, size, misses)
    assert c == clean and a == auxiliary
    assert 0 < sum(c.values()) < sum(a.values())
    assert sum(n*m for n, m in ways.items()) == sum(2**(h+j)*v for (_, h, j), v in c.items())
    first_moment(rows, bans, private, size, auxiliary)
    support = {(h,j) for _, h, j in clean}
    assert (1,1) in support
    return cells, len(clean), max(ways), max(h for h, _ in support)


def check173():
    # The two sublists of (209). Even when no row needs the shared prime,
    # an unused hit there may increase the number of assignments.
    for left, right, t, expected, clean in (
        (59,257,66,{1:485, 2:2},485),
        (58,256,66,{1:483, 2:2},483),
        (59,257,127,{1:486, 3:1},486),
    ):
        mult, strict = Counter(), Counter()
        for a,b,r in product((False,True), (False,True), range(173)):
            rows = [[59]*a+[173]*(r==127), [257]*b+[173]*(r==t)]
            n = injections(rows)
            if n:
                w = (1 if a else left-1)*(1 if b else right-1)
                mult[n] += w
                if int(r in (127,t)) == 2-int(a)-int(b):
                    strict[n] += w
        assert mult == expected and strict == {1:clean}
        assert sum(k*v for k,v in mult.items()) == 173+left+right


def main():
    check173()
    triangle = [(23,0,1,0,0), (29,1,2,1,1), (31,0,2,2,2)]
    cases = [
        # A triangle with a leaf. A private double can coexist with a cycle.
        ([(2,3),(5,7),(11,13),(17,19)], triangle+[(37,2,3,3,3)], {}),
        # Both triangles can reverse in the same address.
        ([(2,3),(5,),(7,),(11,13),(17,),(19,)],
         triangle+[(37,3,4,0,0), (41,4,5,0,0), (43,3,5,0,0)], {}),
        # Two triangles share one vertex. An additional edge has distinct
        # phases. A second such edge loses one of its requests under a ban.
        ([(2,),(3,5),(7,),(11,13),(17,)],
         triangle+[(37,0,3,0,0), (41,3,4,0,0), (43,0,4,0,0),
                   (47,2,3,0,1), (53,1,4,0,1)], {53: (0,), 13: (2,3), 31: (5,)})
    ]
    results = [check(*case) for case in cases]
    assert results == [(508,50,16,1), (1089,128,4,2), (1655,75,4,1)]
    print('PASS | multiplicities at 173 before exclusion, after exclusion and after copying')
    print('PASS | clean cells, conditional coefficients, max assignments, max cycles', results)


if __name__ == '__main__':
    main()
