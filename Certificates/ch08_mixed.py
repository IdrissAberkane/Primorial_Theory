"""Finite mixed budgets. Direct integer execution and a separate modular grid."""
from collections import Counter
from math import comb, gcd, prod


def check(ok):
    if not ok:
        raise ArithmeticError('Mixed-budget check failed')


X = (2, 3, 1)
Y = (4, 5, 1)
Z = (2, 1, 1)
WORDS = {'XY': (X, Y), 'YX': (Y, X), 'XX': (X, X), 'YY': (Y, Y)}


def shift(x, n):
    return 16**n*x - (16**n-1)//15


def stages(word, i, j):
    """Integer execution from 1. Failed integrality stops the path."""
    x = shift(1, i)
    for (m, d, b), wait in zip(WORDS[word], (j, 0)):
        x, error = divmod(m*x-b, d)
        if error:
            return None
        x = shift(x, wait)
    return x


def representatives(word):
    """Index the whole two-wait table by target and sum residue."""
    result = [[None]*225 for _ in range(15)]
    for i in range(225):
        for j in range(225):
            y = stages(word, i, j)
            if y is None:
                continue
            z, r = y % 15, (i+j) % 225
            check(result[z][r] is None)
            result[z][r] = (i, j)
    for row in result:
        check(None not in row)
    return result


