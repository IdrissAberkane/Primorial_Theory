"""Cross-check Muhammad coordinates against a chronological walk and a decoded hull."""
from collections import defaultdict
from itertools import product


def require(good):
    if not good:
        raise ValueError('Muhammad geometry mismatch')


def row_data(v):
    """Odd coordinate. The extra test is a guard against a failed finiteness claim."""
    rows = [{(): 1}]
    for _ in range(v):
        row = {}
        for address, parent in rows[-1].items():
            x, j = 4*parent + 1, 0
            while True:
                require(j <= 70)
                row[address+(j,)] = x
                if x % 3 == 0:
                    break
                x = ((4 if x % 3 == 1 else 2)*x - 1)//3
                j += 1
        rows.append(row)
    return rows


def direct(v):
    """Half-coordinate u. Store the number of preceding Vs separately for each X."""
    todo = [(1, 0, ())]
    grouped = defaultdict(list)
    unique = set()
    while todo:
        u, t, times = todo.pop()
        x = 2*u-1
        require(x not in unique and len(times) <= 70)
        unique.add(x)
        h = tuple(times.count(i) for i in range(1, v+1))
        require(times == tuple(i for i, n in enumerate(h, 1) for _ in range(n)))
        grouped[h].append((t, x))
        if t < v:
            todo.append((4*u-1, t+1, times))
        if u % 3 == 0:
            todo.append((2*u//3, t, times+(t,)))
        if u != 1 and u % 3 == 1:
            todo.append(((4*u-1)//3, t, times+(t,)))
    return {h: sorted(points) for h, points in grouped.items()}


def hull_sites():
    return {(a,b,c) for a,b,c in product(range(2), range(5), range(5))
            if b <= 4*a and 4*c <= 8+4*a+b}


def check():
    rows = row_data(8)
    counts, caps = [], []
    for v, row in enumerate(rows):
        stacks = direct(v)
        require(stacks.keys() == row.keys())
        for h, x in row.items():
            first = max((i for i,n in enumerate(h,1) if n), default=0)
            expected = [(j,rows[j][h[:j]]) for j in range(first,v+1)]
            require(stacks[h] == expected and expected[-1] == (v,x))
            require(all(y == 4*z+1 for (_,z),(_,y) in zip(expected,expected[1:])))
            if first:
                p = list(h)
                p[first-1] -= 1
                require(tuple(p) in row)
        for i in range(1,v+1):
            p = [0]*v
            p[i-1] = 1
            if i % 3 == 2:
                p[0] = 1
            require(tuple(p) in row)
        if v:
            require(sum(x%3 == 0 for x in row.values()) == len(rows[v-1]))
        counts.append(len(row))
        caps.append(sum(map(len,stacks.values())))
        require(caps[-1] == sum(counts))
    require(counts[:5] == [1,2,6,18,41] and caps[:5] == [1,3,9,27,68])
    require(caps[-1] == 5374)
    require(set(rows[2]) == {(a,b) for a in range(2) for b in range(4*a+1)})
    lengths = [max(h[-1] for h in rows[3] if h[:-1] == p) for p in rows[2]]
    require(lengths == [2,3,0,0,3,4])
    prism = hull_sites()
    require(len(prism) == 24 and set(rows[3]) <= prism)
    require(prism - rows[3].keys() == {(1,b,c) for b in (1,2) for c in (1,2,3)})
    for a,b in ((0,0),(1,0),(1,4)):
        require((a,b,0) in rows[3] and (a,b,2+a+b//4) in rows[3])
    print('PASS  Muhammad geometry. Exact rows', counts, 'cumulative counts', caps,
          'prism seats', len(prism), 'forbidden', len(prism)-len(rows[3]))


if __name__ == '__main__':
    check()
