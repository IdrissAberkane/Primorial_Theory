"""Reproduce the exact variance decomposition and predictive tree in Figure 23.23."""
from fractions import Fraction as F
from math import comb
from ch04_geometry import center, text, line, rect, require, navy, grey, teal, mint, blue, pale, gold
from ch23_plate import head, finish, verify


def posterior(t, yes):
    lo, hi = 3**(t-yes), 3**yes
    weight = F(comb(t, yes)*(lo+hi), 2*4**t)
    price = F(lo+3*hi, 4*(lo+hi))
    variance = F(lo*hi, 4*(lo+hi)**2)
    return weight, price, variance


def split(t):
    residual = displacement = step = total = F(0)
    for yes in range(t+1):
        mass, price, variance = posterior(t, yes)
        up = posterior(t+1, yes+1)[1]
        down = posterior(t+1, yes)[1]
        require(price*up + (1-price)*down == price)
        total += mass
        residual += mass*variance
        displacement += mass*(price-F(1, 2))**2
        step += mass*(price*(up-price)**2+(1-price)*(down-price)**2)
    require(total == 1 and residual+displacement == F(1, 16))
    return residual, displacement, step


def budget():
    times = (0, 1, 2, 4, 8, 16)
    values = {}
    cumulative = F(0)
    for t in range(max(times)+1):
        residual, displacement, step = split(t)
        require(cumulative == displacement)
        cumulative += step
        values[t] = residual, displacement
    require(values[1] == (F(3, 64), F(1, 64)))
    require(values[2] == (F(3, 80), F(1, 40)))
    head(23, 'Where the initial variance goes',
         'The hidden price is 1/4 or 3/4 with equal weight. Each answer updates the price of the next yes.',
         'The initial price of one half moves to five eighths or three eighths. After two answers '
         'the possible prices are seven tenths, one half and three tenths. The expected posterior '
         'variance and mean squared displacement sum to one sixteenth at every depth.')
    text(40, 166, 'PRICE AFTER EACH HISTORY', 15, teal, 700, sp=.7)
    text(505, 166, 'MEAN SHARES OF THE INITIAL 1/16', 15, teal, 700, sp=.7)
    line(476, 156, 476, 475)
    nodes = [(255, 215), (146, 308), (364, 308),
             (92, 408), (200, 408), (310, 408), (418, 408)]
    histories = ['', '+', '−', '++', '+−', '−+', '−−']
    prices = [posterior(len(h), h.count('+'))[1] for h in histories]
    require(prices == [F(1, 2), F(5, 8), F(3, 8), F(7, 10), F(1, 2), F(1, 2), F(3, 10)])
    for i in range(1, 7):
        line(*nodes[(i-1)//2], *nodes[i], grey, 1.8)
    for i, (x, y) in enumerate(nodes):
        fg, bg = (blue, pale) if i in (0, 4, 5) else (teal, mint)
        rect(x-43, y-21, 86, 42, bg, 6)
        center(x, y+7, prices[i], 21, fg, 700)
        if i:
            center(x, y+43, histories[i], 18, navy, 650)
    center(255, 481, '+ means yes.   − means no.', 16, grey, 550)
    for x, color, label in [(506, teal, 'Posterior variance'), (710, blue, 'Squared displacement')]:
        rect(x, 191, 15, 14, color, 2)
        text(x+23, 204, label, 16, color, 600)
    text(507, 237, 'Replies', 15, grey, 600)
    text(951, 237, 'Remaining', 15, grey, 600, 'end')
    for j, t in enumerate(times):
        y = 251+39*j
        ratio = 16*values[t][0]
        width = round(282*float(ratio), 3)
        center(532, y+18, t, 17, navy, 600)
        rect(577, y, width, 25, teal)
        rect(577+width, y, 282-width, 25, blue)
        text(951, y+18, f'{float(ratio):.2%}', 16, teal, 650, 'end')
    finish('After two replies, mean posterior variance plus mean squared displacement gives 3/80 + 1/40 = 1/16.')


if __name__ == '__main__':
    budget()
    verify()
