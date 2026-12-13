"""Reproduce the two Chapter 23 figures on independent sides of additive boxes."""
from math import gcd, prod
from ch04_geometry import center, right, mint, pale, ink, blue, gold, sand, rule, violet, lilac
from ch23_plate import head, finish, verify, text, line, teal, grey, navy, rect, require, paper


def cancellations():
    head(5, 'How many sides must change to reveal a wave?',
         'Modulo 30, the three independent replacement rates are t², t³ and t⁴. A filled cell cancels the given order.',
         'The two sides of steps two and three cancel order five. Changing both has probability t to the fifth power.')
    text(40, 166, 'CANCELLING SIDES', 14, teal, 700, sp=1.1)
    text(572, 166, 'EXPONENT OF THE FIRST ERROR', 14, teal, 700, sp=1.1)
    line(544, 152, 544, 473)
    pairs = [(2, 15), (3, 10), (5, 6)]
    center(85, 200, 'Order', 16, grey, 600)
    for j, (h, l) in enumerate(pairs):
        center(188+j*109, 200, f'Step {h}', 16, grey, 600)
    center(490, 200, 'Sum', 16, grey, 600)
    costs = {}
    for k, d in enumerate([2, 3, 5, 6, 10, 15, 30]):
        y = 228+k*38
        active = [d//gcd(d, h)>1 and h*l % d == 0 for h, l in pairs]
        c = costs[d] = sum(j+2 for j, a in enumerate(active) if a)
        if c==5:
            rect(41, y-16, 480, 32, sand, 5)
        center(85, y+6, d, 17, gold if c==5 else ink, 680)
        for j, a in enumerate(active):
            x = 188+j*109
            rect(x-48, y-15, 96, 30, (gold if c==5 else teal) if a else pale, 4)
            center(x, y+6, str(j+2) if a else '–', 17, paper if a else grey, 650)
        center(490, y+6, c, 18, gold if c==5 else ink, 680)
    require(costs=={2:7, 3:6, 5:5, 6:9, 10:9, 15:9, 30:9})
    for j, d in enumerate([5, 3, 2, 6]):
        y = 233+53*j
        center(616, y+5, f'D = {d}' if d<6 else 'All others', 16, navy, 600)
        rect(673, y-13, 240, 26, mint, 4)
        width = round(240*costs[d]/9)
        rect(673, y-13, width, 26, gold if d==5 else teal, 4)
        center(938, y+6, costs[d], 18, gold if d==5 else teal, 700)
    line(572, 427, 957, 427)
    center(765, 461, 'Order 5 appears first, at degree 2 + 3 = 5.', 17, gold, 650)
    finish('With all three replacement rates equal to t, the smallest exponent drops to two.')


def assignment():
    head(6, 'Two cancellations at every order',
         'Give one prime factor to each of the first two visible sides in every row. Each column multiplies its factors.',
         'At resolution twelve the lengths are twelve, six and two. At thirty the lengths are fifteen, ten and six.')
    line(500, 151, 500, 479)
    for x, q, H, layers in [(39, 12, [1, 2, 3], [(2,2), (2,4), (3,3)]),
                            (539, 30, [2, 3, 5], [(2,2), (3,3), (5,5)])]:
        text(x, 164, f'RESOLUTION  {q}', 15, teal, 700, sp=1)
        center(x+51, 202, 'Level', 16, grey, 600)
        L = [1]*3
        for j, h in enumerate(H):
            center(x+156+j*105, 202, f'Step {h}', 16, grey, 600)
        for i, (p, d) in enumerate(layers):
            y = 239+i*50
            center(x+51, y+6, d, 20, navy, 650)
            taken = 0
            for j, h in enumerate(H):
                c = x+156+j*105
                if h % d and taken<2:
                    fg, bg, label = (*{2:(teal,mint),3:(blue,pale),5:(violet,lilac)}[p], '× '+str(p))
                    L[j] *= p
                    taken += 1
                elif h % d:
                    fg, bg, label = gold, sand, 'Spare'
                else:
                    fg, bg, label = grey, '#EEF1F2', '–'
                rect(c-48, y-20, 96, 40, bg, 6)
                center(c, y+6, label, 18, fg, 650)
            require(taken==2)
        line(x, 376, x+418, 376)
        center(x+51, 414, 'Length', 17, navy, 600)
        for j, l in enumerate(L):
            c = x+156+j*105
            rect(c-48, 388, 96, 40, navy, 6)
            center(c, 414, l, 20, paper, 700)
        require(prod(L)==q*q and all(sum(h%d != 0 and h*l%d==0 for h,l in zip(H,L))>=2
                                        for d in range(2,q+1) if q%d==0))
        center(x+209, 467, f'{L[0]} × {L[1]} × {L[2]} = {prod(L)} addresses', 19, teal, 650)
    finish('A dash marks an invisible step. The spare step is visible, but two earlier sides already took the prime factor.')


if __name__ == '__main__':
    cancellations()
    assignment()
    verify()
