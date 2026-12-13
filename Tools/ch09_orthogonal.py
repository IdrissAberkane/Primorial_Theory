"""Reproduce the exact diagonals and sections from CH09. No network or browser."""
import sys
import ch04_geometry as g
from ch04_geometry import ROOT, line, text, center, dot, rect, navy, teal, grey, paper, rule
from ch09_plate import head, finish, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch09_orthogonal import data, position

rows,last=data()
red,green,blue='#C74439','#09805D','#2567B5'
violet,orange='#7752A4','#B46015'
ink,guide='#234866','#7898A9'


def face(p,fill,edge='none',weight=1):
    points=' '.join(f'{x},{y}' for x,y in p)
    g.s.append(f'<polygon points="{points}" fill="{fill}" stroke="{edge}" stroke-width="{weight}" stroke-linejoin="round"/>')


def ball(p,n,r=14):
    color=(red,green,blue)[n%3]
    dot(*p,r+1.4,paper)
    dot(*p,r,color)
    center(p[0],p[1]+4.2,n,11.5 if n>99 else min(15,r+1),paper,700)


def arrow(p,q,c):
    x,y=p
    u,v=q
    line(x,y,u,v,c,2.1)
    t=((u-x)**2+(v-y)**2)**.5
    i,j=(u-x)/t,(v-y)/t
    x+=.62*(u-x)
    y+=.62*(v-y)
    face([(x,y),(x-8*i+4*j,y-8*j-4*i),(x-8*i-4*j,y-8*j+4*i)],c)


def slopes():
    head(19,'Why the diagonals flatten',
         'Each new horizontal column begins at one endpoint of the previous diagonal.',
         'Secants from the two-V to the nine-V diagonals. The number of columns increases from two to 3591. Heights use the order at nine Vs.')
    counts=[1]+[len(r) for r in rows[:-1]]
    s=sum(.46+c**.82 for c in counts)
    x=40
    text(40,166,'V COUNT',12,grey,700,sp=1)
    text(40,192,'COLUMNS',12,grey,700,sp=1)
    colors=[violet,teal,blue,red,green,violet,teal,orange]
    for j,c in enumerate(counts):
        w=53+(920-53*len(counts))*(.46+c**.82)/s
        if j>=2:
            color=colors[j-2]
            center(x+w/2,167,j,17,color,700)
            center(x+w/2,193,f'{c:,}',14,grey)
            rect(x+1,209,w-2,221,'#EAF1F4',3)
            p=(x+w/(2*c),430)
            q=(x+w-w/(2*c),430-220*last[j-2]/last[-1])
            line(*p,*q,color,3.8)
            dot(*p,4,color)
            dot(*q,4,color)
            line(*q,q[0],430,color,1,'3 4')
        x+=w
    text(40,232,'Rank at',14,grey,500)
    text(40,251,'nine Vs',14,grey,500)
    text(40,430,'0',14,grey,600)
    text(40,470,'Each segment joins the first and last points. Column spacing follows the front view.',16,grey)
    finish('With unit height and one unit between column centres, the slope goes from 1 to 1/3590.')


def geometry():
    head(20,'A new horizontal direction for every V',
         'After the entrance from 1 to 5, X always rises. Each V records the length of the preceding X-run.',
         'The two-V diagonal is the triangle 21, 13, 9. The next V takes each of the six labels to a new column. The six unoccupied sites lie above 69 and 45.')
    line(381,153,381,478,rule)
    text(40,170,'TWO Vs',14,violet,700,sp=1.4)
    text(405,170,'THREE Vs',14,teal,700,sp=1.4)
    for x,n,c in [(751,'A',blue),(814,'B',red),(877,'C',green)]:
        dot(x,165,6,c)
        text(x+12,170,n,14,grey,600)
    def xy(h):
        u,y=position(h)
        return 73+122*(u[1] if len(u)>1 else 0),450-46*y
    tri=[xy(h) for h in [(0,0),(1,0),(1,4)]]
    face(tri,'#EEE8F9',violet,2)
    for h in rows[1]:
        arrow(xy(h),xy(h+(0,)),violet)
    line(*xy((0,)),*xy((1,)),ink,2.8)
    line(*xy((1,0)),*xy((1,4)),ink,2.8)
    for j in (1,2):
        for h,n in rows[j].items():
            ball(xy(h),n,15)
    text(97,380,'V₂',16,violet,700)
    text(95,431,'V₂',16,violet,700)
    text(44,431,'X',14,teal,700)
    center(73,483,'1 V',14,grey,600)
    center(251,483,'2 V',14,violet,600)
    def xyz(h):
        u,y=position(h)
        a,b=u[1]-1,(u[2]-1 if len(u)==3 else -1)
        return 505+130*a+72*b,451-50*a+19*b-27*y
    old=[xyz(h) for h in ((0,0),(1,0),(1,4))]
    lo=[xyz(h) for h in ((0,0,0),(1,0,0),(1,4,0))]
    hi=[xyz(h) for h in ((0,0,2),(1,0,3),(1,4,4))]
    for j in range(3):
        line(*old[j-1],*old[j],violet,1.3,'4 4')
    face([lo[0],lo[2],hi[2],hi[0]],'#EDF6F2',teal,1.3)
    face([lo[1],lo[2],hi[2],hi[1]],'#DEF1EC',teal,1.4)
    face(hi,'#EAF2F9',teal,1.4)
    face(lo,'none',teal,1.8)
    for h,n in rows[2].items():
        p=xyz(h)
        q=xyz(h+(0,))
        arrow(p,q,violet)
        dot(*p,10.6,paper)
        center(p[0],p[1]+4,n,12,violet,600)
    for h,n in rows[3].items():
        if h[-1]:
            line(*xyz(h[:-1]+(h[-1]-1,)),*xyz(h),ink,2.4)
    for b in (1,2):
        for k in (1,2,3):
            x,y=xyz((1,b,k))
            dot(x,y,6,'#DEF1EC')
            for d in (-4,4):
                line(x-4,y-d,x+4,y+d,guide,1.7)
    for h,n in rows[3].items():
        ball(xyz(h),n,11.6)
    text(432,465,'V₃',16,violet,700)
    text(596,482,'Six missing sites above 69 and 45',15,grey,600)
    finish('The lower triangle is the V-image of the preceding diagonal. The new vertical columns begin there.')


def scales():
    head(21,'Three blocks of three Vs',
         'Take one V, then allow every legal X continuation. Repeat that entire operation nine times.',
         'Grouped budgets one through three, four through six and seven through nine contribute 26, 570 and 15461 endpoints. Adding the root gives 16058.')
    for j,(c,bg) in enumerate([(teal,g.mint),(blue,g.pale),(violet,g.lilac)]):
        x=40+312*j
        rect(x,171,296,235,bg,12)
        center(x+148,205,'BLOCK '+str(j+1),14,c,700)
        for k in range(3):
            v=3*j+k+1
            q=x+54+94*k
            center(q,250,f'{v} V',16,grey,500)
            center(q,282,f'{len(rows[v]):,}',21,navy,700)
        line(x+24,309,x+272,309,c,1)
        count=sum(len(r) for r in rows[3*j+1:3*j+4])
        center(x+148,351,f'{count:,}',30,c,700)
        center(x+148,381,'new endpoints',15,grey,500)
    center(500,464,'1  +  26  +  570  +  15,461  =  16,058',26,navy,600)
    finish('The initial 1 is the root. The final diagonal contains 10,684 words using exactly nine Vs.')


slopes()
geometry()
scales()
verify()
print('CH09 launch figures OK | 9.19, 9.20 and 9.21')
