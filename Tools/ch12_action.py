"""The entropy profile, an exact pinned split, reflection and a limiting tent."""
from itertools import accumulate
from math import log
import sys
from ch12_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require,
                            dot, right, polygon)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch12_action import bridges, reflect, weight


def entropy(u):
    return sum(t*log(t)/2 for t in (1-u, 1+u) if t > 0)


def action():
    head(3, 'How many paths pass through a checkpoint?',
         'The action governs the exponential cost. Exact path counts also depend on parity and block length.',
         'The spin action lies between two quadratics. Of 792 paths ending at 2 in twelve moves, '
         '336 pass through 2 at move eight and 112 pass through 4.')
    text(40, 167, 'ACTION PER ACTIVE PRIME', 14, teal, 700, sp=1)
    text(536, 167, 'AFTER 8 OF 12 STEPS', 14, blue, 700, sp=1)
    line(506, 151, 506, 482)
    x = lambda u: round(268+198*u, 2)
    y = lambda a: round(394-270*a, 2)
    for a in (0, .25, .50, log(2)):
        line(70, y(a), 466, y(a))
        right(61, y(a)+5, 'ln 2' if a == log(2) else f'{a:g}', 14, grey)
    for u in (-1, -.5, 0, .5, 1):
        line(x(u), 207, x(u), 394, rule, 1, '3 4')
        center(x(u), 414, f'{u:g}'.replace('-', '−'), 14, grey, 500)
    for func, col, width in [(lambda u: log(2)*u*u, gold, 1.8),
                             (lambda u: u*u/2, blue, 1.8), (entropy, teal, 3.4)]:
        pts = [(x(i/100), y(func(i/100))) for i in range(-100, 101)]
        for p, q in zip(pts, pts[1:]):
            line(*p, *q, col, width)
    dot(x(.5), y(entropy(.5)), 5, teal)
    text(256, 294, 'I(½) ≈ 0.131', 15, teal, 650)
    line(340, 302, x(.5), y(entropy(.5))-8, teal, 1.5)
    center(268, 440, 'Mean spin  u', 15, navy, 600)
    for xx, col, title in ((63, blue, 'u² / 2'), (200, teal, 'I(u)'), (318, gold, '(ln 2) u²')):
        line(xx, 467, xx+27, 467, col, 3)
        text(xx+36, 473, title, 17, col, 650)
    rows = [(i, bridges(8, i)*bridges(4, 2-i)) for i in range(-2, 7, 2)]
    require(sum(c for i, c in rows) == bridges(12, 2) == 792)
    text(536, 201, 'Spin', 16, grey, 600)
    text(609, 201, 'Paths ending at 2', 16, grey, 600)
    for j, (i, c) in enumerate(rows):
        yy = 229 + 42*j
        center(555, yy+5, str(i).replace('-', '−'), 18, navy, 600)
        col = teal if i == 2 else gold if i == 4 else blue
        rect(607, yy-11, .83*c, 22, col, 2)
        text(619+.83*c, yy+6, str(c), 17, col, 700)
    line(536, 421, 948, 421)
    center(740, 448, 'Through 4 at step 8', 17, gold, 600)
    center(740, 475, '28 × 4 = 112 paths out of 792', 18, navy, 700)
    finish('A fixed endpoint still allows many histories. Each extra checkpoint selects a fraction of those histories.')


def crossing():
    word = (1, 1, -1, 1, 1, -1, 1, 1, -1, 1, -1, -1)
    alt = reflect(word, 4)
    require(sum(alt) == 6 and reflect(alt, 4) == word)
    require(bridges(12, 6) == 220 and weight(8, 4)*weight(4, -2) == weight(12, 6))
    head(4, 'Reflect the tail at first contact',
         'A path ending at 2 that reaches 4 becomes a path ending at 6. The same geometry gives the limiting shape.',
         'Left, a twelve-step bridge touches the barrier at step eight. Turning the last four steps upside '
         'down sends 2 to 6. Right, at large scales the most likely crossing has two slopes, ½ and −½.')
    panels = [
        ('EXACT REFLECTION', 'Steps', ('0', '4', '8', '12'), ('0', '2', '4', '6')),
        ('LEAST ACTION AT LARGE SCALE', 'Time', ('0', '⅓', '⅔', '1'), ('0', '⅙', '⅓', '½'))]
    line(501, 151, 501, 482)
    for j, (title, xlabel, ticks, marks) in enumerate(panels):
        x = lambda k: 73+j*481+31*k
        y = lambda v: 392-v*30
        text(40+481*j, 166, title, 14, teal, 700, sp=1)
        for k, s in enumerate(ticks):
            line(x(4*k), 205, x(4*k), 392, rule, 1, '3 5')
            center(x(4*k), 414, s, 15, navy, 500)
        for k, s in enumerate(marks):
            right(x(0)-11, y(2*k)+5, s, 16, gold if k == 2 else navy, 600)
            line(x(0), y(2*k), x(12), y(2*k), gold if k == 2 else rule,
                 1.5 if k == 2 else 1, '4 3' if k == 2 else '')
        text(x(0)+5, y(4)-10, 'Barrier', 16, gold, 600)
        center(x(6), 438, xlabel, 15, grey, 600)
        if j == 0:
            s = [0]+list(accumulate(word))
            r = [0]+list(accumulate(alt))
            for i in range(12):
                col = teal if i < 8 else blue
                line(x(i), y(s[i]), x(i+1), y(s[i+1]), col, 3.6)
                dot(x(i), y(s[i]), 4.3, col)
                if i >= 8:
                    line(x(i), y(r[i]), x(i+1), y(r[i+1]), gold, 3.4)
                    dot(x(i+1), y(r[i+1]), 4.3, gold)
            dot(x(12), y(2), 5, blue)
            dot(x(8), y(4), 6, navy)
            center(x(6), 474, 'Crossing fraction   220 / 792 = 5 / 18', 17, navy, 650)
        else:
            line(x(0), y(0), x(12), y(2), grey, 1.8, '4 4')
            line(x(0), y(0), x(8), y(4), teal, 4)
            line(x(8), y(4), x(12), y(2), blue, 4)
            line(x(8), y(4), x(12), y(6), gold, 2.5, '5 4')
            text(x(3), y(2.6), '+½', 18, teal, 650)
            text(x(10), y(3.2)-9, '−½', 18, blue, 650)
            dot(x(8), y(4), 6, navy)
            dot(x(12), y(2), 5, blue)
            dot(x(12), y(6), 5, gold)
            center(x(6), 474, 'Contact at time ⅔ with spin ⅓', 17, navy, 650)
    finish('With final spin ⅙ and barrier ⅓ per active step, the crossing costs an extra I(½) − I(⅙) per step.')


if __name__ == '__main__':
    action()
    crossing()
    verify()
    print('PASS | 792 bridges, 112 checkpoint paths, 220 crossings and the reflected action identity')