def two_slots():
    direct = branches = matched = 0
    data = {}
    for word, good in [('XY', 112), ('YX', 113)]:
        keys = representatives(word)
        d = WORDS[word][0][1]
        for z, row in enumerate(keys):
            check(sorted(j for i, j in row) == list(range(225)))
            check(Counter(i for i, j in row) == {i: d for i in range(2, 225, d)})
            check(sum(i <= r for r, (i, j) in enumerate(row)) == good)
            check(sum(j == 0 for i, j in row) == 1)
        data[word] = keys
        v0 = [min(i+j for i, j in row) for row in keys]
        check(v0 == {'XY': [9,33,13,7,48,28,8,2,43,23,17,14,38,18,12],
                     'YX': [35,11,32,8,29,5,26,2,23,15,20,12,17,9,14]}[word])
        print('EXACT |', word, 'least waits', v0, 'per phase through 224', good)

    s = [(16**j-1)//15 for j in range(676)]
    cumulative = [0]*15
    physical = [0]*15
    prev = 0
    for v in range(675):
        h, r = divmod(v, 225)
        seen = {}
        for word, c in [('XY', 64), ('YX', 32)]:
            observed = Counter()
            for i in range(v+1):
                j = v-i
                y = stages(word, i, j)
                direct += 1
                u, err = divmod(8*shift(1, v)-7-c*s[j], 15)
                check(y == (None if err else u))
                if y is None:
                    continue
                check(prev < y)
                branches += 1
                z = y % 15
                observed[z] += 1
                cumulative[z] += 1
                if y in seen:
                    check(word == 'YX' and seen[y] == ('XY', 0) and j == 0)
                    matched += 1
                else:
                    physical[z] += 1
                seen[y] = word, j
            for z, row in enumerate(data[word]):
                check(observed[z] == h + (row[r][0] <= r))
        if seen:
            prev = max(seen)
        if r == 224:
            check(cumulative == [225*(h+1)**2]*15)
            check(physical == [225*(h+1)**2-h-1]*15)
    check(stages('XY', 2, 0) == stages('YX', 2, 0) == 127)
    print('PASS | exact two-slot labels', direct, 'legal', branches, 'doubles', matched)


def terminal():
    """Enumerate all words of both orders with an optional final run through 224."""
    s = [(16**j-1)//15 for j in range(225)]
    endpoints = {}
    counts = {w: Counter() for w in ('XY', 'YX')}
    doubles = Counter()
    for word, a, b in [('XY',3,4), ('YX',5,2)]:
        for i in range(225):
            for j in range(225-i):
                y = stages(word, i, j)
                if y is None:
                    continue
                for k in range(225-i-j):
                    v = i+j+k
                    check(15*y == 8*shift(1,v)-7 - 16*(a*s[k]+b*s[j+k]))
                    z = y % 15
                    counts[word][z] += 1
                    if y in endpoints:
                        check(word == 'YX' and j == 0 and endpoints[y] == ('XY', i, j, k))
                        doubles[z] += 1
                    else:
                        endpoints[y] = (word, i, j, k)
                    y = 16*y-1
    for values, expected in ((counts['XY'],8440), (counts['YX'],8551), (doubles,118),
                             (Counter(y % 15 for y in endpoints),16873)):
        check(values == {z: expected for z in range(15)})
    print('PASS | terminal through 224 per phase',
          'XY', counts['XY'][0], 'YX', counts['YX'][0], 'doubles', doubles[0],
          'distinct', len(endpoints)//15)


def grid(B, steps, q):
    """Generate the numerator by modular arithmetic with independent axis periods."""
    P = q * prod(d for _, d, _ in steps)
    state = Counter({(0, 1): 1})
    p = P
    for m, d, off in steps:
        # Distinguish congruence classes at current precision p until division.
        cache = {}
        nxt = Counter()
        for (total, u), weight in state.items():
            if u not in cache:
                launch, edges = u, []
                for t in range(P):
                    quotient, remainder = divmod(m*launch-off, d)
                    if not remainder:
                        edges.append((t, quotient % (p//d)))
                    launch = (B*launch-1) % p
                cache[u] = edges
            for t, a in cache[u]:
                nxt[total+t, a] += weight
        state = nxt
        p //= d
    check(p == q)
    return [[state[s, z] for s in range(len(steps)*P)] for z in range(q)]


def admissible(steps, q):
    """Test every block between two waits. A terminal wait uses an identity row."""
    for i in range(len(steps)-1):
        p = q * prod(d for _, d, _ in steps[i:])
        M = D = 1
        for m, d, _ in steps[i:-1]:
            M, D = M*m, D*d
            if gcd(M-D, p) != 1:
                return False
    return True


def exact(A, P, m, v):
    h, r = divmod(v, P)
    return sum(A[r+w*P] * comb(h-w+m-1, m-1) for w in range(m))


def direct_budget(B, steps, q, stop):
    """Iterate a single V-step at a time, independently of period lifting."""
    p = q * prod(d for _, d, _ in steps)
    state = [Counter() for _ in range(stop)]
    state[0][1] = 1
    for m, d, off in steps:
        nxt = [Counter() for _ in range(stop)]
        for t, layer in enumerate(state):
            for u, weight in layer.items():
                if t+1 < stop:
                    state[t+1][(B*u-1) % p] += weight
                y, r = divmod(m*u-off, d)
                if not r:
                    nxt[t][y % (p//d)] += weight
        state = nxt
        p //= d
    return state


def check_rows():
    last = (1, 1, 0)
    # Entries are B, horizontal actions, Q, and the expected unit test.
    # An identity row creates an independent terminal V run.
    trials = [(16, (X,), 15, True),
              (16, (X,Y), 15, True), (16, (Y,X), 15, True),
              (16, (X,Y,last), 15, True), (16, (Y,X,last), 15, True),
              (16, (X,X,last), 15, False),
              (16, (X,Y,X), 3, True), (16, (Y,X,Y), 3, True),
              (16, (Z,X,Z,X), 3, True),
              (16, (Z,X,Z,X,last), 3, True),
              (729, ((3,1,1),)*5+(last,), 7, True),
              (729, ((3,1,1),)*6+(last,), 7, False)]
    tested = gaps = moments = address = 0
    for B, steps, q, good in trials:
        check(admissible(steps, q) == good)
        m = len(steps)
        P = q * prod(d for _, d, _ in steps)
        grid_rows = grid(B, steps, q)
        stop = (m+2)*P
        direct = direct_budget(B, steps, q, stop)
        for z, row in enumerate(grid_rows):
            check(sum(row) == P**(m-1))
            address += sum(row)
            for v, labels in enumerate(direct):
                check(exact(row, P, m, v) == labels[z])
                tested += 1
        hist = [[sum(row[w*P:(w+1)*P]) for w in range(m)] for row in grid_rows]
        if good:
            check(all(h == hist[0] for h in hist))
            for z, row in enumerate(grid_rows):
                for r in range(P):
                    for d in range(m-1):
                        check(sum((row[r+w*P]-grid_rows[0][r+w*P])*w**d
                                  for w in range(m)) == 0)
                        moments += 1
                g = [layer[z] - layer[0] for layer in direct]
                check(g[P:] == g[:-P])
                check(sum(g[:P]) == 0)
                c = 0
                cumulative = []
                for h in g:
                    c += h
                    cumulative.append(c)
                check(cumulative[P:] == cumulative[:-P])
                gaps += 2*(stop-P)
            print('EXACT | slots', m, 'P', P, 'common wrap counts', hist[0])
        else:
            if steps == (X,X,last):
                check([h[0] for h in hist] == [3035,3035,3037,3036,3037]*3)
            print('EXACT | nonunit slots', m, 'P', P, 'first block', [h[0] for h in hist])
    print('PASS | mixed tables', len(trials), 'legal grid vectors', address,
          'coefficients', tested, 'conditional moments', moments, 'phase gaps', gaps)


if __name__ == '__main__':
    two_slots()
    terminal()
    check_rows()
