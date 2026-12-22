"""Step reductions and exact attainable survivor sets on eight sites."""
from fractions import Fraction
from itertools import product
from math import gcd, prod


def steps(clocks):
    period = prod(clocks)
    first = {}
    for step in range(1, period+1):
        ns = tuple(m//gcd(m, step) for m in clocks)
        cost = prod(m//n for m, n in zip(clocks, ns))
        assert first.setdefault(ns, step) == cost
        assert step % cost == 0 and gcd(step//cost, prod(ns)) == 1
        for m, n in zip(clocks, ns):
            h = m//n
            for sign in (-1, 1):
                b = step*sign
                for a in range(-1, 3):
                    reachable = [(a + b*t) % m for t in range(n)]
                    assert sorted(reachable) == list(range(a % h, m, h))
                    assert all((x-a)//h * pow(b//h, -1, n) % n == t
                               for t, x in enumerate(reachable))
    assert len(first) == prod(sum(m % n == 0 for n in range(1, m+1)) for m in clocks)


def gaps(length):
    # For each possible subset of active clocks keep ALL sets of survivors.
    clocks = (3, 7, 31, 127, 2047)
    for active in product((0, 1), repeat=5):
        sets = {(1 << length)-1}
        for m, on in zip(clocks, active):
            if on:
                kills = {sum(1 << i for i in range(r, length, m))
                         for r in range(min(m, length+1))}
                sets = {s & ~k for s in sets for k in kills}
        passes = prod(m-on for m, on in zip(clocks, active))
        yield min(s.bit_count() for s in sets), sum(active), -Fraction(passes, prod(clocks))


if __name__ == '__main__':
    for clocks in [(12, 25, 7), (16, 9, 5), (3, 7, 31)]:
        steps(clocks)
    cases = [list(gaps(L)) for L in range(1, 9)]
    limits = []
    for threshold in ('0', '1/2', '3/5', '13/20', '2/3', '4/5', '9/10', '99/100', '999/1000', '1'):
        best = [min(x for x in options if -x[2] >= Fraction(threshold)) for options in cases]
        gap = sum(x[0] == 0 for x in best)
        assert [x[0] for x in best[:gap]] == [0]*gap and gap < 8
        limits.append(gap)
    print('Five-clock gap thresholds', limits)
    assert limits[0] == 7 and limits[4] == 4 and limits[-1] == 0
