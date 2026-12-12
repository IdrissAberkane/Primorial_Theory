"""CH02 mathematical plates. Recompute from integers. No fonts or resources fetched."""
from itertools import combinations
from html import escape
from pathlib import Path
from math import prod, gcd
from fractions import Fraction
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
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="pt2-%d-title pt2-%d-desc">'%(num,num),
       f'<title id="pt2-{num}-title">{escape(title)}</title>',f'<desc id="pt2-{num}-desc">{escape(desc)}</desc>',
       '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0,0,1000,560,paper)
    text(40,34,'PRIMORIAL THEORY     /     BOOK I',13,teal,700,sp=1.6)
    text(960,34,f'CHAPTER 02      ·      FIG. 2.{index}',13,grey,600,'end',1)
    text(38,80,title,33,navy,700)
    text(40,112,sub,18,grey)
    line(40,133,960,133)
def finish(foot):
    line(40,498,960,498)
    text(40,534,foot,17,navy,600)
    s.extend(['</g>','</svg>'])
    val='\n'.join(s)+'\n'
    ET.fromstring(val)
    files[f'CH02-{num:02}.svg']=val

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
def mirror(x,q,r,c):
    require(gcd(q,r)==1)
    return (x+r*((c-2*x)*pow(r,-1,q)%q))%(q*r)
def loss(q,r,L):
    f=[0]*(q*r)
    for x in range(L):f[x%(q*r)]+=1
    return sum(max(0,cnt-f[mirror(x,q,r,L-1)]) for x,cnt in enumerate(f))

def window():
    I=set(range(6,26))
    J={mirror(i,3,10,31) for i in I}
    left=I-J
    rightside=J-I
    require(left=={7,10,13,18,21,24} and len(I&J)==14)
    require([sum(x%3==a for x in I) for a in range(3)]==[sum(x%3==a for x in J) for a in range(3)]==[7,7,6])
    head(1,'A perfect local mirror loses six visits','Reflect x to 31 − x modulo 3 and hold its digits modulo 2 and 5 fixed.',
         'The window 6 through 25 and its reflected image on the 30 residue cells share fourteen points. Seven maps to 27. Both ternary histograms are 7, 7, 6.')
    x0=164
    step=26.5
    for i in range(30):
        x=x0+i*step
        center(x,173,i,14,grey if i not in (7,27) else navy,700 if i in (7,27) else 500)
        for jj,(a,y) in enumerate([(I,207),(J,275)]):
            rect(x-11.5,y-20,23,40,'#EDF0EF',4)
            if i in a:
                col=teal if i in I&J else (gold if i in I else blue)
                rect(x-11.5,y-20,23,40,col,4)
                center(x,y+6,'•' if i in I&J else ('−' if jj==0 else '+'),18,'white',700)
        if i in I&J:line(x,227,x,255,'#8AB4AB',1.2)
    text(40,213,'Original',17,navy,700)
    text(40,281,'Reflected',17,navy,700)
    for x,c,t in [(165,teal,'14 common'),(419,gold,'6 departures'),(686,blue,'6 arrivals')]:
        rect(x-11,324,18,18,c,4)
        text(x+17,339,t,17,ink,600)
    line(40,365,960,365)
    text(40,399,'COUNTS MODULO 3',14,teal,700,sp=1)
    for i,v in enumerate([7,7,6]):
        x=40+117*i
        rect(x,413,106,52,mint,6)
        center(x+53,446,f'{i}    →    {v}',19,teal,700)
    text(440,399,'ONE LOST VISIT',14,gold,700,sp=1)
    text(440,445,'7   →   27',25,gold,700)
    text(723,399,'FULL TV DISTANCE',14,blue,700,sp=1)
    text(723,445,'6 / 20  =  3 / 10',24,blue,700)
    finish('The projected counts agree. Keeping the omitted digits visible exposes the six missing partners.')

