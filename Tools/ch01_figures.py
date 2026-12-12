"""CH01 mathematical plates. Recompute from integers. No fonts or resources fetched."""
from collections import Counter
from html import escape
from pathlib import Path
from math import log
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
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="pt1-%d-title pt1-%d-desc">'%(num,num),
       f'<title id="pt1-{num}-title">{escape(title)}</title>',f'<desc id="pt1-{num}-desc">{escape(desc)}</desc>',
       '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0,0,1000,560,paper)
    text(40,34,'PRIMORIAL THEORY     /     BOOK I',13,teal,700,sp=1.6)
    text(960,34,f'CHAPTER 01      ·      FIG. 1.{index}',13,grey,600,'end',1)
    text(38,80,title,33,navy,700)
    text(40,112,sub,18,grey)
    line(40,133,960,133)
def finish(foot):
    line(40,498,960,498)
    text(40,534,foot,17,navy,600)
    s.extend(['</g>','</svg>'])
    val='\n'.join(s)+'\n'
    ET.fromstring(val)
    files[f'CH01-{num:02}.svg']=val
def counts(ds,q):
    c=Counter(n%q for n in ds)
    return [c[i] for i in range(q)]
def energy(c):
    return Fraction(len(c)*sum(x*x for x in c),sum(c)**2)-1
def square():
    head(1,'Four views of one Legendre window','The 20 integers from 6 through 25, observed modulo 5, 10, 15 and 30.',
         'The four scaled energies are 0, 0, 50 and 200. The joint contribution is (200 minus 50) divided by 400, or three eighths.')
    for x1,y1,x2,y2 in [(320,208,182,285),(320,208,458,285),(182,326,320,403),(458,326,320,403)]:
        line(x1,y1,x2,y2,'#9EB4BC',2)
    for x,y,v in [(210,236,'× 2'),(430,236,'× 3'),(210,383,'× 3'),(430,383,'× 2')]:
        center(x,y,v,16,grey,600)
    values=[]
    for q,x,y,t,c in [(5,320,181,teal,mint),(10,169,304,teal,mint),(15,471,304,blue,pale),(30,320,430,gold,sand)]:
        ns=counts(range(6,26),q)
        value=400*energy(ns)
        values.append(value)
        rect(x-123,y-36,246,74,c,8)
        text(x-106,y-9,'mod '+str(q),18,t,700)
        text(x+106,y-9,'B = '+str(value),17,t,600,'end')
        dx=212/q
        for i,v in enumerate(ns):
            rect(x-106+i*dx,y+24-max(v*6,2),dx-2,max(v*6,2),t if v else '#CEB49D',1)
    require(values==[0,0,50,200])
    line(640,158,640,464)
    text(675,184,'Residue counts',20,navy,700)
    for i,(m,lab) in enumerate([(5,'5 classes with 4 visits'),(10,'10 classes with 2 visits'),(15,'5 doubles and 10 singles'),(30,'20 singles and 10 empty')]):
        y=221+33*i
        text(675,y,str(m),17,grey,600)
        text(719,y,lab,17,ink)
    line(675,343,953,343)
    text(675,379,'MIXED ENERGY',13,gold,700,sp=1.1)
    text(675,416,'(200 − 50) / 400',23,navy,500)
    text(675,460,'= 3/8',35,gold,700)
    finish('B is Fourier energy multiplied by 20². Reading the two extra digits together reveals the mixed term.')
def fibres():
    head(2,'One parent, two kinds of refinement','Take the integers 0 through 6. Each dot counts one visit. The numbers above the dots are residue labels.',
         'At modulus three the three counts are 3, 2, 2. At modulus six only the first parent splits unevenly. At modulus nine the second and third do.')
    for cx,v in [(204,'MOD 6   ·   ADD 2'),(500,'MOD 3'),(792,'MOD 9   ·   DEEPEN 3')]:
        center(cx,174,v,16,grey,700)
    for a in range(3):
        col,bg=palette[a]
        y=236+a*98
        ns=[n for n in range(7) if n%3==a]
        rect(429,y-34,142,68,bg,9)
        center(500,y-7,f'{a} mod 3',18,col,700)
        for i in range(len(ns)):dot(500+(i-(len(ns)-1)/2)*20,y+15,6,col)
        line(307,y,429,y,rule,2)
        line(571,y,636,y,rule,2)
        for r,cx in [(2,204),(3,792)]:
            for j in range(r):
                x=cx+(j-(r-1)/2)*106
                n=a+3*j
                rect(x-47,y-34,94,68,'#F1F4F2',6)
                center(x,y-5,n,19,col,600)
                z=sum(u%(3*r)==n for u in ns)
                for i in range(z):dot(x+(i-(z-1)/2)*19,y+15,6,col)
                if z==0:center(x,y+21,'empty',13,grey)
    finish('The class 2 mod 3 contains 2 and 5. At resolution 9 the third possible lift, 8, gets no visit.')
