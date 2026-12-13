"""CH09.THM018 and CH09.PROP008. Exact integer paths and phase censuses."""
from collections import Counter


def check(ok):
    if not ok:
        raise ArithmeticError("CH09 iterated phase check")


def census():
    """All reduced prefixes including the root and terminal V tails, no X cutoff."""
    data = {}
    pending = [(1, 0, 0, 1, "")]
    while pending:
        x, v, k, peak, w = pending.pop()
        # A failed uniqueness or size test aborts the certificate, never a branch.
        check(x not in data and len(data) < 5374)
        data[x] = (v, k, peak, w)
        if v < 8:
            y = 4*x+1
            pending.append((y, v+1, k, max(y, peak), w+"V"))
        if x % 3 == 2:
            pending.append(((2*x-1)//3, v, k+1, peak, w+"A"))
        elif x % 3 == 1 and x > 1:
            y = (4*x-1)//3
            pending.append((y, v, k+1, max(y, peak), w+"C"))
    counts = Counter(v for v, _, _, _ in data.values())
    check([counts[i] for i in range(9)] == [1, 2, 6, 18, 41, 130, 399, 1186, 3591])
    check(len(data) == 5374)
    check(sorted((k, x) for x, (_, k, _, _) in data.items() if k >= 38)
          == [(38, 31), (39, 41), (40, 27)])
    return data


def path(word):
    """Independent forward evaluation in u=(x+1)/2. Return the visited odds."""
    u = 1
    result = [1]
    for letter in word:
        if letter == "V":
            u = 4*u-1
        elif letter == "A":
            check(u % 3 == 0)
            u = 2*u//3
        else:
            check(letter == "C" and u % 3 == 1 and u > 1)
            u = (4*u-1)//3
        result.append(2*u-1)
    return result


def clock(q):
    ticks = {}
    x = 1
    for j in range(q):
        ticks[x] = j
        x = (4*x+1) % q
    check(x == 1 and len(ticks) == q)
    return ticks


def trajectory(data):
    prefix = "VAVVAAAVCVCCCVAAAAVAAAAACACAAAVCAAACAACAC"
    w = prefix+"CAAAACA"
    xs = path(w)
    check(xs[-8:] == [121, 161, 107, 71, 47, 31, 41, 27])
    check(data[27] == (8, 40, 3077, w) and data[31][:3] == (8, 38, 3077))
    for i, x in enumerate(xs):
        v = w[:i].count("V")
        check(data[x] == (v, i-v, max(xs[:i+1]), w[:i]))
    check(path(prefix+"VAAAAA")[-7:] == [121, 485, 323, 215, 143, 95, 63])
    check(2*121+1 == 3**5 and 161+1 == 2*3**4 and 485+1 == 2*3**5)
    check(2429+1 == 10*3**5 and xs[19:25] == [2429, 1619, 1079, 719, 479, 319])
    runs = [xs[i:i+5] for i in (14, 20, 42)]
    check(runs == [[3077, 2051, 1367, 911, 607],
                   [1619, 1079, 719, 479, 319],
                   [161, 107, 71, 47, 31]])
    expected = [(40, 769, 1498), (391, 148, 634), (139, 220, 58),
                (79, 52, 25), (12, 21, 3)]
    for s, row in enumerate(zip(*runs)):
        q = 3**(6-s)
        check(row == tuple(2**(s+1)*3**(4-s)*(1+9*j)-1 for j in (2, 1, 0)))
        check(len({x % q for x in row}) == 1)
        check({x % (3*q) for x in row} == {row[0] % q + q*t for t in range(3)})
        tick = clock(3*q)
        labels = tuple(tick[x % (3*q)] for x in row)
        check(labels == expected[s])
        check(all((b-a-(-1)**s*q) % (3*q) == 0 for a,b in zip(labels,labels[1:])))
    tick = clock(2187)
    for x, j, bits in [(3077,40,81), (1619,769,1539), (161,1498,2997),
                       (31,192,385), (27,2051,4103)]:
        check(tick[x % 2187] == j)
        y = (4**(j+1)-1)//3
        check(y.bit_length() == bits and (y-x) % 2187 == 0)


def first_visits(data):
    # Each tuple gives the exact V count, X depth and actual odd representative.
    expected = {
        3077: [(6,8,3077)],
        1619: [(7,13,1619), (8,2,154709), (8,13,93473), (8,17,36611)],
        161: [(8,34,161)],
        31: [(7,6,30649), (8,10,21901), (8,12,17527), (8,38,31)],
        27: [(8,12,39393), (8,16,109377), (8,40,27)]
    }
    for target, hits in expected.items():
        actual = sorted((v,k,x) for x,(v,k,_,_) in data.items() if (x-target) % 2187 == 0)
        check(actual == hits)
    check(data[30649][2] == 34481)
    check(data[1457] == (6,8,1457,"VAVCAAVAVAVCVC"))
    check(path(data[1457][3]+"AAAAAA")[-7:] == [1457,971,647,431,287,191,127])
    for q, wait, count in [(81,40,5), (243,121,2), (729,364,1)]:
        check(clock(q)[q-1] == wait)
        hits = [x for x,(v,_,_,_) in data.items() if v <= 6 and (x+1) % q == 0]
        check(len(hits) == count and 1457 in hits and all(data[x][0] == 6 for x in hits))
    targets = [(v, k, x) for x,(v,k,_,_) in data.items() if (x+1)%243 == 0]
    check([min(v for v,k,x in targets if k<=d) for d in range(4,9)] == [8,8,8,7,6])
    check([(data[x][0],data[x][1],x) for x in (137537,4373,1457)]
          == [(8,4,137537),(7,7,4373),(6,8,1457)])
    print("Lift minima 6, 7, 8 Vs. Modulo 2187 the first 31 phase is 30649 at 7 Vs.",
          "The first 27 phase has 3 representatives at 8 Vs.")


def coverage(data):
    profiles = {
        243: ([1,3,9,27,68,161,235,243,243], [9,33,74,128,187,221,236,243]),
        729: ([1,3,9,27,68,195,474,703,729],
              [9,33,84,166,278,403,505,588,650,687,708,716,722,727,728,728,728,728,729])
    }
    for q, (v_counts, k_counts) in profiles.items():
        by_v = [len({x % q for x,(v,_,_,_) in data.items() if v <= c}) for c in range(9)]
        by_k = [len({x % q for x,(_,k,_,_) in data.items() if k <= c})
                for c in range(len(k_counts))]
        check((by_v, by_k) == (v_counts, k_counts))
        print("Modulus", q, "by V ceiling", by_v, "by X ceiling at most eight Vs", by_k)


if __name__ == "__main__":
    nodes = census()
    trajectory(nodes)
    first_visits(nodes)
    coverage(nodes)
    print("PASS | CH09 rolls |", len(nodes), "prefixes, five lifted triples,",
          "first minus-one hits at six Vs for four, five and six trits")
