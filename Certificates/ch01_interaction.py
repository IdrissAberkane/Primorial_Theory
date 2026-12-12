#!/usr/bin/env python3
"""Exact finite checks of CH01 interactions. Run python3 -B Certificates/ch01_interaction.py.

The axes are pairwise coprime, but may divide the parent modulus Q. Each table
is indexed by t in the parent a + Q t. Its coordinates are t modulo each axis.
All energies below use sums of squares, without averaging over characters.
These tests use integer histograms and exact ratios, with no numerical logs.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod


def require(test, *context):
    if not test:
        raise ArithmeticError(context)


def counts(samples, modulus):
    table = [0] * modulus
    for value in samples:
        table[value % modulus] += 1
    return tuple(table)


def project(table, d):
    return tuple(sum(table[i::d]) for i in range(d))


@lru_cache(None)
def geometry(axes):
    """Subquotients with inclusion-exclusion signs and all signed rectangles."""
    size = prod(axes)
    index = {tuple(t % r for r in axes): t for t in range(size)}
    require(len(index) == size, axes, 'coprime axes')
    subsets = []
    signs = ([], [])
    for bits in product((0, 1), repeat=len(axes)):
        signs[sum(bits) % 2].append(bits)
        d = prod(r for r, bit in zip(axes, bits) if bit)
        subsets.append((d, (-1)**(len(axes) - sum(bits))))
    boxes = []
    for pairs in product(*(combinations(range(r), 2) for r in axes)):
        boxes.append(tuple(tuple(index[tuple(pair[b] for pair, b in zip(pairs, bits))]
                                 for bits in group) for group in signs))
    return subsets, boxes


def mixed_square(table, q, axes):
    """L² times the alternating energy. The constant terms cancel."""
    return sum(sign * q*d * sum(x*x for x in project(table, q*d))
               for d, sign in geometry(axes)[0])


def local(table, axes):
    """Compare projected energy with all alternating corner differences."""
    value = active = 0
    at = table.__getitem__
    for even, odd in geometry(axes)[1]:
        diff = sum(map(at, even)) - sum(map(at, odd))
        value += diff*diff
        active += int(diff != 0)
    require(value == mixed_square(table, 1, axes), axes, table, 'difference formula')
    if active:
        require(value >= active >= prod(r-1 for r in axes), axes, table, 'lower bound')
    return value


def check_tables():
    cases = 0
    # Exhaustive signed 2-by-3 tables, including negative entries and zero mass.
    for table in product((-1, 0, 1), repeat=6):
        local(table, (2, 3))
        cases += 1
    for axes in ((3,), (4, 3), (2, 3, 5), (2, 3, 5, 7)):
        size = prod(axes)
        flat = tuple((t*t + t) % (size//axes[-1]) - 1 for t in range(size))
        require(local(flat, axes) == 0, axes, 'one axis absent')
        for sign in (-1, 1):
            perturbed = tuple(x + sign*(i == size//2) for i, x in enumerate(flat))
            require(local(perturbed, axes) == prod(r-1 for r in axes), axes, 'sharpness')
        cases += 3
        for j in range(5):
            local(tuple(((t*t + 5*t + 11*j) % 17) - 8 for t in range(size)), axes)
            cases += 1
    return cases


def exp_information(table, q, r, s):
    """exp(L * conditional mutual information), using integer entropy products."""
    def den(d):
        return prod(x**x for x in project(table, d) if x)
    return Fraction(den(q*r*s) * den(q), den(q*r) * den(q*s))


def check_progressions():
    cases = rows = 0
    for q, axes, start, step in ((4, (2, 3), -5, 5), (3, (4, 3), 9, -5),
                                  (6, (2, 3, 5), -11, 7), (1, (2, 3, 5, 7), 13, 11)):
        size = prod(axes)
        modulus = q*size
        require(gcd(step, modulus) == 1, 'unit step')
        table = [0]*modulus
        for length in range(1, 2*modulus+2):
            table[(start + step*(length-1)) % modulus] += 1
            total = 0
            for a in range(q):
                row = table[a::q]
                energy = local(row, axes)
                require((energy > 0) == (sum(row) % size != 0), axes, a, length, 'activity')
                total += q * energy
                rows += 1
            require(total == mixed_square(table, q, axes), axes, length, 'fibre sum')
            require((total == 0) == (length % modulus == 0), axes, length, 'energy zeros')
            if len(axes) == 2:
                info = exp_information(table, q, *axes)
                require(info >= 1 and (info == 1) == (length <= q or length % modulus == 0),
                        axes, length, 'conditional independence')
            cases += 1
    return cases, rows


def check_window():
    # I_5 = (5,25]. Each of five parent cells contains four observations.
    table = counts(range(6, 26), 30)
    require(project(table, 5) == (4,)*5, 'parent counts')
    require(all(local(table[a::5], (2, 3)) == 6 for a in range(5)), 'local cost')
    energy = Fraction(mixed_square(table, 5, (2, 3)), 20**2)
    require(energy == Fraction(3, 8), 'Legendre energy')
    require(exp_information(table, 5, 2, 3) == 2**10, 'Legendre information')


def check_boxes():
    """Compare raw histogram energy with the divisor test on parameter boxes."""
    cases = zeros = 0
    for q, axes in ((1, (2, 3)), (4, (2, 3)), (3, (2, 3, 5)), (2, (4, 3))):
        modulus = q*prod(axes)
        conductors = [d for d in range(1, modulus+1) if modulus % d == 0
                      and all((modulus//r) % d for r in axes)]
        for steps in ((1, 1), (2, 3), (0, 5), (-1, 4), (6, 10), (2, 15)):
            for lengths in product((1, 2, 3, 5, 6, 12), repeat=2):
                samples = (7 + steps[0]*i + steps[1]*j
                           for i in range(lengths[0]) for j in range(lengths[1]))
                table = counts(samples, modulus)  # Keep all parameter multiplicities.
                energy = mixed_square(table, q, axes)
                predicted = all(any(h % d and h*length % d == 0
                                    for h, length in zip(steps, lengths))
                                for d in conductors)
                require(energy >= 0 and (energy == 0) == predicted,
                        q, axes, steps, lengths, 'conductor criterion')
                cases += 1
                zeros += int(predicted)
    require(0 < zeros < cases, 'both outcomes')
    return cases, zeros


if __name__ == '__main__':
    tables = check_tables()
    progressions, parents = check_progressions()
    check_window()
    boxes, zeros = check_boxes()
    print(f'PASS | {tables} signed tables | {progressions} APs, {parents} parent tables | '
          f'{boxes} additive boxes, {zeros} vanish | p=5 energy 3/8, information log(2)/2')
