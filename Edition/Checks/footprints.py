"""Independent finite checks for TARIFF.PROP009, TARIFF.THM007–009."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod
from collections import Counter


def primes(y):
    return [q for q in range(2, y + 1)
            if all(q % h for h in range(2, isqrt(q) + 1))]


def free_clocks():
    for sizes in product(range(1, 6), repeat=2):
        for L in range(1, 12):
            masks = [sum(1 << t for t in range(L) if (t - a) % n == 0)
                     for n in sizes for a in range(n)]
            least = {0: 0}
            for mask in masks:
                for before, cost in list(least.items()):
                    after = before | mask
                    least[after] = min(least.get(after, L + 1), cost + 1)
            assert least[(1 << L) - 1] == min(L, *sizes)


def shared_lengths():
    total = 0
    for a,b in product(range(2,7),repeat=2):
        period = lcm(a,b)
        for A,B in product(range(1<<a),range(1<<b)):
            passing = [t for t in range(period)
                       if not (A >> (t%a) & 1 or B >> (t%b) & 1)]
            if passing:
                D = (1+A.bit_count())*(1+B.bit_count())
                assert max(y-x for x,y in zip(passing,passing[1:]+[passing[0]+period]))<=D
                assert len(passing)*D>=period
            total+=1
    for R in range(1,11):
        assert [t for t in range(1<<R)
                if all(t%(2<<i)!=1<<i for i in range(R))] == [0]
    return total


def footprint(A, qs):
    return sum(len({v % q for v in A} - {0}) for q in qs)


def proth(p):
    t = 1 << (p.bit_length() - 1)
    qs = primes(p)
    # First enumerate coefficients; then independently scan adjacent integers.
    rows = {b: {1 + k*b for k in range(1, min(b, (p*p-2)//b + 1), 2)}
            for i in range(1, (p*p).bit_length()) for b in (1 << i,)}
    all_sites = set.union(*rows.values())
    assert len(all_sites) == sum(map(len, rows.values()))
    actual = {v for v in all_sites if v > p}
    expected = {v for v in range(p+2, p*p, 2)
                if v-1 < ((v-1) & (1-v))**2}
    assert expected == actual
    assert sum(len(s) for b, s in rows.items() if b <= t) == t-1
    assert sum(len(s) for b, s in rows.items() if b > t) == (p*p-2)//(2*t)
    assert len(actual) == t-1+(p*p-2)//(2*t)-sum(v <= p for v in all_sites)
    assert all(1+t*r in actual for r in range(2, t))
    assert all(1+2*t*r in actual for r in range(1, (p*p-2)//(2*t)+1))
    # The intervals are exact before lower-edge deletion, accounting for r=0.
    for q in qs[1:]:
        real = {((v-1)*pow(t, -1, q)) % q for v in all_sites}
        if q < t:
            assert len(real) == q
            continue
        missing = set()
        for r in range(q):
            first = r or q
            if first < t or (first + q*(first % 2))*t + 1 < p*p:
                continue
            small = False
            for i in range(1, t.bit_length()-1):
                u = 1 << i
                j, k = divmod(r*u, q)
                if j % 2 and 0 < k < t//u:
                    small = True
                    break
            if not small:
                missing.add(r)
        assert set(range(q)) - real == missing, (p, q, real, missing)
    assert footprint(set(range(p+2, p+2+2*p, 2)), qs) == sum(q-1 for q in qs)
    if p == 17:
        assert sorted(rows[32]) == [33, 97, 161, 225]
        assert (len(actual), footprint(actual, qs)) == (18, 50)
    # Pierpont needs precisely two nonzero marks.
    if p >= 11:
        pier = {a*b+1 for a in (2**j for j in range((p*p).bit_length()))
                for b in (3**i for i in range((p*p).bit_length()))
                if p < a*b+1 < p*p}
        assert all(v % 2 or v % 3 == 1 for v in pier)
        assert all(len({v % q for v in pier}) > 1 for q in qs)


def lucas():
    vs = [2, 1]
    for _ in range(512):
        vs.append(vs[-1]+vs[-2])
    for n in range(2, 513):
        for m in range(3, n, 2):
            if n % m == 0:
                assert 1 < vs[n//m] < vs[n] and vs[n] % vs[n//m] == 0
    witnesses = 0
    for q in primes(50000):
        v = 3 % q
        seen = False
        for j in range(1, 17):
            n = 1 << j
            if not v:
                assert not seen
                seen = True
                witnesses += 1
                assert (q % (4*n), q % 5) in {
                    (1, 1), (1, 4), (2*n-1, 2), (2*n-1, 3)}
            v = (v*v-2) % q
    assert witnesses >= 5
    # For all small pairs of trial sets test the largest-moved-row obstruction.
    for a,b in combinations([3,7,47,2207,4870847], 2):
        for p,q in combinations(primes(17), 2):
            both = any((a+h)%p == (b+h)%q == (a+h)%q == (b+h)%p == 0
                       for h in range(p*q))
            assert both == ((b-a) % (p*q) == 0)
    return witnesses


def output():
    for y in [3, 5, 7, 11, 13]:
        qs = primes(y)[1:]
        P = lcm(*(q*(q-1) for q in qs))
        M = prod(qs)
        assert set(Counter(n*pow(2, n, M) % M for n in range(P)).values()) == {P//M}
    for size in (5, 12, 31, 64, 101):
        for start in [1, size, 3*size]:
            for q in primes(size)[1:]:
                hist = Counter(n*pow(2,n,q)%q for n in range(start,start+size))
                assert sum(h*(h-1) for h in hist.values()) * q <= 6*size*size
    for z in [5,7,11,13]:
        qs = primes(z)
        P = prod(qs)
        for sign in (-1,1):
            values = [n*(2**n)+sign for n in range(1,(z*z).bit_length())
                      if z < n*(2**n)+sign <= z*z]
            counts = [sum(gcd(v+h,P)==1 for v in values) for h in range(P)]
            assert not any(counts[1::2])
            for k in range(1,len(values)+1):
                joint = sum(prod(Fraction(q-len({v%q for v in subset}),q)
                                 for q in qs[1:]) for subset in combinations(values,k))
                assert joint == Fraction(sum(comb(s,k) for s in counts[::2]),P//2)


if __name__ == '__main__':
    free_clocks()
    print(shared_lengths(), "shared-clock checks")
    tests = primes(509)[2:]
    for p in tests:
        proth(p)
    witnesses = lucas()
    output()
    print(f'Passed. 275 clock problems, {len(tests)} Proth windows, '
          f'{witnesses} dyadic Lucas divisors, joint residue and moment checks.')
