"""Reproduce the two phase-average plates from the partition and digit law."""
import sys
from math import log, log2
from ch11_plate import head, finish, verify
from ch04_geometry import (paper, navy, grey, rule, teal, mint, blue, pale,
                            gold, sand, dot, line, rect, text, center, right,
                            label, ROOT, require)
sys.path.insert(0, str(ROOT/'Certificates'))
from ch11_mean import working_point, crossing


def response():
    require(working_point())
    head(5, 'The two budgets meet at the joint mean',
         'Phase-averaged multiplier weights at s = 9/8. All words are counted, including the empty word.',
         'The four step probabilities give mean horizontal count 33.9281 and vertical count 9.2972. '
         'The two conditional mean lines intersect at these values.')
    s = 9/8
    a, c, v = (3/2)**s/3, (3/4)**s/3, 4**(-s)
    u = a+c
    d = 1-u-v
    k0, v0 = u/d, v/d
    label(40, 165, 'CHANCE AT EACH DRAW')
    x=40
    for p,col in zip((a,c,v,d),(blue,teal,gold,navy)):
        w = round(324*p,3)
        rect(x,183,w,19,col)
        x=round(x+w,3)
    for i,(name,p,col) in enumerate(zip(('A','C','V','Stop'),(a,c,v,d),(blue,teal,gold,navy))):
        y=234+32*i
        rect(40,y-13,13,13,col,2)
        text(66,y,name,18,col,700)
        right(364,y,f'{100*p:.4f}%',17,col,600)
    line(40,349,364,349)
    for i,(name,value) in enumerate((('Total mass',1/d),('Mean X count',k0),
                                       ('Mean V count',v0),('Mean C count',c/d))):
        text(40,377+31*i,name,17,grey)
        right(364,377+31*i,f'{value:.4f}',17,navy,600)
    line(398,153,398,474)
    label(431,165,'CONDITIONAL MEANS')
    for x,col,name in ((435,blue,'V given X'),(635,teal,'X given V')):
        line(x,189,x+29,189,col,3)
        text(x+40,195,name,16,col,600)
    X=lambda k:round(488+5.64*k,2)
    Y=lambda v:round(430-8.5*v,2)
    for i in range(0,81,20):
        line(X(i),Y(0),X(i),Y(24),rule)
        center(X(i),454,i,15,grey,500)
    for i in range(0,25,6):
        line(X(0),Y(i),X(80),Y(i),rule)
        right(475,Y(i)+5,i,15,grey)
    text(432,234,'V',17,navy,700)
    center(X(40),481,'X count',16,navy,600)
    line(X(0),Y(v/(1-v)),X(80),Y(81*v/(1-v)),blue,3)
    line(X(u/(1-u)),Y(0),X(80),Y(80*(1-u)/u-1),teal,3)
    dot(X(k0),Y(v0),6,navy)
    line(X(k0),Y(v0)-8,X(k0),Y(v0)-48,navy,1.3)
    center(X(k0),Y(v0)-59,'(33.93, 9.30)',17,navy,700)
    require(abs((k0+1)*v/(1-v)-v0)<1e-10 and abs((v0+1)*u/(1-u)-k0)<1e-10)
    finish('Each extra X opens a V gap. Each extra V opens an X run. The two regression lines are different.')


def crossing_plot():
    head(6,'When weighted words select rare starting phases',
         'A horizontal letter and its following V gap use one geometric digit. Its entropy falls as s increases.',
         'The digit entropy drops below log 3 near s = 1.35509. At s = 2 the mean depth factor is one '
         'while the upper limit for the geometric rate at almost every starting phase is below one.')
    low,high=crossing()
    t=float((low+high)/2)
    eta=log2(1+1/t)
    def H(s):
        z=2**(-s)
        return -log(1-z)-z*log(z)/(1-z)
    def Q(s):
        return (3/2)**s/(3*(1-2**(-s)))
    def bound(s):
        return 2**(s*(log2(3/2)-t))
    require(abs(H(eta)-log(3)) < 1e-8 and abs(Q(eta)-bound(eta)) < 1e-8)
    for i in range(2):
        X=lambda s:round(95+i*480+365*(s-1),3)
        Y=(lambda y:round(424-(y-.7)*280,3)) if i==0 else (lambda y:round(424-(y-.9)*2000,3))
        label(40+480*i,163,('DIGIT ENTROPY IN NATS','MASS PER DEPTH AS A GROWTH FACTOR')[i])
        rect(X(eta),213,X(2)-X(eta),211,pale)
        for y in ((.7,.9,1.1,1.3) if i==0 else (.90,.93,.96,.99)):
            line(X(1),Y(y),X(2),Y(y),rule)
            right(X(1)-8,Y(y)+5,f'{y:.{i+1}f}',15,grey)
        for s in (1,1.125,eta,1.5,1.75,2):
            line(X(s),424,X(s),430,grey)
            center(X(s),450,'η' if s==eta else f'{s:g}',15,navy,600)
        line(X(eta),211,X(eta),424,blue,1.4,'4 3')
        center(X(1.5),480,'Exponent s',16,grey,600)
        if i==0:
            line(X(1),Y(log(3)),X(2),Y(log(3)),gold,2.1,'6 4')
            text(X(1.75),Y(log(3))-10,'log 3',16,gold,700)
            text(40,191,'η ≈ 1.35509',17,blue,700)
            text(188,191,'One trit of capacity',16,gold,600)
        else:
            text(520,191,'Phase mean',16,teal,700)
            text(674,191,'Haar-typical upper bound',16,gold,700)
        curves=[(H,1,blue)] if i==0 else [(Q,1,teal),(bound,eta,gold)]
        for fun,left,col in curves:
            pts=[(X(s),Y(fun(s))) for s in (left+(2-left)*j/90 for j in range(91))]
            for p,q in zip(pts,pts[1:]):
                line(*p,*q,col,2.7)
            dot(*pts[-1],4,col)
        dot(X(eta),Y((H if i==0 else Q)(eta)),4,navy)
    finish('At s = 2 the mean mass is constant with depth. For almost every ternary input the mass decays exponentially.')


if __name__ == '__main__':
    response()
    crossing_plot()
    verify()
    print('PASS | conditional means, geometric digit entropy and typical rate at the crossing')
