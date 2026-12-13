"""CH09 (67)-(74). Integer data and rank calculations for the three plates."""
from collections import Counter
from fractions import Fraction
from ch09_geometry import row_data, require


def position(h):
    if not h:
        return (), 0
    return (1,) + tuple(a+1 for a in h[:-1]), sum(h)


def read(u, y):
    if not u:
        require(y == 0)
        return ()
    require(u[0] == 1 and min(u) >= 1)
    past = tuple(t-1 for t in u[1:])
    require(y >= sum(past))
    return past+(y-sum(past),)


def descendants(x, n):
    if n == 0:
        yield x
        return
    y = 4*x+1
    for _ in range(71):
        yield from descendants(y, n-1)
        if y % 3 == 0:
            return
        y = ((4 if y % 3 == 1 else 2)*y-1)//3
    raise ValueError("unverified length")


def data():
    rows = row_data(9)
    sizes = [len(r) for r in rows]
    require(sizes == [1,2,6,18,41,130,399,1186,3591,10684])
    ranks = {k:i for i,k in enumerate(rows[9])}
    last = []
    factors = []
    unique = set()
    for j,row in enumerate(rows):
        if j >= 2:
            c = sizes[j-1]
            r = ranks[next(reversed(row))+(0,)*(9-j)]
            last.append(r)
            factors.append(Fraction(r*c,c-1))
        if j > 0:
            colors = Counter(x%3 for x in row.values())
            require(colors[0] == sizes[j-1])
            if j >= 2:
                require(colors[1] >= sizes[j-2])
            if j < 9:
                require(sizes[j+1] >= sizes[j]+colors[0]+colors[1])
        for h,x in row.items():
            u,y = position(h)
            key = u+(0,)*(9-j)+(y,)
            require(key not in unique and read(u,y) == h)
            unique.add(key)
            if not j:
                continue
            require((y == sum(z-1 for z in u[1:])) == (h[-1] == 0))
            if h[-1]:
                parent = h[:-1]+(h[-1]-1,)
                require(position(parent) == (u,y-1))
            else:
                parent = h[:-1]
                w = 1+(parent[-1] if parent else 0)
                require(position(parent) == (u[:-1],y) and u[-1] == w)
                require(x == 4*rows[j-1][parent]+1)
    require(len(unique) == 16058)
    require(last == [7333,9234,10332,10544,10661,10674,10682,10683])
    require(all(a>b for a,b in zip(factors,factors[1:])))
    require({position(h)[0][1:]+(sum(h),):x for h,x in rows[2].items()} ==
            {(1,0):21, (2,1):13, (2,2):17, (2,3):11, (2,4):7, (2,5):9})
    for j,parts in [(4,[8,33]),(5,[23,107])]:
        require([sum(h[0]==a for h in rows[j]) for a in range(2)] == parts)
    slices = [list(descendants(x,3)) for x in rows[2].values()]
    require(list(map(len,slices)) == [23,22,10,10,26,39])
    require(sum(slices,[]) == list(rows[5].values()))
    for step in (1,3):
        q = [1]
        for i in range(1,4):
            q = [y for x in q for y in descendants(x,step)]
            require(q == list(rows[step*i].values()))
    require([sum(sizes[i:i+3]) for i in (1,4,7)] == [26,570,15461])
    for end in (1,3,9):
        ordinals = {}
        for first,stop in ((2,3),(4,9)):
            if stop > end:
                continue
            launches = [(j,h) for j in range(first,stop+1) for h in rows[j-1]]
            ordinals.update({k:i for i,k in enumerate(launches,1)})
        seen = set()
        for v in range(1,end+1):
            for h in rows[v]:
                slots = [0]*{1:0,3:1,9:2}[end]
                for j in range(2,v+1):
                    i = int(j>3)
                    rank = ordinals[j,h[:j-1]]
                    require(rank > slots[i])
                    slots[i] = rank
                code = tuple(slots)+(sum(h),)
                require(code not in seen)
                seen.add(code)
    from math import ceil
    require(1+2*ceil(Fraction(6740,46512)*Fraction(29,10)**24) == 36280797709)
    for n in range(6):
        m = 3**n
        for x in rows[3].values():
            delta = (3*x+1)*((4**m-1)//3)
            require(delta % (3*m) == m)
    return rows, last


if __name__ == '__main__':
    rows, last = data()
    print('CH09 launch coordinates, faces, widths and ternary blocks OK |',
          sum(map(len,rows)), 'addresses')
