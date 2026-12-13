"""Planar projections of the common cone. True equal scales on both axes."""
from math import sqrt, sin, cos, pi
from collections import Counter
import sys
import ch04_geometry as g
from ch04_geometry import ROOT, rule, paper, line, dot, text, center, grey, navy, teal, require
from ch09_plate import head, finish, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch09_conics import visit

blue,green,orange,purple = '#245CB6','#00806A','#B2471F','#843DA1'
faint = '#C6D4D9'


def path(points,c,width=2.6,dash=''):
    coords=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
    opt = f' stroke-dasharray="{dash}"' if dash else ''
    g.s.append(f'<polyline points="{coords}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"{opt}/>')


def key(x,y,c,name,size=15):
    line(x,y,x+22,y,c,3)
    text(x+30,y+5,name,size,c,650)


def stage():
    head(17,'Pascal and Muhammad meet at right angles',
         'The origin is the common focus. Distance from it measures the total word length k + v.',
         'The blue and green parabolas intersect at D equal to zero and Y equal to four. The same point lies on a circle, an ellipse and a hyperbola. Dashed lower halves are reflections.')
    key(55,164,blue,'Pascal    k = 2',16)
    key(250,164,green,'Muhammad    v = 2',16)
    key(515,164,grey,'k + v = 4')
    key(653,164,purple,'k + 3v = 8')
    key(816,164,orange,'3k − v = 4')
    line(485,148,485,478,rule)
    for i,ox in enumerate((253,705)):
        oy = 336
        s = 18
        def pos(d,y):
            return ox+s*d,oy-s*y
        line(ox,191,ox,478,rule,1.1)
        line(ox-172,oy,ox+178,oy,rule,1.1)
        text(ox+184,oy+6,'D',15,grey,600)
        text(ox-16,201,'Y',15,grey,600)
        for t in range(-8,9,2):
            line(ox+s*t,oy-3,ox+s*t,oy+3,rule,1.3)
        for sign,dash,w in ((-1,'4 5',1.8),(1,'',3)):
            if i==0:
                for a,c in ((1,blue),(-1,green)):
                    ys = [7.6*j/200 for j in range(201)]
                    path([pos(a*(2-y*y/8),sign*y) for y in ys],c,w,dash)
            else:
                theta=[pi*j/320 for j in range(321)]
                path([pos(4*cos(t),sign*4*sin(t)) for t in theta],grey,w-0.6,dash)
                path([pos(8/3+16/3*cos(t),sign*8/sqrt(3)*sin(t)) for t in theta],purple,w,dash)
                path([pos((8-sqrt(16+3*y*y))/3,sign*y) for y in (7.6*j/200 for j in range(201))],orange,w,dash)
        if i==0:
            x,y=pos(0,4)
            path([(x-9,y+9),(x,y+18),(x+9,y+9)],navy,1.4)
            text(58,234,'Fixed X',16,blue,650)
            text(439,234,'Fixed V',16,green,650,'end')
            text(61,306,'D = k − v',15,grey,500)
            text(61,369,'Y = 2√(kv)',15,grey,500)
        else:
            text(ox+111,221,'Ellipse',15,purple,650)
            text(ox-168,221,'Hyperbola',15,orange,650)
            text(ox-150,298,'Circle',15,grey,650)
        dot(*pos(0,4),7.2,paper)
        dot(*pos(0,4),5.5,navy)
        dot(*pos(0,0),5,navy)
        text(ox-19,oy+20,'O',14,navy,600)
        center(ox+23*i,237,'(0, 4)',15,navy,650)
    finish('All five cuts pass through the word VAVC, which reaches 17. Dashed arcs show the reflected half.')


def net():
    head(18,'Which intersections carry legal words?',
         'The two counts determine a point. Each number counts all reduced words from 1 at that point.',
         'Parabolic grid of exact X and V counts from zero through five. At every intersection on the left of the central axis there is a legal word. Empty circles mark unreachable budget pairs.')
    counts=Counter((k,v) for _,_,k,v in visit(5) if k<=5)
    def xy(k,v):
        return 270+30*(k-v),468-60*sqrt(k*v)
    line(270,148,270,468,rule,1.2,'4 4')
    line(103,468,437,468,rule,1.2)
    for i in range(1,6):
        path([xy(i,5*(j/160)**2) for j in range(161)],blue,1.65)
        path([xy(5*(j/160)**2,i) for j in range(161)],green,1.65)
    for k in range(6):
        for v in range(6):
            x,y=xy(k,v)
            n=counts[k,v]
            if k<=v:
                require(n>0)
            if n:
                dot(x,y,12,paper)
                dot(x,y,10.8,navy if k!=v else orange)
                center(x,y+4.4,n,12.5,'white',700)
            else:
                dot(x,y,7,grey)
                dot(x,y,5.3,paper)
    line(472,151,472,478,rule)
    key(505,182,blue,'Pascal     k = 1, 2, 3, 4, 5',17)
    key(505,220,green,'Muhammad     v = 1, 2, 3, 4, 5',17)
    key(505,258,orange,'Equal counts     k = v',17)
    text(505,313,'Every pair with k ≤ v occurs.',20,navy,700)
    text(505,348,'At most one wait is needed for each X.',16,grey)
    text(505,372,'Unused Vs can follow the last X.',16,grey)
    dot(514,421,7,grey)
    dot(514,421,5.3,paper)
    text(535,427,'No legal word at this pair of budgets',16,grey,500)
    text(505,463,'The origin represents the empty word.',16,navy,500)
    finish('Read from the origin. Pure V words run to the left. The deleted C loop leaves the right axis empty.')


if __name__ == '__main__':
    stage()
    net()
    verify()
    print('PASS  Budget conics and legal incidence plates 9.17 and 9.18.')
