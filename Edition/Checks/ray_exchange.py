"""Path order on two vertical rays, from equal intervals and actual primes."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import isqrt, prod


def spin(r, q):
    j = r % q
    return 0 if j == 0 else (1 if 2*j < q else -1)


def reorder(law, order):
    return Counter({tuple(w[i] for i in order): count for w, count in law.items()})


def displaced(law, order):
    return sum((law-reorder(law, order)).values())


def continuous(m):
    # Equal angular intervals on which both comparisons are constant.
    n = 6 * 4**(m-1)
    words = Counter()
    for j in range(1, 2*n, 2):
        words[tuple(int(spin(j*4**k, 2*n) != spin(3*j*4**k, 2*n))
                    for k in range(m))] += 1
    assert len(words) == 2**m
    for w, mass in words.items():
        assert mass == 2*(2-w[0])*prod(((3, 1), (2, 2))[a][b] for a, b in zip(w, w[1:]))
    indices = tuple(range(m))
    assert displaced(words, indices[::-1]) == 0
    count = 0
    if m <= 7:
        for order in permutations(indices):
            error = displaced(words, order)
            if order == indices or order == indices[::-1]:
                assert error == 0
            else:
                assert 12*error >= n
            count += 1
    blocks = 0
    for i in range(m):
        for j in range(i+2, m+1):
            order = indices[:i]+indices[i:j][::-1]+indices[j:]
            cost = F(displaced(words, order), n)
            assert cost == (0 if j-i == m else (1-F(1, 4**(j-i-1)))/9)
            blocks += 1
    return count, blocks


def physical():
    x = 1800000000007
    a, b = (4*x-1)//3, 4*x+1
    rows = []
    for _ in range(8):
        rows.append((a,b))
        a, b = 4*a+1, 4*b+1
    # Retain a neutral observation as a third letter.
    n = isqrt(x)
    composite = bytearray(n+1)
    words = Counter()
    for q in range(3, n+1, 2):
        if composite[q]:
            continue
        for j in range(q*q, n+1, 2*q):
            composite[j] = 1
        word = tuple({1:0, -1:1, 0:2}[spin(a,q)*spin(b,q)] for a,b in rows)
        words[word] += 1
    assert sum(words.values()) == 102972
    assert sum(n for w,n in words.items() if 2 not in w) == 102948
    assert words[(1,)*8] == 305
    for m in (2,3,8):
        law = Counter()
        for w, count in words.items():
            law[w[:m]] += count
        indices = tuple(range(m))
        swaps = [displaced(law, indices[:i]+indices[i:i+2][::-1]+indices[i+2:]) for i in range(m-1)]
        print('Prime rows', m, 'starts', sum(law.values()), 'ordinary', sum(n for w,n in law.items() if 2 not in w),
              'reversal', displaced(law, indices[::-1]), 'adjacent', swaps)
        assert (displaced(law, indices[::-1]), swaps) == {
            2: (126, [126]), 3: (303, [8620, 8679]),
            8: (6220, [8626, 9165, 9122, 8973, 8915, 9610, 9512])}[m]
        if m == 3:
            assert sum(n for w, n in law.items() if 2 in w) == 9


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    checks = [continuous(m) for m in range(1,9)]
    print('PASS permutations and intervals', *map(sum, zip(*checks)))
    physical()
