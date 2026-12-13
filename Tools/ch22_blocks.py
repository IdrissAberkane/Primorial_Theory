"""Reproduce the two Chapter 22 plates on the relative sieve estimate."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, isqrt, prod
from ch22_plate import head, finish, verify
from ch04_geometry import (center, text, line, rect, dot, navy, teal, grey, rule,
                           gold, blue, mint, pale, violet, lilac, sand, require)


def relative():
    head(7, 'How the relative error is spent',
         'Avoid zero at every prime through 97. Use ten million consecutive integers.',
         'Two blocks use different truncation depths. Their normalized omissions '
         'and the joint counting error add up to less than 8.874 percent.')
    ps = [q for q in range(2, 98) if all(q % j for j in range(2, isqrt(q)+1))]
    groups = ps[6:], ps[:6]
    beta = []
    C, V = 1, 1
    text(40, 166, 'TWO PRIME BLOCKS', 14, teal, 700, sp=1)
    for x, label in ((162, 'Primes'), (391, 'Depth'), (564, 'Survival'),
                     (752, 'Count C'), (899, 'Cost β')):
        center(x, 201, label, 15, grey, 650)
    for i, block in enumerate(groups):
        k = 3+2*i
        v = prod(F(q-1, q) for q in block)
        b = sum(F(1, prod(t)) for t in combinations(block, k))/v
        c = sum(comb(len(block), j) for j in range(k+1))
        C *= c
        V *= v
        beta.append(b)
        bg, col = ((mint, teal), (lilac, violet))[i]
        y = 215+54*i
        rect(40, y, 920, 46, bg, 6)
        for x, val in ((162, f'{block[0]} to {block[-1]}  ({len(block)} primes)'),
                       (391, k), (564, f'{float(v):.6f}'), (752, f'{c:,}'), (899, f'{float(b):.6f}')):
            center(x, y+30, val, 18, col, 650)
    require(C == 73080)
    a, b = beta
    total = a+b+2*a*b + (C-1)/(10**7*V)
    require(F(8873, 100000) < total < F(8874, 100000))
    text(40, 358, 'UNIFORM UPPER BOUND', 14, teal, 700, sp=1)
    text(958, 359, f'{float(total)*100:.4f} %', 23, navy, 700, 'end')
    x = 40
    for v, col in ((a*(1+b), teal), (b*(1+a), violet), ((C-1)/(10**7*V), blue)):
        width = round(920*float(v/total), 2)
        rect(x, 379, width-2, 36, col, 3)
        x += width
    for x, col, label, val in ((40, teal, 'Large primes', a*(1+b)),
                               (345, violet, 'Small primes', b*(1+a)),
                               (654, blue, 'Interval ends', (C-1)/(10**7*V))):
        rect(x, 444, 18, 18, col, 3)
        text(x+28, 459, label, 16, navy, 600)
        text(x+252, 459, f'{float(val)*100:.4f} %', 16, col, 650, 'end')
    finish('The count cost uses 73,079 nonconstant assignments. The complete expansion has 33,554,431.')


def slices():
    head(8, 'Two tests on thirteen survivors',
         'Among 1 to 64, keep integers coprime to 30,030. Read their residues modulo five.',
         'The four rows contain 4, 3, 3 and 3 survivors. Four highlighted entries '
         'also survive after a shift of two. Two are in the last row.')
    rows = [n for n in range(1, 65) if gcd(n, 30030) == 1]
    pairs = [n for n in rows if gcd(n+2, 30030) == 1]
    require(pairs == [17, 29, 41, 59] and len(rows) == 13)
    for x, label in ((102, 'Residue'), (374, 'Surviving integers'), (696, 'Share'), (870, 'Relative error')):
        center(x, 178, label, 16, grey, 600)
    for j in range(1, 5):
        row = [n for n in rows if n % 5 == j]
        y = 197+55*(j-1)
        rect(40, y, 124, 44, pale, 5)
        center(102, y+30, j, 21, blue, 700)
        for i, n in enumerate(row):
            x = 193+96*i
            col, bg = (gold, sand) if n in pairs else (teal, mint)
            rect(x, y, 86, 44, bg, 5)
            center(x+43, y+30, n, 21, col, 700)
        center(696, y+29, f'{len(row)} / 13', 19, navy, 650)
        e = 4*len(row)-13
        center(870, y+29, ('+' if e > 0 else '−')+f'{abs(e)} / 13',
               19, blue if e > 0 else violet, 650)
    line(40, 425, 960, 425)
    for x, label, c, bg in ((40, 'Passes at n alone', teal, mint), (338, 'Passes at n and n + 2', gold, sand)):
        rect(x, 445, 27, 27, bg, 4)
        dot(x+13, 458, 5, c)
        text(x+37, 465, label, 17, c, 650)
    text(956, 465, 'Haar share per row = 1 / 4', 17, navy, 600, 'end')
    finish('The second test keeps 17, 29, 41 and 59. Its observed conditional share is 4 / 13.')


if __name__ == '__main__':
    relative()
    slices()
    verify()
    print('PASS | Relative sieve plates 22.7 and 22.8')
