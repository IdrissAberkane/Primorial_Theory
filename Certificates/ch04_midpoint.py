"""CH04.PROP004. Recover each phase by lifting along the clock, with no run formulas."""
from math import gcd


def phase(x, k):
    p, q = 0, 1
    for _ in range(k):
        n = 3*q
        hits = [a for a in (p, p+q, p+2*q) if pow(4, a+1, 3*n) == (3*x+1) % (3*n)]
        assert len(hits) == 1
        p, q = hits[0], n
    return p


def check_run(k, h, start):
    q = 3**k
    x = start
    direction = -1 if h == 2 else 1
    assert (x-direction) % q == 0
    unit = ((x-direction)//q) % 3
    assert unit
    p = phase(x, k)
    phases = [p]
    for j in range(1, k+1):
        m = 3**(k-j)
        x, rem = divmod(h*x-1, 3)
        assert not rem
        t = phase(x, k)
        step = (t-p) % q
        assert gcd(step, q) == m
        assert step % (3*m) == (direction*unit*h**(j-1)*m) % (3*m)
        phases.append(t)
        p = t
    assert x % 3 != direction % 3
    return phases


def check(k):
    q = 3**k
    t = (q-1)//2
    # Keep k further ternary places so that all k divisions remain exact modulo q.
    start = (pow(4, t+1, 3*q*q)-1)//3
    assert (start+1) % (3*q) == 2*q
    p = check_run(k, 2, start)
    assert p[0] == t
    assert (p[1]-p[0]) % q == q//3
    for j in range(1, k+1):
        r = k-j
        predicted = t + 2**(j-1)*3**r
        if 2*j <= k+1:
            assert p[j] == predicted
        elif j < k:
            assert gcd(p[j]-predicted, q) == 3**(2*r+1)
        if k >= 3 and j == (k+1)//2+1:
            assert p[j] != predicted
    if k == 3:
        assert p == [13, 22, 19, 23]
    if k == 2:
        assert p == [4, 7, 6]
    for h, s in ((2, -1), (4, 1)):
        for b in (2, 4):
            check_run(k, h, s+b*q)
    assert phase(1, k) == 0 and pow(4, q+1, 3*q) == 4 and pow(4, q//3+1, 3*q) != 4


if __name__ == '__main__':
    levels = 32
    for k in range(1, levels+1):
        check(k)
    steps = levels*(levels+1)//2
    print(f'PASS | CH04.PROP004 | {levels} midpoint runs, {steps} midpoint turns, '
          f'{4*steps} other pure turns, {levels} fixed-point clocks')
