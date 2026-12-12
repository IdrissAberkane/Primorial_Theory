"""CH04 mathematical plates. Recompute from integers. No fonts or resources fetched."""
from collections import Counter
from fractions import Fraction
from html import escape
from pathlib import Path
from math import cos, sin, tau
import sys
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
paper='#FCFCF8'
navy='#102D47'
ink='#203C53'
grey='#516779'
rule='#CCD9DB'
teal='#006E66'
mint='#DBF0E9'
gold='#A74024'
sand='#FCE5D5'
blue='#215EA6'
pale='#E1ECFB'
violet='#6B4E9B'
lilac='#EEE8F9'
black='#0A2339'
palette=[(teal,mint),(blue,pale),(gold,sand)]
files={}
def require(b):
    if not b: raise ValueError('Data mismatch')
def line(x,y,x2,y2,c=rule,w=1,dash=''):
    s.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def rect(x,y,w,h,c,rad=0):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{c}"/>')
def text(x,y,value,size=17,c=ink,bold=400,anchor='start',sp=0):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}" letter-spacing="{sp}">{escape(str(value))}</text>')
def center(x,y,v,size=17,c=ink,bold=500):text(x,y,v,size,c,bold,'middle')
def dot(x,y,r,c):
    s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def head(index,title,sub,desc):
    global s,num
    num=index
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="pt4-%d-title pt4-%d-desc">'%(num,num),
       f'<title id="pt4-{num}-title">{escape(title)}</title>',f'<desc id="pt4-{num}-desc">{escape(desc)}</desc>',
       '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0,0,1000,560,paper)
    text(40,34,'PRIMORIAL THEORY     /     BOOK II',13,teal,700,sp=1.6)
    text(960,34,f'CHAPTER 04      ·      FIG. 4.{index}',13,grey,600,'end',1)
    text(38,80,title,33,navy,700)
    text(40,112,sub,18,grey)
    line(40,133,960,133)
def finish(foot):
    line(40,498,960,498)
    text(40,534,foot,17,navy,600)
    s.extend(['</g>','</svg>'])
    val='\n'.join(s)+'\n'
    ET.fromstring(val)
    files[f'CH04-{num:02}.svg']=val

def polygon(points,fill,stroke,w=1.5):
    data=' '.join(f'{x},{y}' for x,y in points)
    s.append(f'<polygon points="{data}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>')
def arrow(x1,y,x2,c=ink):
    line(x1,y,x2-1,y,c,2)
    line(x2-9,y-5,x2,y,c,2)
    line(x2-9,y+5,x2,y,c,2)
def ring(x,y,r,c,width=2):
    s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{paper}" stroke="{c}" stroke-width="{width}"/>')
def right(x,y,val,sz=16,col=ink,bold=500):text(x,y,val,sz,col,bold,'end')


def label(x,y,t,col=teal):text(x,y,t,14,col,700,sp=1)


def centred(a,m):
    r=a%m
    return r if 2*r<=m else r-m


def point(x,y,r,theta):
    return round(x+r*sin(theta),3),round(y-r*cos(theta),3)


def dial(x,y,q,a):
    k=centred(a,q)
    require(k and 2*abs(k)<q)
    c=teal if k>0 else blue
    ring(x,y,54,rule,1.5)
    for i in range(q):
        t=tau*i/q
        line(*point(x,y,50,t),*point(x,y,58,t),grey,1.6 if q<30 else 0.9)
    # From twelve o'clock, positive screen angles move clockwise.
    sign=1 if k>0 else -1
    t=tau*k/q
    xa,ya=point(x,y,43,t-sign*0.16)
    s.append(f'<path d="M {x} {y-43} A 43 43 0 0 {int(k>0)} {xa} {ya}" '
             f'fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')
    polygon([point(x,y,43,t),point(x,y,37,t-sign*0.23),
             point(x,y,49,t-sign*0.23)],c,c,0)
    dot(x,y-43,3.8,navy)
    dot(*point(x,y,54,t),4,c)
    center(x,y+8,f'{k:+}'.replace('-','−'),25,c,700)
    center(x,y+81,f'mod {q}',17,navy,600)


