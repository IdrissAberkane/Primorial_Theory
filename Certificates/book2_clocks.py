"""Independent finite checks for Chapter 4. Replay odd integers and actual V ticks.

Run python3 -B Certificates/book2_clocks.py. All tests use integer arithmetic.
No period, terminal digit or affine coefficient is read from the manuscript.
"""
from collections import Counter
from itertools import product


def v(x, t):
    return ((3*x + 1) * (1 << (2*t)) - 1) // 3


def apply(x, word):
    for letter in word:
        if letter == 'V':
            x = 4*x + 1
        else:
            x, r = divmod((2 if letter == 'A' else 4)*x - 1, 3)
            if r:
                return None
    return x


def valuation(x):
    assert x
    e = 0
    while x % 3 == 0:
        e += 1
        x //= 3
    return e


def check_exchanges():
    """Compare growing and fixed budgets for every word of ordinary length 1 through 5."""
    words = comparisons = 0
    for length in range(1, 6):
        for letters in product('ACV', repeat=length):
            word = ''.join(letters)
            d = length - word.count('V')
            den = 3**d
            starts = [x for x in range(1, 2*den, 2) if apply(x, word) is not None]
            x, = starts
            # Avoid the C loop without changing the domain class.
            x += 2*den
            sign = (-1)**word.count('A')
            total = 10*den + (den-1)
            launches = [apply(v(x, i*den), word) for i in range(11)]
            fixed = [v(y, total-i*den) for i, y in enumerate(launches)]
            if not d:
                assert len(set(fixed)) == 1
                continue
            assert fixed == sorted(set(fixed))
            for seq in (launches, fixed):
                for i, y in enumerate(seq):
                    assert len(set(z % 9 for z in seq[i:i+9])) == min(9, len(seq)-i)
                    for j in range(i):
                        gap = i-j
                        scale = 3**valuation(gap)
                        assert (y-seq[j] - sign*gap) % (3*scale) == 0
                        comparisons += 1
            words += 1
    assert [v(apply(v(5, t),'A'), 6-t) for t in (0,3,6)] == [13653,14549,14563]
    return words, comparisons


def check_poles():
    waits = reflections = pairs = 0
    previous = [0]
    for k in range(1, 9):
        q = 3**k
        # Construct the clock by successive steps. Index every possible destination.
        x = 1
        phase = {}
        for t in range(q):
            phase[x] = t
            x = (4*x+1) % q
        assert x == 1 and len(phase) == q
        T = phase[q-1]
        assert 2*T+1 == q
        mirror = [(T-p) % q for p in range(q)]
        for p, r in enumerate(mirror):
            assert mirror[r] == p and mirror[(p+1) % q] == (r-1) % q
            assert r % (q//3) == previous[p % (q//3)]
            reflections += 1
        previous = mirror
        for letter, start, target in [('A', T, -1), ('C', q, 1)]:
            x = v(1, start)
            for j in range(k+1):
                m = 3**(k-j)
                assert valuation(x-target) == k-j
                # Look for the first exact hit at one digit more than the run left.
                y = x % (3*m)
                for wait in range(3*m):
                    if (y-target) % (3*m) == 0:
                        break
                    y = (4*y+1) % (3*m)
                else:
                    raise AssertionError('missing pole')
                assert wait == (m if letter == 'A' and j % 2 == 0 else 2*m)
                waits += 1
                x = apply(x,letter)
            assert x is None
        # Original neighbouring ticks must both allow the next k letters.
        hits = []
        x = 1
        for t in range(0, 3*q, 3):
            a, b = apply(x,'C'), apply(4*x+1,'A')
            assert b == 2*a+1
            match = phase[a % q] == phase[b % q]
            assert match == (apply(a,'A'*k) is not None and apply(b,'A'*k) is not None)
            if match:
                hits.append(t)
            pairs += 1
            x = v(x,3) % (3*q)
        assert hits == [(3*q-3)//2]
    return waits, reflections, pairs


def check_occupation():
    # Keep k+1 further digits for every division. Loop through original launch order.
    endpoints = 0
    for k in range(1, 9):
        q = 3**k
        x = 1
        outputs = []
        for t in range(1,q+1):
            x = (4*x+1) % (3*q*q)
            for letter in 'AC':
                y = apply(x,letter)
                while y is not None:
                    outputs.append(y)
                    assert len(outputs) < q
                    y = apply(y,letter)
        assert len(outputs) == q-1
        counts = Counter(y % 3 for y in outputs)
        assert [counts[i] for i in range(3)] == [q//3 - int(i==k%2) for i in range(3)]
        for r in range(1,k+1):
            m = 3**r
            c = Counter(y % m for y in outputs)
            # Twice the TV deviation times m(q-1).
            assert sum(abs(m*c[i]-(q-1)) for i in range(m)) <= 2*(m-1)**2
        endpoints += len(outputs)
    return endpoints


def check_spectrum():
    def signed(n, q):
        r = n % q
        return r if r*2 <= q else r-q
    assert [signed(13,q) for q in (2,3,5,7,11)] == [1,1,-2,-1,2]
    assert [signed(7,q) for q in (2,3,5)] == [signed(37,q) for q in (2,3,5)]
    assert [t for t in range(1,55) if 4**t % 109 == 1] == [18,36,54]
    assert all(v(145,t) % 109 == 145 % 109 for t in range(55))


if __name__ == '__main__':
    check_spectrum()
    words, comparisons = check_exchanges()
    waits, mirrors, pairs = check_poles()
    print(f'PASS | Book II clocks | {words} words, {comparisons} differences, {waits} first waits, '
          f'{mirrors} reflections, {pairs} adjacent pairs, {check_occupation()} pure outputs')
