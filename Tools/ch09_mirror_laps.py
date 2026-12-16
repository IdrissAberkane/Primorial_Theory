"""Recompute the launch, phase and cost of each fragment in Figures 9.23a–b."""
from ch04_geometry import (
    blue, center, dot, gold, grey, line, navy, paper, point, rect, require,
    right, rule, sand, tau, teal, text,
)
from ch09_plate import finish, head, verify


def clock(q):
    ticks = {}
    x = 1
    for i in range(q):
        ticks[x] = i
        x = (4*x+1) % q
    require(len(ticks) == q and x == 1 and ticks[q-1] == (q-1)//2)
    return ticks


def launch(i, word):
    x = (4**(i+1)-1)//3
    for letter in word:
        x, r = divmod({'C': 4, 'A': 2}[letter]*x-1, 3)
        require(r == 0)
    return x


def adjacent():
    q = 27
    phases = clock(q)
    costs = (3, 4)
    roots = [launch(i, w) for i, w in zip(costs, 'CA')]
    starts = [phases[x % q] for x in roots]
    lengths = [(starts[1-i]-starts[i]) % q for i in range(2)]
    totals = [c+l-1 for c, l in zip(costs, lengths)]
    require(roots == [113, 227] and starts == [1, 16])
    require(lengths == [15, 12] and totals == [17, 15])
    head('23a', 'Adjacent exits cover all 27 phases',
         'Start at 1. Leave after three Vs for C and after four Vs for A. Read the new phases clockwise.',
         'The C ray from 113 covers ticks 1 through 15, including the triple A at 13. '
         'The A ray from 227 covers 16 through 26 and then 0, the triple C. The two paths cost 17 and 15 Vs.')

    cx, cy, r = 220, 315, 145

    def spot(p, radius=r):
        return point(cx, cy, radius, tau*p/q)

    for p in range(q):
        line(*spot(p), *spot(p+1), teal if 1 <= p <= 15 else blue, 4)
    for p, run in [(0, 'C³'), (13, 'A³')]:
        line(*spot(p, 127), *spot(p, 104), gold, 1.8)
        x, y = spot(p, 85)
        center(x, y+7, run, 22, gold, 700)
    for p in range(q):
        x, y = spot(p)
        color = teal if 1 <= p <= 15 else blue
        dot(x, y, 16.4, paper)
        if p in (0, 13):
            dot(x, y, 16, gold)
            dot(x, y, 14, paper)
        dot(x, y, 12.5 if p in (0, 13) else 14.5, color)
        center(x, y+5, p, 14, paper, 700)
    center(cx, cy+4, '15 + 12', 32, navy, 700)
    center(cx, cy+32, 'consecutive ticks', 17, grey, 500)
    line(414, 158, 414, 474, rule)
    for idx, (letter, color, interval, target, tick) in enumerate((
        ('C', teal, '1 through 15', 'A³', 13),
        ('A', blue, '16 through 26, then 0', 'C³', 0),
    )):
        y = 177+173*idx
        rect(447, y-15, 5, 125, color, 2)
        text(470, y, f'{letter}  /  {costs[idx]} INITIAL Vs', 14, color, 700, sp=1)
        right(951, y, f'{lengths[idx]} positions', 17, color, 700)
        text(470, y+37, f'{roots[idx]} starts at tick {starts[idx]}', 25, navy, 700)
        text(470, y+69, f'Ticks {interval}', 18, grey)
        text(470, y+102, f'{target} at tick {tick}', 18, gold, 700)
        right(951, y+102, f'{costs[idx]} + {lengths[idx]-1} = {totals[idx]} Vs', 19, color, 700)
    finish('The launch itself counts as the first position. The longer path sets the common ceiling of 17 Vs.')


def mirror():
    q = 729
    phases = clock(q)
    i, j = 70, 66
    k = j+q//3
    a, b, c = [phases[launch(t, w) % q] for t, w in ((i, 'AC'), (j, 'CA'), (k, 'CA'))]
    d, e = (b-a) % q, (c-a) % q
    need, available = q-d, q-j+1
    costs = i+e-1, k+q-e-1
    hit = (q-1)//2
    require((a, b, c, d, e) == (722, 1, 541, 8, 548))
    require((need, available, costs) == (721, 664, (617, 489)))
    require((hit-a) % q < e)
    head('23b', 'A later CA launch completes the lap',
         'Keep AC fixed at 70 initial Vs. Each strip reads 729 phases from tick 722, wrapping past zero.',
         'The CA launch at 66 Vs starts at tick 1. It leaves 57 positions uncovered. '
         'At 309 Vs it starts at tick 541. AC now supplies 548 positions and CA supplies 181. '
         'The AC piece includes the six-A position at tick 364. The paths cost 617 and 489 Vs.')

    def pos(t):
        return round(40+920*t/q, 3)

    def fragment(t, stop, y, color):
        rect(pos(t), y, round(pos(stop)-pos(t), 3), 41, color)

    text(40, 166, f'CA after {j} Vs starts at tick {b}', 21, navy, 700)
    right(960, 166, f'{need} needed  /  {available} available', 17, gold, 700)
    fragment(0, d, 190, teal)
    fragment(d, d+available, 190, blue)
    fragment(d+available, q, 190, sand)
    center(pos(d+available/2), 217, f'CA   ·   {available} positions', 18, paper, 700)
    center(pos(q-(need-available)/2), 217, need-available, 19, gold, 700)
    line(pos(d/2), 234, pos(d/2), 246, teal, 2)
    text(40, 268, f'AC covers {d} positions before the join.', 17, teal, 600)
    right(960, 268, f'{need-available} positions short', 17, gold, 700)
    line(40, 289, 960, 289)
    text(40, 324, f'CA after {k} Vs starts at tick {c}', 21, navy, 700)
    right(960, 324, f'{k-j} extra Vs shift the join by {e-d} ticks', 17, grey, 600)
    fragment(0, e, 351, teal)
    fragment(e, q, 351, blue)
    line(pos(e), 351, pos(e), 392, paper, 2)
    center(pos(e/2), 378, f'AC   ·   {e} positions', 18, paper, 700)
    center(pos((q+e)/2), 378, f'CA   ·   {q-e} positions', 18, paper, 700)
    x = pos((hit-a) % q+.5)
    line(x, 351, x, 394, paper, 2)
    dot(x, 392, 6, paper)
    dot(x, 392, 4.5, gold)
    line(x, 395, x, 408, gold, 1.8)
    center(x, 429, f'A⁶ at tick {hit}', 17, gold, 700)
    text(40, 468, f'AC    {i} + {e-1} = {costs[0]} Vs', 19, teal, 700)
    right(960, 468, f'CA    {k} + {q-e-1} = {costs[1]} Vs', 19, blue, 700)
    finish('The launch cost counts Vs from 1. The phase tells us where the new ray starts on the clock.')


if __name__ == '__main__':
    adjacent()
    mirror()
    verify()
