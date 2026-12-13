"""Generate the mirror scores and the optimal relative starts in Chapter 17."""
from ch17_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, blue, pale, violet, lilac, gold, sand, mint, paper


def signed(z):
    return str(z).replace('-', '−') if z <= 0 else '+'+str(z)


def scores():
    head(9, 'One mirror, three resolutions',
         'Pair the five integers 4, 5, 6, 11, 17 with their reflected copy. The table shows 25 times the score K.',
         'Columns list the six mirror parameters. Every column has a positive entry. Parameters zero and two give '
         'the lowest sum. Choosing the odd parameter one gives the largest saving modulo six.')
    vals = [4,5,6,11,17]
    rows = [[q*sum((x+y-c) % q == 0 for x in vals for y in vals)-25
             for c in range(6)] for q in (2,3,6)]
    require(all(max(z)>0 for z in zip(*rows)))
    rows.append(list(map(sum, zip(*rows))))
    require(rows[-1] == [-22,-18,-22,6,50,6])
    text(43, 175, 'Q  /  c', 16, grey, 700)
    for c in range(6):
        center(165+78*c, 175, c, 18, navy, 700)
    for i, (name,row) in enumerate(zip(['2','3','6','Sum'],rows)):
        y = 214+63*i+18*(i==3)
        text(44,y+7,name,20,navy,700)
        for c, v in enumerate(row):
            fg,bg = (gold,sand) if v>0 else (teal,mint)
            if i==3 and v == min(row):
                fg,bg = paper,teal
            x = 165+78*c
            rect(x-35,y-24,70,48,bg,5)
            center(x,y+7,signed(v),20,fg,650)
    line(43, 382, 592, 382)
    line(627, 165, 627, 462)
    text(660, 183, 'REFINE  2  →  6', 15, blue, 700, sp=1.3)
    text(660, 224, 'c = 1', 27, navy, 700)
    text(660, 260, '−1  →  −25', 22, teal, 650)
    text(660, 289, 'The cost at 3 is +8.', 18, gold, 600)
    text(660, 342, 'REFINE  3  →  6', 15, violet, 700, sp=1.3)
    text(660, 382, 'c = 0 or 2', 27, navy, 700)
    text(660, 417, '−4  →  −19', 22, teal, 650)
    text(660, 446, 'The cost at 2 is +1.', 18, gold, 600)
    finish('Negative entries save energy. Every column incurs a cost somewhere. Two columns tie for the best sum.')


def starts():
    head(10, 'Two positions balance every quotient',
         'Place seven votes at 0 through 6 and eleven at t through t + 10. Each cell counts avoidable double visits.',
         'Seven rows give the excess overlaps at the nontrivial divisors of thirty. Only columns seven and '
         'nineteen are zero in all seven rows.')
    ds = [q for q in range(2,31) if 30 % q == 0]
    table = []
    for q in ds:
        j, k = 7 % q, 11 % q
        table.append([len(set(range(j)) & {(t+i) % q for i in range(k)})-max(0,j+k-q)
                      for t in range(30)])
    common = [t for t, col in enumerate(zip(*table)) if not any(col)]
    require(common == [7,19])
    text(42, 170, 'Q / t', 16, grey, 700)
    for t in range(30):
        x = 110+t*28.8
        center(round(x), 170, t, 14, teal if t in common else grey, 700)
    for i, (q,row) in enumerate(zip(ds,table)):
        y = 200+37*i
        center(60, y+6, q, 17, navy, 700)
        for t,h in enumerate(row):
            x = round(110+t*28.8)
            fg, bg = ((paper,teal) if t in common else (teal,mint)) if not h else (
                (gold,sand) if h < 3 else (paper,gold))
            rect(x-13, y-16, 26, 32, bg, 3)
            center(x, y+5, h, 15, fg, 650)
    for x,label in [(40,'t = 7     First rail, then the reflected rail.'),
                    (504,'t = 19     The reflected rail ends at 29.')]:
        text(x,475,label,17,teal,650)
    finish('Both orders of concatenation attain the integer minimum for total variation and for squared energy.')


if __name__ == '__main__':
    scores()
    starts()
    verify()