def lattice():
    head(2,'How the divisor cube nests','Multiplying by a prime moves one step along its exponent chain.',
        'On the left is the divisor cube for 30 with the four multiples of 2 marked. On the right the divisors of 12 form two squares meeting on the edge from 2 to 6.')
    line(538,154,538,470)
    center(280,172,'30   ·   three independent bits',19,navy,700)
    center(755,172,'12   ·   one repeated prime',19,navy,700)
    # Oblique parallel projection of the two faces for the 2-coordinate.
    pos={1:(92,429),3:(315,429),5:(92,289),15:(315,289),2:(202,359),6:(425,359),10:(202,219),30:(425,219)}
    for d,(x,y) in pos.items():
        for q in (2,3,5):
            if d*q in pos:
                X,Y=pos[d*q]
                line(x,y,X,Y,teal if d%2==0 else grey,3 if d%2==0 else 1.7,'6 4' if q==2 else '')
    for d,(x,y) in pos.items():
        rect(x-25,y-18,50,36,teal if d%2==0 else '#E5EBEF',7)
        center(x,y+6,d,18,'white' if d%2==0 else navy,700)
    center(280,481,'Teal face    2, 6, 10, 30',16,teal,600)
    for i in range(2):
        x=605+150*i
        rect(x,228,150,192,pale if i==0 else sand,4)
        center(x+75,329,'× 2',19,blue if i==0 else gold,700)
    for i in range(3):
        x=605+i*150
        line(x,228,x,420,teal if i==1 else grey,5 if i==1 else 2)
        for y in (228,420):
            if i<2:line(x,y,x+150,y,grey,2)
    for i in range(3):
        x=605+150*i
        for y,d in ((228,3*2**i),(420,2**i)):
            rect(x-25,y-18,50,36,teal if i==1 else navy,7)
            center(x,y+6,d,18,'white',700)
    center(755,481,'Shared edge    2, 6',16,teal,600)
    finish('At 12, the pair 3 and 4 gives a CRT split. The pair 2 and 6 shares a digit and has no such split.')

def walk():
    q,r,c=3,10,31
    steps=[15,10,6]
    top=[7]
    for v in steps:top.append((top[-1]+v)%30)
    bottom=[mirror(x,q,r,c) for x in top]
    require(top==[7,22,2,8] and bottom==[27,12,2,8])
    head(3,'One successor, three independent ticks','Reflecting the 3-coordinate reverses its tick. Both walks still have period 30.',
         'Starting at 7 the steps 15, 10, 6 give 22, 2, 8. Starting at the reflected point 27 the steps 15, minus 10, 6 give 12, 2, 8.')
    xs=[98,321,544,767]
    for i,x in enumerate(xs):
        line(x,230,x,403,rule,2,'4 4')
        center(x,158+14,['Start','After 2-axis','After 3-axis','After 5-axis'][i],16,grey,600)
        rect(x-29,303,58,27,'#EDF1F2',6)
        center(x,322,'flip 3',15,grey,600)
    for a,y,col,bg,vals in [(0,233,teal,mint,top),(1,399,blue,pale,bottom)]:
        for i,x in enumerate(xs):
            rect(x-43,y-31,86,62,bg,11)
            center(x,y+9,vals[i],28,col,700)
            if i<3:
                rev=a==1 and i==1
                color=gold if rev else col
                arrow(x+57,y,xs[i+1]-57,color)
                center(x+111,y-14,('−' if rev else '+')+str(steps[i]),19,color,700)
        center(900,y-6,'Net step',15,grey,600)
        center(900,y+22,f'+{(vals[-1]-vals[0])%30}',25,col,700)
    finish('Modulo 30 the sum 15 + 10 + 6 is 1. Reversing the middle tick gives 15 − 10 + 6 = 11.')

def diamonds():
    head(4,'The geometry of a surviving pair','For Q = 3 and R = 10, count points with 3|m| + 10|n| ≤ L − 1 and m odd.',
         'At length 20 the three rows contain 4, 6, 4 admissible points. At length 10 the sole row has 4. Both lengths have 6 lost visits.')
    line(561,153,561,474)
    for cx,L,col,bg in [(291,20,teal,mint),(758,10,blue,pale)]:
        cy=310
        dx=34
        dy=53
        a=round((L-1)*dx/3,3)
        b=round((L-1)*dy/10,3)
        center(cx,171,f'L = {L}',21,navy,700)
        polygon([(cx-a,cy),(cx,cy-b),(cx+a,cy),(cx,cy+b)],bg,col)
        line(cx-a-20,cy,cx+a+20,cy,'#748996',1)
        line(cx,cy-b-15,cx,cy+b+15,'#748996',1)
        center(cx+a+27,cy+5,'m',15,grey)
        center(cx+14,cy-b-8,'n',15,grey)
        total=0
        for j in range(-1,2):
            for i in range(-6,7):
                if 3*abs(i)+10*abs(j)>L-1: continue
                x,y=cx+dx*i,cy-dy*j
                if i%2: dot(x,y,8,col); total+=1
                else:ring(x,y,4,'#9BABAE',1.4)
                if j==0 and i%2:center(x,y+(38 if abs(i)==5 else 25),i,14,ink,500)
        require(L-total==loss(3,10,L)==6)
        center(cx,460,f'{L} − {total} = {L-total} lost',21,col,700)
    finish('Each filled point is one ordered pair. Folding the window to its complement leaves the loss unchanged.')

