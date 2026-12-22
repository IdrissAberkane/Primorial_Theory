"""Independent finite checks of the power-menu and three-clock formulas."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def factor(n):
    factors = {}
    trial = 2
    while trial * trial <= n:
        while n % trial == 0:
            factors[trial] = factors.get(trial, 0) + 1
            n //= trial
        trial += 1
    if n > 1:
        factors[n] = 1
    return factors


def check_powers():
    for m, n in [(1, 1), (2, 1), (2, 2), (3, 2), (4, 2)]:
        q, r = 3**m, 7**n
        M = q*r
        allowed = {r*i % q for i in range(q//3)}, {q*j % r for j in range(r//7)}
        hits = [x for x in range(M) if x % q in allowed[0] and x % r in allowed[1]]
        assert len(hits) == M//21
        assert {x % (M//21) for x in hits} == set(range(M//21))
        assert max(b-a-1 for a, b in zip(hits, hits[1:] + [M])) == 11*M//21+q+r-1
        assert max(hits) < M//2
        for d in (-441, -21, 1, 27, 49, 63):
            start = -25
            overhead = []
            for p, power, local in zip((3, 7), (q, r), allowed):
                h = p ** factor(abs(d)).get(p, 0)
                units = {(u*(d//h)) % power for u in local}
                assert len({u % (power//p) for u in units}) == power//p
                overhead.append((h, power, units))
            def accepts(x):
                for h, power, units in overhead:
                    u, _ = divmod((x - start) % (h * power), h)
                    if u not in units:
                        return False
                return True
            assert hits == [i for i in range(M) if accepts(start + d*i)]
    q, r = 3**9, 7**5
    M = q*r
    budget = q-q//3+r-r//7
    assert (M, budget, 8*budget*(M-1).bit_length()) == (330812181, 27528, 6386496)
    assert r*(q//3-1) + q*(r//7-1) < M//2
    assert Fraction(M//2, 21) > 7876480


def cycle(a, M):
    u = [1]
    while u[-1]*a % M != 1:
        u.append(u[-1]*a % M)
    return u


def last(a, M):
    i = 0
    while a ** (i+1) < M:
        i += 1
    return i


def check_arms():
    tested = 0
    for A, B, M in product(range(2, 8), range(2, 8), range(3, 181)):
        if gcd(A, B) > 1 or gcd(A*B, M) > 1:
            continue
        I, J = last(A, M), last(B, M)
        if min(I, J) < 3:
            continue
        U, V = cycle(A, M), cycle(B, M)
        group = {u*v % M for u in U for v in V}
        assert len(group)*len(set(U) & set(V)) == len(U)*len(V)
        full = list(product(range(3, I+1), range(3, J+1)))
        physical = [(i, j) for i, j in full if A**i+B**j == M]
        arms = [(i, j) for i, j in full if i == I or j == J]
        assert physical == [(i, j) for i, j in arms if (A**i+B**j) % M == 0]
        if M-1 not in group:
            assert not physical
            continue
        H = len(group)
        assert H >= I*J + gcd(I-1, J-1) + 1 > I*J > 3*len(arms)
        k = sum((A**s * B**t) % M == 1
                for s in range(1, I-2) for t in range(1, J-2))
        assert k <= 1
        counts = Counter(sum((pow(A, i, M) + g * pow(B, j, M)) % M == 0
                             for i, j in arms) for g in group)
        assert counts[2] == k and counts[1] == len(arms)-2*k
        assert counts[0] == H-len(arms)+k
        tested += 1
    for M, H, length in [(35, 24, 3), (125, 100, 5)]:
        assert last(2, M) + last(3, M) - 5 == length
        assert len({u*v % M for u in cycle(2, M) for v in cycle(3, M)}) == H
    M = 22621
    assert pow(2, M-1, M) == 1 and all(pow(2, (M-1)//p, M) != 1 for p in factor(M-1))
    assert [pow(2, (M-1)//q, M) for q in (2,3,5,13,29)] == [22620,13088,12,1591,18264]
    assert len(cycle(2, M)) == M-1 and 2**10*3**5 == 11*M+1
    assert (last(2, M), last(3, M)) == (14, 9)
    arms = [(14, j) for j in range(3, 10)] + [(i, 9) for i in range(3, 14)]
    assert len({2**i*pow(3, -j, M) % M for i, j in arms}) == 17
    return tested


def half_bin(n):
    w = 1 << max(n.bit_length()-2, 0)
    return range(n//w*w, (n//w+1)*w)


def check_box(a, b):
    c = a+b
    da, db, dc = [n//prod(factor(n)) for n in (a, b, c)]
    r = prod(factor(a*b*c))
    D = da*db*dc
    assert D*r == a*b*c
    counts, labels = Counter(), {}
    for u, v in product(half_bin(a), half_bin(b)):
        observed = (u % da, v % db, (u+v) % dc)
        label = (b*u-a*v) % D
        assert labels.setdefault(label, observed) == observed
        counts[observed] += 1
    assert len(labels) == len(counts)
    ceiling = (a*b-1)//D+1
    assert max(counts.values()) <= ceiling
    assert counts[0, 0, 0] >= 1
    if c >= r:
        assert counts[0, 0, 0] == 1
    p = Fraction(len(counts), D)
    assert 1 < max(Fraction(c, r), 1)*p*16 and p*max(Fraction(c, r), 1) <= 1
    return p


def check_radicals():
    assert pow(3, 147, 343) == 342 and pow(5, 294, 343) == 1
    for c in range(2, 181):
        factors = factor(c)
        y = max(factors)
        k = c//y
        nums = range(y+1, y*y)
        hits = [n for n in nums if n % c == 0]
        s = len(nums) % c
        assert s
        counts = Counter(j % c for j in nums)
        assert max(abs(c*counts[i]-len(nums)) for i in range(c)) == max(s, c-s)
        assert (len(counts) != c) == (k >= y-1)
        if k > 1:
            assert len(hits)*c-len(nums) == 1-y*((y-1) % k)
        else:
            assert len(hits) == y-2
        exact = [n for n in hits if not any(p <= y for p in factor(n//c))]
        assert exact == ([c] if 1 < k < y else [])
        for p, e in factors.items():
            for f in (e, e+1):
                assert sum(n % (p**e) != 0 for n in range(p**f)) == p**(f-e)*(p**e-1)
    for a, b in product(range(1, 71), repeat=2):
        if gcd(a, b) == 1:
            check_box(a, b)
    assert check_box(8, 15625) == Fraction(16384, 337500)
    assert check_box(1, 8) == Fraction(1, 3) and check_box(2, 7) == Fraction(2, 3)
    assert 193*81 == 15633 and 15633 == 8+15625
    assert 193**2-1 >= 2*15633 and 193**2 <= 3*15633


if __name__ == "__main__":
    check_powers()
    count = check_arms()
    check_radicals()
    print(f"PASS POWER: two fixed prime towers, {count} attainable arm tests, "
          "three-clock boxes, signs and exact valuations")
