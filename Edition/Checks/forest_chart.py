"""Finite checks for the prime-base condition and the sharpened box bound."""
from itertools import combinations
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def repunit(p, m):
    return (p**m - 1) // (p - 1)


def depth(n, q):
    e = 0
    while n % q == 0:
        n //= q
        e += 1
    return e


def main():
    q = repunit(3, 13)
    assert q == 797161 and isqrt(q) == 892 and prime(q)
    assert repunit(9, 13) == q * (3**13 + 1) // 4
    assert min(depth(repunit(b, 13), q) for b in (3, 9)) > depth(13, q)
    assert 4**2 > 13 and q > (3*9)**3 == 19683
    print('Dependent bases violate the proposed bound:', q, '>', 27**3)
    primes = [p for p in range(3, 73) if prime(p)]
    checks = strict = deep = 0
    for m in range(2, 31):
        values = {p: repunit(p, m) for p in primes}
        for q in primes:
            d = gcd(m, q - 1)
            depths = {p: depth(value, q) - depth(m, q)
                      for p, value in values.items() if p != q}
            good = [p for p in depths if depths[p] >= 1]
            for n in (1, 2, 3):
                for bases in combinations(good, n):
                    v = min(depths[p] for p in bases)
                    for B in (1, 2, 3):
                        box = (B+1)**n
                        a = (box+d-1)//d
                        if a >= 2:
                            assert (a-1)*q**v <= prod(bases)**B-1
                            checks += 1
                            strict += box <= m
                            deep += v > 1
    assert deep and strict
    print(checks, 'prime cases,', strict, 'beyond the original box threshold,',
          deep, 'with excess depth at least two')


if __name__ == '__main__':
    main()
