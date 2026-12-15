"""Exact finite checks for the two repair bounds in CH13.PROP003."""
from itertools import permutations
from fractions import Fraction as F


def agreements(p, d):
    """Count failed ordered pairs, conditioning on a common input cell."""
    n = len(p)
    size = n // d
    table = [[0] * d for _ in range(d)]
    for x, y in enumerate(p):
        table[x % d][y % d] += 1
    passed = sum(t*t for row in table for t in row)
    return F(n*size - passed, n*size)


def fixed(p, perms):
    return max(sum(x == y for x, y in zip(p, h)) for h in perms)


def compatible(h, levels):
    return all(all(h[i] % d == h[i % d] % d for i in range(d,len(h))) for d in levels)


def check(n, levels, expected):
    # For prime powers the final singleton test is automatic.
    family = [h for h in permutations(range(n)) if compatible(h, levels)]
    assert len(family) == expected
    count = 0
    for p in permutations(range(n)):
        errors = [agreements(p, d) for d in levels]
        D = F(n-fixed(p,family), n)
        assert D <= min(1,sum(errors))
        for d,e in zip(levels, errors):
            a = F(d-1,d)
            assert 0 <= e <= a and (D >= a or a*e <= 2*a*D - D*D)
        count += 1
    return count


def exchange(p):
    """Transpose the base-p digits and match one point in each input cell."""
    n = p*p
    flip = [(x//p) + p*(x%p) for x in range(n)]
    assert sorted(flip) == list(range(n))
    keep = [x for x in range(n) if x == flip[x]]
    assert len(keep) == p
    for a in range(p):
        assert sorted(flip[x] % p for x in range(a,n,p)) == list(range(p))
    assert agreements(flip,p) == F(n-len(keep),n) == F(p-1,p)
    return flip,keep


if __name__ == '__main__':
    total = sum(check(*spec) for spec in [(4,(2,),8), (6,(2,3),12), (8,(2,4),128)])
    assert total == 41064
    for p in (2,3,5,7,11,13,17,19):
        exchange(p)
    swap = [1,0]+list(range(2,30))
    assert [agreements(swap,d) for d in (2,3,5)] == [F(56,450),F(36,300),F(20,180)]
    print('PASS | 41,064 permutations, eight digit exchanges and the transposition modulo 30')
