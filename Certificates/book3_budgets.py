"""Book III, Chapter 8. Exact finite tests for (25) and the two exhaustions.

Mixed schedules are compared to full integer execution, retaining coincident
addresses. For VX.U03 and VX.T02 clip reduced words by ordinary length.
A separate mass test clips only births and sums their infinite tails at s=2.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod
import re


def check(ok, *info):
    if not ok:
        raise ArithmeticError(info)


def mixed():
    # V(u)=13u-1 is a clock at 2 and 3. X,Y fix 1, hence commute on
    # their shared legal domain. X followed by Y fails (26) at the prime 3.
    X, Y, I = (5, 2, 3), (7, 3, 4), (1, 1, 0)
    root = 7
    tested = skipped = 0
    for q, orders in [(1, [(I,)]), (4, [(X,)]),
                      (2, [(X, Y), (Y, X)]), (2, [(X, Y, I), (Y, X, I)])]:
        physical = Counter()
        for steps in orders:
            m = len(steps)
            P = q * prod(d for _, d, _ in steps)
            # Clear every denominator in the common box. A terminal I
            # permits a last wait. The congruence tests the final phase.
            rows = Counter()
            for waits in product(range(P), repeat=m):
                num, den = root, 1
                for t, (a, d, b) in zip(waits, steps):
                    num = 13**t*num - den*((13**t-1)//12)
                    num, den = a*num-b*den, d*den
                u, rem = divmod(num, den)
                if rem == 0:
                    w, r = divmod(sum(waits), P)
                    rows[u % q, r, w] += 1
            phases = Counter()
            for (b, r, w), n in rows.items():
                phases[b] += n
            check(phases == {b: P**(m-1) for b in range(q)}, steps)

            # No phases or periodic reductions in this search. Reject
            # illegal intermediate divisions as soon as they occur.
            direct = Counter()

            def walk(i, v, u):
                if i == m:
                    direct[v, u % q] += 1
                    physical[v, u] += 1
                    return
                a, d, b = steps[i]
                while v < 4*P:
                    y, rem = divmod(a*u-b, d)
                    if rem == 0:
                        walk(i+1, v, y)
                    v, u = v+1, 13*u-1

            walk(0, 0, root)
            for v, b in product(range(4*P), range(q)):
                h, r = divmod(v, P)
                value = 0
                for w in range(m):
                    lifts = comb(h+m-1-w, m-1)
                    if w > h:
                        check(lifts == 0, steps, v, w)
                        skipped += rows[b, r, w]
                    value += rows[b, r, w] * lifts
                check(value == direct[v, b], steps, v, b)
                tested += 1
        if len(orders) == 2:
            # The two unseparated moves give 1 + 35*(u-1)/6. Both
            # orders are legal exactly at initial waits divisible by 6.
            doubles = set()
            u = root
            for i in range(4*P):
                if i % 6 == 0:
                    y = 1 + 35*((u-1)//6)
                    for v in range(i, 4*P if m == 3 else i+1):
                        doubles.add((v, y))
                        y = 13*y-1
                u = 13*u-1
            check(physical[0, 36] == 2 and max(physical.values()) == 2)
            check(doubles == {key for key, n in physical.items() if n == 2}, m)
            check(len({u for v, u in physical}) == len(physical), m)
            print('PASS | mixed slots', m, 'labels', sum(physical.values()),
                  'distinct endpoints', len(physical))
    check(skipped > 0)
    print('PASS | (25) coefficients', tested, 'rows with h < w', skipped)


def addresses(limit):
    """Use odd x, starting at 1. The root loop is explicitly deleted."""
    words = {}

    def visit(w, x):
        words[w] = x
        if len(w) == limit:
            return
        visit(w+'V', 4*x+1)
        for letter, a in [('A', 2), ('C', 4)]:
            y, r = divmod(a*x-1, 3)
            if r == 0 and y != 1:
                visit(w+letter, y)

    visit('', 1)
    check(len(words) == len(set(words.values())))
    return words


def closure(words):
    """Compute each stage by appending letters, then compare first entry times."""
    initial = {w for w in words if not w.strip('V')}
    runs = {w: len(re.findall('A+|C+', w)) for w in words}
    depth = {w: len(w.replace('V', '')) for w in words}

    def extend(family, letter):
        result = set(family)
        for w in family:
            while w+letter in words:
                w += letter
                result.add(w)
        return result

    vx = individual = initial
    for k in range(max(depth.values())+2):
        check(vx == {w for w, m in runs.items()
                     if m == 0 or m + w.endswith('V') <= k}, 'VX', k)
        check(individual == {w for w, n in depth.items() if n <= k}, 'X', k)
        if k == 1:
            check('VVVVAA' in vx-individual and 'VAV' in individual-vx)
        launches = extend(vx, 'V')
        vx = extend(launches, 'A') | extend(launches, 'C')
        check(individual <= vx, 'cutoff shift', k)
        children = {w+a for w in individual for a in 'AC' if w+a in words}
        individual = extend(individual | children, 'V')
    check(vx == individual == set(words))
    print('PASS | reduced words', len(words), 'max runs', max(runs.values()),
          'max X depth', max(depth.values()))
    return runs


def masses(words, runs):
    """Check all three columns and total for every order of a finite birth set."""
    rho = F(1, 16)

    def positive(B):
        return [sum(rho**t * B[(i-t) % 3] for t in (1, 2, 3))/(1-rho**3)
                for i in range(3)]

    def add(a, b):
        return [x+y for x, y in zip(a, b)]

    # Compare (45) to grouping the first three actual odd points of a ray.
    def ray(x, full):
        result = [F(0)]*3
        for _ in range(3 if full else 1):
            result[x % 3] += F(1, (3*x+1)**2)
            x = 4*x+1
        return [a/(1-rho**3) for a in result] if full else result

    births = [(m, words[w]) for w, m in runs.items() if w.endswith(('A', 'C'))]
    W = [rho**(1+(i-1) % 3)/(1-rho**3) for i in range(3)]
    check(W == ray(1, True) and sum(W) == rho/(1-rho))
    last = [F(0)]*3
    closed = sum(W)
    for k in range(1, max(runs.values())+2):
        B = [F(0)]*3
        direct = ray(1, True)
        for m, x in births:
            if m == k:
                B[x % 3] += F(1, (3*x+1)**2)
            if m <= k:
                direct = add(direct, ray(x, m < k))
        W = add(add(W, positive(last)), B)
        check(W == direct and sum(W) == closed + sum(B), 'VX.T02', k)
        closed += sum(B)/(1-rho)
        last = B
    print('PASS | VX histogram at s=2, nonroot births', len(births),
          'through order', k)


if __name__ == '__main__':
    mixed()
    sample = addresses(14)
    closure(sample)
    short = {w: x for w, x in sample.items() if len(w) <= 9}
    masses(short, closure(short))
