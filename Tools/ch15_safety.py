"""Reproduce the two protection tests in Chapter 15, using rational scores and curve samples."""
from fractions import Fraction as F
from itertools import product
from ch15_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, dot, pale, mint, blue, paper, violet, lilac, rule, gold, sand
import ch04_geometry as g


def arrow(x, y, a, b, color, label):
    dx, dy = a-x, b-y
    mag = (dx*dx+dy*dy)**.5
    u, v = dx/mag, dy/mag
    line(x, y, a, b, color, 3)
    for i in (-1, 1):
        line(a, b, a-10*u+i*5*v, b-10*v-i*5*u, color, 3)
    X, Y = (x+a)/2, (y+b)/2
    rect(X-20, Y-14, 40, 28, paper, 4)
    center(X, Y+6, label, 17, color, 700)


def scores():
    p = F(1,2)+F(1,10)
    score = (1-p, -p)
    cols = ((2,1), (1,1), (0,1))
    w = [sum(a*b for a,b in zip(score, col)) for col in cols]
    require(w == [F(1,5), -F(1,5), -F(3,5)])
    choices = [(x*w[i]+y*w[2], x,y,i) for x,y,i in product((1,3),(2,4),(0,1))]
    require(max(choices) == (F(-3,5),3,2,0))
    require(max(F(x*a, x*(a+b)+y) for x,y,(a,b) in product((1,3),(2,4),cols[:2])) == F(6,11))
    head(1,'Can the top output exceed the limit?',
         'The target share is 1/2 and the tolerance is 1/10. The upper limit is therefore 3/5.',
         'The first input can send two units or one to the top and one to the bottom per unit of mass. The second input sends one to the bottom. The upper and lower scores are two fifths and minus three fifths. The maximizing input sends six to the top and five to the bottom.')
    text(40,169,'MASS FLOWS RIGHT',14,teal,700,sp=1.1)
    text(589,169,'SCORES RETURN LEFT',14,violet,700,'end',1.1)
    line(613,154,613,473)
    for y,pt,txt,fg,bg in [(195,'x  in  [1, 3]','+1/5',teal,mint),
                           (356,'y  in  [2, 4]','−3/5',gold,sand)]:
        rect(40,y,166,88,bg,9)
        center(123,y+31,pt,19,navy,600)
        center(123,y+65,txt,24,fg,700)
    for y,label,val,fg,bg in [(195,'Top','+2/5',teal,mint),(356,'Bottom','−3/5',gold,sand)]:
        rect(425,y,164,88,bg,9)
        center(507,y+31,label,19,navy,600)
        center(507,y+65,val,24,fg,700)
    arrow(206,239,421,239,teal,'× 2')
    arrow(206,262,421,376,blue,'× 1')
    arrow(206,400,421,400,blue,'× 1')
    center(315,472,'Selected multipliers on the three outgoing paths',16,grey,500)
    text(640,169,'BACKWARD TEST',14,violet,700,sp=1.1)
    text(640,206,'Two choices for x',19,navy,700)
    text(640,237,'(2, 1)',18,teal,700)
    text(710,237,'2 × 2/5 − 3/5 = +1/5',18,teal,600)
    text(640,267,'(1, 1)',18,grey,600)
    text(710,267,'1 × 2/5 − 3/5 = −1/5',18,grey,500)
    line(640,288,960,288)
    text(640,320,'Use x = 3 and y = 2',19,navy,700)
    text(640,351,'3 × 1/5 − 2 × 3/5 = −3/5',18,violet,600)
    rect(640,375,320,77,pale,8)
    center(800,404,'Output masses  (6, 5)',18,navy,600)
    center(800,435,'6/11  <  3/5',24,blue,700)
    finish('Even the largest signed excess is negative. Every admissible input keeps the top share below 3/5.')


