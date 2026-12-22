"""Exchange of two offsets on finite binary wheels. All comparisons are exact."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def joint(M, j):
    return [u for u in range(M) if all(gcd(u + r, M) == 1 for r in (0, 2, j, j+2))]


def lifts(q, j):
    return [u for u in range(q) if all((u + r) % q for r in (0, 2, j, j+2))]


def defect(test, h, k, starts):
    """Repeated starts represent arbitrary nonnegative rational relative weights."""
    M = len(test)
    rows = Counter(tuple(test[(u + j) % M] for j in (0, h, k)) for u in starts)
    delta = F(sum(abs(rows[a,b,c] - rows[a,c,b])
                  for a,b,c in product(range(2), repeat=3)), 2*len(starts))
    boundary = sum((b-c)*n for (a,b,c),n in rows.items())
    # Row u of S_j P - P S_j has the single possible entry e(u+j) - e(u).
    order = sum(((b-a)**2 - (c-a)**2)*n for (a,b,c),n in rows.items())
    assert delta == F(max(abs(boundary),abs(order)),len(starts))
    return delta


def twins(M):
    return [int(gcd(u*(u+2), M)==1) for u in range(M)]


def check():
    count = 0
    for M in range(1,7):
        for test in product(range(2), repeat=M):
            for h,k in product(range(M),repeat=2):
                full = defect(test,h,k,range(M))
                for starts in ([0], [1,1,3], [0,1,3,7]):
                    avg = sum(defect(test,h,k,[(u+t) % M for u in starts])
                              for t in range(M))/M
                    assert avg >= full
                    count += 1
    assert [joint(30,j) for j in (12,18)] == [[17,29],[11,29]]
    assert [lifts(7,j) for j in (12,18)] == [[1,3,4,6],[2,4,6]]
    assert [len(joint(210,j)) for j in (12,18)] == [8,6]
    for M,global_tv,local_tv in [(30,0,F(2,18)),(210,F(2,105),F(1,18))]:
        test = twins(M)
        assert all(test[u] == test[(-2-u)%M] for u in range(M))
        assert defect(test,12,18,range(M)) == global_tv
        assert defect(test,12,18,range(72,90)) == local_tv

    # Compare complete enumeration with the CRT counts on the first six wheels.
    for M,q in [(1,2),(2,3),(6,5),(30,7),(210,11),(2310,13)]:
        for j in (0,2,6,12,18):
            assert len(joint(M*q,j)) == len(joint(M,j))*len(lifts(q,j))
    # For larger primes use exact products, stopping here at 997.
    ratio = F(56,15)
    d, delta = F(1,14), F(2,105)
    product_odd = F(1)
    for q in range(11,1000,2):
        term = 1-F(4,(q-2)**2)
        product_odd *= term
        assert product_odd == F(7*q,9*(q-2))
        if any(q%j == 0 for j in range(3,q,2)):
            continue
        assert len(lifts(q,12)) == len(lifts(q,18)) == q-4
        ratio *= term
        d *= F(q-2,q)
        delta *= F(q-4,q)
        assert ratio == delta/(d*d) and ratio >= F(392,135)
    print('PASS |',count,'weighted comparisons, twin CRT lifts through 30030 and ratios through 997')


if __name__ == '__main__':
    check()
