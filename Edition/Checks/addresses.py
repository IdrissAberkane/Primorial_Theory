"""Independent finite checks of address, mirror and continuation prices."""

from collections import Counter
from itertools import product
from math import gcd, isclose, log


def carry():
    # Keep a joint table of original digit and actual destination. Infer the
    # optimal deterministic prediction from the largest entry in each row.
    cases = 0
    for n in range(1, 41):
        for d in range(1, 15):
            for t in range(n):
                table = [[0] * d for _ in range(d)]
                for i in range(n):
                    table[i % d][(i+t) % n % d] += 1
                optimum = n - sum(map(max, table))
                ignored = n - sum(row[(j+t) % d] for j, row in enumerate(table))
                a, u = divmod(n-t, d)
                b, v = divmod(t, d)
                truth = list(map(sum, zip(*table)))
                guessed = [sum(table[(i-t) % d]) for i in range(d)]
                tv = sum(abs(x-y) for x, y in zip(truth, guessed)) // 2
                s = n % d
                assert tv == min(s, d-s, v, d-v)
                if s:
                    assert ignored == t
                    assert optimum == (min(n-t, t) if a != b else a*d+max(0, u+v-d))
                else:
                    assert ignored == optimum == 0
                cases += 1
    return cases


def boundaries():
    # Verify the extremizing shape by the finite second-difference equation
    # and search all small integer assignments for the minimum half variation.
    cases = 0
    for r in range(2, 8):
        for allowed in product(range(2), repeat=r):
            if not 0 < sum(allowed) < r:
                continue
            start = allowed.index(0)
            seq = allowed[start:]+allowed[:start]
            profile = [0]*r
            lengths = []
            j = 0
            while j < r:
                if not seq[j]:
                    j += 1
                    continue
                i = j
                while j < r and seq[j]:
                    j += 1
                length = j-i
                lengths.append(length)
                for k in range(i, j):
                    profile[k] = (k-i+1)*(j-k)
            for i, label in enumerate(seq):
                if label:
                    assert 2*profile[i]-profile[i-1]-profile[(i+1) % r] == 2
            assert 6*sum(profile) == sum(t*(t+1)*(t+2) for t in lengths)
            assert sum((u-profile[i-1])**2 for i, u in enumerate(profile)) == 2*sum(profile)
            min_tv = {}
            for values in product(*[range(4) if x else (0,) for x in seq]):
                w = sum(values)
                tv = sum(abs(u-values[i-1]) for i, u in enumerate(values)) // 2
                assert sum((u-values[i-1])**2 for i, u in enumerate(values))*sum(profile) >= 2*w*w
                min_tv[w] = min(tv, min_tv.get(w, tv))
            for w in range(3*max(lengths)+1):
                assert min_tv[w] == (w+max(lengths)-1)//max(lengths)
            cases += 1
    return cases


def entropy(counter):
    total = sum(counter.values())
    return sum(c*log(total/c)/total for c in counter.values() if c)


def information(joint):
    x, y = Counter(), Counter()
    for (i, j), n in joint.items():
        x[i] += n
        y[j] += n
    return entropy(x)+entropy(y)-entropy(joint)


def phi(t):
    return sum(c*log(c)/2 for c in (1+t, 1-t) if c)


def mirror_info(q, r, c, data):
    joint = Counter((x % q, x % r) for x in data)
    orbits, moving = Counter(), Counter()
    loss = 0
    for (x, y), n in joint.items():
        a, b = (c-x) % q, (c-y) % r
        assert joint[a, b] == n
        orbits[min(x, a), min(y, b)] += n
        moving[x != a, y != b] += n
        loss += max(0, n-joint[a, y])
    information_cost = information(joint)-information(orbits)
    double = moving[True, True]
    assert double >= loss
    if double:
        assert information(joint) + 1e-12 >= information(moving)+double*phi(loss/double)/len(data)
    if len(data) == len(joint):
        assert isclose(information_cost, (loss/len(data))*log(2), abs_tol=1e-12)
    return loss


