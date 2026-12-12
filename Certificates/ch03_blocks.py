#!/usr/bin/env python3
"""CH03 | Reproduce the two ACV growth bounds using integer arithmetic.

Run python3 -B Certificates/ch03_blocks.py. Both policies use one X and a
possible V tail per step. First minimize expenditure over nine steps, then
test a separate one-step potential. Break all ties by least exponent.
"""
from collections import Counter
from pathlib import Path

EXPONENTS = range(1, 7)
MAXIMA = (4, 7, 10, 12, 14, 17, 19, 21, 23)
HIST9 = (2, 18, 81, 277, 766, 1780, 3489, 5694, 7510, 7780,
         6207, 3790, 1619, 344, 9)
WORST9 = (2023, 14902, 21337, 28267, 40291, 43711, 43855, 53053, 56599)
BLOCKS = (
    ('321314121', 59), ('323112321', 779), ('512322131', 41491),
    ('412124211', 552583), ('243211122', 7359457), ('211312131', 12251923),
    ('446111121', 1305397787), ('511141211', 8692836391),
    ('225111212', 57886879609), ('241215112', 1541909075657),
)
# h(0)..h(80). Entries at multiples of three are unused.
H = (
    0, 4, 2, 0, 4, 5, 0, 6, 2,
    0, 3, 3, 0, 0, 4, 0, 7, 1,
    0, 4, 1, 0, 2, 7, 0, 8, 0,
    0, 2, 3, 0, 6, 5, 0, 9, 5,
    0, 2, 2, 0, 1, 6, 0, 7, 0,
    0, 5, 1, 0, 3, 6, 0, 9, 2,
    0, 5, 0, 0, 7, 4, 0, 8, 4,
    0, 3, 4, 0, 4, 7, 0, 6, 0,
    0, 6, 0, 0, 0, 8, 0, 10, 0,
)
TRACES = {
    5: ('321142214213', (13, 17, 11, 7, 37, 49, 65, 43, 229, 305, 203, 541)),
    31: ('2324114123211', (41, 109, 145, 773, 515, 343, 1829, 1219, 1625,
                           4333, 5777, 3851, 2567)),
}


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