def ceiling():
    def tv(t):
        return (1-t)/(1+t)
    t = F(1,2)
    require(tv(t) == F(1,3) and t*t == F(1,4))
    cap = (1,2)
    floor = tuple(t*t*x for x in cap)
    adverse = cap[0], floor[1]
    require(floor == (F(1,4),F(1,2)) and adverse == (1,F(1,2)))
    require(F(cap[0],sum(cap)) == F(1,3) and adverse[0]/sum(adverse) == F(2,3))
    head(2,'How much imbalance can still appear?',
         'Every cell already holds at least a fraction f of its capacity. Further additions may favour one cell.',
         'The universal total variation bound tends to one as f tends to zero and falls to zero at f equal to one. At one quarter it equals one third. Capacities one and two, occupied first to one quarter each and then to full capacity only in the first cell, attain the limit.')
    text(40,168,'WORST TOTAL VARIATION',14,teal,700,sp=1)
    text(548,168,'(1 − √f) / (1 + √f)',18,teal,700,'end')
    line(581,154,581,475)
    X = lambda f: 94+444*f
    Y = lambda t: 416-216*t
    for n, label in enumerate(('0','1/3','2/3','1')):
        y = Y(n/3)
        text(80,y+6,label,16,grey,500,'end')
        line(X(0),y,X(1),y,rule,1.2)
    for n, label in enumerate(('0','1/4','1/2','3/4','1')):
        x = X(n/4)
        line(x,Y(0),x,Y(0)+6,grey,1.3)
        center(x,Y(0)+27,label,16,grey,500)
    center(316,475,'Minimum occupied fraction  0 < f ≤ 1',17,navy,600)
    points = []
    for i in range(501):
        a = F(i,500)
        val = tv(a)
        require(0 <= val <= 1)
        points.append(f'{float(X(a*a)):.3f},{float(Y(val)):.3f}')
    require(points[250] == '205.000,344.000')
    g.s.append('<polygon points="94,416 '+' '.join(points)+'" fill="'+mint+'"/>')
    g.s.append('<polyline points="'+' '.join(points)+'" fill="none" stroke="'+teal+'" stroke-width="3.5"/>')
    line(94,416,538,416,grey,1.5)
    line(94,200,94,416,grey,1.5)
    line(94,344,205,344,violet,1.7,'5 4')
    line(205,344,205,416,violet,1.7,'5 4')
    dot(94,200,5,teal)
    dot(94,200,3,paper)
    dot(205,344,6,violet)
    line(211,339,254,296,violet,1.6)
    rect(251,240,233,59,lilac,7)
    center(367,265,'f = 1/4',17,violet,600)
    center(367,287,'TV ceiling = 1/3',18,violet,700)
    text(610,168,'EQUALITY AT ONE QUARTER',14,violet,700,sp=1)
    text(610,200,'Cell capacities are 1 and 2.',18,navy,600)
    for i,(tag,values,share,fraction) in enumerate((
        ('Both at the floor','(1/4, 1/2)','1/3',F(1,3)),
        ('Fill the first cell','(1, 1/2)','2/3',F(2,3)))):
        y=239+i*105
        text(610,y,tag,17,navy,600)
        text(953,y,values,17,grey,600,'end')
        width=342
        cut=int(width*fraction)
        rect(610,y+14,cut,39,blue)
        rect(610+cut,y+14,width-cut,39,teal)
        center(610+cut/2,y+40,share,18,'#FFFFFF',700)
        center(610+(width+cut)/2,y+40,'2/3' if i==0 else '1/3',18,'#FFFFFF',700)
    text(610,435,'First cell’s share',17,blue,600)
    text(953,435,'1/3  →  2/3',19,blue,700,'end')
    text(610,469,'Total variation',17,violet,600)
    text(953,469,'2/3 − 1/3 = 1/3',19,violet,700,'end')
    finish('The curve is sharp across all partitions. A fixed partition may give a smaller worst-case shift.')


if __name__ == '__main__':
    scores()
    ceiling()
    verify()
