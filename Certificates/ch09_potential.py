"""Finite integer certificate for CH09.LEM006, CH09.THM008 and CH09.THM010.

Only Python's standard library is needed. Values are ordered by u mod 3^d.
The optional --small flag reproduces the nine-class calculation only.
"""
import sys
from array import array

SMALL = [90, 138, 48, 69, 108, 61, 135, 109, 48]
P, Q, D, STEPS = 29, 10, 14, 67


def require(ok):
    if not ok:
        raise ArithmeticError("Birth potential certificate failed")


def xlower(f, a):
    """Minimum over all possible outputs of a legal X given this input."""
    if a % 3 == 2:
        return 0
    k = (2*a)//3 if a % 3 == 0 else (4*a-1)//3
    m = len(f)//3
    k %= m
    return min(f[k], f[k+m], f[k+2*m])


def check_local(f, p, q):
    n = len(f)
    require(min(f) > 0 and n % 3 == 0)
    # Independent scalar substitution. No reliance on the fast index slices.
    for a in range(n):
        require(p*f[a] <= q*f[(4*a-1) % n] + p*xlower(f, a))


def small():
    check_local(SMALL, 9, 4)
    require(9*max(SMALL) <= 7*4*min(SMALL))
    f = SMALL
    g = [0]*9
    for i in range(1, 7):
        g = [f[(4*a-1) % 9] + xlower(g, a) for a in range(9)]
        require(all(4*v >= 9*w for v, w in zip(g, f)) == (i == 6))
    return g


def vertical(f):
    """Gather f[(4a-1) mod n] by reading four copies in strides of four."""
    n = len(f)
    return (f[-1:] + f[3::4] + f[(3-n)%4::4] +
            f[(3-2*n)%4::4] + f[(3-3*n)%4:-1:4])


def combine(old, base, discount=None):
    """Add the worst X successor to a fixed or discounted vertical term.

    a=3j gives X=2j, a=3j+1 gives X=4j+1, and a=3j+2 has no X.
    All horizontal indices are taken modulo m=n/3.
    """
    m = len(old)//3
    low = list(map(min, old[:m], old[m:2*m], old[2*m:]))*4
    if discount is not None:
        # base contains the vertical values. The scaled output fits 16 bits
        # at each checked update. array throws on any overflow.
        out = base
        out[0::3] = array('H', [discount[y]+x for y, x in zip(base[0::3], low[:2*m:2])])
        out[1::3] = array('H', [discount[y]+x for y, x in zip(base[1::3], low[1::4])])
        out[2::3] = array('H', [discount[y] for y in base[2::3]])
        return out
    out = array('I', base)
    out[0::3] = array('I', [y+x for y, x in zip(base[0::3], low[:2*m:2])])
    out[1::3] = array('I', [y+x for y, x in zip(base[1::3], low[1::4])])
    return out


def potential():
    discount = [Q*j//P for j in range(65536)]
    f = array('H', [10000])
    for step in range(STEPS):
        # Before d updates the table only uses the first 'step' trits.
        if step < D:
            f = f*3
        f = combine(f, vertical(f), discount)
    require((len(f), min(f), max(f), f[3]) == (4782969, 2208, 46512, 6740))
    check_local(f, P, Q)
    return f


def shortened(f):
    base = vertical(f)
    g = array('I', [0])*len(f)
    for i in range(18):
        g = combine(g, base)
    # Last update computed directly and checked on every input phase.
    shortfall = 0
    tight = 0
    for a, fa in enumerate(f):
        shortfall += Q*g[a] < P*fa
        total = f[(4*a-1) % len(f)] + xlower(g, a)
        require(Q*total >= P*fa)
        tight += Q*total == P*fa
    require(shortfall > 0)
    return shortfall, tight


def improved(f):
    """CH09.THM010. Use the same fourteen trits and 19 block choices.

    The discount is still 10/29 while preparing the table. The larger
    factor is tested by integer substitution only after all 30 updates.
    """
    g = array('I', (1000*x for x in f))
    for _ in range(30):
        base = array('I', (10*x//29 for x in vertical(g)))
        g = combine(g, base)
    require((min(g), max(g), g[3]) == (2221273, 46749165, 6776151))
    v = vertical(g)
    s = array('I', [0])*len(g)
    for _ in range(18):
        s = combine(s, v)
    # Verify both the local condition and the full 19-option inequality
    # directly on every row. At the tight blocked row only V is available.
    p, q = 195520, 67409
    require(2000*p > 5801*q and 22*min(g) > max(g))
    tight = 1852469
    require(tight % 3 == 2 and (v[tight],g[tight]) == (84*p,84*q))
    margin = None
    for a, ga in enumerate(g):
        va = g[(4*a-1) % len(g)]
        delta = ga-xlower(g,a)
        require(q*va >= p*delta)
        require(q*(va+xlower(s,a)) >= p*ga)
        slack = 2000*va-5801*delta
        if margin is None or slack < margin:
            margin = slack
    require(margin == 29780)
    require(count_at(20,p,q,g[3],max(g)) == 514879138)
    require(count_at(21,p,q,g[3],max(g))//2 == 746704214)
    print('PASS | 30 updates from 1000 F67, min, max, g(3)',
          min(g), max(g), g[3], flush=True)
    print('PASS | 19 choices, exact rate bound 195520/67409, tight index',
          tight, 'minimum local margin at 5801/2000', margin, flush=True)


def count_at(B, p, q, weight, cap):
    """Twice the integer ceiling of the prefix bound."""
    n, d = (p**B)*weight, (q**B)*cap
    return 2*((n+d-1)//d)


def run():
    print('PASS | 9 classes, rate 9/4, stopped weights after 6 options', small(), flush=True)
    if '--small' in sys.argv:
        return
    f = potential()
    print('PASS | classes, min, max, f(3)', len(f), min(f), max(f), f[3], flush=True)
    require(P*max(f) <= Q*62*min(f))
    require(22*min(f) > max(f) and 7*f[3] > max(f))
    print('PASS | deficient classes after 18 options, tight classes after 19', shortened(f), flush=True)
    print('PASS | guaranteed per-phase births at excess budgets 10, 20, 40',
          [count_at(b, P, Q, f[3], max(f)) for b in (10, 20, 40)])
    improved(f)


if __name__ == '__main__':
    run()
