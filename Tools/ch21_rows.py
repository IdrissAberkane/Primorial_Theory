"""Recompute the discrepancy chart and the inverse-stride comparison of CH21.D."""
from math import prod
from ch04_geometry import (rect, line, text, center, right, dot, navy, grey, teal,
                           mint, blue, pale, gold, sand, require)
from ch21_plate import head, finish, verify

qs = [q for q in range(3, 32, 2) if all(q % k for k in range(2, q))]
P = prod(qs)
K = len(qs)


def rows():
    def error(t, i, j):
        g = [a*P-(j-i)*x for a, x in enumerate(sorted((t % q)*(P//q) for q in qs[i:j]))]
        return P+max(g)-min(g)
    sets = [(error(t, 0, K), max(error(t, i, j) for i in range(K) for j in range(i+1, K+1)))
            for t in range(186)]
    values = [sum(2*e[h] >= K*P for e in sets) for h in (0,1)]
    require(values == [11,12])
    head(7, 'How many rows cross the halfway mark?',
         'Ten odd primes through 31. The run starts at a multiple of all ten. Each row chooses its own arc.',
         'For 186 consecutive rows the sector discrepancy reaches one half on 11 full lists. '
         'Allowing any consecutive band of primes raises this count to 12.')
    for x, col, label in [(72, teal, 'Whole list'), (242, gold, 'Extra from choosing a band')]:
        rect(x, 158, 16, 16, col, 3)
        text(x+26, 172, label, 16, navy, 600)
    right(959, 173, '11 rows  /  12 rows at or above ½', 18, navy, 650)
    left, width, base, scale = 72, 884, 434, 230
    unit = width/len(sets)
    for i, label in enumerate(('0','¼','½','¾','1')):
        y = base-scale*i/4
        line(left, y, left+width, y)
        right(57, y+6, label, 17, grey, 550)
    for t,(x,y) in enumerate(sets):
        a,b = round(scale*x/(K*P),3), round(scale*y/(K*P),3)
        xx = round(left+t*unit,3)
        rect(xx, base-a, 3.9, a, teal)
        if b>a:
            rect(xx, base-b, 3.9, round(b-a,3), gold)
    line(left, base-scale/2, left+width, base-scale/2, navy, 1.6, '5 4')
    for t in (0,31,62,93,124,155,185):
        x = round(left+(t+.5)*unit,3)
        line(x, 434, x, 441, grey)
        center(x, 462, t, 16, grey)
    center(514, 483, 'Row offset from the initial multiple', 15, navy, 600)
    finish('A band keeps the ten-prime denominator. A narrow band cannot gain by dividing by a smaller list.')


def speeds():
    head(8, 'One change of stride creates two tight groups',
         'Turns over 186 steps. Each dot shows the excess over the whole number of turns printed on its left.',
         'For primes 17 through 31 the excesses range from zero to nearly five turns at stride one. '
         'At the inverse of six each group spans less than one turn.')
    order = [17,23,29,19,31]
    center(71, 171, 'Prime', 17, navy, 650)
    for x, label in [(202, 'Stride one'),(637, 'Inverse of six')]:
        center(x+153, 171, label, 19, navy, 650)
        rect(x, 191, 61, 242, mint, 4)
        for i in range(6):
            xx = x+61*i
            line(xx, 191, xx, 438)
            center(xx, 461, i, 16, grey)
    for i,q in enumerate(order):
        y = 216+48*i
        c, bg = (blue,pale) if i<3 else (gold,sand)
        rect(40,y-17,62,34,bg,6)
        center(71,y+6,q,18,c,700)
        u = pow(6,-1,q)
        A = (6*u-1)//q
        require(A == (1 if i<3 else 5))
        for x,m,r in [(202,6,1),(637,31*A+1,u)]:
            dx = round(61*(186*r/q-m),3)
            require(0<=dx<305)
            if r==u:
                require(dx<61)
            right(x-22, y+6, str(m)+' +', 17, navy, 550)
            line(x, y, x+dx, y, c, 3)
            dot(x+dx, y, 6, c)
    center(570, 485, 'Extra turns', 15, navy, 600)
    finish('Blue clocks share 32 whole turns at the new stride. Orange clocks share 156. Green marks one turn.')


if __name__ == '__main__':
    rows()
    speeds()
    verify()
