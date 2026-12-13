"""CH09.THM015. Check the last X on complete Muhammad rows from odd root 1."""
from collections import Counter


def require(ok):
    if not ok:
        raise ArithmeticError("CH09 row or phase count")


def rows_through(n):
    rows = [{"": 1}]
    seen = {1}
    for _ in range(n):
        row = {}
        for w, x in rows[-1].items():
            w, x = w + "V", 4*x + 1
            for _ in range(256):
                require(x not in seen and x % 2 == 1)
                seen.add(x)
                row[w] = x
                if x % 3 == 0:
                    break
                if x % 3 == 1:
                    w, x = w + "C", (4*x - 1)//3
                else:
                    w, x = w + "A", (2*x - 1)//3
            else:
                raise ArithmeticError("horizontal column not verified to termination")
        rows.append(row)
    return rows


def launches(row, q):
    # Compute independently in u. Check each letter and phase at every parent.
    leaves = {}
    for w, x in row.items():
        u = (x + 1)//2
        visits = set()
        for d in range(3*q):
            if u % 3 != 2:
                letter, y = ("A", 2*u//3) if u % 3 == 0 else ("C", (4*u - 1)//3)
                address = w + "V"*d + letter
                require(address not in leaves and (letter, y % q) not in visits)
                leaves[address] = 2*y - 1
                visits.add((letter, y % q))
            u = 4*u - 1
        require(len(visits) == 2*q)
    require(len(set(leaves.values())) == 2*q*len(row))
    return leaves


def check():
    rows = rows_through(11)
    sizes = list(map(len, rows))
    require(sizes == [1, 2, 6, 18, 41, 130, 399, 1186, 3591, 10684, 32132, 96907])
    births = [{w: x for w, x in row.items() if w.endswith(("A", "C"))}
              for row in rows]
    tri = [1, 2, 4]
    while len(tri) < len(rows):
        tri.append(sum(tri[-3:]))
    first, tests = {}, 0
    for q in (1, 3, 9, 27):
        counts = []
        total = Counter()
        for v, born in enumerate(births):
            total.update((x + 1)//2 % q for x in born.values())
            counts.append(tuple(total[b] for b in range(q)))
            require(sum(counts[v]) + 1 == sizes[v])
        first[q] = next(v for v, values in enumerate(counts) if min(values) >= 2)
        if q == 3:
            require(counts[2:4] == [(2, 1, 2), (6, 5, 6)])
            require(counts[9] == (3625, 3490, 3568))
            require(counts[10] == (10798, 10685, 10648))
            # These certify lower bounds at 19 and 29, without enumerating those rows.
            require(min(counts[10]) + 2*sizes[11] == 204462)
            numerator, den = 6740*29**21, 46512*10**21
            require(2*((numerator + den - 1)//den) == 1487588574)
        for v in range(3*q, len(rows)):
            B = v - 3*q
            t = B + 1
            block = launches(rows[t], q)
            # Remove the last X, then all trailing Vs to find the previous X.
            actual = {w: x for row in births[t:v+1] for w, x in row.items()
                      if w[:-1].rstrip("V").count("V") <= t}
            require(block == actual)
            hits = Counter((x + 1)//2 % q for x in block.values())
            for b in range(q):
                require(hits[b] == 2*sizes[t] >= 4*tri[B])
                require(counts[v][b] >= counts[B][b] + hits[b])
                tests += 1
            if (q, v) == (3, 9):
                require(sorted(x for x in block.values() if (x + 1)//2 % 3 == 0)
                        == [17, 35, 113, 227])
    require(first == {1: 2, 3: 3, 9: 5, 27: 6})
    print("PASS | CH09 row phases |", sum(sizes), "endpoints through 11 Vs |",
          tests, "phase comparisons | first ceilings for two births", first)


if __name__ == "__main__":
    check()