def modes():
    head(3,'Old frequencies and new frequencies','Five observations, 0 through 4. Refining modulo 2 to modulo 4 separates the two odd frequencies.',
         'Two even cells get 2 and 1 visits. Two odd cells get 1 each. The mode zero is constant. The squared coefficients at one, two and three are one twenty-fifth each.')
    text(43,179,'Count split',21,navy,700)
    for a,cc in enumerate([(teal,mint),(blue,pale)]):
        col,bg=cc
        yc=254+134*a
        rect(43,yc-33,145,66,bg,6)
        center(115,yc-6,'Even' if a==0 else 'Odd',18,col,600)
        center(115,yc+18,str(counts(range(5),2)[a])+' visits',15,col)
        for j in range(2):
            z=a+2*j
            y=yc+(2*j-1)*26
            line(188,yc,233,y,col,1.8)
            text(247,y+6,f'{z} mod 4',17,ink,500)
            for i in range(counts(range(5),4)[z]):dot(355+i*24,y,8,col)
    line(440,163,440,466)
    text(480,179,'Squared Fourier coefficients',21,navy,700)
    for i,n in enumerate([25,1,1,1]):
        c,b=(teal,mint) if i%2==0 else (gold,sand)
        x=530+117*i
        rect(x-47,211,94,189,b,7)
        center(x,246,'k = '+str(i),18,c,700)
        center(x,305,f'{n}/25',23,navy,600)
        center(x,370,['constant','new','old','new'][i],16,c,600)
    text(480,447,'Energy gain     1/25 + 1/25 = 2/25',21,gold,600)
    finish('The old nonconstant frequency survives at k = 2. The odd frequencies measure the uneven split.')
def boxes():
    head(4,'When two directions fill a quotient','Each box has six parameter pairs, with i = 0, 1, 2 and j = 0, 1. Both are observed modulo 6.',
         'For i plus two j, two is visited twice and five is absent. For two i plus three j all six cells appear once. The repeated value is marked twice.')
    line(500,162,500,469)
    for ix,(b,c) in enumerate([(1,2),(2,3)]):
        x=48+482*ix
        text(x,184,['i + 2j','2i + 3j'][ix],23,navy,700)
        rows=[[(b*i+c*j)%6 for i in range(3)] for j in range(2)]
        flat=sum(rows,[])
        for i in range(3):center(x+130+102*i,223,'i = '+str(i),15,grey,500)
        for j,row in enumerate(rows):
            text(x,272+63*j,'j = '+str(j),16,grey,500)
            for i,n in enumerate(row):
                col,bg=(gold,sand) if flat.count(n)>1 else [(blue,pale),(teal,mint)][ix]
                rect(x+85+102*i,236+63*j,90,54,bg,5)
                center(x+130+102*i,272+63*j,n,23,col,700)
        text(x,399,'Visits',16,grey,500)
        for k,num in enumerate(counts(flat,6)):
            center(x+110+k*52,400,num,19,gold if num!=1 else navy,700)
            center(x+110+k*52,426,k,14,grey)
        text(x,426,'Residue',14,grey)
        text(x,469,'Fourier energy   '+str(energy(counts(flat,6))),18,[gold,teal][ix],600)
    finish('Translation by one horizontal step cancels interior visits. The two vertical faces carry the signed error.')
