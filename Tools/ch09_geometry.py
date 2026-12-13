"""Reproduce the two Muhammad geometry plates from the odd-coordinate rows."""
import sys
import ch04_geometry as g
from ch04_geometry import ROOT, line, text, center, dot, navy, teal, grey, paper, rule
from ch09_plate import head, finish, verify
sys.path.insert(0, str(ROOT/'Certificates'))
from ch09_geometry import row_data, direct, hull_sites, require

rows = row_data(3)
red, green, blue = '#C34338', '#00775E', '#2865AF'
ink, guide, shade = '#264963', '#8198AC', '#EAF2F6'


def marker(q, x, r=17):
    c = (red, green, blue)[x % 3]
    dot(*q, r+1.6, paper)
    dot(*q, r, c)
    center(q[0], q[1]+5, x, 14 if x > 99 else 16, '#FFFFFF', 700)


def face(qs, color):
    points = ' '.join(f'{x},{y}' for x,y in qs)
    g.s.append(f'<polygon points="{points}" fill="{color}"/>')


def label(x,y,s):
    text(x,y,s,14,teal,700,sp=1)


def budget():
    head(15, 'Nine endpoints occupy six sites',
         'At most two Vs from 1. Each V starts a new run. Every X adds one to the current run length.',
         'Left, the full tree. On the right each site holds all endpoints differing by a final string of Vs. The origin holds 1, 5 and 21. The next site holds 3 and 13.')
    label(44,168,'THE FULL TREE')
    label(515,168,'THE SAME TREE WITH V EDGES CONTRACTED')
    line(472,153,472,478)
    loc = {1:(75,240),5:(75,318),3:(145,318),21:(75,396),13:(145,396),
           17:(215,396),11:(285,396),7:(355,396),9:(425,396)}
    require(set(loc) == {x for row in rows[:3] for x in row.values()})
    for x,y in ((1,5),(5,21),(3,13)):
        line(*loc[x],*loc[y],guide,2.4,'5 4')
        text(loc[x][0]-23,loc[x][1]+44,'V',15,grey,600)
    for x,y in ((5,3),(13,17),(17,11),(11,7),(7,9)):
        line(*loc[x],*loc[y],ink,2.4)
        center(loc[x][0]+35,loc[x][1]-9,'A' if x%3==2 else 'C',15,ink,600)
    for x,q in loc.items():
        marker(q,x,18)
    text(189,243,'No V',16,grey,500)
    text(189,321,'One V',16,grey,500)
    text(45,458,'Two Vs give six endpoints in the last row.',17,navy,500)
    stacks = direct(2)
    require([x for _,x in stacks[0,0]] == [1,5,21])
    require([x for _,x in stacks[1,0]] == [3,13])
    line(560,396,726,396,ink,2.4)
    line(726,396,726,216,ink,2.4)
    for (a,b),stack in stacks.items():
        x,y = 560+166*a,396-45*b
        dot(x,y,7,navy)
        if b:
            text(x-59,y+6,f'(1,{b})',15,grey,500)
        else:
            center(x,y+33,f'({a},0)',16,grey,500)
        if (a,b)==(0,0):
            for j,(_,value) in enumerate(stack):
                marker((560,242+48*j),value)
            line(560,356,560,389,guide,1.5,'3 4')
        else:
            for j,(_,value) in enumerate(stack):
                marker((800+58*j,y),value)
            line(733,y,776,y,guide,1.5,'3 4')
    text(516,462,'The pair records X counts after V₁ and V₂.',17,navy,500)
    finish('The coordinate sum is the X-depth. Keeping the V count alongside each value recovers its full word.')


def hulls():
    head(16, 'The first four Muhammad polytopes',
         'Labels use the full V budget. Solid lines show the tree after contracting V edges.',
         'A point, a segment, a right triangle, then a triangular prism with a sloping top. Two zero columns over 69 and 45 leave six forbidden lattice sites. Colours refer to the displayed odd integers.')
    for x in (194,423):
        line(x,154,x,467,rule)
    label(46,173,'0 V')
    marker((109,214),1,19)
    center(109,259,'Point',18,navy,600)
    line(43,285,173,285,rule)
    label(46,320,'1 V')
    line(67,375,151,375,ink,3)
    for (a,),x in rows[1].items():
        marker((67+84*a,375),x,19)
    center(109,447,'Segment',18,navy,600)
    label(220,173,'2 V')
    def tri(a,b):
        return 246+108*a,391-51*b
    o,p,q = tri(0,0),tri(1,0),tri(1,4)
    face([o,p,q],shade)
    line(*o,*q,guide,1.8,'6 5')
    line(*o,*p,ink,3)
    line(*p,*q,ink,3)
    for h,x in rows[2].items():
        marker(tri(*h),x,18)
    center(306,447,'Right triangle',18,navy,600)
    center(306,472,'6 legal sites',15,grey,500)
    label(451,173,'3 V')
    def pr(a,b,c):
        return 494+112*a+82*b,323+82*a-11*b-48*c
    a,b,c = pr(0,0,0),pr(1,0,0),pr(1,4,0)
    d,e,f = pr(0,0,2),pr(1,0,3),pr(1,4,4)
    face([a,b,e,d], '#DCE9F0')
    face([b,c,f,e], '#EDF4F7')
    face([d,e,f], '#D6EBE6')
    for u,v in ((a,c),(d,e),(e,f),(f,d)):
        line(*u,*v,guide,1.8,'6 5')
    for u,v in ((a,b),(b,c)):
        line(*u,*v,ink,3)
    for h in rows[2]:
        pts = [k for k in rows[3] if k[:2] == h]
        line(*pr(*min(pts)),*pr(*max(pts)),ink,3)
    for h in sorted(hull_sites() - rows[3].keys()):
        xx,yy = pr(*h)
        dot(xx,yy,10,guide)
        dot(xx,yy,8,paper)
        for t in (1,-1):
            line(xx-3.5,yy-3.5*t,xx+3.5,yy+3.5*t,grey,1.6)
    for h,x in rows[3].items():
        marker(pr(*h),x,17)
    center(705,447,'Triangular prism with a sloping top',18,navy,600)
    center(705,472,'18 legal sites   +   6 forbidden sites',15,grey,500)
    for x,c,t in ((48,blue,'A'),(122,green,'C'),(198,red,'B · blocked')):
        dot(x,529,7,c)
        text(x+15,535,t,16,navy,600)
    line(346,529,385,529,ink,3)
    text(396,535,'Run tree',16,navy,500)
    line(510,529,549,529,guide,1.8,'6 5')
    text(560,535,'Hull only',16,navy,500)
    dot(700,529,10,guide)
    dot(700,529,8,paper)
    for t in (1,-1):
        line(696.5,529-3.5*t,703.5,529+3.5*t,grey,1.6)
    text(720,535,'Forbidden address',16,navy,500)
    finish('')


if __name__ == '__main__':
    budget()
    hulls()
    verify()
    print('PASS  Muhammad geometry plates 9.15 and 9.16.')