def mirrors():
    cases = 0
    for q in range(1, 9):
        for r in range(1, 9):
            if gcd(q, r) > 1:
                continue
            n = q*r
            pooled = 0
            for length in range(1, 2*n+1):
                drop = mirror_info(q, r, length-1, range(length))
                # Count the lattice pairs independently of the histogram.
                h = min(length % n, (-length) % n)
                matches = sum(q*abs(i)+r*abs(j)<h and (q*i+r*j-h) % 2 == 1
                              for i in range(-h//q, h//q+1)
                              for j in range(-h//r, h//r+1))
                assert drop == h-matches
                if length <= n:
                    pooled += drop
                cases += 1
            assert 6*pooled == (q*q-1)*(r*r-1)
            for t, u in ((0, 1), (-2, 3), (2, 3)):
                for l, m in ((2, 3), (3, 5), (4, 3)):
                    x = [t*i for i in range(l)]
                    y = [u*j for j in range(m)]
                    a = mirror_info(q, r, x[-1], x)
                    b = mirror_info(q, r, y[-1], y)
                    d = mirror_info(q, r, x[-1]+y[-1], [i+j for i in x for j in y])
                    assert l*m-d >= (l-a)*(m-b)
    assert mirror_info(3, 10, 31, range(6, 26)) == 6
    assert mirror_info(10, 21, 129, [35*i+6*j for i in range(4) for j in range(5)]) == 18
    assert mirror_info(2, 3, 2, [0, 1, 1, 2]) == 0
    return cases


def sharp_mirrors():
    # A two-element orbit and one or more fixed orbits on each side.
    # Use x -> -x modulo 4 and y -> -y modulo 3. Vary all four masses
    # and both possible signs of the bias inside the doubleton block.
    cases = 0
    for a, b, c, d in product(range(1, 5), repeat=4):
        for orient in range(-a, a+1):
            joint = Counter()
            for x, y in product((1, 3), (1, 2)):
                joint[x, y] = 3*(a+orient if (x == 1) == (y == 1) else a-orient)
            for x in (1, 3):
                joint[x, 0] = 6*b
            for x, mult in ((0, 1), (2, 2)):
                joint[x, 0] = 4*mult*d
                for y in (1, 2):
                    joint[x, y] = 2*mult*c
            binary = Counter({(1, 1): a, (1, 0): b, (0, 1): c, (0, 0): d})
            loss = sum(max(0, n-joint[-x % 4, y]) for (x, y), n in joint.items())
            assert loss == 12*abs(orient)
            target = information(binary)+a*phi(abs(orient)/a)/(a+b+c+d)
            assert isclose(information(joint), target, abs_tol=1e-12)
            cases += 1
    return cases


def blocks():
    # Build edges backwards. A target y and a bit charge b determine
    # the entire input class modulo 3**11, including the revealed trit.
    m = 3**10
    states = [r for r in range(m) if r % 3]
    menu = [[] for _ in range(3*m)]
    for bit in range(1, 7):
        inverse = pow(2**bit, -1, 3*m)
        for y in states:
            source = (3*y+1)*inverse % (3*m)
            menu[source].extend((bit, y))
    assert all(len(menu[i]) == (4 if i % 3 else 0) for i in range(3*m))
    edges = [(r, *menu[r], *menu[r+m], *menu[r+2*m]) for r in states]
    f = [0]*m
    saved = []
    for t in range(1, 70):
        g = [0]*m
        for r, a, i, b, j, c, k, d, l, e, u, z, v in edges:
            g[r] = max(min(a+f[i], b+f[j]), min(c+f[k], d+f[l]), min(e+f[u], z+f[v]))
        f = g
        if t >= 64:
            saved.append(f)
    assert all(saved[-1][r]-saved[0][r] == 11 for r in states)
    assert min(saved[0][r] for r in states) == 131
    assert max(saved[0]) == 144 and sum(saved[0]) == 5466619
    raw = {r: min(5*saved[i][r]-11*(i+64) for i in range(5)) for r in states}
    offset = min(raw.values())
    h = {r: x-offset for r, x in raw.items()}
    assert (max(h.values()), sum(h.values()), h[31], h[8543]) == (63, 1472979, 44, 24)

    def works(x, b):
        v = (x << b)-1
        return v % 9 in (3, 6) and 5*b+h[v//3 % m] <= 11+h[x % m]

    assert all(any(works(x, b) for b in range(1, 7)) for x in range(3*m) if x % 3)
    prefix = (2, 3, 2, 4, 1, 1, 4, 1, 2, 3, 2, 1, 1, 1, 4, 1, 1, 5, 1, 1, 1, 1)
    x = 31
    total = peak = 0
    for n in range(1, 513):
        bit = prefix[n-1] if n <= len(prefix) else next(i for i in range(1, 7) if works(x, i))
        z = (x << bit)-1
        assert z % 9 in (3, 6)
        x = z//3
        total += bit
        peak = max(peak, 5*total-11*n)
        if n == 12:
            assert x == 3851
        if n == 22:
            assert x == 8543 and total == 43 and peak == 11
        if n >= 22:
            assert 5*total-11*n+h[x % m] <= -3
        assert x**5 * 3**(5*n) < 2**(40+11*n)
    return len(states), 3*len(states)


if __name__ == "__main__":
    print("Cyclic digit experiments", carry())
    print("Run patterns", boundaries())
    print("Mirror intervals", mirrors())
    print("Fixed-marginal information equalities", sharp_mirrors())
    print("Allowance states and all lifts", blocks())