def contrast():
    head(5,'What survives both projections?','In each class modulo 5, the four visits have quotient indices t = 0, 1, 2, 3. Read t modulo 2 and 3.',
         'The two rows are 1 0 1 and 1 1 0, whose differences are 0 minus 1 plus 1. Pairwise contrasts are 1, minus 1 and minus 2. The sum of squares is 6.')
    table=[[sum(t%2==i and t%3==j for t in range(4)) for j in range(3)] for i in range(2)]
    dif=[u-v for u,v in zip(*table)]
    text(40,179,'One parent table',21,navy,700)
    for j in range(3):
        x=214+j*88
        center(x,223,str(j)+' mod 3',15,grey,500)
        for i in range(2):
            y=272+74*i
            if j==0:text(42,y+6,str(i)+' mod 2',16,grey,500)
            rect(x-39,y-31,78,62,[mint,pale][i],7)
            center(x,y+8,table[i][j],23,[teal,blue][i],700)
        center(x,434,('+' if dif[j]>0 else '')+str(dif[j]).replace('-','−'),23,navy,600)
    line(41,395,430,395)
    text(41,433,'Difference',16,navy,600)
    line(487,162,487,462)
    text(527,179,'Choose two columns',21,navy,700)
    for i,(j,k) in enumerate([(0,1),(0,2),(1,2)]):
        y=244+i*68
        v=dif[j]-dif[k]
        text(528,y,f'{j} and {k}',17,grey,600)
        text(633,y,('0 − (−1) = 1','0 − 1 = −1','−1 − 1 = −2')[i],18,ink,500)
        for h in range(v**2):rect(777+32*h,y-20,25,25,gold,3)
        text(951,y,v*v,19,gold,700,'end')
    line(527,403,955,403)
    text(527,446,'Sum of squares',18,navy,600)
    text(951,446,'1 + 1 + 4 = 6',22,gold,700,'end')
    finish('Each of the five parents contributes 6. The mixed Fourier energy is 5 × (5 × 6) / 20² = 3/8.')
