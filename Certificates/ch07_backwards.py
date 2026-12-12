"""CH07. Integer inverse-kernel tests, cycle formula and Haar decoding.
Columns are source residues.  Keep the transfer scaled by the count of
equiprobable carrier labels at every step.  No floating point arithmetic.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod


# Tuple order is multiplier, denominator, offset, scaled probability.
ACV = ((2, 3, 0, 2), (4, 3, 1, 1), (4, 1, 1, 1))


def code(ds):
    b = len(ds)
    return tuple((b, d, (-d*j) % b, 1) for j, d in enumerate(ds))


BOTH = code([15]*15+[1])
MIX = code([3]*8+[5]*7+[1])


def labels(branches, depth):
    """Enumerate all carrier inputs, check exact branch frequencies and remainders."""
    H = sum(w for _, _, _, w in branches)
    R = H**depth
    tail = H
    maps = []
    for j in range(H):
        eligible = [(i, m, d, c) for i, (m, d, c, w) in enumerate(branches)
                    if (d*j+c) % m == 0]
        assert len(eligible) == 1
        maps.append(eligible[0])
    counts = Counter()
    for x in range(R*tail):
        y = x
        word = []
        for _ in range(depth):
            i, m, d, c = maps[y % H]
            assert (d*y+c) % m == 0
            y = (d*y+c)//m
            word.append(i)
        counts[tuple(word), y % tail] += 1
    assert len(counts) == len(branches)**depth * tail
    for (word, _), n in counts.items():
        assert n == prod(branches[i][3] for i in word)
    return R*tail, len(counts)


def matrix(branches, Q):
    return [[((d*x+c)*pow(m, -1, Q) % Q, h) for m,d,c,h in branches] for x in range(Q)]


def update(rows, x):
    dest = [0]*len(x)
    for row, w in zip(rows, x):
        if w:
            for i, a in row:
                dest[i] += a*w
    return dest


def reduce_mod(x, q):
    assert len(x) % q == 0
    return [sum(x[j::q]) for j in range(q)]


def solve(rows, H):
    """Independent stationary solve. Last row fixes total mass one."""
    Q = len(rows)
    A = [[Fraction(0) for _ in range(Q+1)] for _ in range(Q)]
    for j,row in enumerate(rows):
        for i,k in row:
            A[i][j] += k
        A[j][j] -= H
    A[-1] = [Fraction(1)]*(Q+1)
    for col in range(Q):
        k = next(i for i in range(col,Q) if A[i][col])
        A[k],A[col] = A[col],A[k]
        lead = A[col][col]
        A[col] = [v/lead for v in A[col]]
        for k in range(Q):
            if k != col and A[k][col]:
                fac = A[k][col]
                A[k] = [a-fac*b for a,b in zip(A[k],A[col])]
    return [a[-1] for a in A]


def cycle(branches, Q):
    H = sum(a[-1] for a in branches)
    rows = matrix(branches,Q)
    mu = None
    periods = 0
    for j in range(Q):
        x = [int(i == j) for i in range(Q)]
        for _ in range(Q):
            x = update(rows, x)
        x[j] -= 1
        if mu is None:
            mu = x
        assert mu == x
        periods += 1
    assert min(mu)>0 and sum(mu) == H**Q-1
    assert update(rows,mu) == [H*v for v in mu]
    if Q <= 45:
        assert solve(rows, H) == [Fraction(v, H**Q-1) for v in mu]
    # Check exact recurrence for the signed errors of all point masses
    # at selected times, using the common column calculated above.
    for j in {0, 1 % Q, Q//2, Q-1}:
        z = [-a for a in mu]
        z[j] += H**Q-1
        start = z
        for _ in range(Q):
            z = update(rows,z)
        assert z == start
    return mu, periods


def check_cycles():
    total = solves = reductions = 0
    for branches, qs in ((ACV, [1,3,9,27,81,243]),
                         (BOTH, [1,3,5,9,15,25,27,45,75])):
        laws = {}
        for Q in qs:
            mu,n = cycle(branches,Q)
            total += n
            solves += Q <= 45
            for q,v in laws.items():
                if Q % q == 0:
                    assert [x*sum(v) for x in reduce_mod(mu,q)] == [x*sum(mu) for x in v]
                    reductions += 1
            laws[Q] = mu
            if branches == ACV and Q in (3,9):
                g = gcd(*mu)
                numer = [a//g for a in mu]
                goal = [11,8,2] if Q == 3 else [23285,9632,4316,5240,6392,2408,17246,17264,1598]
                assert numer == goal
                print('EXACT | stationary u mod', Q, numer, 'over', sum(numer))
    print('PASS | periodicity on', total, 'point masses,', solves,
          'independent rational solves,', reductions, 'stationary reductions')


def coupling():
    itineraries = pairs = 0
    for branches, depths, Qs in ((ACV, 7, (3,9,27,81)), (MIX, 3, (15,45,75))):
        H = sum(a[-1] for a in branches)
        for Q in Qs:
            for n in range(depths+1):
                lost = stays = distance = 0
                for letters in product(branches,repeat=n):
                    w = prod(a[-1] for a in letters)
                    D = prod(a[1] for a in letters)
                    itineraries += 1
                    if D%Q:
                        stays += w
                    if branches == ACV:
                        # Scale 3-adic distance from any initially unit difference by 3^n.
                        distance += w*(3**n//D)
                    # Compare direct inverse steps and the denominator test.
                    for x,y in [(0,1), (2,7), (15,18), (6,21), (Q//3, 0)]:
                        a,b = x,y
                        for m,d,c,_ in letters:
                            a,b = ((d*a+c)*pow(m,-1,Q))%Q, ((d*b+c)*pow(m,-1,Q))%Q
                        assert ((a-b)%Q == 0) == (D*(x-y)%Q == 0)
                        pairs += 1
                        if x == 0 and y == 1 and (a-b)%Q:
                            lost += w
                assert lost == stays
                if branches == ACV:
                    assert distance*2**n == (3*H)**n
                    tail = sum(comb(n,j)*3**j for j in range(n+1) if 3**j%Q)
                else:
                    # Multiplicities 8, 7, 1 for denominator 3, 5 and 1.
                    tail = sum(comb(n,j)*comb(n-j,k)*8**j*7**k
                               for j in range(n+1) for k in range(n-j+1) if 3**j*5**k%Q)
                assert stays == tail
    print('PASS | joint erasure tails', itineraries, 'itineraries,', pairs, 'pairs')


def main():
    cover = [labels(B,n) for B,n in [(ACV,7), (BOTH,3), (MIX,3)]]
    print('PASS | carrier histories and independent remainders', sum(a for a,b in cover),
          'inputs,', sum(b for a,b in cover), 'label and remainder cells')
    coupling()
    check_cycles()


if __name__ == '__main__':
    main()