def clocks():
    qs=(3,5,7,11)
    vals=[[centred(13,q**p) for q in qs] for p in (1,2)]
    require(vals==[[1,-2,-1,2],[4,-12,13,13]])
    head(1,'How 13 turns on four prime clocks',
         'Start at the top. Green turns clockwise and blue anticlockwise. Each lower dial adds one digit.',
         'The signed steps of 13 modulo 3, 5, 7 and 11 are +1, −2, −1 and +2. '
         'At the squared moduli they are +4, −12, +13 and +13. Only the 7-clock changes direction.')
    for y,p in [(216,1),(390,2)]:
        text(45,y+2,['','q','q²'][p],30,navy,700)
        text(45,y+28,['','One digit','Two digits'][p],15,grey,500)
        for j,q in enumerate(qs):
            dial(226+211*j,y,q**p,13)
    line(40,316,960,316)
    finish('At 7 the step reverses from −1 to +13. At 5 it stays negative, moving from −2 to −12.')


def unit_cycles(q,a):
    m=q**a
    # Trace the entire permutation, including checks that cycles close.
    seen=set()
    periods=Counter()
    for x in range(1,m):
        if x%q==0 or x in seen:continue
        y=x
        t=0
        while y not in seen:
            seen.add(y)
            y=(3*y)%m
            t+=1
        require(y==x)
        periods[t]+=1
    require(len(periods)==1 and len(seen)==m-m//q)
    length,count=next(iter(periods.items()))
    return m,length,count


def lifting():
    head(2,'When one more digit splits an orbit',
         'Multiply by 3. The centre gives the period on units. Each dot on the rim represents one cycle.',
         'At powers of 11 the unit periods are 5, 5, 55, 605 and 6655. At powers of 2 they are 1, 2, 2, 4 and 8. '
         'Green splits preserve period. Blue joins preserve the number of cycles.')
    for q,y,periods,counts in [(11,227,[5,5,55,605,6655],[2,22,22,22,22]),
                               (2,402,[1,2,2,4,8],[1,1,2,2,2])]:
        data=[unit_cycles(q,a) for a in range(1,6)]
        require([z[1] for z in data]==periods and [z[2] for z in data]==counts)
        text(40,y-5,f'q = {q}',22,navy,700)
        text(40,y+21,'Units only',15,grey)
        for j,(m,length,count) in enumerate(data):
            x=208+169*j
            col=navy
            if j:
                _,prior,old=data[j-1]
                split=length==prior
                require((split and count==q*old) or (length==q*prior and count==old))
                col=teal if split else blue
                arrow(x-116,y+3,x-53,col)
                center(x-84,y-10,'split' if split else 'join',15,col,600)
            center(x,y-54,f'mod {m:,}',15,ink,600)
            ring(x,y,39,rule,1.8)
            for i in range(count):
                dot(*point(x,y,39,tau*i/count),3.7 if count>2 else 4.7,col)
            center(x,y+7,f'{length:,}',20 if length>999 else 23,col,700)
            center(x,y+67,f'{count} cycle'+('s' if count!=1 else ''),15,ink,500)
    line(40,315,960,315)
    finish('A split makes q cycles of the old length. A join makes one cycle q times as long.')


def reciprocity():
    head(3,'Reciprocity on the clocks of 3 and 7',
         'The signed images on the left count flips. The line 7j = 3i on the right separates the two floor sums.',
         'Modulo 7 the images of 1, 2 and 3 under multiplication by 3 are 3, −1 and 2. '
         'Modulo 3 the image of 1 under multiplication by 7 is 1. Of three lattice points one is below the line and two above.')
    line(474,155,474,473)
    label(42,170,'CENTRED IMAGES')
    label(508,170,'THE THREE LATTICE POINTS')
    for y,q,r in [(245,7,3),(410,3,7)]:
        images=[centred(i*r,q) for i in range(1,1+q//2)]
        flips=sum(i<0 for i in images)
        require(images==([3,-1,2] if q==7 else [1]))
        text(42,y-10,f'× {r}',24,navy,700)
        text(42,y+18,f'mod {q}',17,grey,500)
        for j,v in enumerate(images):
            yy=y+43*(j-(len(images)-1)/2)
            col,bg=(gold,sand) if v<0 else (teal,mint)
            rect(145,yy-18,147,36,bg,6)
            center(168,yy+6,j+1,19,navy,600)
            arrow(194,yy,238,col)
            center(266,yy+6,str(v).replace('-','−'),20,col,700)
        center(382,y-6,'1 flip' if flips else '0 flips',18,ink,600)
        center(382,y+24,'sign −1' if flips else 'sign +1',18,gold if flips else teal,600)
    line(42,334,440,334)
    # The half-rectangle extends to (7/2,3/2). Its lattice is 3 by 1.
    x0,y0,dx,dy=557,390,106,119
    x1,y1=x0+3.5*dx,y0-1.5*dy
    polygon([(x0,y0),(x1,y1),(x1,y0)],mint,mint,0)
    polygon([(x0,y0),(x0,y1),(x1,y1)],lilac,lilac,0)
    line(x0,y0,x0,y1-9,grey,1.5)
    line(x0,y0,x1+9,y0,grey,1.5)
    line(x0,y0-dy,x1,y0-dy,grey,1,'4 5')
    line(x0,y0,x1,y1,navy,2.4)
    center(x0-17,y1-2,'j',17,navy,600)
    center(x1+20,y0+5,'i',17,navy,600)
    right(x0-12,y0-dy+6,'1',17,navy,600)
    right(x0-10,y0+18,'0',15,grey)
    below=0
    for i in range(1,4):
        x=x0+i*dx
        lower=7<3*i
        below+=lower
        line(x,y0,x,y0-dy,grey,1,'3 5')
        dot(x,y0-dy,10,paper)
        dot(x,y0-dy,7.5,teal if lower else violet)
        center(x,y0+23,i,17,navy,600)
    require(below==1 and sum(7*i//3 for i in [1])==3-below)
    for x,col,txt in [(516,violet,'2 above   ·   7j > 3i'),(758,teal,'1 below   ·   7j < 3i')]:
        dot(x,452,6,col)
        text(x+15,458,txt,17,col,600)
    finish('The flip counts are 1 and 0. The floor sums are 1 and 2. Both totals are odd, so the sign product is −1.')


def fourier_grid():
    head(4,'The Fourier labels of 21',
         'Each tile keeps its global frequency k and its colour. The inverse cofactor moves it to a new column.',
         'Each grid has three rows and seven columns. In row k modulo 3, the tile in column k modulo 7 '
         'moves to column 5k modulo 7. The column permutation has one six-cycle and a fixed zero.')
    a,b=pow(7,-1,3),pow(3,-1,7)
    require((a,b)==(1,5))
    colours=[(grey,'#E9EDEA'),(teal,mint),(blue,pale),(gold,sand),(violet,lilac),
             ('#825609','#F8EDBC'),('#005A80','#CBEAF0')]
    for x0,mult,heading,side in [(80,1,'Residue labels','k₃'),(594,b,'Fourier labels','b₃')]:
        label(x0,167,heading.upper())
        right(x0+348,167,'k₇' if mult==1 else 'b₇ = 5k₇ mod 7',16,navy,600)
        center(x0-24,202,side,16,grey,600)
        grid={(k%3,(mult*k)%7):k for k in range(21)}
        require(len(grid)==21)
        for j in range(7):
            center(x0+50*j+23,202,j,16,ink,600)
        for i in range(3):
            y=216+51*i
            center(x0-24,y+29,i,17,ink,600)
            for j in range(7):
                x=x0+j*50
                k=grid[i,j]
                col,bg=colours[k%7]
                rect(x,y,46,46,bg,5)
                center(x+23,y+30,k,20,col,700)
    arrow(458,289,542,teal)
    center(500,274,'× 5',19,teal,700)
    line(40,388,960,388)
    cycle=[1]
    for _ in range(6):cycle.append((cycle[-1]*b)%7)
    require(cycle==[1,5,4,6,2,3,1])
    text(42,449,'Column cycle',17,navy,600)
    for j,d in enumerate(cycle):
        x=217+j*94
        col,bg=colours[d]
        dot(x,442,22,bg)
        center(x,449,d,20,col,700)
        if j<6:arrow(x+30,442,x+64,grey)
    right(957,449,'0 is fixed',17,grey,600)
    finish('One six-cycle has sign −1. Repeating it on all three rows leaves the sign negative.')


def launch(k,j):
    t=(3**k-1)//2+3**k*j
    x=(4**(t+1)-1)//3
    for _ in range(k):
        x,rem=divmod(2*x-1,3)
        require(not rem and x>0 and x%2==1)
    return x


def slices():
    head(5,'How a fixed slice fills the ternary clock',
         'From 1 follow V to each legal launch, then take k A steps. Count 27 visits to the first class modulo 109.',
         'Each row is ordered by the odd output modulo 27. At k=0, residues 1, 10 and 19 each receive 9 visits. '
         'At k=1, every multiple of 3 receives 3 visits. At k=2, all 27 residues receive 1 visit each.')
    start,dx=122,31
    label(40,164,'x mod 27',grey)
    for r in range(27):
        center(start+dx*r+14,164,r,15,grey,600)
    for k,(T,modulus,root,tv,col) in enumerate([
            (18,9,1,Fraction(8,9),teal),
            (6,3,3,Fraction(2,3),blue),
            (2,1,42,Fraction(0),violet)]):
        # The orbit in the launch index j is measured after each 3^k V ticks.
        require(launch(k,0)%109==root)
        period=next(j for j in range(1,110) if launch(k,j)%109==root)
        require(period==T)
        sequence=[launch(k,j)%109 for j in range(27*T)]
        require([j for j,z in enumerate(sequence) if z==root]==list(range(0,27*T,T)))
        hist=Counter(launch(k,j*T)%27 for j in range(27))
        require(hist=={i:modulus for i in range(27) if (i-root)%modulus==0})
        require(Fraction(sum(abs(hist[i]-1) for i in range(27)),54)==tv)
        y=189+k*104
        text(40,y+24,f'k = {k}',19,navy,700)
        text(40,y+49,f'T = {T}',16,grey,600)
        for i in range(27):
            x=start+dx*i
            n=hist[i]
            rect(x,y,28,42,col if n else '#E9EEEA',4)
            if n:center(x+14,y+28,n,18,paper,700)
            else:dot(x+14,y+21,1.9,'#A7B7B6')
        text(start,y+69,f'x ≡ {root} mod 109',17,ink,500)
        text(344,y+69,['1 mod 9','0 mod 3','All classes'][k],17,col,600)
        text(575,y+69,f'{len(hist)} of 27 phases',17,ink,500)
        right(955,y+69,f'TV = {tv}',17,col,700)
        if k<2:line(40,y+87,960,y+87)
    finish('T is the return period in legal launches. As T falls from 18 to 2, the support grows from 3 phases to 27.')


def wheel():
    head(12,'Opposite turns on the V-wheel',
         'One clockwise tick sends z to 4z + 1 modulo 9. Each input is specified modulo 27.',
         'The wheel reads 0, 1, 5, 3, 4, 8, 6, 7, 2 clockwise. The two highlighted arrows show '
         'A at 11 moving from 2 to 7, and C at 13 moving from 4 to 8. The table gives all nine pairs.')
    cycle=[0]
    for _ in range(8):cycle.append((4*cycle[-1]+1)%9)
    require(len(set(cycle))==9 and (4*cycle[-1]+1)%9==0)
    cx,cy,r=241,316,143
    ring(cx,cy,r,rule,3)
    def pt(i):return point(cx,cy,r,tau*(i/9-1/6))
    for i,z in enumerate(cycle):
        direction,col=(-1,blue) if z==2 else (1,teal) if z==4 else (1,grey)
        if z==7:continue
        bold=z in (2,4)
        u=pt(i+direction*0.25)
        v=pt(i+direction*(0.62 if bold else 0.67))
        a=tau*((i+direction*(0.62 if bold else 0.67))/9-1/6)
        dx,dy=direction*cos(a),direction*sin(a)
        size=13 if bold else 8
        tip=(round(v[0]+size*dx,2),round(v[1]+size*dy,2))
        wings=[(round(v[0]+w*size*dy*0.56,2),round(v[1]-w*size*dx*0.56,2)) for w in (-1,1)]
        if bold:
            s.append(f'<path d="M {u[0]} {u[1]} A {r} {r} 0 0 {int(direction>0)} {v[0]} {v[1]}" stroke="{col}" stroke-width="6" fill="none"/>')
        polygon([tip]+wings,col,col,1)
    for i,z in enumerate(cycle):
        x,y=pt(i)
        col=blue if z in (2,7) else teal if z in (4,8) else grey
        if z in (2,4):dot(x,y,22,col)
        else:ring(x,y,21,col,3 if z in (7,8) else 1.4)
        center(x,y+7,z,21,paper if z in (2,4) else col,700)
    center(cx,268,'d = 1',19,navy,700)
    center(cx,309,'A(11) = 7',25,blue,700)
    center(cx,343,'C(13) = 17',25,teal,700)
    center(cx,377,'mod 9',16,grey,600)
    line(460,155,460,475)
    for x,label_,col in [(542,'Ticks  d',navy),(695,'A input  x',blue),(860,'C input  y',teal)]:
        center(x,173,label_,18,col,700)
    line(494,186,956,186)
    for d in range(9):
        t=pow(4,d,27)
        a=pow(2*t-3,-1,27)
        b=t*pow(4-3*t,-1,27)%27
        require((cycle.index(a%9)-cycle.index(((2*a-1)//3)%9))%9==d)
        require((cycle.index(((4*b-1)//3)%9)-cycle.index(b%9))%9==d)
        base=210+d*32
        if d==1:rect(494,base-23,462,31,'#DCECE9',5)
        elif d%2==1:rect(494,base-23,462,31,'#EFF3F2',5)
        for x,tick,col in [(542,d,navy),(695,a,blue),(860,b,teal)]:
            center(x,base,tick,19,col,700 if d==1 else 500)
    finish('In each row, A turns d ticks backwards and C turns d ticks forwards. Every turn occurs exactly once.')


def midpoint():
    head(13,'The A run from the middle of the V-wheel',
         'The numbers on the dial count V ticks from 1. Clockwise is positive.',
         'The three turns on 27 ticks are plus 9, minus 3, plus 4. On 2187 ticks the first four offsets '
         'from the middle are 729, 486, 324 and 216, each two thirds of the preceding one.')
    def phases(k):
        q=3**k
        pos={}
        z=1
        for t in range(q):
            pos[z]=t
            z=(4*z+1)%q
        x=(pow(4,(q+1)//2,3*q*q)-1)//3
        row=[pos[x%q]]
        for _ in range(k):
            x,r=divmod(2*x-1,3)
            require(r==0)
            row.append(pos[x%q])
        return row
    marks=phases(3)
    require(marks==[13,22,19,23])
    label(40,162,'27 TICKS   /   ALL THREE TURNS',grey)
    line(472,153,472,477)
    cx,cy=176,321
    def mark(i,r):return point(cx,cy,r,tau*i/27)
    ring(cx,cy,116,rule,1.4)
    for i in range(27):
        line(*mark(i,111),*mark(i,121),grey,1.5)
    for j,(a,b,c,r) in enumerate(zip(marks,marks[1:],(teal,blue,violet),(111,86,61))):
        sign=1 if b>a else -1
        start=mark(a,r)
        stop=mark(b-sign*13*27/(tau*r),r)
        s.append(f'<path d="M {start[0]} {start[1]} A {r} {r} 0 0 {int(sign>0)} {stop[0]} {stop[1]}" stroke="{c}" stroke-width="6" fill="none"/>')
        t=tau*b/27
        tip=mark(b,r)
        wings=[(round(stop[0]+d*7*sin(t),2),round(stop[1]-d*7*cos(t),2)) for d in (-1,1)]
        polygon([tip]+wings,c,c,1)
        dot(*start,3,c)
        y=271+j*53
        text(319,y,f'{b-a:+d}'.replace('-','−'),22,c,700)
        text(364,y,f'{a} → {b}',18,ink,500)
    for m,c in zip(marks,(gold,teal,blue,violet)):
        dot(*mark(m,116),5,c)
        x,y=mark(m,140)
        center(x,y+6,m,18,c,700)
    x,y=mark(0,132)
    center(x,y+3,'0',16,grey,600)
    center(cx,cy+6,'V',22,grey,700)
    text(216,467,'Launch',16,gold,600)
    label(506,162,'2,187 TICKS   /   FIRST FOUR OFFSETS',grey)
    row=phases(7)
    require(row[:5]==[1093,1822,1579,1417,1309])
    text(506,199,'Distance clockwise from tick 1,093',18,navy,600)
    for j,(a,c) in enumerate(zip(row[1:5],(teal,blue,violet,navy))):
        y=240+55*j
        text(507,y+6,'A'+('₁','₂','₃','₄')[j],18,c,700)
        length=(a-row[0])*0.35
        rect(547,y-12,round(length,3),24,c,3)
        text(559+length,y+6,str(a-row[0]),17,ink,600)
        right(947,y+6,str(Fraction(a-row[0],2187)),20,c,700)
    line(547,216,547,428,grey,1.3)
    text(506,465,'Each offset is ⅔ of the previous one.',19,navy,600)
    finish('A turn compares consecutive positions. An offset compares the new position with the launch tick.')


def arc_positions(k,m):
    q=3**k
    launch=(q-1)//2 if m==2 else q
    x=(pow(4,launch+1,3*q*q)-1)//3
    vals=[]
    for j in range(k+1):
        p=0
        for i in range(k):
            step=3**i
            p,=[h for h in (p,p+step,p+2*step) if (pow(4,h+1,9*step)-3*x-1)%(9*step)==0]
        vals.append(p)
        if j<k:
            x,res=divmod(m*x-1,3)
            require(res==0)
    require(len(set(vals))==k+1 and vals[0]==launch%q)
    return vals


def arc_plot(k,m,cx,large):
    col=blue if m==2 else teal
    q=3**k
    pts=arc_positions(k,m)
    a=sorted(pts)
    gap,end,start=max((v-u,u,v%q) for u,v in zip(a,a[1:]+[a[0]+q]))
    cy,r=(316,104) if large else (286,84)
    def polar(p,rad):return point(cx,cy,rad,tau*p/q)
    if not large:
        require((gap,pts)==((94,[121,202,175,157,91,53]) if m==2 else (12,[0,9,21,25])))
    name=('A' if m==2 else 'C')+('⁹⁰' if large else ('⁵' if m==2 else '³'))
    center(cx,166,name+'    /    '+('3⁹⁰ ticks' if large else f'{q} ticks'),22,col,700)
    ring(cx,cy,r,'#D6E0E2',7)
    a0=polar(start,r)
    a1=polar(end,r)
    s.append(f'<path d="M {a0[0]} {a0[1]} A {r} {r} 0 {int(2*gap<q)} 1 {a1[0]} {a1[1]}" stroke="{col}" stroke-width="8" fill="none"/>')
    for j,p in enumerate(pts):
        if large:
            line(*polar(p,r-10),*polar(p,r+10),col if j else gold,1.8)
        else:
            c=col if j else gold
            x,y=polar(p,r)
            dot(x,y,10,paper)
            dot(x,y,7.5,c)
            x,y=polar(p,109)
            center(x,y+6,p,18,c,700)
    center(cx,cy+1,f'{100*(q-gap)/q:.1f}%',32,navy,700)
    center(cx,cy+28,'minimum arc' if large else f'{q-gap} of {q} ticks',17,grey,500)
    if large:
        base='Launch at the middle tick' if m==2 else 'Launch after one V revolution'
        center(cx,477,base,18,ink,600)
        return
    residues=[(pow(4,p+1,3*q)-1)//3 for p in pts]
    require(residues==([242,80,215,62,203,135] if m==2 else [1,10,22,20]))
    x0=cx-214
    rect(x0,409,428,36,pale if m==2 else mint,5)
    text(x0+10,433,'V tick',17,col,700)
    text(x0+10,475,f'x mod {q}',17,navy,700)
    for i,(p,z) in enumerate(zip(pts,residues)):
        x=round(x0+137+259*i/k,2)
        center(x,433,p,18,col if i else gold,700)
        center(x,475,z,18,navy,500)


def semicircle():
    head(14,'Wheel positions and integer residues',
         'Each column pairs a V tick with the residue of the integer reached. Orange marks the launch.',
         'The coloured arcs contain all tick positions. On 243 ticks, V tick 121 corresponds to residue 242. '
         'The first A output is at tick 202 and has residue 80. On 27 ticks, C starts at tick 0 with residue 1.')
    line(500,156,500,481)
    arc_plot(5,2,266,False)
    arc_plot(3,4,734,False)
    finish('The percentages measure the shortest arcs containing the V ticks. Each action uses the actual integer.')


def deep_arcs():
    head(15,'A long run can span almost the whole wheel',
         'Each diagram shows 91 positions. Nearby marks can overlap. The grey arc is the largest empty gap.',
         'At depth 90 the shortest arc for A covers 93.0 percent of the wheel. The shortest arc for C covers 93.9 percent.')
    line(500,156,500,473)
    arc_plot(90,2,266,True)
    arc_plot(90,4,734,True)
    finish('The percentage measures the length of the covering arc. The number of visited ticks is only 91.')


def actual485():
    head(16,'Starting at 485 on the 243-tick wheel',
         'Tick 0 holds 1. Each clockwise tick applies V(x) = 4x + 1 modulo 243.',
         'The first A action sends the integer 485 at tick 121 to 323 at tick 202, moving 81 ticks clockwise. '
         'Continuing from the actual integers gives 215, 143, 95 and 63 at ticks 175, 238, 64 and 170.')
    z=1
    positions={}
    for i in range(243):
        positions[z]=i
        z=(4*z+1)%243
    x=485
    rows=[]
    for j in range(6):
        p=positions[x%243]
        rows.append((x,x%243,p,centred(p-rows[-1][2],243) if j else 0))
        if j<5:
            x,res=divmod(2*x-1,3)
            require(res==0)
    require(rows==[(485,242,121,0),(323,80,202,81),(215,215,175,-27),
                   (143,143,238,63),(95,95,64,69),(63,63,170,106)])
    cx,cy,r=232,315,128
    def mark(i,R): return point(cx,cy,R,tau*i/243)
    ring(cx,cy,r,rule,2)
    for i in range(243):
        main=(i%9==0)
        line(*mark(i,r-3),*mark(i,r+(10 if main else 4)),grey if main else rule,1.8 if main else 0.9)
    a,b=rows[0][2],rows[1][2]
    start,stop=mark(a,r),mark(b-7,r)
    s.append(f'<path d="M {start[0]} {start[1]} A {r} {r} 0 0 1 {stop[0]} {stop[1]}" stroke="{blue}" stroke-width="8" fill="none"/>')
    polygon([mark(b-3.5,r),mark(b-8,r+9),mark(b-8,r-9)],blue,blue,1)
    for j,col in ((a,gold),(b,blue)):
        dot(*mark(j,r),11,paper)
        dot(*mark(j,r),8,col)
    center(cx,166,'0',18,grey,600)
    center(cx,478,'121',22,gold,700)
    center(84,230,'202',22,blue,700)
    center(cx,290,'First A step',18,grey,600)
    center(cx,333,'+81 ticks',31,blue,700)
    center(cx,363,'⅓ turn clockwise',18,navy,500)
    line(418,157,418,475)
    for x,label_ in [(498,'Integer'),(624,'mod 243'),(762,'V tick'),(892,'Move')]:
        center(x,181,label_,18,grey,600)
    line(443,196,956,196)
    for i,(x,v,p,d) in enumerate(rows):
        y=225+i*47
        col=(gold,blue)[i] if i<2 else navy
        if i<2:rect(443,y-21,513,43,sand if i==0 else pale,5)
        elif i>2:line(443,y-24,956,y-24)
        for X,val in [(498,x),(624,v),(762,p),(892,'—' if not i else f'{d:+d}'.replace('-','−'))]:
            center(X,y+7,val,22,col if X!=624 else grey,700 if X!=624 else 500)
    finish('A(485) = 323. On the wheel, 485 occupies tick 121 and 323 occupies tick 202.')


def main():
    for gen in (clocks,lifting,reciprocity,fourier_grid,slices,wheel,midpoint,semicircle,deep_arcs,actual485):gen()
    require(len(files)==10)
    for name,val in files.items():
        p=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:p.write_text(val,encoding='utf-8')
        require(p.read_text(encoding='utf-8')==val)
    print('PASS | 10 Chapter 4 arithmetic figures reproduced from the data')


if __name__=='__main__':main()
