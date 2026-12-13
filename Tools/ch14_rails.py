"""Regenerate or compare the two terminal V rail figures."""
from fractions import Fraction as F
from ch14_plate import head, finish, verify, navy, teal, grey, line, text, rect, require
from ch04_geometry import center, blue, pale, violet, lilac, gold, sand, mint, dot, paper


def orbit(y, q, n):
    for _ in range(n):
        yield y % q
        y = 4*y+1


head(13, 'The same clock can cancel or reinforce', 'Each filled cell is one retained point. The signed row records starts minus exits.',
     'The rails from 1 and 17 cover the nine ticks once. The rails from 17 and 35 both cover ticks 4 to 8, leaving a double current.')
clock = list(orbit(1, 9, 9))
require(clock == [1, 5, 3, 4, 8, 6, 7, 2, 0])
xs = [239+65*j for j in range(9)]
text(43, 163, 'Tick', 16, grey, 600)
for j, x in enumerate(xs):
    center(x, 163, j, 17, grey, 600)
center(886, 163, 'TV distance', 16, grey, 600)
for ix, pair in enumerate((((1, 4), (17, 5)), ((17, 5), (35, 5)))):
    top = 178+160*ix
    cur = [0]*9
    for row, (s, n) in enumerate(pair):
        y = top+42*row
        c, tint = {1:(blue, pale), 17:(teal, mint), 35:(violet, lilac)}[s]
        a = list(orbit(s, 9, n))
        b = clock.index(a[0])
        cur[b] += 1
        cur[(b+n) % 9] -= 1
        rect(41, y+5, 4, 26, c, 2)
        text(56, y+24, f'From {s}', 18, c, 600)
        for x, u in zip(xs, clock):
            if u in a:
                rect(x-30, y, 60, 36, tint, 4)
                center(x, y+24, u, 18, c, 700)
            else:
                dot(x, y+18, 2.8, '#B3C5CE')
    y = top+84
    text(55, y+24, 'Current', 17, navy, 600)
    for x, m in zip(xs, cur):
        if m:
            rect(x-30, y, 60, 36, sand, 4)
        center(x, y+24, ('+' if m > 0 else '')+str(m).replace('-', '−'), 18, gold if m else grey, 700 if m else 400)
    line(799, top+2, 799, top+119)
    center(886, top+55, ('0', '4/9')[ix], 34, (teal, gold)[ix], 700)
    center(886, top+82, ('cancellation', 'alignment')[ix], 15, grey, 500)
    require(cur == ([0]*9, [-2, 0, 0, 0, 2, 0, 0, 0, 0])[ix])
line(40, 317, 960, 317)
finish('Entries show residues modulo 9. A rail ending at tick 8 exits at tick 0.')

head(14, 'Tail damping varies with the lifted root', 'CVC and VAVA from 7, with equal launch weights and geometric ratio 1/4.',
     'The fraction of exact conductor-nine energy left after terminal V completion repeats three values, 765, 693 and 999 over 1387. Their mean is 819 over 1387.')
ratios = []
for t in range(9):
    mass = [0]*9
    for y in (49+64*t, 51+64*t):
        for j, z in enumerate(orbit(y, 9, 9)):
            mass[z] += 4**(8-j)
    energy = 9*sum(u*u for u in mass)-3*sum(sum(mass[k::3])**2 for k in range(3))
    ratios.append(F(energy, 3*sum(mass)**2))
avg = sum(ratios)/9
require(avg == F(819, 1387))
text(44, 164, 'Fraction of energy retained at conductor 9', 17, navy, 600)
py = lambda z: round(431-287*z, 3)
for j in range(5):
    y = py(j/5)
    line(89, y, 688, y)
    text(77, y+5, f'{20*j}%', 14, grey, 400, 'end')
for j, z in enumerate(ratios):
    y = float(py(float(z)))
    x = 123+66*j
    c = [teal, blue, violet][j % 3]
    rect(x-24, y, 48, 431-y, c, 3)
    center(x, 455, j, 16, grey, 500)
    center(x, 411, f'{100*float(z):.1f}%', 13, paper, 700)
y = py(float(avg))
line(89, y, 708, y, gold, 2.5, '7 4')
dot(708, y, 4, gold)
center(387, 482, 'Lift t modulo 9', 16, grey, 600)
rect(732, 181, 227, 144, sand, 8)
text(750, 211, 'MEAN AT NINE', 13, gold, 700, sp=1)
text(750, 256, '819 / 1387', 30, gold, 700)
text(750, 295, '59.0% retained', 17, navy, 500)
require(round(100*float(avg), 1) == 59.0)
rect(732, 343, 227, 113, mint, 8)
text(750, 372, 'AT THREE', 13, teal, 700, sp=1)
text(750, 407, '3 / 7', 27, teal, 700)
text(750, 435, 'for every lift', 16, navy, 500)
finish('Each bar compares the completed law with its own launch law at the same precision.')
verify()