def replay(x, e):
    """One A for odd e, one C for even e, then floor((e-1)/2) V's."""
    require(x > 1 and x % 2 and e in EXPONENTS, x, e)
    if e % 2:
        require(x % 3 == 2, x, 'A')
        y = (2*x - 1)//3
    else:
        require(x % 3 == 1, x, 'C')
        y = (4*x - 1)//3
    for _ in range((e-1)//2):
        y = 4*y + 1
    require(y > 1 and y % 2 and 3*y == (x << e) - 1, x, e, y)
    return y


def representative(r, modulus):
    """Least positive odd representative above the root."""
    return r + (modulus if r % 2 == 0 else 2*modulus if r == 1 else 0)


def transitions(r, modulus):
    """Check all six e and replay each integral case on two odd lifts."""
    x = representative(r, modulus)
    for e in EXPONENTS:
        y, rem = divmod((r << e)-1, 3)
        require(rem == ((x << e)-1) % 3, r, modulus, e)
        if rem:
            continue
        period = modulus//3
        for u in (x, x + 2*modulus):
            value = replay(u, e)
            q = (u-r)//modulus
            require(value == y + ((q*period) << e), r, e, u)
            require(value % period == y % period, r, e, u)
        yield e, y % period


def next_level(previous):
    """None denotes infinite cost. Finite entries are (cost, first e)."""
    modulus = 3*len(previous)
    current = [None]*modulus
    for r in range(modulus):
        candidates = []
        for e, t in transitions(r, modulus):
            if previous[t] is not None:
                candidates.append((e + previous[t][0], e))
        require(len(candidates) == (2 if r % 3 else 0), r, modulus)
        current[r] = min(candidates, default=None)
    # Independent enumeration by inverse edges: for every finite child t
    # and every e the predecessor r is unique modulo 3^(n+1).
    backward = [None]*modulus
    for e in EXPONENTS:
        inverse = pow(1 << e, -1, modulus)
        for t, tail in enumerate(previous):
            if tail is None:
                continue
            r = (3*t + 1)*inverse % modulus
            offer = (e + tail[0], e)
            if backward[r] is None or offer < backward[r]:
                backward[r] = offer
    require(current == backward, 'forward and reverse minima', modulus)
    return current


def follow(levels, x):
    start, digits = x, []
    for row in reversed(levels[1:]):
        _, e = row[x % len(row)]
        x = replay(x, e)
        require(x % 3, start, x)
        digits.append(e)
    cost = sum(digits)
    require(cost == levels[-1][start % len(levels[-1])][0], start, digits)
    require(3**len(digits)*x < start << cost, start, digits, x)
    return x, cost, ''.join(map(str, digits))


def blocks():
    levels = [[None, (0, 0), (0, 0)]]
    for n, bound in enumerate(MAXIMA, 1):
        row = next_level(levels[-1])
        levels.append(row)
        counts = Counter(pair[0] for pair in row if pair is not None)
        width = sum(counts.values())
        require(width == 2*3**n and max(counts) == bound, n, counts)
        histogram = tuple(counts[i] for i in range(n, bound+1))
        worst = tuple(i for i, pair in enumerate(row) if pair and pair[0] == bound)
        print(f'n={n} mod={len(row)} units={width} b={n}..{bound} counts={histogram} worst={worst}')
        for r, pair in enumerate(row):
            if pair is not None:
                follow(levels, representative(r, len(row)))
    require(histogram == HIST9 and worst == WORST9, 'last row')
    x, greedy = 5, []
    for _ in range(9):
        e = next(e for e in EXPONENTS if ((x << e)-1) % 9 in (3, 6))
        x = replay(x, e)
        greedy.append(e)
    require(greedy == [3,2,1,1,4,2,2,1,4] and sum(greedy) == 20 and x == 229, greedy)
    x = 5
    for i, expected in enumerate(BLOCKS, 1):
        x, cost, digits = follow(levels, x)
        require((digits, x) == expected, i, digits, x)
        print(f'Block {i} | e={digits} cost={cost} x={x}')


def printed_tables(policy):
    """Check both tables in the chapter itself against the independent calculation."""
    chapter = Path(__file__).resolve().parents[1] / 'Chapters' / 'CH03.md'
    part = chapter.read_text(encoding="utf-8").split('### CH03.LEM004 · ')[1].split('\n### ')[0]
    rows = [[t.strip() for t in s.strip('|').split('|')]
            for s in part.splitlines() if s.startswith('| ') and s[2].isdigit()]
    require(len(rows) == 18, 'table row count')
    for i, row in enumerate(rows[:9]):
        base = 9*i
        require(int(row[0]) == base and len(row) == 10, 'allowance row', i)
        for k, item in enumerate(row[1:]):
            require(item == ('–' if k%3 == 0 else str(H[base+k])), 'allowance', base+k)
    for i, row in enumerate(rows[9:]):
        require(int(row[0]) == 9*i and len(row) == 4, 'policy row', i)
        for j, digits in enumerate(row[1:]):
            r = 9*i + 81*j
            require(digits == ''.join(str(policy.get(r+k, '.')) for k in range(9)),
                    'least exponent', i, j)


def potential():
    require(len(H) == 81 and min(H) == 0 and H[5] == 5 and H[31] == 6, 'h')
    policy, sizes, slack = {}, Counter(), Counter()
    for r in range(243):
        if not r % 3:
            continue
        good = []
        for e, t in transitions(r, 243):
            if t % 3 and 2*e + H[t] <= 5 + H[r % 81]:
                good.append(e)
        # Re-evaluate directly using the numerator mod 9 and the quotient.
        literal = []
        for e in EXPONENTS:
            numerator = (r << e) - 1
            if (numerator % 9 in (3, 6) and
                    2*e + H[(numerator//3) % 81] <= 5 + H[r % 81]):
                literal.append(e)
        require(good and good == literal, r, good, literal)
        sizes[len(good)] += 1
        e = policy[r] = min(good)
        t = ((r << e) - 1)//3 % 81
        slack[5 + H[r % 81] - 2*e - H[t]] += 1
    printed_tables(policy)
    frequency = tuple(Counter(policy.values())[e] for e in EXPONENTS)
    require(len(policy) == 162 and sizes == {1: 144, 2: 18}, sizes)
    require(frequency == (47, 47, 27, 27, 7, 7), frequency)
    print(f'Potential | {len(policy)} units, choices={dict(sorted(sizes.items()))}, '
          f'least-e counts={frequency}, slack={dict(sorted(slack.items()))}')
    for seed, (digits, endpoints) in TRACES.items():
        x, cost = seed, 0
        require(len(digits) == len(endpoints), seed)
        for n, target in enumerate(endpoints, 1):
            e = policy[x % 243]
            y = replay(x, e)
            require(y == target and e == int(digits[n-1]) and y % 3, seed, n)
            require(2*e + H[y % 81] <= 5 + H[x % 81], seed, n)
            x, cost = y, cost+e
            require(2*cost + H[x % 81] <= 5*n + H[seed % 81], seed, n)
            require(3**n*x < seed << cost, seed, n, x)
        print(f'Seed {seed} | e={digits} endpoints={endpoints} cost={cost}')
    for seed in TRACES:
        x12 = TRACES[seed][1][11]
        require(x12*x12*(1 << H[x12 % 81]) < 2**24, seed, 'restart at n=12')


if __name__ == '__main__':
    blocks()
    potential()
    print('PASS | exact nine-step minima, potential and lifted ACV witnesses')
