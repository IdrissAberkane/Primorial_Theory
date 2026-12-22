"""Verify the Proth figure for SIGN.THM004. Pass --write to regenerate it.

The plane calculation uses the original strips of TARIFF.THM007. The
coefficient curve uses the transformed integral of SIGN.THM004. Its samples
do not enter the proof of the minimum in proth_enclosure.py.
"""
import argparse
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import xml.etree.ElementTree as ET

from proth_enclosure import envelope, lower

FIGURE = Path(__file__).resolve().parents[1] / 'Figures' / 'proth.svg'
WITNESS = F(6727, 10000)
HALF = F(1, 2)


def uncovered(x, strips):
    """Integrate the length left after taking the union of the strips in r."""
    # Each endpoint is m*s + b. Between crossings the order is fixed,
    # so the uncovered length is affine and the midpoint rule is exact.
    lines = [(1, 0), (0, x), (-1, 1/x)]
    for slope, width in strips:
        lines.extend([(slope, 0), (slope, width)])
    cuts = {x, F(1)}
    for (m, b), (n, c) in combinations(lines, 2):
        if m != n:
            s = F(c-b, m-n)
            if x < s < 1:
                cuts.add(s)
    cuts = sorted(cuts)
    area = F(0)
    for lo, hi in zip(cuts, cuts[1:]):
        s = (lo+hi)/2
        start = max(x, 1/x-s)
        length = max(0, s-start)
        for slope, width in sorted(strips):
            left = slope*s
            right = min(s, left+width)
            length -= max(0, right-max(left, start))
            start = max(start, right)
        assert length >= 0
        area += length*(hi-lo)
    return area


def gap(x):
    """Return the outline, visible strips and fraction of the gap they fill."""
    # At this x the lower edge max(x, 1/x-s) changes inside the gap.
    a, b = 1/(2*x), 1/x-x
    assert x < a < b < 1
    outline = [(a, a), (1, 1), (1, x), (b, x)]
    area = abs(sum(s*v-r*u for (s, r), (u, v) in
                   zip(outline, outline[1:]+outline[:1])))/2
    assert area == uncovered(x, []) == 1-2*lower(envelope(0), x, x)
    strips = []
    for i in range(1, 7):
        for j in range(1, 2**i, 2):
            slope, width = F(j, 2**i), x/4**i
            if slope+width > x:  # even at s = 1 the others miss the gap
                strips.append((slope, width))
        remaining = uncovered(x, strips)
        assert remaining == 1-2*lower(envelope(i), x, x), i
    share = 1-remaining/area
    assert F(19719, 100000) < share < F(19720, 100000)
    return outline, strips, share


def curve():
    """Evaluate every plotted point exactly, including the marked witness."""
    pieces = list(envelope(10))
    values = {}
    for x in sorted({F(j, 1024) for j in range(512, 1025)} | {WITNESS}):
        # At x = 1 the s interval has zero length.
        value = HALF if x == 1 else lower(pieces, x, x)
        assert F(480, 1000) < value <= HALF
        assert (value == HALF) == (x in (HALF, 1))
        assert x*(1-x)/2**12 <= F(1, 16384)
        values[x] = value
    assert F(48060916073, 10**11) < values[WITNESS] < F(48060916074, 10**11)
    return values


def render():
    outline, strips, share = gap(WITNESS)
    values = curve()
    position = f'{float(WITNESS):.4f}'
    filled = f'{float(share):.2%}'
    svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="940" height="587" viewBox="0 0 940 587" role="img" aria-labelledby="pr-title pr-desc">
