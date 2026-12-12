#!/usr/bin/env python3
"""CH03. Run python3 -B Certificates/ch03_clocks.py from the project directory.

Enumerate every padded suffix pair for h=4,...,8. Replay the full A bridge
for the least positive j forcing the specified alternating suffixes at each
width. This bridge assumes no address from 1. Separately test rooted V^t A^r.
All calculations are exact integers and all checks remain active under -O.
"""

from collections import Counter
from math import comb


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


def digits(value, base, width):
    """Fixed width, most significant digit first. Leading zeros count."""
    letters = []
    for _ in range(width):
        value, digit = divmod(value, base)
        letters.append(str(digit))
    require(value == 0, 'overflow', base, width)
    return ''.join(reversed(letters))


def runs(s):
    return int(bool(s)) + sum(a != b for a, b in zip(s, s[1:]))


def step_a(x):
    y, rem = divmod(2*x - 1, 3)
    require(not rem and y > 0 and y % 2, 'illegal A', x.bit_length())
    return y


def replay_bridge(h, j, targets):
    """For E=2j, B=2*3^E-1 and M=2*2^E-1 are positive odd integers."""
    e = 2*j
    b, m = 2*3**e - 1, 2*2**e - 1
    suffixes = (digits((m//2) % (3**h), 3, h), digits((b//2) % (2**h), 2, h))
    require(suffixes == targets, 'full powers', h, j)
    x = b
    for _ in range(e):
        x = step_a(x)
    require(x == m, 'bridge endpoint', h, j)
    return e


def clocks(h):
    p, q = 3**(h-1), 2**(h-3)
    m, n = 3**h, 2**h
    period = p*q
    require({pow(4, i, m) for i in range(p)} == set(range(1, m, 3))
            and pow(4, p, m) == 1, 'ternary orbit', h)
    require({pow(9, i, n) for i in range(q)} == set(range(1, n, 8))
            and pow(9, q, n) == 1, 'binary orbit', h)

    # Choose only digits 0 and 1 in the ternary maximum. The histogram
    # below counts all maxima, including the ones that use the digit 2.
    targets = (('10'*h)[-h:], ('10'*h)[-(h-2):] + '00')
    require(tuple(map(runs, targets)) == (h, h-2), 'target runs', h)
    seen, hist, hits = set(), Counter(), []
    for j in range(1, period+1):
        a, b = pow(4, j, m) - 1, pow(9, j, n) - 1
        require(a % 3 == b % 8 == 0, 'forced zeros', h, j)
        seen.add((a, b))
        words = digits(a, 3, h), digits(b, 2, h)
        hist[tuple(map(runs, words))] += 1
        if words == targets:
            hits.append(j)

    require(seen == {(a, b) for a in range(0, m, 3) for b in range(0, n, 8)},
            'joint orbit', h)
    predicted = {(a, b): comb(h-1, a-1)*2**(a-1)*comb(h-3, b-1)
                 for a in range(1, h+1) for b in range(1, h-1)}
    require(dict(hist) == predicted and sum(predicted.values()) == period,
            'joint run histogram', h)
    require(len(hits) == 1, 'least positive witness', h, hits)
    j = hits[0]
    e = replay_bridge(h, j, targets)
    print(f'h={h} J={period} suffixes={targets[0]},{targets[1]} '
          f'j={j} E={e} maxima={hist[h, h-2]}')
    return period, len(hist), e


def inverse_counts(x):
    """Parse a constructed V^t A^r endpoint independently in the odd coordinate."""
    k = v = 0
    while x > 1 and x % 4 == 3:
        x = (3*x + 1)//2
        k += 1
    while x > 1 and x % 8 == 5:
        x = (x - 1)//4
        v += 1
    require(x == 1, 'unexpected predecessor', k, v)
    return k, v


def rooted_phase(r):
    period = 3**r
    first = (period - 1)//2
    # At V^t(1), the input u obeys 3u = 2*4^t + 1.
    modulus = 3*period
    entries = [t for t in range(period) if (2*pow(4, t, modulus)+1) % modulus == 0]
    require(entries == [first] and pow(4, period, modulus) == 1, 'A phase', r)

    for shift in range(3):
        t = first + shift*period
        x = (4**(t+1) - 1)//3
        before = bin(x//2)[2:]
        require(before == '10'*t, 'initial SG', r, t)
        y = x
        for _ in range(r):
            y = step_a(y)
        require(3**r * (y+1) == 2**r * (x+1), 'terminal A power', r, t)
        after = bin(y//2)[2:]
        require(len(after) < len(before) and after.endswith('1'*r), 'SG tail', r, t)
        old, new = runs(before), runs(after)
        require(old - new >= r, 'SG decrease', r, t, old, new)
        require(inverse_counts(x) == (0, t) and inverse_counts(y) == (r, t),
                'ACV counts', r, t)
        if shift == 0:
            print(f'r={r} least t={t} SG runs={old}->{new} k=0->{r}')
    return period


def main():
    periods = cells = steps = 0
    for h in range(4, 9):
        j, count, e = clocks(h)
        periods += j
        cells += count
        steps += e
    phases = sum(rooted_phase(r) for r in range(1, 9))
    print(f'PASS | {periods} suffix pairs, {cells} histogram cells, '
          f'5 bridges with {steps} A steps, {phases} phase residues, 24 rooted paths')


if __name__ == '__main__':
    main()
