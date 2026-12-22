"""Independent finite tests for CH08.THM010, CH08.THM012 and CH08.THM013.

Signed x coordinates throughout.  Empty expenditure rows are balanced.
The local slabs for THM013 check incidence identities only.  They make
no assumption about the infinite orbit, uniformity, or convergence.
Run from the repository root with python3 -B Edition/Checks/ch08.py.
"""
from collections import deque
from fractions import Fraction


def test_missing_mass():
    """Finite depth threshold and outward rounding for outstanding trit TV."""
    worst = (0, 1)
    for x in range(1, 2**15, 2):
        y = x
        hit = 0
        while y != 1 and hit < 113:
            even = 3*y + 1
            y = even // (even & -even)
            hit += 1
        assert y == 1
        worst = max(worst, (max(0, hit - 1), x))
    assert worst == (112, 26623)
    print("PASS | odd inputs below 2^15, worst X depth and witness", 2**14, *worst)
    bases = [Fraction(a, b) for a, b in ((3, 2), (3, 4), (1, 4), (98304, 98303))]
    for power, upper, threshold in (
        (9, (1577985, 723509, 210225, 1000012), 143),
        (11, (1746327, 673301, 148651, 1000014), 256),
    ):
        for u, base in zip(upper, bases):
            assert (u-1)**8 < 10**48 * base**power < u**8
        a, c, rho, correction = (Fraction(u, 10**6) for u in upper)
        floor = ((1-rho)/correction - (a+c)/3)/a
        assert floor > Fraction(threshold, 10000)
        print("PASS | exponent, lower bound under a permanent omission", power, "/ 8", floor)


def vertical(x):
    return 4 * x + 1


def horizontal(x):
    """Return (child, expenditure) or None at a blocked trit."""
    if x % 3 == 2:
        return (2 * x - 1) // 3, 1
    if x % 3 == 1:
        return (4 * x - 1) // 3, 2
    return None


def tv(hist):
    total = sum(hist)
    q = len(hist)
    assert total
    return Fraction(sum(abs(q * v - total) for v in hist), 2 * q * total)


def histogram(values, q):
    out = [0] * q
    for x in values:
        out[x % q] += 1
    return out


def expenditure_rows(root, cap, reduced):
    todo = [(root, 0, False)]
    seen = set()
    deleted = set()
    endpoints = [[0] * 3 for _ in range(cap + 1)]
    launches = [[0] * 3 for _ in range(cap + 1)]
    while todo:
        x, cost, birth = todo.pop()
        assert x % 2
        if reduced:
            assert x not in seen
            seen.add(x)
        endpoints[cost][x % 3] += 1
        launches[cost][x % 3] += int(birth)
        children = [(vertical(x), 2, False)]
        step = horizontal(x)
        if step:
            children.append((*step, True))
        for y, added, fresh in children:
            if cost + added > cap:
                continue
            if reduced and y == root:
                deleted.add((x, cost + added))
                continue
            todo.append((y, cost + added, fresh))
    assert len(deleted) <= 1
    return endpoints, launches, max((e for _, e in deleted), default=0)


def test_expenditures(cap=32):
    windows = recurrences = words = 0
    for root in (1, -1, 3, -3, 5, -5, 7, -7, 17, -17, 27, -27):
        for reduced in (False, True):
            t, b, last_deletion = expenditure_rows(root, cap, reduced)
            words += sum(map(sum, t))
            if root == 1 and reduced:
                assert b[8:12] == [[0, 0, 3], [1, 1, 2], [1, 1, 0], [1, 0, 0]]
            for e in range(max(2, last_deletion + 1), cap + 1):
                assert t[e] == [b[e][i] + t[e-2][(i-1) % 3] for i in range(3)]
                assert sum(t[e]) == sum(t[e-2]) + t[e-2][1] + t[e-1][2]
                assert sum(t[e]) <= 2**e
                recurrences += 1
            for a in range(max(6, last_deletion + 1), cap + 1):
                # Compute floor((a+6) log_3 2) without floating point.
                power = 0
                while 3**(power+1) <= 2**(a+6):
                    power += 1
                end = a + 6 + power
                if end > cap:
                    break
                d = sum(map(sum, b[a:a+6]))
                assert 0 < d < 2**(a+6) < 3**(end-a-5)
                unequal = [v for v in b[a:end+1] if len(set(v)) > 1]
                assert unequal and all(sum(v) * tv(v) >= Fraction(2, 3) for v in unequal)
                windows += 1
    print("PASS | signed expenditure visits, recurrences, windows", words, recurrences, windows)


def close_slab(n, sign, stride):
    """Keep arbitrary boundary seeds and close legal moves inside four bands."""
    pending = deque()
    reached = {i: set() for i in range(n-2, n+2)}
    for i in (n-2, n-1, n+1):
        for u in range(2**(i-1)+1, 2**i, 2):
            if (u + i) % stride == 0:
                pending.append(sign * u)
    while pending:
        x = pending.popleft()
        i = x.bit_length()
        if i not in reached or x in reached[i]:
            continue
        reached[i].add(x)
        pending.append(vertical(x))
        step = horizontal(x)
        if step:
            pending.append(step[0])
    return reached


def test_bands():
    pair_count = slabs = estimates = 0
    for n in range(5, 18):
        for sign in (-1, 1):
            for stride in (1, 5, 13):
                t = close_slab(n, sign, stride)
                colors = {i: histogram(row, 3) for i, row in t.items()}
                births = set()
                trit_two = set()
                for i in range(n-1, n+2):
                    for x in t[i]:
                        step = horizontal(x)
                        if not step:
                            continue
                        y, price = step
                        if i == n-1 and price == 2:
                            z = horizontal(vertical(x))[0]
                            assert z == 2*y + 1
                            assert y.bit_length() in (n-1, n)
                            assert z.bit_length() == y.bit_length() + 1
                            assert y % 8 == 1 and z % 8 == 3
                            assert (y if y.bit_length() == n else z) in t[n]
                            pair_count += 1
                        if y.bit_length() != n:
                            continue
                        assert y not in births
                        births.add(y)
                        if i == n-1 or i == n+1:
                            address = vertical(x) if i == n-1 else x
                            assert address in t[n+1] and address % 3 == 2
                            assert address not in trit_two
                            trit_two.add(address)
                tails = {vertical(x) for x in t[n-2]}
                assert t[n] == births | tails and not births & tails
                if stride == 1:
                    assert len(t[n]) == 2**(n-2)
                    m = 2**(n-4)
                    assert len(births) == 3*m
                    if sign == 1:
                        assert histogram(births, 3) == [m+(-1)**n, m-(-1)**n, m]
                assert colors[n-1][1] <= len(births) <= sum(colors[n][1:]) + colors[n+1][2]
                assert colors[n-2][1] <= len(t[n-1])
                slabs += 1
                if not (births and t[n-2] and t[n-1]):
                    continue
                for q in (3, 9, 27):
                    ep = {i: tv(histogram(t[i], q)) for i in (n-2, n-1, n)}
                    one = Fraction(1, 3)
                    c = max(0, one - ep[n-1]) * max(0, one - ep[n-2])
                    assert len(births) >= c * len(t[n-2])
                    if c:
                        assert c * tv(histogram(births, q)) <= (1+c)*ep[n] + ep[n-2]
                        estimates += 1
    print("PASS | signed local slabs, paired parents, positive-c estimates", slabs, pair_count, estimates)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    test_missing_mass()
    test_expenditures()
    test_bands()
