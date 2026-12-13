"""Recompute the finite observations and missing-ray example for Figures 24.15–16."""
from fractions import Fraction as F

from ch04_geometry import center, mint, pale, ink, blue, gold, sand, dot, arrow
from ch24_plate import head, finish, verify, text, line, teal, grey, navy, rect, require


def show(x):
    return str(x).replace('-', '−')


def observation():
    weights = {1: 3, 3: 1, 7: 2}
    kept = {1, 3}
    H, W = sum(weights.values()), sum(weights[x] for x in kept)
    P = {x: F(w, H) for x, w in weights.items()}
    Q = {x: F(w, W) if x in kept else F(0) for x, w in weights.items()}
    delta = 1-F(W, H)
    diff = {x: Q[x]-P[x] for x in weights}
    require(sum(abs(d) for d in diff.values()) == 2*delta)
    head(15, 'How the root can hide an omission',
         'Keep 1 and 3. Remove 7. Modulo three, the excess at 1 offsets part of the deficit at 7.',
         'The missing fraction is one third. At modulus three the lower estimate is negative one ninth. At modulus nine both endpoints equal one third.')
    for x, label in zip((98,240,428,631,849),
                        ('ODD', 'WEIGHT', 'AMBIENT', 'RETAINED LAW', 'SIGNED CHANGE')):
        center(x, 165, label, 14, teal, 700)
    for i, x in enumerate(weights):
        y = 193+35*i
        for xpos, v in zip((98, 240, 428, 631), (x, weights[x], P[x], Q[x])):
            center(xpos, y+6, str(v), 18, navy, 600)
        fg, bg = (teal, mint) if x in kept else (gold, sand)
        rect(766, y-15, 166, 30, bg, 5)
        center(849, y+6, ('+' if diff[x] > 0 else '')+show(diff[x]), 18, fg, 700)
    line(40, 295, 960, 295)
    for x, label in zip((98,240,428,631,849),
                        ('MODULUS', 'VISIBLE TV', 'ROOT TAIL  t', 'LOWER  η', 'UPPER')):
        center(x, 324, label, 14, teal, 700)
    for i, q in enumerate((3, 9)):
        y = 355+42*i
        cell = [x for x in weights if x % q == 1]
        tv = sum(abs(sum(diff[x] for x in weights if x % q == a)) for a in range(q))/2
        t = sum(P[x] for x in cell)/P[1]-1
        eta = 1-sum(P[x] for x in cell)/sum(Q[x] for x in cell)
        upper = (eta+t)/(1+t)
        require((tv,t,eta,upper) == ((F(1,12),F(2,3),F(-1,9),delta),
                                    (delta,0,delta,delta))[i])
        for xpos, v in zip((98,240,428,631,849), (q, tv, t, eta, upper)):
            if xpos >= 631:
                rect(xpos-83, y-17, 166, 34, mint if v == delta else sand, 5)
            center(xpos, y+6, show(v), 19, navy if xpos < 631 else (teal if v == delta else gold), 600)
    rect(42, 437, 916, 41, pale, 6)
    require(diff[1]+diff[7] == -F(1,12))
    center(500, 464, 'At modulus three the combined change in the root cell is  1/4 − 1/3 = −1/12.', 18, blue, 600)
    finish('The true missing fraction is 1/3 at either resolution. Modulo nine the root cell contains only 1.')


def threshold():
    head(16, 'What it costs to miss a seed',
         'At s = 2, removing the entire ray of 3 attains the exact missing weight threshold for the odds up to 5.',
         'The ray of one includes five. The ray of three has mass four over three hundred and seventy-five. The missing fraction at depth k includes both permanent and late mass.')
    V = lambda x: 4*x+1
    w = lambda x: F(1,(3*x+1)**2)
    rho = F(1,16)
    require(max(x for x in range(1,6,2) if x%8 != 5) == 3)
    for x, label in zip((108,252,385,518,651,861),
                        ('EXAMPLE', 'SEED', 'ONE V', 'TWO Vs', 'THREE Vs', 'FULL RAY WEIGHT')):
        center(x, 165, label, 14, teal, 700)
    for i, seed in enumerate((1,3)):
        y = 204+58*i
        fg, bg = (teal, mint) if i == 0 else (gold, sand)
        center(108, y+6, ('Retained', 'Omitted')[i], 18, fg, 600)
        x = seed
        for j in range(4):
            xpos = 252+133*j
            if j:
                arrow(xpos-85, y, xpos-48, fg)
            rect(xpos-43, y-20, 86, 40, bg, 6)
            center(xpos, y+7, x, 20, fg, 650)
            require(w(V(x)) == w(x)*rho)
            x = V(x)
        mass = w(seed)/(1-rho)
        require(mass == (F(1,15), F(4,375))[i])
        center(727, y+4, '…', 22, grey, 600)
        center(861, y+7, str(mass), 21, fg, 700)
    line(40,303,960,303)
    text(43,336,'ACTUAL TREE   /   FRACTIONS OF AMBIENT WEIGHT',14,teal,700,sp=1)
    for xpos, label, expression, detail, fg, bg in (
            (176, 'Outstanding at k', '1 − W(ℛₖ) / H', 'All odds still missing', navy, pale),
            (500, 'Permanent', '1 − W(ℛ) / H', 'Odds never reached', gold, sand),
            (824, 'Late mass', 'Dₖ', 'Odds reached after k', teal, mint)):
        rect(xpos-135,354,270,119,bg,8)
        center(xpos,384,label,18,fg,650)
        center(xpos,421,expression,23,fg,650)
        center(xpos,454,detail,16,ink,500)
    for xpos, sign in ((338,'='),(662,'+')):
        center(xpos,421,sign,28,navy,600)
    finish('The rate in (64) concerns only the late mass. The permanent term may be zero.')


if __name__ == '__main__':
    observation()
    threshold()
    verify()
