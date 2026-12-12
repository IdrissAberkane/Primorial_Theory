"""Directed phase differences, their ternary partitions and Figure 4.18."""
from collections import Counter
import csv
from html import escape
from pathlib import Path
import sys
from ch04_phasecomb import clock, rows

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'Figures/Original/CH04-18.svg'
entries = [(0,'',0)] + [(t,w,p) for t,w,p,_ in rows]
order = sorted(entries, key=lambda a:(a[2]%3,a[2]%9,a[2]))
phases = [p for t,w,p in order]
def centred(n):
    return (n+13)%27-13

def difference(ps):
    return [[centred(b-a) for b in ps] for a in ps]

D=difference(phases)
N=range(27)
assert order[0] == (0,'',0) and len(order)==27
assert [x%27 for x in D[0]] == phases
assert len(set(phases))==22
for s in N:
    assert difference([(x+s)%27 for x in phases]) == D
    for i in N:
        for j in N:
            assert D[i][j]==-D[j][i]
            assert centred(D[i][s]+D[s][j])==D[i][j]
            assert clock[(phases[i]+D[i][j]+s)%27] == clock[(phases[j]+s)%27]
for m,pairs,augmented in [(3,100,108),(9,26,28),(27,6,6)]:
    for first,total in ((0,augmented),(1,pairs)):
        count=sum(D[i][j]%m==0 for i in range(first,27) for j in range(first,i))
        assert count==total
        assert count == sum(x*(x-1)//2 for x in Counter(k%m for k in phases[first:]).values())
assert [sum(p%3==v for p in phases) for v in range(3)]==[9,9,9]
assert [sum(p%9==v for p in phases) for v in (0,3,6,1,4,7,2,5,8)]==[3,3,3,3,3,3,3,4,2]
assert order[18:21]==[(1,'A',11),(15,'C',11),(22,'AA',11)]
assert D[18][9]==-10 and D[9][16]==-12 and D[18][16]==5

def level(d):
    return 3 if d==0 else 2 if d%9==0 else 1 if d%3==0 else 0

def plate():
    paper,ink,muted,rule='#FCFCF8','#102D47','#506779','#C5D3D7'
    teal,gold,blue='#006B61','#A1451B','#145B98'
    fills=['#EFF2F2','#BCE4D9','#237277','#FFCA63']
    inks=['#516574','#0D4A45','#FFFFFF','#583200']
    body=['<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="1320" viewBox="0 0 1360 1320" role="img" aria-labelledby="pm-title pm-desc">',
          '<title id="pm-title">Directed shifts between 27 V rays</title>',
          '<desc id="pm-desc">Rows and columns are the same 26 pure outputs and reference, ordered by low ternary digits of the phase. The three groups have nine labels each. Gold marks zero shifts, including the three rays at phase 11.</desc>',
          '<g font-family="Helvetica Neue, Arial, sans-serif">']
    def box(x,y,w,h,fill,r=0):
        body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')
    def text(x,y,value,size=17,c=ink,bold=500,side='middle'):
        body.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{side}">{escape(str(value))}</text>')
    def left(x,y,value,size=17,c=ink,bold=500):
        text(x,y,value,size,c,bold,'start')
    box(0,0,1360,1320,paper)
    left(38,35,'PRIMORIAL THEORY     /     BOOK II',16,teal,700)
    text(1320,35,'CHAPTER 04     ·     FIG. 4.18',16,muted,600,'end')
    left(36,87,'How far apart are two V wheels?',45,ink,700)
    left(38,123,'Read from a row to a column. Each entry is the shortest signed turn in ticks, with clockwise positive.',23,ink,400)
    box(38,144,1284,2,rule)
    x0,y0,dx,dy=158,251,43,33
    for x,label in [(48,'t'),(87,'X'),(132,'p')]:
        text(x,y0-6,label,15,ink,700)
    for y,label in [(169,'Launch  t'),(192,'Word  X'),(215,'Phase  p')]:
        left(38,y,label,17,muted,600)
    for i,(t,w,p) in enumerate(order):
        x=x0+i*dx+dx/2
        y=y0+i*dy+dy/2+6
        k=ink if not w else blue if w[0]=='A' else gold
        label='Ref' if not w else w[0]+['','','²','³'][len(w)]
        text(x,175,t,17,muted)
        text(x,203,label,18,k,700)
        text(x,231,p,19,ink,700)
        text(48,y,t,17,muted)
        text(87,y,label,18,k,700)
        text(132,y,p,18,ink,700)
        for j,d in enumerate(D[i]):
            h=level(d)
            box(x0+j*dx+1,y0+i*dy+1,dx-2,dy-2,fills[h],2)
            v='+'+str(d) if d>0 else str(d).replace('-','−')
            text(x0+j*dx+dx/2,y,v,17 if h!=3 else 19,inks[h],700 if h>=2 else 500)
    for i in range(1,27):
        spacing=4 if i%9==0 else 2 if phases[i]%9!=phases[i-1]%9 else 0
        if spacing:
            x=x0+i*dx
            y=y0+i*dy
            box(x-spacing/2,153,spacing,27*dy+y0-153,paper if spacing==4 else rule)
            box(29,y-spacing/2,27*dx+x0-29,spacing,paper if spacing==4 else rule)
            if spacing==4:
                box(x-1,153,2,27*dy+y0-153,ink)
                box(29,y-1,27*dx+x0-29,2,ink)
    for h,(x,name,val) in enumerate([(38,'Different mod 3','+1'),(350,'Match mod 3 only','+3'),(688,'Match mod 9 only','+9'),(1020,'Match mod 27','0')]):
        box(x,1170,50,33,fills[h],4)
        text(x+25,1193,val,18,inks[h],700)
        left(x+62,1193,name,20,ink,600)
    box(38,1220,1284,1,rule)
    left(38,1253,'Each axis contains the reference and 26 pure outputs. Sorting by phase modulo 3, then 9, then 27 reveals the blocks.',20,ink,500)
    left(38,1288,'The gold 3 × 3 square at phase 11 links A after launch 1, C after launch 15 and A² after launch 22.',20,teal,700)
    return '\n'.join(body+['</g></svg>',''])

def save_csv(path):
    def tag(t,w,p):
        return f'V^{t} then {w} (phase {p})' if t else 'Reference (phase 0)'
    labels=[tag(*a) for a in order]
    with Path(path).open('x',encoding='utf-8',newline='') as f:
        out=csv.writer(f)
        out.writerow(['Row to column in signed V ticks mod 27']+labels)
        for name,row in zip(labels,D):
            out.writerow([name]+row)

if __name__=='__main__':
    data=plate()
    if '--write' in sys.argv:
        OUT.write_text(data,encoding='utf-8')
    assert OUT.read_text(encoding='utf-8') == data
    if '--csv' in sys.argv:
        save_csv(sys.argv[sys.argv.index('--csv')+1])
    print('PASS | 729 directed shifts, 19,683 triangles, 27 common turns, nested coincidences and Figure 4.18')
