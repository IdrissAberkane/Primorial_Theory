"""Recompute the nine lags and both terminal clock rows for Chapter 9."""
from ch09_plate import head, finish, verify
from ch04_geometry import (paper, teal, mint, blue, pale, violet, lilac, gold, sand,
                           grey, navy, rect, text, line, require, center, right, label)


def inventory():
    a = []
    for n in range(31):
        a.append(1+sum(a[n-t] for d in (3, 5) for t in range(d-1, n+1, d)))
    return a


def charges():
    a = inventory()
    head(3, 'Two waiting periods, one recurrence',
         'A prefix uses packets of three or five V steps. Both lists repeat after a shift of fifteen.',
         'The X charges are 2, 5, 8, 11, 14 and the Y charges are 4, 9, 14. '
         'At budget fifteen their contributions are 144 and 55. The common shift adds one for a total of 200.')
    label(40, 165, 'CHARGE')
    x = lambda t: 155+55*(t-1)
    for t in range(1, 16):
        center(x(t), 165, t, 16, navy, 600)
    rows = [('X', list(range(2, 15, 3)), teal, mint),
            ('Y', list(range(4, 15, 5)), blue, pale),
            ('Shift', [15], violet, lilac)]
    totals = []
    for j, (name, lags, dark, light) in enumerate(rows):
        y = 201+45*j
        text(40, y+5, name, 18, dark, 700)
        for t in range(1, 16):
            if t in lags:
                rect(x(t)-23, y-18, 46, 34, light, 5)
                center(x(t), y+5, a[15-t], 18, dark, 700)
            else:
                line(x(t)-4, y, x(t)+4, y, grey, 1)
        totals.append(sum(a[15-t] for t in lags))
    require(totals == [144, 55, 1] and sum(totals) == a[15])
    line(40, 323, 960, 323)
    label(40, 351, 'PREFIXES AT BUDGET 15')
    right(960, 351, 'Each coloured cell gives the count at 15 minus its charge.', 16, grey)
    left = 40
    for (name, _, dark, _), n in zip(rows, totals):
        width = 920*n/a[15]
        rect(round(left, 2), 372, round(width, 2), 39, dark)
        if n > 1:
            center(round(left+width/2, 2), 398, f'{name}    {n}', 19, paper, 700)
        left += width
    text(40, 459, '144 + 55 + 1 = 200', 24, navy, 700)
    right(960, 459, 'The last strip adds one copy of the empty prefix.', 17, violet, 600)
    finish('Charge 14 occurs twice. Counting that column only once would give 199 prefixes instead of 200.')


def row(d):
    u = 1
    visits = []
    for t in range(15*d):
        u = 16*u-1
        if u % d == 0:
            visits.append((t, u//d % 15))
    require([t for t, _ in visits] == list(range(0, 15*d, d)))
    require(sorted(value for _, value in visits) == list(range(15)))
    require((15, 0) in visits)
    return visits


def clocks():
    a = inventory()
    head(4, 'Each last letter visits every phase',
         'Start at u = 1. Wait t times under V(u) = 16u − 1, then divide 16u − 1 by three or five.',
         'Both lists visit each residue modulo 15 once. From root one both first hit zero at wait 15. '
         'At budget 74 the uniform reserves are 44 and 74. There are 48,011 guaranteed endpoints in each phase.')
    label(40, 164, 'PHASE MODULO 15')
    right(960, 164, 'The wait t appears above each phase.', 16, grey)
    for j, (name, d, dark, light) in enumerate([('X', 3, teal, mint), ('Y', 5, blue, pale)]):
        y = 220+j*85
        text(42, y+6, f'{name}   ÷ {d}', 19, dark, 700)
        for i, (t, b) in enumerate(row(d)):
            x = 151+56*i
            center(x, y-24, t, 15, grey, 500)
            rect(x-23, y-17, 46, 35, gold if b == 0 else light, 5)
            center(x, y+7, b, 19, paper if b == 0 else dark, 700)
    line(40, 345, 960, 345)
    label(40, 373, 'UNIFORM GUARANTEE AT 74 V STEPS')
    right(960, 373, 'Each prefix starts its own pair of clocks.', 16, grey)
    for j, (name, d, dark) in enumerate([('X', 3, teal), ('Y', 5, blue)]):
        y = 414+43*j
        reserve = 15*d-1
        text(40, y, f'End in {name}', 18, dark, 700)
        text(210, y, f'Reserve {reserve} waits', 18, navy)
        text(428, y, f'Prefix budget {74-reserve}', 18, navy)
        right(960, y, f'{a[74-reserve]:,} per phase', 20, dark, 700)
    require(a[30]+a[0] == 48011)
    finish('The two final letters occupy different residues modulo 16. Their 48,011 endpoints per phase are distinct.')


if __name__ == '__main__':
    charges()
    clocks()
    verify()
    print('PASS | Chapter 9 common-period recurrence and 30 mixed terminal visits')
