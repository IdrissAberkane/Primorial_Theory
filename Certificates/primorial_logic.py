"""Finite tests for Session 028. All decisions use integers or fractions."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29)


def twin_test():
    starts = {i for i in range(210) if gcd(i*(i+2), 210) == 1}
    counts = [sum((x+h) % 210 in starts for x in starts) for h in (0, 6, 2)]
    assert len(starts) == 15 and counts == [15, 3, 0]
    print('Sieve on 210, shifts 0, 6, 2 |', counts)


def weights(k):
    # Return integer masses on the common wheel, including both unresolved tails.
    zero, nonzero = [], []
    m = prod(PRIMES[:k])
    t = s = m
    for q in PRIMES[:k]:
        assert t % q == s % q == 0
        zero.append(t//q)
        nonzero.append(s-s//q)
        t -= zero[-1]
        s -= nonzero[-1]
    assert t == prod(q-1 for q in PRIMES[:k]) and s == 1
    assert sum(zero)+t == sum(nonzero)+s == m
    return m, zero+[t], nonzero+[s]


def read(x, k, is_zero):
    return next((i for i, q in enumerate(PRIMES[:k]) if (x % q == 0) == is_zero), k)


def direct_counts():
    for k in range(1, 6):
        m, t, s = weights(k)
        for z, prediction in ((True,t),(False,s)):
            actual = [0]*(k+1)
            for x in range(m):
                actual[read(x, k, z)] += 1
            assert actual == prediction
    print('CRT stop counts | both rules on five wheels through', m)


def subset_sums(row):
    totals = [0]
    for n in row:
        totals += [v+n for v in totals]
    return totals


def modulus():
    # The final bit means every index beyond k, or none.
    # This includes the extremizers for each earlier tail.
    k = 9
    m, t, s = weights(k)
    a, b = subset_sums(t), subset_sums(s)
    assert len(set(b)) == len(b)
    cutoffs = [m//prod(PRIMES[:i]) for i in range(2,k+1)]
    found = [0]*len(cutoffs)
    seen = 0
    for x, u in enumerate(b):
        for y in range(x):
            seen += 1
            delta = abs(u-b[y])
            diff = x ^ y
            assert b[diff] <= 3*delta
            first = (diff & -diff).bit_length()-1
            if first < k:
                assert delta >= (PRIMES[first]-2)*(m//prod(PRIMES[:first+1]))
            for i, radius in enumerate(cutoffs):
                if delta > radius:
                    break
                assert not diff & ((1 << (i+2))-1)
                found[i] = max(found[i], abs(a[x]-a[y]))
    assert found == [sum(t[i:]) for i in range(2,k+1)]
    print('Modulus |',len(a),'predicates,', seen,'pairs,',len(found),'sharp radii')
    # Check that every real target is covered by the finite prefix intervals.
    partial = subset_sums(t[:-1])
    spans = sorted(partial)
    assert spans[0] == 0 and spans[-1]+t[-1] == m
    assert all(v-u <= t[-1] for u,v in zip(spans,spans[1:]))


def connectives():
    _, _, s = weights(5)
    b = subset_sums(s)
    sharp = False
    for x, y, z in product(range(len(b)), repeat=3):
        delta = abs(b[x]-b[y])
        cut = abs(b[x & z]-b[y & z])
        assert cut <= 2*delta and abs(b[x | z]-b[y | z]) <= 2*delta
        sharp |= cut == 2*delta and delta > 0
    assert sharp
    print('Sharp scalar connective bound |',len(b)**3,'triples')


def grid():
    # Two lists of lengths a,b on the odd wheel 3*5.
    k = 2
    m, _, weights_s = weights(k)
    weights_s[0] += weights_s.pop()
    draws = [read(x, k, False) % k for x in range(m)]
    assert [draws.count(i) for i in range(k)] == weights_s
    count = 0
    for a,b in product((1,2),repeat=2):
        f = sum(max(g[:a]) < max(g[a:]) for g in product(draws, repeat=a+b))
        cdf = [0, weights_s[0], m]
        assert f == sum(cdf[j]**a*(cdf[j+1]**b-cdf[j]**b) for j in range(k))
        if a == b:
            assert 2*f < m**(a+b)
        count += m**(a+b)
    # A single vertical CRT address gives the entire Cartesian list of draws.
    hist = {}
    for z in range(m**3):
        row = tuple(tuple((z//q**l)%q for q in PRIMES[:k]) for l in range(3))
        hist[row] = hist.get(row, 0)+1
    assert len(hist) == m**3 and set(hist.values()) == {1}
    print('Ordered lists |',count,'grids and',len(hist),'vertical addresses')


def ordered_limits_table():
    # Bound the remaining probability by the chance some Y falls in the tail.
    lengths = (1, 4, 16, 64)
    expected = ((241,601,852,957), (105,302,602,847),
                (28,101,299,576), (6,24,89,277))
    for a, row in zip(lengths, expected):
        for b, value in zip(lengths, row):
            low = h = Q(0)
            m = 1
            for q in PRIMES + (31,37,41):
                m *= q
                H = 1-Q(1,m)
                low += h**a*(H**b-h**b)
                h = H
            assert round(1000*low) == round(1000*(low+1-h**b)) == value
    print('Ordered-limit table | 16 rounded entries with certified tails')


def robin():
    # Cross-check the geometric product including omitted prime factors.
    limit = 30030
    sig = [0]*(limit+1)
    for d in range(1,limit+1):
        for n in range(d,limit+1,d):
            sig[n] += d
    checks = 0
    for k in range(2,6):
        m, t, _ = weights(k)
        for a in product(range(5), repeat=k+1):
            pairs = list(zip((2,)+PRIMES[:k],a))
            n = prod(q**j for q,j in pairs)
            if not 5040 < n <= limit:
                continue
            B = prod(1-Q(1,q**(j+1)) for q,j in pairs)
            assert 2*B*m/t[-1] == Q(sig[n],n)
            checks += 1
    m,t,_ = weights(3)
    assert Q(t[-1],m)==Q(16,35) and Q(sig[10080],10080)==Q(39,10)
    assert Q(t[-1],m)*Q(sig[10080],2*10080)==Q(156,175)
    print('Robin factor identity |',checks,'profiles and the record 10080')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    twin_test()
    direct_counts()
    modulus()
    connectives()
    grid()
    ordered_limits_table()
    robin()
