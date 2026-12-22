"""Arithmetic at physical zero. Only integer operations enter the window proof."""
from itertools import combinations
from math import isqrt, prod
from fractions import Fraction


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


CERTIFICATES = (
    (3,6,5,5), (9,7,5,11), (30,9,7,5), (12,16,5,5),
    (243,24,7,3), (72,40,5,9), (315,72,11,9), (6129,135,5,11),
    (5610,258,13,5), (22260,505,23,9), (282285,1001,7,5),
    (128112,1950,7,3), (1556667,3330,13,3)
)


def window_proof():
    # The lower endpoint is ceil(sqrt(y+1)) for a twin centre y.
    end = 2
    for y in (6,12,30):
        assert prime(y-1) and prime(y+1) and y+1 <= (end+1)**2
        end = y-2
    for k,n,a,t in CERTIFICATES:
        y = k << n
        assert n >= 2 and (2**n-1)**2 > y+1
        assert pow(a,y//2,y+1) == y
        # Trace of a norm-one root to power y/4, using only operations mod y-1.
        u,v = 2,t
        for bit in bin(y//4)[2:]:
            middle = (u*v-t) % (y-1)
            if bit == '0':
                u,v = (u*u-2) % (y-1),middle
            else:
                u,v = middle,(v*v-2) % (y-1)
        assert u == 0
        assert y+1 <= (end+1)**2 and y-2 > end
        end = y-2
    assert end >= 10**1000
    print('16 overlapping certified intervals from 3 through', len(str(end)), 'digits')


def charge(rows):
    return sum((len(s)-1)*(len(s)-3) for s in rows)


def depth():
    p = 11717
    x = p*p
    assert prime(p) and 91**1000 < x**241 < 92**1000 and 113**1000 < x**277
    labels = (97,101,103,113)
    large = (11783,11779,11813,11801,11887,11777)
    factors = [(11779,),labels]+[pair+(r,) for pair,r in zip(combinations(labels,2),large)]
    assert len(factors) == 8
    rows = []
    for fs in factors:
        m = prod(fs)
        assert p+3 <= m <= x and prime(m-2)
        assert len(fs) == len(set(fs)) and all(prime(q) and q > 92 for q in fs)
        rows.append({q for q in fs if q <= p})
    assert list(map(len,rows)) == [0,4]+[2]*6
    for i,expected in enumerate([0,0,2]):
        for history in combinations(labels,i):
            assert charge(row for row in rows if row.isdisjoint(history)) == expected
    for d in range(101):
        f = (d-1)*(d-3)
        assert f*(d*(d-1)-3*d+4) == f*(d-2)**2 >= 0


def physical():
    ps = [q for q in range(5,24) if prime(q)]
    rows = {}
    for y in range(30,529,6):
        m = y+1
        if not prime(y-1) or any(m % (q*q) == 0 for q in ps):
            continue
        if not any(m == q*r for q in ps for r in ps):
            rows[y] = {q for q in ps if m % q == 0}
    assert [y for y in rows if 349 <= y <= 420] == [354,384,402,420]
    assert len(rows) == 36 and rows[384] == {5,7,11}
    samples = [(25,528,21),(349,419,0),(349,420,1)]
    for i in range(len(ps)+1):
        for history in combinations(ps,i):
            for lo,hi,twins in samples:
                left = {y:s for y,s in rows.items() if lo <= y <= hi and s.isdisjoint(history)}
                assert charge(left.values()) == 3*twins
                n = len(left)
                hits = sum(map(len,left.values()))
                if n:
                    mu = Fraction(hits,n)
                    var = sum((len(s)-mu)**2 for s in left.values()) / n
                    assert (var-(mu-1)*(3-mu))*n == 3*twins
                total = neg = pos = mixed = 0
                recovered = set()
                for y,s in left.items():
                    j = 0
                    while (j+1)**3 <= y+1:
                        j += 1
                    total += all(q <= j for q in s) + all(q > j for q in s)
                    for q,r in combinations(s,2):
                        neg += (q%3 == r%3 == 2)
                        pos += (q%3 == r%3 == 1)
                        mixed += (q%3 != r%3)
                        if q*r >= j*j:
                            candidates = [m for m in range(j**3,(j+1)**3) if m%6 == 1 and m%(q*r) == 0]
                            assert candidates == [y+1]
                            recovered.add(y)
                assert recovered == {y for y,s in left.items() if len(s)==3}
                assert 2*total-3*n+hits == twins
                assert mixed == 2*neg and pos%3 == 0 and n-hits+2*neg+2*(pos//3) == twins
                assert any(sum(1+len(s) for y,s in left.items() if y//6%a == b)%2
                           for a in range(9,24,2) for b in range(a)) == bool(twins)


def parity():
    # Check the rank of the class comparisons over the two-element field.
    for p in (23,101,199):
        basis = {}
        width = (p*p-p-2)//6+1
        for a in range(p//3+1,p+1):
            if a%2:
                for j in range(a):
                    row = sum(1 << k for k in range(j,width,a))
                    while row and row.bit_length() in basis:
                        row ^= basis[row.bit_length()]
                    if row:
                        basis[row.bit_length()] = row
        assert len(basis) == width
    assert sum(Fraction(1,q*q) for q in (3,5,7))+Fraction(1,14) < Fraction(1,4)


if __name__ == '__main__':
    depth()
    physical()
    parity()
    window_proof()
    print('Depth, 128 histories on three volumes, residues, cubic strips and parity verified.')
