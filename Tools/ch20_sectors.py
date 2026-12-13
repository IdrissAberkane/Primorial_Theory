"""Legendre wedge losses and distances between the two inclusive odd-prime laws."""
from fractions import Fraction as F
from math import sqrt
import sys
from ch04_geometry import ROOT, center, text, line, dot, rect, require
from ch04_geometry import mint, teal, blue, pale, violet, lilac, sand, gold, navy, grey, rule, paper
from ch20_plate import head, finish, verify

sys.path.insert(0,str(ROOT/'Certificates'))
from ch20_sectors import primes, compare, slack


def wedge():
    p=13
    v,t,c=slack(p)
    require((v,t,c)==(F(1844,715),F(6,13),32))
    qs=[q for q in primes(p) if q*q>p]
    weights={q:F(q*q-p-1,q) for q in qs}
    ticks=sorted({F(1,p),F(1)}|{F(j,q) for q in qs for j in range(1,q)})
    require(len(ticks)==c+1)
    def loss(x):
        return sum(w*((x*q)%1) for q,w in weights.items())
    slope=sum(w*q for q,w in weights.items())
    require(slope==308 and (v,t)==min((loss(x),x) for x in ticks[:-1]))
    head(15,'Where the wedge loses the least',
         'At p = 13 the 308 deleted cells give a rising line of slope 308 between prime ticks. Each tick resets one term.',
         'For sector lengths from one thirteenth up to, but excluding, one turn, the weighted sum of fractional parts '
         'has its minimum at six thirteenths. The four contributions there sum to 1844 over 715.')
    text(40,166,'WEIGHTED LOSS',14,teal,700,sp=1)
    dot(365,161,4,teal)
    text(377,166,'At a tick',15,grey,550)
    dot(480,161,4,blue)
    dot(480,161,2.4,paper)
    text(493,166,'Just before',15,grey,550)
    X=lambda x:round(74+522*float((x-F(1,p))/(1-F(1,p))),2)
    Y=lambda y:round(430-7.9*float(y),2)
    for y in range(0,31,5):
        text(59,Y(y)+5,y,14,grey,550,'end')
        line(72,Y(y),600,Y(y),rule,1)
    for x,label in [(ticks[0],'1/13'),(F(1,4),'1/4'),(t,'6/13'),(F(3,4),'3/4'),(F(1),'1')]:
        line(X(x),431,X(x),437,gold if x==t else grey,1.4)
        center(X(x),457,label,16,gold if x==t else navy,700 if x==t else 500)
    center(335,482,'Sector length in turns',15,grey,550)
    line(72,Y(v),599,Y(v),gold,1.3,'4 4')
    for a,b in zip(ticks,ticks[1:]):
        z=loss(a)
        end=z+(b-a)*slope
        require(z<end<=30)
        line(X(a),Y(z),X(b),Y(end),blue,2.1)
        dot(X(b),Y(end),3.3,blue)
        dot(X(b),Y(end),1.85,paper)
        if a!=t:
            dot(X(a),Y(z),3.6,teal)
    dot(X(t),Y(v),8,sand)
    dot(X(t),Y(v),5,gold)
    line(X(t),Y(v)+6,X(t),437,gold,1.8)
    line(626,156,626,476)
    text(651,166,'AT THE MINIMUM',14,teal,700,sp=1)
    text(651,199,'Prime',15,grey,600)
    center(773,199,'{6q / 13}',15,grey,600)
    text(957,199,'Contribution',15,grey,600,'end')
    for i,q in enumerate(qs):
        y=233+40*i
        line(650,y-22,957,y-22)
        part=(q*t)%1
        center(673,y+5,q,18,navy,650)
        center(773,y+5,part,18,blue,600)
        text(957,y+5,weights[q]*part,18,navy,600,'end')
    rect(648,381,313,78,sand,6)
    text(664,412,'Minimum',17,gold,600)
    text(943,412,'1,844 / 715',21,gold,700,'end')
    text(943,441,f'≈ {float(v):.5f}',17,gold,600,'end')
    finish('The minimum over 1/13 ≤ ℓ < 1 occurs at 6/13. The full turn is excluded.')


def distances():
    cuts=(13,41,83)
    values=[compare(p)[1] for p in cuts]
    target=1/(3*sqrt(3))
    limits=[(1/3,'1/3'),(target,'1 / (3√3)'),(target,'1 / (3√3)'),(0,'0')]
    require(values[0]==(F(77,195),F(347,1180),F(242,885),F(5107,92040)))
    head(16,'How much of the cutoff change is visible?',
         'Compare the fixed and moving laws on odd prime cells, keeping the square. Bars share a 0 to 40% scale.',
         'The full cell distance approaches one third. The prime label and exact angle distances both approach '
         'one over three times the square root of three. The sector distance tends to zero.')
    text(40,174,'OBSERVATION',14,teal,700,sp=1)
    for i,p in enumerate(cuts):
        center(304+193*i,174,'p = '+str(p),18,navy,650)
    center(891,174,'Limit',18,navy,650)
    line(40,189,960,189)
    line(799,146,799,466)
    for j,(name,fg,bg) in enumerate([('Cell TV',navy,rule),('Prime label TV',blue,pale),
                                     ('Exact angle TV',teal,mint),('Sector distance',gold,sand)]):
        y=215+70*j
        text(40,y+16,name,18,navy,650)
        for i,col in enumerate(values):
            x=226+193*i
            val=float(col[j])
            require(0<val<=0.4)
            rect(x,y+13,156,14,bg,3)
            rect(x,y+13,round(val*390,2),14,fg,3)
            text(x,y+4,f'{val:.2%}',17,fg,650)
        value,formula=limits[j]
        center(891,y+6,formula,18,fg,650)
        if value:
            center(891,y+29,f'≈ {value:.2%}',15,grey,550)
        if j<3:
            line(40,y+44,960,y+44)
    finish('A sector reads one arc. Exact angle TV can collect separated ticks from many different primes.')


if __name__=='__main__':
    wedge()
    distances()
    verify()
    print('PASS | Legendre wedge and distance plates 20.15 and 20.16')
