#!/usr/bin/env python3
"""Finite cross-check for GEN P01 / ISO r38 using direct residue counts.

For every Q dividing 30, every initial residue and every unit step modulo Q,
sample all lengths from 1 to 3Q + 1. Compare twice HQ times the measured TV
against the closed expression. The final control deliberately uses a nonunit.
"""
from math import gcd


def require(condition, case):
    if not condition:
        raise ArithmeticError(case)


def check():
    cases = 0
    for q in range(1, 31):
        if 30 % q:
            continue
        for a in range(q):
            for d in range(q):
                if gcd(d, q) != 1:
                    continue
                bins = [0] * q
                for h in range(1, 3 * q + 2):
                    bins[(a + d * (h - 1)) % q] += 1
                    m, j = divmod(h, q)
                    observed = sum(abs(q * n - h) for n in bins)
                    key = (q, a, d, h)
                    require(sorted(bins) == [m] * (q - j) + [m + 1] * j, key)
                    require(observed == 2 * j * (q - j), key)
                    require(2 * observed <= q * q, key)
                    cases += 1
    # Q = H = 6, d = 2 gives TV = 1/2, despite zero boundary remainder.
    bins = [0] * 6
    for t in range(6):
        bins[2 * t % 6] += 1
    require(sum(abs(6 * n - 6) for n in bins) == 36, 'nonunit control')
    print(f'PASS | {cases} unit-step cases and one nonunit control')


if __name__ == '__main__':
    check()
