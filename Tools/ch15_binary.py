"""Exact terminal survival and residue overlap for Chapter 15."""
from collections import Counter
import math
import sys
from ch15_plate import head, finish, verify, text, rect, line, require, g, navy, teal, grey
from ch04_geometry import center, blue, pale, violet, lilac, mint, gold, sand, dot, rule, ROOT
sys.path.insert(0,str(ROOT/'Certificates'))
from ch15_binary import walk, decode, encode, grid


def survival():
    head(9,'How long is the final run of V moves?',
         'The ceiling is two X moves. Divide the final wait by a = H / 6, where H is the height in bits.',
         'For the three heights 60, 120, 240 the survival probabilities approach the cubic. An exponential curve shows the separate limit for growing depth.')
    x=lambda t:86+191*t
    y=lambda v:438-265*v
    for i in range(5):
        h=y(i/4)
        line(86,h,x(3),h)
        text(72,h+6,str(25*i)+'%',15,grey,500,'end')
    for i in range(7):
        t=i/2
        line(x(t),438,x(t),445,grey)
        center(x(t),463,'%g'%t,15,grey)
    text(86,156,'Share with wait at least a × x',15,navy,600)
    text(x(3)+19,463,'x',15,navy,600)
    for f,color,dash in [(lambda t:math.exp(-t),violet,'6 5'),(lambda t:(1-t/3)**3,navy,'')]:
        points=' '.join(f'{x(i/40):.2f},{y(f(i/40)):.2f}' for i in range(121))
        g.s.append(f'<polyline points="{points}" stroke="{color}" stroke-width="2.5" stroke-dasharray="{dash or "none"}" fill="none"/>')
    line(702,164,702,465)
    text(735,180,'AT  x = 1',14,teal,700,sp=1)
    for j,(H,c) in enumerate([(60,gold),(120,blue),(240,teal)]):
        counts=Counter(l for _,l,k in walk(2,H))
        N=sum(counts.values())
        def p(t):return sum(n for l,n in counts.items() if l>=t)/N
        for i in range(1,16):
            t=i/5
            px,py=x(t),y(p(H*i//30))
            if j==0:rect(px-4,py-4,8,8,c)
            elif j==1:dot(px,py,4.2,c)
            else:
                g.s.append(f'<path d="M {px} {py-5} l 5 9 h -10 Z" fill="{c}"/>')
        py=217+j*35
        if j==0:rect(739,py-10,9,9,c)
        elif j==1:dot(744,py-6,5,c)
        else:g.s.append(f'<path d="M 744 {py-12} l 6 11 h -12 Z" fill="{c}"/>')
        text(763,py,f'H = {H}',17,c,600)
        text(956,py,f'{100*p(H//6):.2f}%',17,c,700,'end')
    line(735,313,956,313)
    line(735,344,759,344,navy,3)
    text(770,350,'K = 2 limit',16,navy,600)
    text(956,350,'29.63%',17,navy,700,'end')
    text(770,375,'(1 − x / 3)³',16,grey,500)
    line(735,414,759,414,violet,3,'6 4')
    text(770,420,'K grows',16,violet,600)
    text(956,420,'36.79%',17,violet,700,'end')
    text(770,445,'exp(−x)',16,grey,500)
    finish('At H = 240, exactly 41,229 of the 135,355 endpoints end in a run of at least 40 Vs.')


def overlap():
    head(10,'Reading four bits and one trit together',
         'At height H = 12 and X ceiling K = 2, the 43 endpoints occupy 18 of the 48 joint cells.',
         'Columns are binary residues sorted by the number of cuts. Rows are ternary phases. Each occupied cell exceeds its Haar mass, so the exact overlap is 18 over 48.')
    G=grid(2,12,4,3)
    require(sum(G.values())==43 and len(G)==18)
    text(39,164,'CUTS',13,teal,700,sp=1.1)
    text(39,210,'mod 16',16,navy,600)
    g.s.append('<text x="40" y="306" text-anchor="middle" font-size="16" font-weight="600" fill="#102D47" transform="rotate(-90 40 306)">mod 3</text>')
    x=115
    for j,c in enumerate([blue,teal,violet,grey,grey]):
        cols=[u for u in range(16) if len(decode(u+16,4))==j]
        width=51*len(cols)
        rect(x,145,width-2,28,c,5)
        center(x+width/2-1,165,j,16,'#FFFFFF',700)
        for u in cols:
            center(x+24,210,u,17,navy,600)
            for phase in range(3):
                n=G[u,phase]
                color=('#EFF1F1',mint,teal,blue)[0 if n==0 else 1 if n==1 else 2 if n<5 else 3]
                rect(x,223+phase*55,48,51,color,5)
                center(x+24,256+phase*55,n,20,grey if n==0 else teal if n==1 else '#FFFFFF',700 if n else 400)
            x+=51
        x+=7
    for i in range(3):text(90,256+55*i,i,18,navy,600,'end')
    line(39,396,960,396)
    for x,label,value,c in [(40,'Empty cut set','20 at residue 11',blue),(344,'One cut','19 on four residues',teal),(672,'Two cuts','4 on four residues',violet)]:
        text(x,428,label,16,c,700)
        text(x,459,value,19,navy,600)
    finish('Each positive count gives more than 1/48 of the mass. The overlap with joint Haar is 18/48 = 3/8.')


if __name__=='__main__':
    survival()
    overlap()
    verify()
