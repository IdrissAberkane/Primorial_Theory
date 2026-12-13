"""Finite tests for (49)–(56). Counts and arc suprema use exact rationals."""
from fractions import Fraction as F
from collections import Counter
from math import isqrt, prod


def odds(p):
    return [q for q in range(3, p+1, 2) if all(q % k for k in range(3, isqrt(q)+1, 2))]


def profile(qs, length, t):
    return sum(min(q*t, length % q)-(length % q)*t for q in qs)


def band_error(qs, length):
    """Unnormalized range of the signed CDF, for every terminal prime band."""
    worst = F(0)
    for i in range(len(qs)):
        xs = sorted(F(length % q, q) for q in qs[i:])
        z = [j-len(xs)*x for j, x in enumerate(xs)]
        worst = max(worst, max(z)+1-min(z))
    return worst


def comparison(p, length):
    qs = odds(p)
    K = len(qs)
    U = sum(F(1, q) for q in qs)
    ticks = sorted({F(r, q) for q in qs for r in range(q)})
    masses = Counter(F(n % q, q) for n in range(length) for q in qs)
    total = 0
    best, winning = -1, None
    d = band_error(qs, length)
    for t in ticks:
        total += masses[t]
        observed = total-K*length*t
        grid = sum((q*t % 1)/q for q in qs)
        main = length*(U-grid)
        h = profile(qs, length, t)
        tent = sum(min(length % q, int(q*t)+1)-F(length % q, q)*(int(q*t)+1) for q in qs)
        assert observed == main + tent and abs(tent-h) <= K
        assert abs(2*h-sum(qs)*t*(1-t)) <= F(p, 2)*d
        if observed > best:
            best, winning = observed, t
    assert total == K*length
    zero = sum((length+q-1)//q for q in qs)
    assert best >= zero
    if (p, length) == (13, 17):
        assert (best, winning, zero) == (18, F(2, 5), 17)
        assert max((profile(qs, length, t), t) for t in ticks) == (F(54, 7), F(3, 7))
    if (p, length) == (13, 26):
        assert best == zero == 24
    return len(ticks), best > zero


def prescribed(p):
    qs = odds(p)
    keep = [q for q in qs if q*q > p]
    N = prod(keep)
    for j in range(9):
        residues = [min(q-1, (j*q+4)//8) for q in keep]
        L = N + sum(r*pow(N//q, -1, q)*(N//q) for r, q in zip(residues, keep)) % N
        assert N <= L < 2*N and [L % q for q in keep] == residues
        for step in range(17):
            t = F(step, 16)
            exact = profile(keep, L, t)
            goal = sum(keep)*(min(F(j, 8), t)-F(j, 8)*t)
            assert abs(exact-goal) <= len(keep)
            if L == N:
                assert exact == 0
    half = (3*N-1)//2
    assert all(half % q == (q-1)//2 for q in keep)
    return 9*17


def check():
    ticks = grids = crt = 0
    winners = []
    for p in (5, 7, 11, 13, 17, 19, 23):
        for L in range(p, 4*p+1):
            n, greater = comparison(p, L)
            ticks += n
            if p == 13 and greater:
                winners.append(L)
    assert winners == [17, 18, 19]
    for p in range(5, 262):
        qs = odds(p)
        for t in (F(1, 2), F(p-1, 2*p)):
            j = sum((q*t % 1)/q for q in qs)
            loss = sum(F(1, 2*q) for q in qs)-j
            assert loss == len(qs)*(F(1, 2)-t)
            grids += 1
        if p % 5 == 0:
            crt += prescribed(p)
    print(f"PASS | CH21 G: {ticks} exact tick comparisons, {grids} grid losses, {crt} CRT profiles.")


if __name__ == "__main__":
    check()
