"""Reproduce the two angular window plates from integer visits and rational bends."""
from fractions import Fraction as F
from ch21_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, gold, blue,
                           pale, rect, text, line, dot, center, right, require)

S = (5,7)
L = 9


def picture():
    head(5, 'One opening angle, two clocks',
         'Integers 0 through 8   /   Sector from zero to just beyond one fifth of a turn',
         'The two ticks admitted on each grid receive two visits apiece. '
         'Both grids together give eight hits against a limiting expected count of 18 over 5.')
    x = lambda u: round(150+595*u, 2)
    cut = x(0.2)
    for t in (0,0.2,0.4,0.6,0.8,1):
        center(x(t), 172, f'{t:g}', 16, gold if t==0.2 else grey, 650)
    rect(136,189,cut-136+15,251,mint,7)
    for u,v in ((181,267),(301,397),(431,449)):
        line(cut,u,cut,v,gold,2,'4 5')
    total = 0
    for q,y in zip(S,(246,376)):
        text(40,y+6,f'q = {q}',20,navy,650)
        line(x(0),y,x(1),y,rule,2)
        visits = [sum(i%q==r for i in range(L)) for r in range(q)]
        count = 0
        for r,v in enumerate(visits):
            xx = x(r/q)
            inside = 5*r <= q
            if inside:
                count += v
            dot(xx,y,19,teal if inside else pale)
            center(xx,y+7,v,21,paper if inside else blue,650)
            center(xx,y+46,f'{r}/{q}' if r else '0',16,teal if inside else grey)
        total += count
        rect(792,y-34,166,68,navy,10)
        center(875,y+7,f'{count} visits',22,paper,620)
    require(total == 8 and 5*total - len(S)*L == 22)
    dot(154,466,6,teal)
    text(168,472,'Accepted tick',16,teal,600)
    dot(337,466,6,blue)
    text(351,472,'Outside',16,blue,600)
    text(490,472,'Numbers give visits to each tick.',16,grey)
    finish('At the right limit the excess is 8 − 18/5 = 22/5. A sector shrinking down to zero collects four visits.')


def profile():
    def tent(t,q):
        return min(q*t,L%q)-t*(L%q)
    def H(t):
        return sum(tent(t,q) for q in S)
    levels = sorted([F(0), F(1)] + [F(L%q,q) for q in S])
    peak, where = max((H(t),t) for t in levels)
    require(peak == F(12,7) and where == F(2,7))
    head(6,'Which width best fits the unfinished turns?',
         'Predicted excess over the two grids   /   Nine integers on clocks 5 and 7',
         'The sum of two triangular profiles is highest at two sevenths of a turn. '
         'Its slopes are six, minus one and minus six. The peak is twelve sevenths.')
    X = lambda t: round(float(96+640*t),3)
    Y = lambda t: round(float(435-143*t),3)
    for v in (0,F(1,2),1,F(3,2)):
        line(96,Y(v),736,Y(v),rule)
        right(80,Y(v)+5,f'{float(v):g}',15,grey)
    for x in levels:
        line(X(x),Y(0),X(x),Y(H(x)),rule,1.5,'3 4')
        center(X(x),462,str(x),17,navy,620)
    for i, t in enumerate(levels[:-1]):
        z = levels[i+1]
        for q,col in ((5,gold),(7,blue)):
            line(X(t),Y(tent(t,q)),X(z),Y(tent(z,q)),col,2.5)
        line(X(t),Y(H(t)),X(z),Y(H(z)),teal,4)
        slope = (H(z)-H(t))/(z-t)
        text(X((t+z)/2)+(10 if i==2 else -22),Y((H(t)+H(z))/2)-16,
             ('+' if slope>0 else '−')+str(abs(slope)),16,teal,700)
    for q,col in ((5,gold),(7,blue)):
        t = F(L%q,q)
        dot(X(t),Y(tent(t,q)),4,col)
        dot(X(t),Y(H(t)),5,teal)
    text(X(where)+10,Y(peak)-13,'12/7',19,teal,700)
    rect(773,171,186,258,pale,10)
    text(790,208,'EXCESS',14,navy,700,sp=1.4)
    for i,(name,col) in enumerate((('Both clocks',teal),('Clock 7',blue),('Clock 5',gold))):
        y = 247+39*i
        line(791,y,817,y,col,3)
        text(830,y+5,name,16,col,600)
    line(792,355,938,355,rule)
    text(791,384,'Width in turns',16,navy,600)
    text(791,407,'along the base',16,grey)
    finish('At 2/7 the slope falls by seven. The exact grid maximum is 64/35, just 4/35 above this estimate.')


if __name__ == '__main__':
    picture()
    profile()
    verify()
