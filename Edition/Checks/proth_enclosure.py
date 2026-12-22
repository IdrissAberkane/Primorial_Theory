"""Rational bounds for the minimum of the full Proth coefficient C(x).

In each prime-scale slice s let u=1-r/s, A=x/s. The uncovered area
at levels through K has x <= A <= min(x^2*(2-u), B_K(u)). Its area
element is x^2/A^3 du dA. The finite calculation below does not use
floating point, a sampled grid of x values or a presumed minimizer.
"""
from collections import Counter
from fractions import Fraction as F


def envelope(K):
    """Yield (left, right, a, b) with B_K(u) = a-b*u > 1/2 inside."""
    # The uncut interval supplies the line 1-u. Since A >= x >= 1/2
    # only 0 <= u <= 1/2 matters. Endpoints of the cells have zero area.
    if K == 0:
        yield F(0), F(1, 2), 1, 1
        return
    for j in range(2**(K-1)):
        lo, hi = F(j, 2**K), F(j+1, 2**K)
        lines = [(1, 1)]
        for i in range(1, K+1):
            # Nearest odd d/2^i strictly to the right of this open cell.
            # A larger d gives a weaker cap with exactly the same slope.
            d = j // 2**(K-i) + 1
            if d % 2 == 0:
                d += 1
            if d < 2**i:
                lines.append((d*2**i, 4**i))

        while lo < hi:
            # At a tie take the line that falls faster. Only a strictly
            # steeper line can replace it before the end of this cell.
            a, b = min(lines, key=lambda pair: (pair[0]-pair[1]*lo, -pair[1]))
            stop = min([hi] + [F(c-a, e-b) for c, e in lines if e > b])
            assert lo < stop
            cut = min(stop, F(2*a-1, 2*b))
            if lo < cut:
                yield lo, cut, a, b
            lo = stop


def lower(pieces, l, h):
    """Lower bound for all x in [l,h]. At l=h this gives C_K exactly."""
    assert F(1, 2) <= l <= h <= 1 and l*h < 1
    # After integration in A, subtract one quarter of the integral of
    # [1 - max(x^2/B_K^2, 1/(x*(2-u))^2)]_+. Enlarge the integrand
    # by replacing x by l in the first term and h in the second.
    total = F(0)
    L, H, w = l*l, h*h, l*h
    last = 2 - 1/h
    for lo, hi, a, b in pieces:
        if lo >= last:
            break
        if a-b*lo <= l:
            continue
        hi = min(hi, last, (a-l)/b)
        # Equality of the two terms is a-b*u = l*h*(2-u).
        c = min(hi, max(lo, (a-2*w)/(b-w)))
        # The integral of 1/F(u)^2 on a segment with positive affine F
        # equals segment length divided by the product of endpoint values.
        if lo < c:
            total += (c-lo)*(1 - 1/(H*(2-lo)*(2-c)))
        if c < hi:
            total += (hi-c)*(1 - L/((a-b*c)*(a-b*hi)))
    return F(1, 2) - total/4


def check():
    # Compare against an independent integration in s with no smaller
    # exponent rows present, including all three pieces of the area.
    for j in range(50, 100):
        x = F(j, 100)
        area = (1-1/(2*x))**2
        if x*x+x > 1:
            area -= (1+x-1/x)**2/2
        if 2*x*x >= 1:
            area = (1-x)**2/2
        assert lower(envelope(0), x, x) == (1-area)/2

    levels = (3, 5, 7, 9, 11)
    pieces = {K: list(envelope(K)) for K in levels}
    visits = Counter()
    leaves = Counter()

    def cover(l, h, depth):
        K = next(k for k, last in zip(levels, (5, 8, 10, 12, 14)) if depth <= last)
        visits[K] += 1
        if lower(pieces[K], l, h) > F(48061, 100000):
            leaves[depth] += 1
            return
        assert depth < 14, (l, h)
        m = (l+h)/2
        cover(l, m, depth+1)
        cover(m, h, depth+1)

    cover(F(1, 2), F(1), 0)
    assert [visits[K] for K in levels] == [17, 42, 68, 114, 152]
    assert sum(leaves.values()) == 197 and max(leaves) == 14
    assert sum(F(n, 2**depth) for depth, n in leaves.items()) == 1

    # For one upper witness restore the entire possible contribution
    # of the uncounted strips, each of total width at most x/2^(i+1).
    x = F(6727, 10000)
    value = lower(envelope(14), x, x)
    assert F(48061586538, 10**11) < value < F(48061586539, 10**11)
    upper = value + x*(1-x)/2**16
    assert upper < F(480619225, 10**9) < F(48062, 100000)
    print("PASS | Proth coefficient, 393 cells, 197 leaves, depth 14, "
          "0.48061 < min C < 0.48062.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for the rational certificate.")
    check()
