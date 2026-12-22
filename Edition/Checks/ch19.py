"""Small independent checks for the packet and entropy calculations in Chapter 19.

Run with python3 -B ch19.py. No inputs or writes. Entropy comparisons on finite
experiments use floating point. The 13000-step example uses integers throughout.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, factorial, gcd, isqrt, log


def signed_budget():
    """Compare all events and all point remainders with the compact program."""
    cases = 0
    for q in range(2, 6):
        for used in product(range(4), repeat=q):
            for r in range(4):
                total = sum(used)+r
                if not total:
                    continue
                v = [q*x-total for x in used]
                expect = q*r + max(v[i]+sum(max(z, 0) for j, z in enumerate(v)
                                             if i != j) for i in range(q))
                events = max(q*r+sum(v[i] for i in group)
                             for n in range(1, q+1)
                             for group in combinations(range(q), n))
                points = max(sum(max(0, z+q*r*(i == j)) for j, z in enumerate(v))
                             for i in range(q))
                assert expect == points == events
                cases += 1
    counts = [sum(12//d for d in range(1, 13) if 12 % d == 0 and d % 3 == a)
              for a in range(3)]
    assert counts == [7, 15, 6]
    assert sum(counts) == 28 and 3*min(counts) == 18
    assert sum(abs(a-b) for a, b in combinations(counts, 2)) == 18
    assert sum(max(3*x-28, 0) for x in counts) == 17
    return cases


def ancestor(y, k):
    paid = 0
    for _ in range(k):
        a = 3*y+1
        g = (a & -a).bit_length()-1
        paid += g
        y = a >> g
    return paid, y


def pattern_test(k, cutoff, weights):
    """Enumerate positive odds first. Classify them only by exact forward steps."""
    width = 2**cutoff
    blocks = defaultdict(list)
    for i in range(width):
        e, x = ancestor(2*i+1, k)
        if i < 2**e and e <= cutoff:
            blocks[e, x].append(i)
    total = sum(weights)
    jumps = sum(max(0, w-v) for w, v in zip(weights, [0]+weights))
    assert sum(len(I) for I in blocks.values()) == comb(cutoff, k)
    whole = used = packed = loss = ceiling = 0
    for (e, x), I in blocks.items():
        p = 2**e
        span = I[-1]-I[0]
        assert 2*span*3**k <= (2**(e-k)-1)*(3**k-2**k)
        full = actual = packable = 0
        for start in range(0, len(weights), p):
            if start+p <= len(weights):
                full += min(weights[start:start+p])
            if start+I[-1] >= len(weights):
                continue
            actual += min(weights[start+i] for i in I)
            classes = [0]*3
            for i in I:
                y = 2*(start+i)+1
                assert ancestor(y, k) == (e, x+2*(start//p)*3**k)
                classes[y % 3] += weights[start+i]
            packable += 3*min(classes)
        mass = min(actual, F(total, p))
        assert full <= mass
        assert p*mass >= total-(p-1+span)*jumps
        smallest = min(sum((2*i+1) % 3 == a for i in I) for a in range(3))
        assert packable >= 3*smallest*mass
        whole += len(I)*full
        used += len(I)*mass
        packed += packable
        loss += len(I)*(total - p*mass)*F(1, p)
        ceiling += len(I)*F(p-1+span, p)
    tail = F(sum(comb(cutoff, a) for a in range(k)), width)
    assert total*tail+loss == total-used
    assert loss <= jumps*ceiling
    assert ceiling <= (1+F(1, 2**(k+1)))*comb(cutoff, k)
    assert 0 <= whole <= used <= total and 0 <= packed <= total
    return whole, used, packed


def pattern_cuts():
    cases = 0
    for k in range(1, 5):
        for cutoff in range(k, 9):
            for shift in range(5):
                length = 2**cutoff+shift
                for data in ([1]*length, list(range(length, 0, -1)),
                             [(v*v+shift) % 7 for v in range(length)]):
                    pattern_test(k, cutoff, [0]*shift+data)
                    cases += 1
    sample = pattern_test(3, 10, [0]+[1]*1024)
    assert sample[1]-sample[0] >= 36
    print("1024 slots from odd 3, whole blocks, fibre mass, matched", *sample)
    return cases


def mask_projections():
    """Test the exact joint law, including a prime shared by two observations."""
    cases = 0
    for m in range(1, 5):
        for t in (1, 2, 3):
            step = 2**(m+1)
            for P in (1, 3, 9, 27):
                for q in (3, 5, 7, 11):
                    for length in range(1, 60):
                        ticks = Counter(((t+i*step) % P, (t+i*step) % q)
                                        for i in range(length))
                        cells = P*q
                        # Sum the negative excess on all cells, including empties.
                        actual = ((cells-len(ticks))*length
                                  + sum(max(length-cells*c, 0) for c in ticks.values()))
                        if gcd(q, P) == 1:
                            rem = length % cells
                            expected = rem*(cells-rem)
                        else:
                            expected = length*(cells-min(P, length))
                        assert actual == expected
                        cases += 1
    for q in (3, 5):
        labels = Counter(x % q for x in range(15) if gcd(x, 15) == 1)
        assert len(labels) == q-1 and labels[0] == 0
        assert set(labels.values()) == {8//(q-1)}
    return cases


def spin_transport():
    """Compare direct and dual extrema, then check the improved single-step cap."""
    cases = 0
    for length in (2, 3, 4):
        for a in product(range(-1, 2), repeat=length):
            for gaps in product((1, 2), repeat=length-1):
                def diffs(seq):
                    return [abs(x-y) for x, y in zip(seq, seq[1:])]
                score = max(sum(c*x for c, x in zip(a, z))
                            for z in product(range(-1, 2), repeat=length)
                            if all(d <= h for d, h in zip(diffs(z), gaps)))
                def budget(flow):
                    b = (0,)+flow+(0,)
                    return (sum(abs(c+u-v) for c, u, v in zip(a, b, b[1:]))
                            + sum(abs(u)*v for u, v in zip(flow, gaps)))
                assert score == min(budget(f) for f in product(range(-2, 3), repeat=length-1))
                cases += 1
    a = (1, -1, 1, 1, -1, -1)
    z = (1, 0, 1, 1, -1, -1)
    assert sum(x*y for x, y in zip(a, z)) == 5
    primes = [p for p in range(3, 150, 2)
              if all(p % i for i in range(2, isqrt(p)+1))]
    def spin(y):
        return sum(0 if y % p == 0 else (1 if 2*(y % p) < p else -1)
                   for p in primes if p*p <= y)
    for N in (16, 32, 64, 128, 256, 512, 1024, 2048, 4096):
        scale = 1
        h = 0
        for p in primes:
            if scale*p >= 4*N:
                break
            h += 1
            scale *= p
        for y in range(N, 2*N-1):
            def omega(a):
                return sum(a % p == 0 for p in primes if p*p <= y)
            diff = spin(y+1)-spin(y)
            assert diff == omega(y)+omega(y+1)-2*omega(2*y+1)
            assert abs(diff) <= 2*h
    return cases


def entropy(counter):
    size = sum(counter.values())
    return sum(c*log(size/c) for c in counter.values())/size


def conditional(data):
    size = sum(sum(c.values()) for c in data.values())
    return sum(sum(c.values())*entropy(c) for c in data.values())/size


def offset(values):
    e = b = 0
    for a in values:
        b = 3*b+2**e
        e += a
    return b, e


def contraction():
    """Check the block inequality directly on finite i.i.d. uniform exponents."""
    cases = positive = 0
    for j in (2, 4, 6):
        for m in (5, 7, 11):
            mixtures = defaultdict(Counter)
            for x in product(range(1, 4), repeat=j):
                B, _ = offset(x)
                code = tuple(tuple(sorted(x[i:i+2])) for i in range(0, j, 2))
                mixtures[code][B % m] += 1
            fraction = F(m*sum(min(c[a] for a in range(m))
                               for c in mixtures.values()), 3**j)
            assert 0 <= fraction <= 1
            positive += fraction > 0
            for k in (1, 2, 3):
                late = defaultdict(Counter)
                early = defaultdict(Counter)
                later_trits = defaultdict(Counter)
                for x in product(range(1, 4), repeat=k):
                    b, e = offset(x)
                    f = (b % 3**k, e)
                    late[f][b % m] += 1
                    later_trits[f, b % m][(b//3**k) % 3**j] += 1
                for x in product(range(1, 4), repeat=k+j):
                    b, e = offset(x)
                    early[b % 3**(k+j), e][b % m] += 1
                before = log(m)-conditional(late)
                after = log(m)-conditional(early)
                delta = j*log(3)-conditional(later_trits)
                assert after <= float(1-fraction)*before+delta+1e-12
                cases += 1
    assert positive
    # Efficiently exercise the actual contraction without spending any trit budget.
    for m in (5, 7):
        a = Counter({0: 8, 1: 2, 2: 1})
        for b in (Counter({i: i+1 for i in range(m)}),
                  Counter({i: 7 for i in range(m)}), Counter({2: 1, 4: 2})):
            c = Counter()
            for u, x in a.items():
                for v, y in b.items():
                    c[(u+v) % m] += x*y
            theta = m*min(b[i] for i in range(m))/sum(b.values())
            assert log(m)-entropy(c) <= (1-theta)*(log(m)-entropy(a))+1e-12
    return cases


def example():
    """Rational inequalities for the finite triple guarantee, including all logs."""
    def exp_lower(x):
        return sum(x**j/factorial(j) for j in range(30))
    assert F(141421, 100000)**2 < 2 and F(173206, 100000)**2 > 3
    assert 2*141421-100000-173206 > F(100000*5, 52)
    # The first three values of sqrt(3R+1)-sqrt(3R), R >= 2^-g.
    bounds = [F(36, 100), F(46, 100), F(57, 100)]
    for g, h in enumerate(bounds, 1):
        assert (1-h*h)**2 < 12*h*h/(2**g)
    assert sum(h/2**g for g, h in enumerate(bounds, 1))+F(1, 8) < F(1, 2)
    assert 1+2*146 == 293 and 146**2 > 2*10600
    assert exp_lower(F(5681, 1000)) > 293
    assert exp_lower(F(1610, 1000)) > 5
    assert exp_lower(F(1825, 1000)) > F(31, 5)
    assert 2088545**16 < 2**17*10**96
    # 3^(13000/16) = 3^812 sqrt(3).
    assert 800*3**812*173206*10**(6*10600) < 100000*1088545**10600
    delta = (1+F(5681, 1000)+F(1610, 1000)+F(5, 2)*F(1825, 1000)+F(1, 50))/2400
    assert delta < F(537, 100000)
    assert 4*delta < F(147, 1000)**2
    assert delta/2 < F(52, 1000)**2
    assert 1-F(147, 1000)-F(9750, 6500**2) > F(85, 100)
    assert exp_lower(F(1)) > 2 and sum(F(1, factorial(i)) for i in range(5))+F(1, 100) < F(11, 4)
    assert F(11, 4)**4 < 4**3
    return delta


if __name__ == "__main__":
    print("Signed budgets", signed_budget())
    print("Weighted cuts", pattern_cuts())
    print("Joint clock counts", mask_projections())
    print("Transport duals", spin_transport())
    print("Finite entropy comparisons", contraction())
    print("Certified deficit below", example())
    print("PASS")
