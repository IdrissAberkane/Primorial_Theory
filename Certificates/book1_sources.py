"""Independent finite checks for the Book I source comparisons. Standard Python 3."""
from collections import Counter
from itertools import product
from math import gcd, prod


def refinement():
    addresses = fibres = 0
    for factors in ((), (3,), (2, 3, 5), (4, 9, 5), (8, 3, 25), (16, 27, 7)):
        d = prod(factors)
        lifts = [(d // q) * pow(d // q, -1, q) for q in factors]
        for x in range(d):
            assert sum(x % q * a for q, a in zip(factors, lifts)) % d == x
            assert sum(lifts) % d == 1 % d
            addresses += 1
        for r in (2, 3, 5, 6):
            # Histogram with nonconstant weights and empty parents.
            fine = [((j + 1)**2 + (j % 5)) % 11 if j % d % 4 else 0 for j in range(d*r)]
            if d == 1:
                fine[0] = 1
            base = [sum(fine[a::d]) for a in range(d)]
            w = sum(base)
            assert w > 0
            inc = d*r * sum(x*x for x in fine) - d * sum(y*y for y in base)
            assert inc*r == d * sum((r*x - base[i % d])**2 for i, x in enumerate(fine))
            tv = sum(abs(d*r*x - w) for x in fine) - r * sum(abs(d*y - w) for y in base)
            cancellation = 0
            for a, count in enumerate(base):
                charges = [d*r*x - w for x in fine[a::d]]
                assert len(charges) == r and sum(charges) == r * (d*count - w)
                cancellation += min(sum(max(t, 0) for t in charges), sum(max(-t, 0) for t in charges))
                fibres += 1
            assert tv == 2*cancellation
    print('CRT inversions', addresses, 'weighted fibre decompositions', fibres)


def slices():
    count = empty = 0
    for m in range(1, 13):
        for d in range(-9, 10):
            g = gcd(d, m)
            step = m // g
            for a in range(-5, 6):
                for b in range(m):
                    indices = [i for i in range(31) if (a+d*i-b) % m == 0]
                    if (b-a) % g:
                        assert not indices
                        empty += 1
                    else:
                        first = (b-a)//g * pow(d//g, -1, step) % step
                        assert indices == list(range(first, 31, step))
                        assert [a+d*i for i in indices] == [a+d*first+d*step*j for j in range(len(indices))]
                    count += 1
    # Events E inside a slice S, and its exterior, on the grid of masses with denominator 12.
    triples = [(a, b, 12-a-b) for a in range(13) for b in range(13-a)]
    events = sharp = 0
    for x, y in product(triples, repeat=2):
        a, b = sum(x[:2]), sum(y[:2])
        err = sum(abs(i-j) for i, j in zip(x, y)) // 2
        if err >= b:
            continue
        assert a >= b-err > 0
        # Absolute conditional error <= TV / (b/12), cleared of both denominators.
        gap = abs(x[0]*b-y[0]*a)
        assert gap <= err*a
        events += 1
        sharp += 0 < gap == err*a
    assert sharp > 0
    print('progression slices', count, 'empty', empty, 'conditional laws', events, 'positive equality cases', sharp)


def kids(x):
    yield 'V', 4*x+1
    if x % 3 == 2:
        yield 'A', (2*x-1)//3
    if x % 3 == 1:
        yield 'C', (4*x-1)//3


def parent(y):
    if y % 8 == 5:
        return 'V', (y-1)//4
    if y % 8 == 1:
        return 'C', (3*y+1)//4
    return 'A', (3*y+1)//2


def addresses():
    windows = 0
    for root in (1, 5, 7, 13, 121):
        # A nonroot here reaches 1 by the deterministic backward map, hence cannot cycle.
        ancestor = root
        for _ in range(80):
            if ancestor == 1:
                break
            ancestor = parent(ancestor)[1]
        assert ancestor == 1
        stack = [(root, (), 0)]
        seen = set()
        while stack:
            x, history, depth = stack.pop()
            assert x not in seen
            seen.add(x)
            for before, k in history:
                assert (before+1) * 2**(depth-k) <= (x+1) * 3**(depth-k)
                windows += 1
            if len(history) == 12:
                continue
            for step, y in kids(x):
                if (x, y) == (1, 1):
                    continue
                assert parent(y) == (step, x)
                stack.append((y, history+((x, depth),), depth + (step != 'V')))
    tests = 0
    for j in range(1, 7):
        a = c = 0
        for y in range(1, 2**15, 2):
            u = y
            suffix = ''
            for _ in range(2*j):
                letter, u = parent(u)
                suffix += letter
            lower = suffix == 'A'*(2*j)
            upper = suffix[:j] == 'C'*j
            assert lower == ((y+1) % (2*4**j) == 0)
            assert upper == ((y-1) % (2*4**j) == 0)
            a += lower
            c += upper
            tests += 1
        assert a == c == 2**14//4**j
    assert all(not any(s == 'A' and y % 3 == 2 for s, y in kids(x)) for x in (5, 7, 9))
    print('suffix bounds', windows, 'equal-cost backward cylinder pairs', tests)


def assignment_checks():
    for j in range(30):
        x = (4**(3*j+1)-1)//3
        z = dict(kids(x))['C']
        assert dict(kids(4*x+1))['A'] == 2*z+1
        assert (z % 3, (2*z+1) % 3) == [(1, 0), (2, 2), (0, 1)][j % 3]
        if j:
            assert z == 64*prev+49
        prev = z
    codes = 0
    for y in range(1, 4097):
        j = y % 16
        d = 3 if j < 8 else 5 if j < 15 else 1
        u = (d*y+15)//16
        assert (u < y or u == y == 1) and 16*u - (-d*j % 16) == d*y
        codes += 1
    for n in range(3, 16):
        lo = 2**(n-1)
        size = lo//2
        old = [parent(i)[1] for i in range(lo+1, 2*lo, 2)]
        assert sum(t < lo for t in old) == sum(t >= 2*lo for t in old) == (size+2)//3
    # Missing-depth identities can be checked at bounded depth without deciding reachability.
    def missing(x, k):
        while x > 1 and k >= 0:
            s, x = parent(x)
            k -= s != 'V'
        return int(k < 0)

    counts = 0
    for k in range(1, 13):
        left = right = 0
        for n in range(1, 513):
            x = 2*n-1
            a, c, v = n//2, (n+3)//4, (n+1)//4
            assert a+c+v == n
            left += missing(x, k)
            # New terms of the three parent progressions, in the odd coordinate.
            if n % 2 == 0:
                right += missing(6*a-1, k-1)
            elif n % 4 == 1:
                right += missing(6*c-5, k-1)
            else:
                right += missing(2*v-1, k)
            assert left == right
            counts += 1
    print('30 launch pairs, code inversions', codes, '13 ambient bands, missing-window identities', counts)


if __name__ == '__main__':
    refinement()
    slices()
    addresses()
    assignment_checks()
