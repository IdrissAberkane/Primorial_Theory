"""Pure ACV launches and a swap with an independent uniform residue.

Execute the odd-integer maps directly, then compare the counts with the
height progressions and the overlap calculation. No external inputs.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations


def launches(a, n):
    """Include every legal pure prefix, with one vote per launch."""
    rows = defaultdict(list)
    x = a
    for t in range(1, n+1):
        x = 4*x+1
        for b in (2, 4):
            y, d = x, 0
            while (b*y-1) % 3 == 0:
                y, d = (b*y-1)//3, d+1
                h = y.bit_length()
                if h <= n:
                    rows[h].append((d, b, t, y))
    return rows


def height_row(a, d, b):
    """Residue of the bit length and its period, by integer comparisons."""
    m = 3**d
    t = {(1, 2): (m-1)//2, (1, 4): m,
         (-1, 2): m, (-1, 4): (m+1)//2}[a, b]
    assert ((3*a+1)*pow(4, t, 3*m)-(1+3*(b-3))) % (3*m) == 0
    num, den = abs(3*a+1)*b**d, 3*m
    # Find the bit length of the leading term by scaling by a power of two.
    z = ((num << (2*d))//den).bit_length()-2*d
    return (2*t+z) % (2*m), 2*m


def swap(rows, q):
    """Count all ordered pairs of replies, retaining or forgetting height."""
    counts = Counter((h, y % q, u) for h, row in rows.items()
                     for d, b, t, y in row for u in range(q))
    pooled = Counter()
    marked = hidden = 0
    for (h, r, u), count in counts.items():
        pooled[r, u] += count
        marked += max(0, count-counts[h, u, r])
    for (r, u), count in pooled.items():
        hidden += max(0, count-pooled[u, r])
    total = sum(counts.values())
    return F(hidden, total), F(marked, total)


def overlap(row, q):
    c = Counter(y % q for d, b, t, y in row)
    return sum(min(i, j) for i in c.values() for j in c.values())


def check(a):
    n = 4096
    rows = launches(a, n)
    m = sum(map(len, rows.values()))
    pairs = sum(len(row)**2 for row in rows.values())
    assert (m, len(rows), pairs) == ((2043, 1401, 3531) if a == 1
                                    else (2042, 1401, 3532))
    if a == 1:
        panel = {h: row for h, row in rows.items() if 1011 <= h <= 1028}
        assert {h: sorted(y % 3 for d, b, t, y in row) for h, row in panel.items()} == {
            1015: [2], 1016: [0, 2], 1021: [0], 1022: [1], 1027: [1], 1028: [0, 1, 2]}
        assert swap(panel, 3) == (0, F(10, 27))
    differences = defaultdict(list)
    for h, row in sorted(rows.items()):
        assert len(row) == len({d for d, b, t, y in row})
        for d, b, t, y in row:
            r, p = height_row(a, d, b)
            assert h % p == r and 3**d <= 2*n+1
        for (d, b, t, y), (e, c, u, z) in combinations(sorted(row), 2):
            differences[d, b, e, c].append((h, y-z))
    for (d, b, e, c), data in differences.items():
        for q in (3, 9, 27, 81):
            for i, (h, diff) in enumerate(data):
                assert h == data[0][0]+2*i*3**e
                assert (diff-data[i % q][1]) % q == 0
            assert len({diff % q for h, diff in data[:q]}) == min(len(data), q)
    for q in (3, 9, 27, 81, 243, 729):
        common = sum(overlap(row, q) for row in rows.values())
        assert m <= common <= pairs
        if q <= 27:
            hidden, marked = swap(rows, q)
            assert hidden <= marked == 1-F(common, q*m)
        for cap in range(8):
            short = [[v for v in row if v[0] <= cap] for row in rows.values()]
            excess = common-sum(overlap(row, q) for row in short)
            tail = sum(4*d-2 for row in rows.values() for d, b, t, y in row if d > cap)
            assert 0 <= excess <= pairs-sum(len(row)**2 for row in short) <= tail
    print('PASS pure launches from', a, m, 'outputs,', pairs, 'ordered pairs at equal height')


def constant(a):
    """Count compatible pairs and bound the series after 48 depths."""
    older, partial = [], F(1)
    for e in range(1, 49):
        current = [height_row(a, e, b) for b in (2, 4)]
        assert current[0] != current[1]
        hits = sum(h % p == r for h, _ in current for r, p in older)
        assert hits <= 2*(e-1)
        partial += F(2*hits, 3**e)
        if e == 12:
            assert partial == F(306673, 177147)
        if e == 32:
            assert partial == F(3207915775583777, 1853020188851841)
        older.extend(current)
    upper = partial+F(2*e+1, 3**e)
    assert partial == F(138090255383053573850465, 79766443076872509863361)
    assert F('1.731182312466575003') < partial <= upper < F('1.731182312466575004')
    return partial


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    check(1)
    check(-1)
    assert constant(1) == constant(-1)
    print('PASS 1011–1028 bit swap 0 and 10/27, both overlap constants through depth 48')