def curves():
    head(6,'When do the two interactions vanish?','Observe 0 through L − 1 at the four resolutions 5, 10, 15 and 30. A ring marks an exact zero.',
         'Energy scaled by L squared vanishes at 30 and 60. Information scaled by L vanishes at 1 through 5, 30 and 60. The Legendre length 20 is highlighted.')
    def vals(L):
        def B(d):return L%d*(d-L%d)
        def A(d):return sum(n*log(n) for n in counts(range(L),d) if n)
        return B(30)+B(5)-B(10)-B(15),A(30)+A(5)-A(10)-A(15)
    pts=[vals(n) for n in range(1,61)]
    xs=lambda n:213+(n-1)*12.2
    for i,(col,M,base) in enumerate([(teal,200,292),(violet,10,453)]):
        text(40,base-80,['Mixed energy','Information'][i],18,navy,700)
        text(40,base-55,['scaled by L²','scaled by L'][i],16,grey,500)
        for t in (0,M//2,M):
            y=base-t*110/M
            line(205,y,941,y,rule,1)
            text(196,y+5,t,14,grey,500,'end')
        line(xs(20),base-120,xs(20),base+5,gold,1.5,'4 4')
        prev=None
        for n,v in enumerate(pts,1):
            zero=n%30==0 or i==1 and n<=5
            require((abs(v[i])<1e-10)==zero)
            x=xs(n)
            y=base-v[i]*110/M
            if prev is not None: line(*prev,x,y,col,1.8)
            prev=x,y
        for n,v in enumerate(pts,1):
            x=xs(n)
            y=base-v[i]*110/M
            z=abs(v[i])<1e-10
            dot(x,y,5.6 if z or n==20 else 2.8,gold if n==20 else col)
            if z:dot(x,y,3.2,paper)
            if i==1 and (n in (1,5) or n%5==0):center(x,479,n,14,gold if n==20 else grey)
    center(xs(20),161,'L = 20',15,gold,600)
    text(40,479,'Length L',14,grey,600)
    finish('At lengths 1 to 5 the parent already identifies the observation. Only a full period removes both effects.')
def transport():
    head(7,'The AC word carries a free integer','First apply A, then C. Input 6 + 9t maps to output 5 + 8t, with the same residual index t.',
         'At residue resolution three the three legal classes 6, 15, 24 modulo 27 correspond to 5, 13, 21 modulo 24. Both sides retain the same labels.')
    for x,label in [(155,'INPUT  /  MOD 27'),(500,'RESIDUAL INDEX'),(845,'OUTPUT  /  MOD 24')]:
        center(x,180,label,15,grey,700)
    for t,(col,bg) in enumerate(palette):
        x=6+9*t
        y=(8*x-3)//9
        require(y==5+8*t)
        cy=237+t*83
        for xpos,z in [(155,x),(845,y)]:
            rect(xpos-74,cy-30,148,60,bg,8)
            center(xpos,cy+8,z,24,col,700)
        line(229,cy,464,cy,col,2)
        line(536,cy,771,cy,col,2)
        s.append(f'<path d="M759 {cy-6} l12 6 -12 6" fill="none" stroke="{col}" stroke-width="2"/>')
        dot(500,cy,29,col)
        center(500,cy+7,t,20,'#ffffff',700)
    center(155,469,'Cell mass  1/27',17,grey,500)
    center(500,469,'Haar ratio  9/8',18,navy,700)
    center(845,469,'Cell mass  1/24',17,grey,500)
    finish('In each strip the conditional masses are 1/3. The ambient cell masses change by a factor of 9/8.')
def clock():
    head(8,'The first legal AC launch occurs at time 7','Start at u = 1. Each tick replaces u by 4u − 1. AC is legal exactly on the class 6 modulo 9.',
         'One nine-tick period visits 1,3,2,7,0,8,4,6,5 modulo 9. Times 7,16,25 have three different output digits 1,2,0.')
    vals=[1]
    for _ in range(26):vals.append(4*vals[-1]-1)
    for i,x in enumerate(vals[:9]):
        cx=214+85*i
        center(cx,179,i,16,grey,600)
        rect(cx-36,197,72,48,sand if x%9==6 else '#E9EFEE',6)
        center(cx,229,x%9,23,gold if x%9==6 else ink,700)
    text(43,179,'Time',16,grey,600)
    text(43,229,'Input mod 9',16,navy,600)
    line(40,275,960,275)
    for j,(col,bg) in enumerate(palette):
        t=7+9*j
        x=vals[t]
        y=(8*x-3)//9
        require(x%9==6 and y%3==(j+1)%3)
        cx=190+310*j
        center(cx,321,f't = {t}',20,col,700)
        center(cx,362,f'Input mod 27      {x%27}',17,ink)
        rect(cx-116,384,232,64,bg,7)
        center(cx,424,f'Output mod 3      {y%3}',19,col,700)
    finish('Every nine ticks give one legal launch. Every three consecutive legal launches give all three trits.')
def tree():
    head(9,'Four legal words among nine input cells','With no V waits, each surviving input class keeps two of its three lifts. The blue and green labels are actions.',
         'A accepts 0 modulo 3 and C accepts 1. At depth two AA, AC, CC and CA accept 0, 6, 1 and 7 respectively. The word AC has code 13.')
    for a,(col,bg) in enumerate([(blue,pale),(teal,mint),(gold,sand)]):
        cx=186+314*a
        rect(cx-110,163,220,57,bg,7)
        center(cx,198,[f'{a} mod 3   ·   A',f'{a} mod 3   ·   C','2 mod 3   ·   blocked'][a],18,col,700)
        for j in range(3):
            x=cx+88*(j-1)
            n=a+3*j
            line(cx,220,x,269,rule,1.8)
            if a==2:word=''
            else:
                y=2*n//3 if a==0 else (4*n-1)//3
                word=('A' if a==0 else 'C')+('A' if y%3==0 else 'C') if y%3!=2 else ''
            require(word=={0:'AA',1:'CC',6:'AC',7:'CA'}.get(n,''))
            rect(x-38,269,76,88,navy if word=='AC' else (bg if word else '#EBEFED'),6)
            center(x,300,n,20,'white' if word=='AC' else ink,600)
            center(x,334,word or '×',20,'white' if word=='AC' else col if word else grey,700)
    line(40,390,960,390)
    text(41,436,'Code 13',22,navy,700)
    text(41,468,'8 + 5',17,grey)
    for i,(v,u) in enumerate([('5 mod 8','read C'),('0 mod 2','read A'),('AC','reverse the list')]):
        x=307+248*i
        if i:line(x-154,432,x-91,432,rule,2)
        center(x,436,v,21,teal if i==0 else blue if i==1 else navy,700)
        center(x,468,u,17,grey)
    finish('The lower cells give residues modulo 9. Crosses mark failed continuations. The decoder reads from the end.')
def main():
    for gen in (square,fibres,modes,boxes,contrast,curves,transport,clock,tree):gen()
    require(len(files)==9)
    for name,val in files.items():
        p=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:p.write_text(val,encoding='utf-8')
        require(p.read_text(encoding='utf-8')==val)
    print('PASS | 9 chapter figures reproduced from the data')
if __name__=='__main__':main()
