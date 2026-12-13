"""Reproduce the ACV Graft plates. All labels and cells use the game coordinate."""
from html import escape
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import ch04_geometry as g
from ch04_geometry import line,rect,text,center,right,dot,ring,navy,grey,blue,pale,teal,mint,gold,sand,rule,ink,arrow

ROOT=Path(__file__).resolve().parents[1]
A,B,C='#2464AF','#C84845','#057F5D'
bg='#F2F5F5'
colors={'A':A,'B':B,'C':C}
def head(n,title,desc):
    global key
    key=f'CH07-{n:02}'
    g.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="286" viewBox="0 0 1000 286" role="img" aria-labelledby="{key}-title {key}-desc">',
         f'<title id="{key}-title">{escape(title)}</title>',f'<desc id="{key}-desc">{escape(desc)}</desc>',
         '<g font-family="Helvetica Neue,Arial,sans-serif">']
    rect(0,0,1000,286,bg,12)
    text(24,36,title,23,navy,700)
    right(975,35,'ACV     /     7.'+str(n),16,teal,700)
    line(24,53,976,53)
def finish():
    doc='\n'.join(g.s+['</g>','</svg>'])+'\n'
    ET.fromstring(doc)
    path=ROOT/f'Figures/Original/{key}.svg'
    if '--write' in sys.argv:path.write_text(doc)
    assert path.read_text()==doc
def node(x,y,v,r=20):
    dot(x,y,r,colors['BCA'[v%3]])
    center(x,y+6,v,18 if v<100 else 16,'#FFFFFF',700)

head(12,'The order of two drops changes the collection','The A and V fork at 5 is saved only when 21 arrives before 13.')
for i in range(2):
    o=i*490
    if i:line(500,67,500,266)
    x=o+104;y=103
    text(o+25,82,'21 before 13' if not i else '13 before 21',20,navy,700)
    line(x,y+32,x+119,y+32,blue,3,'4 6')
    line(x,y+32,x,y+105,navy if not i else grey,3,'' if not i else '3 6')
    line(x+119,y+32,x+119,y+105,navy if i else grey,3,'' if i else '3 6')
    node(x,y+32,5);node(x+119,y+32,3)
    for j,v in enumerate([21,13]):
        if i==j:node(x+j*119,y+105,v)
        else:
            ring(x+j*119,y+105,19,grey,2);center(x+j*119,y+111,v,17,grey)
    center(x+60,y+22,'A',17,blue,700)
    text(o+283,138,'16 cards' if not i else '13 cards',25,teal,700)
    text(o+283,174,'24 playable pairs' if not i else '21 playable pairs',19,ink)
    text(o+25,260,'The fork at 5 is saved.' if not i else 'At 5 the A branch already extends to 13.',18,ink)
finish()

head(13,'The fork repeats every three launches, its colours every nine','Launch index n on the V ray from 0. Output colours are shown only for legal VVA.')
x=0
for i,k in enumerate(['V tick','Host','VVA output']):
    text(24,105+i*64,k,19,navy,650)