def curves():
    head(5,'How many visits leave the interval?','Each panel shows one complementary pair modulo 30. The same loss recurs every 30 lengths.',
        'Rows show losses for reflected factors 2, 3 and 5. At length 20 the losses are 10, 6 and 8. Sums over all lengths are 112, 132 and 140.')
    for j,(q,tot,col) in enumerate(((2,112,blue),(3,132,teal),(5,140,gold))):
        y=239+105*j
        vals=[loss(q,30//q,L) for L in range(1,31)]
        require(sum(vals)==tot)
        text(40,y-47,f'{q} × {30//q}',20,col,700)
        text(40,y-22,'Sum  '+str(tot),15,grey,500)
        line(148,y,943,y,rule)
        line(148,y-56,943,y-56,rule,1,'4 4')
        right(142,y-51,'10',14,grey)
        right(142,y+4,'0',14,grey)
        for i,val in enumerate(vals,1):
            x=160+(i-1)*26.5
            if val:
                rect(x-8,round(y-5.6*val,2),16,round(val*5.6,2),navy if i==20 else col,2)
            else:ring(x,y,2.7,col,1.3)
            if i==20:center(x,y-5.6*val-7,val,15,navy,700)
            if j==2 and (i==1 or i%5==0):center(x,y+28,i,15,navy if i==20 else grey,700 if i==20 else 500)
    text(40,477,'Length L',15,navy,600)
    finish('At length 20, the 2-axis loses the most. Over the whole period, the 5-axis loses the most.')

def legendre():
    head(6,'Which mirrors separate the whole window?','The fraction counts complementary divisor pairs with no shared cell in (p, p²].',
         'At p=5 none of four pairs separate the window. At p=13 the count is fifteen of thirty-two. At p=31 the count is 940 of 1024.')
    for x,label in [(41,'p'),(106,'LENGTH'),(235,'FRACTION OF DISJOINT PAIRS')]:
        text(x,164,label,14,grey,700,sp=1)
    right(958,164,'EXACT COUNT',14,grey,700)
    for i,p in enumerate([5,7,11,13,17,19,23,29,31]):
        y=189+34*i
        ps=[q for q in range(3,p+1) if all(q%j!=0 for j in range(2,q))]
        odds=[prod(t) for j in range(len(ps)+1) for t in combinations(ps,j)]
        l=p*p-p
        hits=sum(m>=l for m in odds)
        require(hits==[0,1,4,15,37,92,205,441,940][i])
        col=blue if p==13 else teal
        text(41,y+6,p,17,navy,700)
        right(175,y+6,l,16,ink)
        rect(235,y-9,540,18,'#E5EDEA',4)
        if hits:rect(235,y-9,round(540*hits/len(odds),3),18,col,4)
        else:ring(235,y,4,col,2)
        right(958,y+6,f'{hits} / {len(odds)}',17,col,700)
    finish('The odd divisor must be at least p² − p. At p = 13, the pair 165 × 182 passes the test.')

def parity():
    head(7,'Which signs account for the six losses?','For 6 through 25, each edge records the energy odd under its two endpoint reflections.',
         'The edge weights for pairs 2 and 3, 2 and 5, and 3 and 5 are 2, 3 and 1. Each single-axis loss is twice the sum of its adjacent edge weights.')
    line(552,154,552,470)
    coords={2:(279,194),3:(104,421),5:(454,421)}
    weights={6:2,10:3,15:1}
    for (p,q),color in zip(combinations((2,3,5),2),(blue,teal,violet)):
        x,y=coords[p];u,v=coords[q];w=weights[p*q]
        line(x,y,u,v,color,w*3+2)
        dot((x+u)/2,(y+v)/2,21,color)
        center((x+u)/2,(y+v)/2+7,w,20,'white',700)
    for p,(x,y) in coords.items():
        dot(x,y,31,navy)
        center(x,y+8,p,24,'white',700)
    center(279,344,'Prime axes',17,grey,600)
    text(590,178,'LOST VISITS',14,grey,700,sp=1)
    for idx,p in enumerate((2,3,5)):
        w=[v for k,v in weights.items() if k%p==0]
        val=loss(p,30//p,20)
        require(val==sum(w)*2)
        y=222+62*idx
        rect(586,y-30,362,49,sand if p==3 else '#E9EFEE',6)
        text(604,y+1,f'Flip {p}',17,navy,600)
        text(697,y+1,f'2 × ({w[0]} + {w[1]})',19,ink)
        right(924,y+1,f'= {val}',21,gold if p==3 else navy,700)
    text(590,412,'Even under all flips',17,grey,600)
    text(590,446,'20 − (2 + 3 + 1) = 14',22,navy,700)
    finish('Flipping the 3-axis changes the signs on its two edges. Their weights 2 and 1 give 2 × (2 + 1) = 6.')

def sectors():
    head(8,'A full period shares energy equally','Sum the squared raw counts after projection over lengths 1 through 30. Read across each row.',
         'At conductor 30 all four even mirror parities have energy 24. At conductors 6, 10 and 15 the two allowed parities have energy 2, 6 and 16 respectively.')
    for x,t in zip((112,318,479,640,801,928),('Conductor','All even','Odd at 2, 3','Odd at 2, 5','Odd at 3, 5','Total')):
        center(x,173,t,16,navy,700)
    total=0
    for i,d in enumerate((2,3,5,6,10,15,30)):
        y=203+42*i
        primes=[p for p in (2,3,5) if d%p==0]
        J=prod(p*p-1 for p in primes)
        val=Fraction(J,3*2**len(primes))
        center(112,y+6,d,18,navy,700)
        for x,a in zip((318,479,640,801),(1,6,10,15)):
            if d%a==0:
                bg=teal if d==30 else (mint if i>2 else pale)
                rect(x-75,y-16,150,33,bg,5)
                center(x,y+6,str(val),17,'white' if d==30 else navy,700)
                total+=val
            else:
                center(x,y+6,'—',17,'#93A4A8',400)
        center(928,y+6,str(Fraction(J,6)),17,navy,700)
    require(total==Fraction(899,6))
    finish('At conductor 30 the four shares sum to 96. Across all nonconstant conductors the total is 899 / 6.')

def patterns():
    head(9,'Four word choices, four launch times','Read the word from left to right. Signs describe the next digit of the odd output x = 2u − 1.',
         'The square of AA, AC, CA and CC has launch indices 4, 7, 3 and 0 modulo nine. The orbit starts at u=1, and its fourth value, at time 3, is 7 modulo 9.')
    orbit=[1]
    for _ in range(8):orbit.append((4*orbit[-1]-1)%9)
    require(orbit==[1,3,2,7,0,8,4,6,5])
    seats={}
    for t,u in enumerate(orbit):
        word=''
        for _ in range(2):
            if u%3==2:break
            if u%3==0:word+='A';u=2*u//3
            else:word+='C';u=(4*u-1)//3
        if len(word)==2:seats[word]=t
    require(seats=={'AA':4,'AC':7,'CA':3,'CC':0})
    for x in (132,372):line(x,227,x,394,'#9EB4BC',2)
    for y in (227,394):line(132,y,372,y,'#9EB4BC',2)
    for i,word in enumerate(('AA','AC','CA','CC')):
        x=132+(i%2)*240
        y=227+(i//2)*167
        col,bg=(blue,pale) if word[0]=='A' else (teal,mint)
        rect(x-83,y-48,166,96,bg,9)
        center(x,y-8,word+'    '+('+' if word.count('A')%2==0 else '−'),23,col,700)
        center(x,y+25,f't = {seats[word]}',19,ink,500)
    line(497,154,497,471)
    text(539,178,'THE V ORBIT FROM 1',15,grey,700,sp=1)
    for i,(label,vals) in enumerate([('Time',list(range(9))),('u mod 9',orbit),('Word',[next((w for w in seats if seats[w]==t),'×') for t in range(9)])]):
        y=229+51*i
        text(536,y+6,label,15,navy,600)
        for t,v in enumerate(vals):
            x=623+t*40
            act=next((w[0] for w in seats if seats[w]==t),'')
            col,bg={'A':(blue,pale),'C':(teal,mint),'':(grey,'#EBEFED')}[act]
            rect(x-18,y-19,36,39,bg,5)
            center(x,y+6,v,16,col,700 if act else 400)
    text(539,401,'At time 3, the word CA gives',17,ink,500)
    text(539,443,'43   →   57   →   38',24,teal,700)
    finish('Every edge toggles one letter and reverses the sign. The green face fixes C as the first letter.')

def main():
    for gen in (window,lattice,walk,diamonds,curves,legendre,parity,sectors,patterns): gen()
    require(len(files)==9)
    for name,val in files.items():
        p=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:p.write_text(val,encoding='utf-8')
        require(p.read_text(encoding='utf-8')==val)
    print('PASS | 9 Chapter 2 figures reproduced from the data')
if __name__=='__main__':main()
