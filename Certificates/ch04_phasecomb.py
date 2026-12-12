"""Reproduce the 27-phase comparison and check each column by direct iteration."""
from collections import Counter
from html import escape
from math import sin, cos, tau
from pathlib import Path
import sys

project = Path(__file__).resolve().parents[1]
file = project/'Figures/Original/CH04-17.svg'
def v(x):
    return 4*x+1

def launch(t):
    return (4**(t+1)-1)//3

clock = [launch(t)%27 for t in range(27)]
assert len(set(clock)) == 27 and launch(27)%27 == 1

def runs():
    parent = 1
    for t in range(1,28):
        parent = v(parent)
        assert parent == launch(t)
        x = parent
        b = {0:0,1:4,2:2}[x%3]
        X = 'A' if b==2 else 'C'
        j = 0
        while b*x%3 == 1:
            j += 1
            x = (b*x-1)//3
            sign = -1 if b==2 else 1
            assert 3**j*(x-sign) == b**j*(parent-sign)
            p = clock.index(x%27)
            assert pow(4,p+1,81) == (3*x+1)%81
            z = x
            for s in range(27):
                assert clock[(p+s)%27] == z%27
                z = v(z)
            yield (t,X*j,p,b*x%3 != 1)

rows = list(runs())
assert len(rows) == 26 and sum(r[3] for r in rows) == 18
freq = Counter(p for t,w,p,last in rows)
assert len(freq) == 21 and {p:n for p,n in freq.items() if n>1} == {1:2,9:2,11:3,14:2}
assert len({p for t,w,p,last in rows if last}) == 15
assert {t for t,w,p,last in rows if p==11} == {1,15,22}
for letter in ('A','C'):
    for j in (1,2,3):
        q = 3**j
        first = (q-1)//2 if letter=='A' else q
        group = [(t,p) for t,w,p,last in rows if w==letter*j]
        assert [t for t,p in group] == list(range(first,28,q))
        assert sorted(p%(27//q) for t,p in group) == list(range(27//q))
        b = 2 if letter=='A' else 4
        sign = -1 if b==2 else 1
        for t,p in group:
            possibilities = set()
            for h in range(q):
                y = sign+b**j*((launch(t+27*h)-sign)//q)
                possibilities.add(clock.index(y%27))
            assert possibilities == {a for a in range(27) if (a-p)%(27//q)==0}

def plate():
    bg,navy,grey,rule = '#FCFCF8','#142F48','#536C7B','#CAD7D9'
    a,c,am,cm = '#1259A0','#A63D1D','#E6EFF9','#FCE9DD'
    green,white = '#006F60','#FFFFFF'
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1520" height="1140" viewBox="0 0 1520 1140" role="img" aria-labelledby="comb-title comb-desc">',
           '<title id="comb-title">The 26 pure outputs of the first 27 launches</title>',
           '<desc id="comb-desc">Tick zero starts at one. Each column gives the start phase and 27 residues along its output ray. Three of the columns start at phase eleven and match at every row.</desc>',
           '<g font-family="Helvetica Neue, Arial, sans-serif">']
    def box(x,y,w,h,color,r=0):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')
    def lab(x,y,val,size=17,color=navy,weight=500,anchor='middle'):
        out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(val))}</text>')
    def dot(x,y,r,color):
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}"/>')
    box(0,0,1520,1140,bg)
    lab(40,38,'PRIMORIAL THEORY     /     BOOK II',16,green,700,'start')
    lab(1480,38,'CHAPTER 04     ·     FIG. 4.17',16,grey,600,'end')
    lab(38,90,'One turn of the V wheel gives 26 pure outputs',43,navy,700,'start')
    lab(40,126,'First 27 positive launches from 1, modulo 27. The open dot marks the launch and the filled dot marks the output.',22,grey,400,'start')
    box(40,149,1440,2,rule)
    for yy,name in [(183,'Launch'),(213,'Word'),(253,'Wheel'),(299,'Phase'),(336,'V steps     ')]:
        lab(80 if yy==336 else 120,yy,name.strip(),17,grey,600,'end')
    for s in range(27):
        yy=330+26*s
        lab(120,yy+6,s,17,navy if s%3==0 else grey,700 if s%3==0 else 400,'end')
        if s%3==0: box(40,yy-14,1440,1,rule)
    for i,(t,w,p,last) in enumerate([(0,'',0,False)]+rows):
        x=157+50*i
        color,tint = (navy,'#E6EDED') if i==0 else (a,am) if w[0]=='A' else (c,cm)
        lab(x,183,t,18,grey)
        box(x-23,191,46,29,tint,4)
        lab(x,212,'Ref' if not i else w[0]+['','','²','³'][len(w)],19,color,700)
        def at(k,r=18):
            return x+r*sin(tau*k/27),248-r*cos(tau*k/27)
        dot(x,248,19,rule)
        dot(x,248,17,bg)
        for k in range(0,27,3):dot(*at(k),1.5,grey)
        if i:
            d=(p-t+13)%27-13
            u,vv=at(t)
            m,n=at(p)
            out.append(f'<path d="M {u:.2f} {vv:.2f} A 18 18 0 0 {int(d>0)} {m:.2f} {n:.2f}" fill="none" stroke="{color}" stroke-width="3"/>')
            dot(*at(t),4.6,navy)
            dot(*at(t),2.6,bg)
        dot(*at(p),4.5,color)
        box(x-23,276,46,31,color if p!=11 else green,5)
        lab(x,299,p,20,white,700)
        for s in range(27):
            z=clock[(p+s)%27]
            yy=330+26*s
            fill=green if z==1 else navy if z==26 else '#D6EFE6' if p==11 else tint if s%3==0 or i==0 else bg
            box(x-23,yy-12,46,24,fill,3)
            lab(x,yy+6,z,17,white if z in (1,26) else navy if s%3==0 or p==11 else grey,
                700 if z in (1,26) or s==0 or p==11 else 400)
    box(40,1031,1440,2,rule)
    for x,label,col in [(40,'1',green),(348,'26',navy)]:
        box(x,1050,42,26,col,4)
        lab(x+21,1069,label,17,white,700)
    lab(94,1069,'Tick 0 on the reference',18,navy,500,'start')
    lab(402,1069,'Tick 13 on the reference',18,navy,500,'start')
    lab(704,1069,'The three green phase labels mark identical columns starting at residue 3.',18,green,600,'start')
    lab(40,1111,'Read down for successive V steps. The reference starts at 1. Each output column is a cyclic shift by its phase.',20,navy,500,'start')
    return '\n'.join(out+['</g></svg>',''])

if __name__ == '__main__':
    data=plate()
    if '--write' in sys.argv:
        file.write_text(data,encoding='utf-8')
    assert file.read_text(encoding='utf-8') == data
    print('PASS | 27 launches, 26 outputs, 18 full runs, 21 phases, all 702 output cells, all lift sets and Figure 4.17')
