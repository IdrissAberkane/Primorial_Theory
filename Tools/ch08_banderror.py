"""Reproduce the two physical band differences at exact X depth two."""
import sys
from ch08_plate import head, finish, verify
from ch04_geometry import (paper, navy, ink, grey, rule, teal, mint, blue, pale,
                           violet, gold, line, rect, text, center, right, label,
                           dot, ROOT, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch08_banderror import bands, UNIT, errors


def plate():
    C, W, _ = bands(2, 216)
    n0, period = 24, 54
    d = {n: row[2]-row[1] for n, row in enumerate(C)}
    w = {n: (row[2]-row[1])/UNIT for n, row in enumerate(W)}
    require(all(d[n] == d[n+period] for n in range(1, 163)))
    require(10**11*errors(C, W, period, n0) < 412*UNIT)
    require((d[41], d[95], C[41], C[95]) == (3, 3, [16, 14, 17], [84, 82, 85]))
    head(13, 'A 54-bit period in the colour difference',
         'Start at 1. Use exactly two X steps, with any final V run. Each bar covers one binary length n of x.',
         'Compare A minus C in two groups of 54 consecutive binary lengths from 24 to 131. '
         'At lengths 41 and 95, A exceeds C by three endpoints. The differences in the '
         'rescaled physical masses are within 4.12 billionths across the two groups.')
    label(42, 162, 'ENDPOINT COUNT    /    A MINUS C')
    right(955, 162, 'n = 41 and n = 95 both give +3', 16, grey, 500)
    label(42, 321, 'SCALED MASS    /    A MINUS C')
    right(955, 321, 'Weight per endpoint    (2ⁿ / (3x + 1))⁹⁄⁸', 16, grey, 500)
    x0, dx = 80, 8
    split = x0+period*dx
    end = x0+2*period*dx

    def pt(n):
        return x0+(n-n0)*dx+dx//2

    for mid, scale, levels, values in ((232, 17, (-3, 0, 3), d), (388, 28, (-2, 0, 2), w)):
        for y in levels:
            line(x0, mid-y*scale, end, mid-y*scale, rule, 1)
            right(68, mid-y*scale+5, ('+' if y > 0 else '')+str(y), 15, grey)
        line(split, mid-59, split, mid+59, violet, 1.5, '4,3')
        for n in range(n0, n0+period*2):
            x = pt(n)
            value = values[n]
            height = round(scale*abs(value), 3)
            if value:
                rect(x-3, round(mid-height, 3) if value > 0 else mid, 6, height,
                     blue if value > 0 else teal, 1)
            if n in (41, 95):
                dot(x, round(mid-height, 3), 4, gold)
    text(42, 474, 'n', 17, grey, 600)
    for n in (24, 33, 41, 51, 60, 69, 78, 87, 95, 105, 114, 123, 131):
        center(pt(n), 474, n, 15, gold if n in (41, 95) else grey, 600)
    finish('Count differences repeat exactly. Scaled mass differences change by less than 4.12 × 10⁻⁹ across the two runs.')


if __name__ == '__main__':
    plate()
    verify()
    print('PASS | Figure 8.13, exact signed differences and enclosed physical weights')
