"""CH09 (29)–(34). Compare an odd-integer traversal with a trit-only census."""
from collections import Counter


def check(ok):
    if not ok:
        raise ArithmeticError('CH09 extremum mismatch')


def trit_scan(start, kmax, vmax, r, root=False):
    """Stop at depth kmax. The active residue always has r+kmax-k trits."""
    q = 3**r
    mod = [q*3**(kmax-k) for k in range(kmax+1)]
    agenda = [(3, 0, 1, 2)] if root else [(start % mod[0], 0, 0, 0)]
    births = Counter()
    while agenda:
        a, k, v, e = agenda.pop()
        if k == kmax:
            continue
        if v < vmax:
            agenda.append(((4*a-1) % mod[k], k, v+1, e+2))
        t = a % 3
        if t < 2:
            b = ((2*a if t == 0 else 4*a-1)//3) % mod[k+1]
            births[k+1, v, e+t+1, b % q] += 1
            agenda.append((b, k+1, v, e+t+1))
    return births


def scan(vmax=13, kmax=71, r=3):
    """Independent scan on x. Count the initial root as one visited state."""
    q = 3**r
    todo = [(5, 0, 1, 2)]
    counts, visited = Counter(), Counter({0: 1})
    depths = [0]*(vmax+1)
    leaders = [[] for _ in depths]
    while todo:
        x, k, v, e = todo.pop()
        visited[v] += 1
        if k == kmax:
            continue
        if v < vmax:
            todo.append((4*x+1, k, v+1, e+2))
        t = x % 3
        if t:
            h = 3-t
            y = ((x << h)-1)//3
            todo.append((y, k+1, v, e+h))
            counts[k+1, v, e+h, ((y+1)//2) % q] += 1
            if k+1 > depths[v]:
                depths[v], leaders[v] = k+1, []
            if k+1 == depths[v]:
                leaders[v].append((y, e+h))
    return counts, visited, depths, [sorted(s) for s in leaders]


def decode(u):
    """Undo one whole trailing A run and its preceding C or V."""
    rev = []
    while u != 1:
        check(0 < u and len(rev) < 84)
        b = (u & -u).bit_length()-1
        z = (u >> b)*3**b
        is_c = z % 4 == 1
        rev.append(('C' if is_c else 'V')+'A'*b)
        u = (3*z+1)//4 if is_c else (z+1)//4
    return ''.join(reversed(rev))


def run(u, w):
    for a in w:
        check(a == 'V' or (a == 'A' and u % 3 == 0)
              or (a == 'C' and u % 3 == 1 and u > 1))
        u = 4*u-1 if a == 'V' else (2*u if a == 'A' else 4*u-1)//3
    return u


def coeffs(counts, k, ceiling):
    row = Counter()
    for (depth, v, e, b), n in counts.items():
        if depth == k and v <= ceiling:
            row[e, b] += n
    return row


def capacity(m, b, q):
    return max(0, 1+(m-(b or q))//q)


def valuation(t):
    check(t > 0)
    d = 0
    while t % 3 == 0:
        t //= 3
        d += 1
    return d


def staircase():
    start = 'VAVVAAAVC'
    check(run(1, start) == 41 and decode(41) == start)
    check(coeffs(trit_scan(1, 5, 4, 4, True), 5, 4)[14, 41] == 1)
    check((1 << 14)//3**5 == 67)
    for n in range(1, 82):
        x = 3**n
        t = 4*x+1
        for j in range(n+1):
            check(t == 1+4**(j+1)*3**(n-j))
            if j == n-1:
                check(valuation(4*t+2) == 2+valuation(2*n+1))
            t = (4*t-1)//3
    word = start+'VCCC'
    u = run(1, word)
    check(u == 385)
    rows = []
    for rail in 'VVCCVCCCCCC':
        d = valuation(4*u-1)
        core = (4*u-1)//3**d
        r = d-int(rail == 'C')
        check(r >= 0)
        step = rail + 'A'*r
        y = run(u, step)
        check(y == (1 << r)*core)
        rows.append((u, d, core, step, y))
        u = y
        word += step
    check(u == 14 and len(word) == 48 and word.count('V') == 8)
    check(word == decode(u))
    check(coeffs(trit_scan(385, 32, 3, 3), 32, 3) == {(46, 14): 1})
    check(385*2**46//3**32 == 14)
    return rows


def verify():
    counts, visited, depths, leaders = scan()
    check(counts == trit_scan(1, 71, 13, 3, True))
    check(sum(n for v, n in visited.items() if v <= 8) == 5374)
    check(depths == [0, 1, 5, 9, 12, 21, 31, 34, 40, 46, 53, 57, 64, 70])
    check(leaders == [[], [(3, 3)], [(9, 11)], [(57, 20)], [(135, 26)],
                      [(897, 43)], [(993, 59)], [(4719, 66)], [(27, 68)],
                      [(74625, 89)], [(17439, 98)], [(14110713, 114)],
                      [(26430375, 126)], [(81147, 127), (1187907243, 141)]])
    for v, row in enumerate(leaders):
        for x, e in row:
            u = (x+1)//2
            w = decode(u)
            check(w.count('V') == v and w[-1] != 'V')
            check(len(w)-v == depths[v] and 2*len(w)-w.count('A') == e)
            check(run(1, w) == u and u % 3 == 2)
    for k, e, b, m, c in [(38, 65, 16, 27, 2), (39, 67, 21, 36, 4),
                          (40, 68, 14, 24, 2)]:
        check(coeffs(counts, k, 8) == {(e, b): 1})
        check((1 << e)//3**k == m and capacity(m, b, 27) == 1)
        check([u for u in range(1, m+1) if u % 9 == b % 9
               and u % c == b % c] == [b])
    check([sum(coeffs(counts, i, 8).values()) for i in range(34, 42)] ==
          [9, 6, 3, 2, 1, 1, 1, 0])
    check(coeffs(counts, 70, 13) == {(127, 20): 1, (141, 8): 1})
    check(not coeffs(counts, 71, 13))
    print('PASS | exact trit and odd scans. States, births, joint cells',
          sum(visited.values()), sum(counts.values()), len(counts))
    print('PASS | 8 Vs, 5374 states. First tie at 13 Vs. Maxima', depths)
    print('PASS | 81 launcher checks and eleven rails', len(staircase()))


if __name__ == '__main__':
    verify()