<title id="pr-title">What do smaller exponents add?</title>
<desc id="pr-desc">At x = {position}, six levels of strips fill {filled} of the gap. The ten-level coefficient starts at one half, dips near 0.481 and returns to one half. With all levels included, the minimum lies between 0.48061 and 0.48062.</desc>
<style>text{{font-family:system-ui,sans-serif;fill:#17394b;font-variant-numeric:tabular-nums;font-size:17px}}.title{{font-size:27px;font-weight:720}}.head{{font-size:19px;font-weight:680}}.small{{font-size:15px;fill:#3b5969}}.mark{{font-weight:680;fill:#a83e1f}}</style>
<rect width="940" height="587" rx="16" fill="#f3f6f1"/>
<rect x="26" y="95" width="391" height="373" rx="10" fill="white"/>
<rect x="433" y="95" width="481" height="373" rx="10" fill="white"/>''']
    add = svg.append

    def text(x, y, label, klass='', anchor='start'):
        add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{klass}">{label}</text>')

    def line(x1, y1, x2, y2, color='#d9e3e3', width=1):
        add(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" fill="none" stroke="{color}" stroke-width="{width}"/>')

    text(32, 44, 'What do smaller exponents add?', 'title')
    text(32, 76, 'Subtract half the uncovered area from one half to get the leading coefficient.')
    text(46, 129, f'The gap at x = {position}', 'head')
    text(46, 153, f'Six levels fill {filled} of its area.', 'small')
    text(456, 129, 'The Proth coefficient over one dyadic range', 'head')
    text(456, 153, 'The curve approximates C(x) with ten levels.', 'small')

    x = WITNESS

    def points(vertices):
        return ' '.join(f'{86+277*float((s-x)/(1-x)):.2f},{423-257*float((r-x)/(1-x)):.2f}'
                        for s, r in vertices)

    edge = points(outline)
    add(f'<clipPath id="pr-gap"><polygon points="{edge}"/></clipPath>')
    add(f'<polygon points="{edge}" fill="#f3c6a9"/>')
    add('<g clip-path="url(#pr-gap)" fill="#137366">')
    for u, v in strips:
        block = points([(x, u*x), (1, u), (1, u+v), (x, u*x+v)])
        add(f'<polygon points="{block}"/>')
    add('</g>')
    add(f'<polygon points="{edge}" fill="none" stroke="#17394b" stroke-width="1.25"/>')
    for left, top, label in [(86, 423, 'x'), (363, 166, '1')]:
        text(left, 449, label, 'small', 'middle')
        text(72, top+5, label, 'small', 'end')
    line(86, 166, 86, 423, '#17394b')
    line(86, 423, 363, 423, '#17394b')
    text(224, 449, 'Prime scale s', 'small', 'middle')
    text(59, 298, 'r', 'head', 'middle')
    for i, (label, color) in enumerate([('Added strips', '#137366'), ('Still uncovered', '#f3c6a9')]):
        add(f'<rect x="110" y="{175+26*i}" width="16" height="16" fill="{color}" rx="3"/>')
        text(134, 188+26*i, label, 'small')

    def X(t):
        return 515+730*(float(t)-.5)

    def Y(t):
        return 409-(float(t)-.480)*11300

    for i in range(5):
        vt = .480+i*.005
        line(515, Y(vt), 880, Y(vt))
        text(500, Y(vt)+5, f'{vt:.3f}', 'small', 'end')
        xt = .5+.125*i
        line(X(xt), 183, X(xt), 409)
        text(X(xt), 431, f'{xt:g}', 'small', 'middle')
    coords = ' '.join(f'{X(a):.3f},{Y(b):.3f}' for a, b in values.items())
    add(f'<polyline points="{coords}" fill="none" stroke="#136f64" stroke-width="3.5"/>')
    text(694, 454, 'Dyadic position x', 'small', 'middle')
    line(X(x), Y(values[x]), X(x), 292, '#a83e1f', 1.5)
    add(f'<circle cx="{X(x):.3f}" cy="{Y(values[x]):.3f}" r="5" fill="#a83e1f"/>')
    text(X(x), 279, f'x = {position}', 'mark', 'middle')
    text(35, 507, 'With all levels included, the minimum lies between 0.48061 and 0.48062.', 'head')
    text(35, 539, 'At each x, the remaining levels can raise the ten-level coefficient by at most 1 / 16,384.')
    text(35, 564, 'A separate calculation with rational bounds certifies the minimum over the whole interval.')
    add('</svg>')
    return '\n'.join(svg)+'\n'


def main():
    if not __debug__:
        raise SystemExit('Enable assertions to verify the Proth figure.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate Edition/Figures/proth.svg.')
    args = parser.parse_args()
    data = render().encode('utf-8')
    root = ET.fromstring(data)
    assert root.get('viewBox') == '0 0 940 587'
    coords = root.find('{*}polyline').get('points').split()
    marker = root.find('{*}circle')
    assert len(coords) == 514 and marker.get('cx')+','+marker.get('cy') in coords
    if args.write:
        FIGURE.write_bytes(data)
    if not FIGURE.is_file() or FIGURE.read_bytes() != data:
        raise SystemExit('Proth figure is missing or stale. Run plot_proth.py --write.')
    print('PASS | Proth figure, six exact strip unions, 514 rational samples and matching SVG.')


if __name__ == '__main__':
    main()
