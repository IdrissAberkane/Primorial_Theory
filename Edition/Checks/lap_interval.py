"""Integer comparisons for LAP.PROP001 at r=120. Run with python3 -B."""
from fractions import Fraction as F
from itertools import product


def valuation(n):
    assert n != 0
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def linear(i, letter, h):
    weight = 2 * (3**i - 2**i) if letter == "A" else 4 * (4**i - 3**i)
    return 3**(i+1), 3**i + 4**h * weight


def check():
    for i in range(1, 17):
        a = 2 * (3**i - 2**i)
        c = 4 * (4**i - 3**i)
        for u, v in ((a, c), (c, a)):
            for t in range(118):
                assert (pow(4, t, 3**8) * u - v) % (3**8) != 0

    # Every pair can be reduced to one shift zero by factoring out a unit
    # from the difference of the two exponential terms in its determinant.
    for i, j, x, y, h in product(range(1, 17), range(1, 17), "AC", "AC", range(118)):
        if (i, x, 0) == (j, y, h):
            continue
        a, b = linear(i, x, 0)
        c, d = linear(j, y, h)
        assert valuation(a*d-c*b) <= 24
    for x, j, y, h in product("AC", range(1, 121), "AC", range(7)):
        if (1, x, 0) == (j, y, h):
            continue
        a, b = linear(1, x, 0)
        c, d = linear(j, y, h)
        assert valuation(a*d-c*b) <= 4

    m = 3**120
    factor = 120 * 241**2
    tail = F(70, 3**16)
    assert sum(8*i*F(1, 3**i) for i in range(17, 121)) < tail
    error = F(3, 472) + F(4*16**2*factor, 3**36) + tail + F(481, m)
    assert error < F(4, 625)
    pair = F(factor, 3**56)
    triple = F(6*140**3, 3**27)
    # e^(11/10)>3 by the first six terms, so 1+log(m)<140.
    assert sum(F(11,10)**i / n for i,n in enumerate((1,1,2,6,24,120))) > 3
    for t in range(1, 8):
        witness = F(8, 27*t) - 240*(2*pair+triple) - F(1,m)
        assert witness > F(1,25)
    print("LAP.PROP001. Upper mean square at 118", float(error),
          "lower TV through seven", float(witness))


if __name__ == "__main__":
    check()