for n in range(18):
    cx=180+45*n
    if n%3==0:rect(cx-21,68,42,194,'#DEE8F1',6)
    center(cx,105,n,17,grey,600)
    phase='BCA'[x%3]
    dot(cx,162,16,colors[phase]);center(cx,168,phase,17,'white',700)
    if x%3==0:
        t='BCA'[((32*x+9)//3)%3]
        rect(cx-16,210,32,32,colors[t],5);center(cx,232,t,17,'white',700)
    else:center(cx,233,'·',21,grey)
    x=4*x+1
finish()

head(14,'The same tree has two kinds of exit','The VVA chain stops at an A. The VVV chain keeps landing on B vertices.')
for j,name in enumerate(['VVA','VVV']):
    y=118+99*j
    text(30,y+7,name,25,navy,700)
    v=0
    for i in range(3):
        x=175+i*182
        if i:arrow(x-139,y,x-45,grey)
        node(x,y,v,35)
        v=(32*v+9)//3 if j==0 else 64*v+21
    text(622,y+8,'A at 35 stops the chain' if not j else 'B at every return',23,A if not j else B,650)
finish()

head(15,'A unique return in every row','The pre-A residue 8 is the sole one that returns to the A class. The three input classes lie above residue 2 modulo 3.')
for j,h in enumerate(['Start mod 9','A','VVVA','VVVVVVA','Returning exit']):
    center([106,303,488,675,882][j],88,h,18,grey,650)
for i,r in enumerate([2,5,8]):
    y=126+i*56;center(106,y+7,r,23,navy,700)
    for j,x in enumerate([303,488,675]):
        v=(r+3*j)%9
        rect(x-79,y-21,158,43,A if v==8 else '#E1E9EB',7)
        center(x,y+7,v,21,'white' if v==8 else grey,700)
        if v==8:center(882,y+7,['A','VVVA','VVVVVVA'][j],21,A,700)
finish()

head(16,'One undecided class at every scale','The first 27 vertical B tiles from 0, with blue A and green C stopping sites. Each stage resolves two thirds of the previous open positions.')
def stop(x):
    k=0
    while x%3==0:
        x=(32*x+9)//3;k+=1
    return k,'BCA'[x%3]
for j,h in enumerate(['1 trit','2 trits','3 trits','Final colour']):
    text(22,120+47*j,h,18,navy,600)
v=0
for n in range(27):
    x=159+30.75*n;k,t=stop(v)
    center(x,80,n,14,grey,600)
    for j in range(4):
        y=114+j*47
        if j==3 or k<=j+1:
            rect(x-13.5,y-16,27,32,colors[t],4);center(x,y+6,t,16,'white',700)
        else:
            rect(x-13.5,y-16,27,32,'#DFE4E9',4);ring(x,y,5.5,grey,1.5)
    v=64*v+21
finish()

head(17,'Exact defects and sharp spectral lines','Fraction of different stopping colours at shifts 1, 3, 9 and 27. The spectrum shows all primitive lines of orders 3, 9 and 27.')
text(24,87,'Shift',18,grey,650);text(120,87,'Fraction changed',18,grey,650)
line(451,68,451,268)
for d in range(4):
    y=120+d*43;p=3**d
    center(48,y+6,p,18,navy,650)
    rect(104,y-10,230,20,'#DFE6EB',4);rect(104,y-10,230*2/(3*p),20,teal,3)
    right(413,y+7,'2 / '+str(3*p),18,navy,600)
text(479,87,'Frequency',18,grey,650);right(970,87,'Intensity per peak',18,grey,650)
for i,den in enumerate([3,9,27]):
    y=130+54*i;line(489,y,850,y,grey,1)
    for p in range(1,den):
        if p%3:
            x=489+361*p/den
            line(x,y,x,y-25,[A,teal,B][i],2.2);dot(x,y-25,3.8,[A,teal,B][i])
    right(970,y-5,'1 / '+str(den**2//3),18,navy,700)
for i,x in enumerate(['0','1/3','2/3','1']):center(489+361*i/3,265,x,16,grey)
finish()

head(18,'Three pasts and three futures in twelve positions','For the formal carrier u=1 through 12, the incoming letter comes from u modulo four. The colour of x=2u−1 reads the first future trit.')
for j,h in enumerate(['u','Incoming letter','Host colour']):text(24,104+j*67,h,18,navy,650)
for u in range(1,13):
    x=191+68*(u-1)
    center(x,104,u,20,grey)
    p='A' if not u%2 else 'C' if u%4==1 else 'V'
    rect(x-28,140,56,48,'#E1E6EA',5);center(x,171,p,21,ink,600)
    t='BCA'[(2*u-1)%3];rect(x-28,207,56,48,colors[t],5);center(x,238,t,21,'white',700)
finish()
print('PASS | Seven ACV Graft plates, 7.12 to 7.18')
