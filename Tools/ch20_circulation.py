"""Reproduce the inclusive odd-prime split and its three limiting signed densities."""
from math import log
import sys
import ch04_geometry as g
from ch04_geometry import ROOT, paper, teal, mint, blue, pale, gold, sand, navy, grey, rule
from ch04_geometry import center, text, line, rect, require
from ch20_plate import head, finish, verify

sys.path.insert(0,str(ROOT/'Certificates'))
from ch20_circulation import population, columns, tent


def signed(s):
    return str(s) if not s else f'{s:+d}'.replace('-','−')


def rectangle():
    head(13,'How the moving cutoff changes total spin',
         'At p = 13 each row contains 156 integers. The moving cutoff keeps a prime q from its square onward.',
         'Columns are drawn horizontally. The 472 retained cells have spin five. The 308 removed cells have spin minus three.')
    p=13
    data=population(p)
    require([a[:3] for a in data]==[[780,132,2],[472,105,5],[308,27,-3]])
    X=lambda n:86+round((n-p-1)*3.8,2)
    x0=X(p+1)
    x1=X(p*p+1)
    rect(87,153,16,16,gold,2)
    text(112,167,'W   Removed before q²',16,gold,650)
    rect(342,153,16,16,teal,2)
    text(367,167,'R   Retained from q²',16,teal,650)
    center(52,201,'q',17,navy,700)
    for n in (14,25,49,81,121,169):
        line(X(n),204,X(n),209,grey)
        center(X(n)+2,198,n,15,grey,500)
    line(707,152,707,477)
    center(845,166,'SPIN IN EACH ROW',14,navy,700)
    cols=(774,848,922)
    for u,name,c in zip(cols,('F','R','W'),(blue,teal,gold)):
        center(u,201,name,17,c,700)
    for i,(q,pieces) in enumerate(columns(p)):
        y=215+40*i
        center(52,y+21,q,18,navy,650)
        for (a,b),c in zip(pieces[1:],(teal,gold)):
            if a==b:
                continue
            rect(X(a),y,round(X(b)-X(a),2),34,c)
            if b-a>6:
                center(round((X(a)+X(b))/2,1),y+23,b-a,17,paper,630)
        for u,(a,b),c in zip(cols,pieces,(blue,teal,gold)):
            center(u,y+23,signed(tent(b,q)-tent(a,q)),18,c,640)
    line(41,422,959,422)
    text(42,447,'Total spin',17,navy,650)
    text(42,476,'Cell count',17,navy,650)
    center(402,449,'F is the entire rectangle. Each segment gives a cell count.',16,grey)
    center(402,475,'The thin strip at q = 13 is the single cell n = 169.',16,grey)
    for u,(m,_,s,*rest),c in zip(cols,data,(blue,teal,gold)):
        center(u,448,signed(s),20,c,700)
        center(u,477,m,20,c,700)
    require(x1-x0>590)
    finish('The retained cells contribute +5. The removed wedge contributes −3. The full rectangle gives +2.')


def density(x):
    # For a decreasing positive summand, the two integral bounds for the tail
    # differ by less than 1/2048². Their midpoint is ample at SVG precision.
    m=2048
    tail=(1/(m+x)+1/(m+1+x))/2
    w=(1-sum(1/(k+x)**2 for k in range(1,m+1))-tail)/2
    r=(1-2*x)/4
    return r+w,r,w


def profiles():
    head(14,'The two large spin terms almost cancel',
         'Grid-centred signed densities on the angle x. Divide the total error by p times the number of odd primes.',
         'The blue density is the sum of the teal and orange densities. The spin integrals are 0.011294, 0.125 and minus 0.113706.')
    X=lambda x:round(96+521*x,2)
    Y=lambda v:round(292-392*v,2)
    for i in range(-3,4):
        y=Y(i/10)
        line(X(0),y,X(1),y,grey if not i else rule,1.3 if not i else 1)
        text(80,y+5,f'{i/10:+.1f}'.replace('-','−') if i else '0',15,grey,500,'end')
    for s,x in [('0',0),('¼',.25),('½',.5),('¾',.75),('1',1)]:
        line(X(x),Y(-.35),X(x),Y(-.35)+6,grey,1)
        center(X(x),455,s,18,navy)
    line(X(.5),Y(.3),X(.5),Y(-.35),grey,1,'4 5')
    center(X(.25),160,'Spin +1',16,navy,600)
    center(X(.75),160,'Spin −1',16,navy,600)
    center(X(.5),482,'Angle x',16,grey,600)
    pts=[density(i/512) for i in range(513)]
    for i,c in [(2,gold),(1,teal),(0,blue)]:
        verts=' '.join(f'{X(j/512)},{Y(v[i])}' for j,v in enumerate(pts))
        g.s.append(f'<polyline points="{verts}" fill="none" stroke="{c}" stroke-width="3.3" stroke-linejoin="round"/>')
    line(651,157,651,474)
    center(813,169,'LIMITING SPIN / (p K)',15,navy,700)
    center(813,196,'K counts odd primes up to p',15,grey,500)
    amounts=(2*log(2)-11/8,1/8,2*log(2)-3/2)
    require(abs(amounts[1]+amounts[2]-amounts[0])<1e-14)
    for i,name,title,c,bg,formula in [(1,'R','Retained',teal,mint,'1/8'),
                                      (2,'W','Removed',gold,sand,'2 log 2 − 3/2'),
                                      (0,'F','Full window',blue,pale,'2 log 2 − 11/8')]:
        y=215+83*((i+2)%3)
        rect(675,y,280,72,bg,6)
        line(689,y+20,712,y+20,c,4)
        text(724,y+26,name+'   '+title,17,c,650)
        text(689,y+55,formula,16,navy,550)
        text(943,y+55,f'{amounts[i]:+.6f}'.replace('-','−'),19,c,700,'end')
        # Integrate the sampled curves separately on each side of the midpoint.
        integral=sum((pts[j][i]+pts[j+1][i])*(1 if j<256 else -1) for j in range(512))/1024
        require(abs(integral-amounts[i])<1e-5)
    finish('Integrate each curve on the left half, then subtract its integral on the right half.')


rectangle()
profiles()
verify()
