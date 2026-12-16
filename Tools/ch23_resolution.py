"""Reproduce the conditioning, descendant and growing-resolution figures."""
import sys
import ch23_plate as plate
import ch04_geometry as g
from ch04_geometry import ROOT, navy, teal, grey, violet, gold, blue, paper, rect, text, line, dot, center
sys.path.insert(0,str(ROOT/'Certificates'))
from ch23_resolution import F, grid, share, physical_limit


def curve(points, color, width=3):
    p=' '.join(f'{float(x):.2f},{float(y):.2f}' for x,y in points)
    g.s.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')


plate.head('6a','What a slice can hide',
           'Reference mass 1/2   ·   observed mass 1/4   ·   joint tolerance 5/16',
           'The continuous cap of five eighths is attained by three of eight children. With four children the best error is one half.')
for offset,m in [(112,4),(573,8)]:
    center(offset+172,172,f'{m} accessible children',19,navy,700)
    def x(v):
        return round(float(offset+344*v),3)
    def y(v):
        return round(float(418-256*v),3)
    for k,tick in [(0,'0'),(.25,'1/4'),(.5,'1/2'),(.625,'5/8')]:
        line(x(0),y(k),x(1),y(k),g.rule,1)
        text(x(0)-15,y(k)+5,tick,15,grey,500,'end')
    line(x(0),y(.25),x(.5),y(.75),blue,2,'5 4')
    line(x(.25),y(.75),x(1),y(0),violet,2,'5 4')
    curve([(x(0),y(.25)),(x(.375),y(.625)),(x(1),y(0))],teal,3)
    vals=grid(m,F(1,4),F(1,2),F(5,16))
    for j,d in enumerate(vals,1):
        col=gold if d==max(vals) else teal
        line(x(j/m),y(0),x(j/m),y(d),col,1.2,'2 4')
        dot(x(j/m),y(d),8 if col==gold else 6,col)
        center(x(j/m),441,j,15,grey)
    center(x(.5),477,'Children in the event',16,navy,500)
    center(x(.78),217,f'Maximum  {max(vals)}',17,gold,700)
plate.finish('Dots mark attainable event sizes. The continuous peak lies at three eighths of the row.')
plate.files['CH23-06a.svg']=plate.files.pop('CH23-6a.svg')

plate.head('16a','How one missing vote changes the answer',
           'One marked vote in a population of M. Each generation gives two or six children per vote.',
           'The marked fraction approaches one quarter for every fixed initial size. More initial votes delay this rise.')
def X(n):
    return round(88+840*n/32,2)
def Y(p):
    return round(431-936*float(p),2)
for v,tick in [(0,'0'),(.05,'5%'),(.1,'10%'),(.15,'15%'),(.2,'20%'),(.25,'25%')]:
    line(X(0),Y(v),X(32),Y(v),g.rule if v<.25 else navy,1.4)
    text(75,Y(v)+5,tick,15,grey,500,'end')
for j in range(0,33,4):
    center(X(j),453,j,15,grey)
center(508,482,'Generation',16,navy,500)
for i,(M,col) in enumerate([(10,teal),(100,blue),(1000,violet),(10000,gold)]):
    x=158+i*196
    line(x,162,x+31,162,col,3)
    dot(x+15,162,4,col)
    text(x+43,168,f'M = {M:,}',16,col,600)
    pts=[(X(n),Y(share(M,n))) for n in range(33)]
    curve(pts,col)
    for a,b in pts[::2]:
        dot(a,b,3.8,col)
plate.finish('The marked fraction is the exact TV distance from the descendants of the unmarked votes.')

plate.head('16b','One visit per residue can still give a biased law',
           'A complete turn with step one, physical exponent 9/8 and Q = H + 1 as H grows.',
           'The limiting cumulative mass lies above the uniform line. The largest vertical difference exceeds 26 percent.')
def X(t):
    return round(91+560*t,2)
def Y(p):
    return round(437-273*float(p),2)
I=lambda t:4*(1-(1+6*t)**(-1/8))/3
a,b,l,u=map(float,physical_limit())
x0=(a+b)/2
for i in range(5):
    t=i/4
    line(X(0),Y(t),X(1),Y(t))
    text(X(0)-13,Y(t)+5,f'{t:.0%}',15,grey,500,'end')
    center(X(t),461,f'{t:.0%}',15,grey)
center(X(.5),485,'First fraction of the turn',16,navy,500)
line(X(0),Y(0),X(1),Y(1),blue,2.7,'6 4')
curve([(X(i/240),Y(I(i/240)/I(1))) for i in range(241)],teal,3.6)
line(X(x0),Y(x0),X(x0),Y(I(x0)/I(1)),gold,3.5)
for u0 in [x0,I(x0)/I(1)]:
    dot(X(x0),Y(u0),5,gold)
for yy,col,s in [(202,teal,'Physical mass'),(239,blue,'Equal votes')]:
    line(708,yy,744,yy,col,3,'6 4' if col==blue else '')
    text(757,yy+6,s,17,col,600)
text(708,310,'LARGEST GAP',14,grey,700,sp=1)
text(706,361,f'{(l+u)/2:.2%}',40,gold,700)
text(708,395,f'at {x0:.2%} of the turn',16,navy,500)
plate.finish('Every residue gets one vote. Earlier votes keep a larger share of the total physical mass.')
plate.verify()
