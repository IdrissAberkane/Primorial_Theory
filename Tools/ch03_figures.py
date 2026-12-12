"""CH03 mathematical plates. Recompute from integers. No fonts or resources fetched."""
from itertools import groupby
from html import escape
from pathlib import Path
from math import comb, log2
import runpy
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
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="560" viewBox="0 0 1000 560" role="img" aria-labelledby="pt3-%d-title pt3-%d-desc">'%(num,num),
       f'<title id="pt3-{num}-title">{escape(title)}</title>',f'<desc id="pt3-{num}-desc">{escape(desc)}</desc>',
       '<g font-family="Helvetica Neue, Arial, sans-serif">']
    rect(0,0,1000,560,paper)
    text(40,34,'PRIMORIAL THEORY     /     BOOK I',13,teal,700,sp=1.6)
    text(960,34,f'CHAPTER 03      ·      FIG. 3.{index}',13,grey,600,'end',1)
    text(38,80,title,33,navy,700)
    text(40,112,sub,18,grey)
    line(40,133,960,133)
def finish(foot):
    line(40,498,960,498)
    text(40,534,foot,17,navy,600)
    s.extend(['</g>','</svg>'])
    val='\n'.join(s)+'\n'
    ET.fromstring(val)
    files[f'CH03-{num:02}.svg']=val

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
def address(x):
    moves=[]
    while x!=1:
        require(x>1 and x%2==1 and len(moves)<500)
        if x%4==3:x,b=(3*x+1)//2,'A'
        elif x%8==1:x,b=(3*x+1)//4,'C'
        else:x,b=(x-1)//4,'V'
        moves.append(b)
    return ''.join(reversed(moves))

def apply(x,b):
    if b=='V':return 4*x+1
    m={'A':2,'C':4}[b]
    require((m*x-1)%3==0)
    return (m*x-1)//3

def digits(x):return format((x-1)//2,'b') if x>1 else ''
def runs(bits):return len(list(groupby(bits)))
def charge(x):
    w=address(x)
    return len(w)-w.count('V')+1 if w else 0
def label(x,y,t,col=teal):text(x,y,t,14,col,700,sp=1)
def strip(x,y,bits,dx=36,h=42):
    for word,group in groupby(bits):
        n=len(list(group))
        c,bg={'0':(blue,pale),'1':(teal,mint),'2':(gold,sand)}[word]
        rect(x,y,n*dx-3,h,bg,6)
        for k in range(n):center(x+dx*(k+.5)-1.5,y+h/2+7,word,21,c,700)
        x+=n*dx
def pairs():
    ns=range(17,32,2)
    a=[runs(digits(x)) for x in ns]
    b=[charge(x) for x in ns]
    require(a==[2,3,4,3,2,3,2,1] and b==[3,6,1,4,7,41,5,39])
    head(1,'One window, two rankings','The eight odd integers with five binary digits. Each row has its own scale.',
         'For 21, SG dimension is four and ACV dimension is one. For 31 the two dimensions are one and thirty-nine. For 27 they are three and forty-one.')
    label(42,172,'ODD INTEGER',grey)
    label(42,210,'BINARY z',grey)
    for i,x in enumerate(ns):
        X=244+93*i
        if x in (21,31):rect(X-41,143,82,343,'#EDF3F1' if x==21 else '#FCF1E9',8)
        center(X,174,x,24,navy,700)
        center(X,211,digits(x),18,grey)
    for j,(arr,col,base,n) in enumerate([(a,teal,322,4),(b,gold,470,41)]):
        line(198,base,945,base,grey,1.3)
        text(42,base-54,['SG','ACV'][j],25,col,700)
        text(42,base-26,['runs','X count + 1'][j],17,grey)
        right(187,base-78,n,14,grey)
        right(187,base+5,0,14,grey)
        for i,v in enumerate(arr):
            X=244+i*93
            h=v*80/n
            rect(X-20,base-h,40,h,col,2)
            center(X,base-h-7,v,18,col,700)
    finish('At 21 the order is 4 versus 1. At 31 it reverses to 1 versus 39. The ACV maximum here is 41 at 27.')

def atlas():
    head(2,'When two constructions agree','Read in the u coordinate. The two words can reach the same outputs from different inputs.',
         'The S input 1+4s and the VA input 1+3s give 2+8s. S and SS have overlapping image classes but disagree at input one.')
    label(42,169,'VARIABLE STARTS')
    for s0 in range(5):
        cx=376+119*s0
        center(cx,170,'s = '+str(s0),16,grey)
        u,v=1+4*s0,1+3*s0
        require(2*u==(8*v-2)//3)
        for i,(val,c,bg) in enumerate([(u,teal,mint),(v,blue,pale),(2*u,navy,'#E7ECEC')]):
            y=185+i*51
            rect(cx-48,y,96,42,bg,6)
            center(cx,y+29,val,23,c,700)
    for y,t,f,c in [(213,'Input to S','1 + 4s',teal),(264,'Input to VA','1 + 3s',blue),(315,'Output','2 + 8s',navy)]:
        text(42,y,t,19,c,700)
        text(215,y,f,18,c)
    line(40,350,960,350)
    label(42,380,'FIXED START',gold)
    text(42,420,'Start at u = 1',20,navy,600)
    text(42,457,'S and VA agree at the root.',17,grey)
    for i,t in enumerate(['S','VA','SS']):
        x=402+183*i
        col,bg=[(teal,mint),(blue,pale),(gold,sand)][i]
        rect(x-60,390,133,76,bg,8)
        center(x+7,416,t,17,col,600)
        center(x+7,450,'1  →  '+str([2,2,4][i]),22,col,700)
    finish('S and SS can both make 4, yet the root 1 selects two different endpoints for those words.')

def pascal():
    head(3,'One run or a switch at every gap','Each cell counts reduced SG addresses of length m and dimension d. The first letter is S.',
         'The first seven rows of the binomial triangle, with the two edges marked. At length four the counts are one, three, three, one.')
    label(43,164,'LENGTH')
    for m in range(1,8):
        y=193+(m-1)*44
        center(73,y+6,m,17,grey,600)
        for d in range(1,m+1):
            X=350+(d-(m+1)/2)*70
            c,bg=(teal,mint) if d==1 else (gold,sand) if d==m else (navy,'#E7ECEC')
            if m==1:c,bg=navy,pale
            if m==4:rect(X-34,y-20,68,40,navy,6)
            rect(X-32,y-18,64,36,bg,5)
            center(X,y+6,comb(m-1,d-1),18,c,700)
    line(614,165,614,470)
    label(652,183,'LENGTH FOUR',navy)
    for ii,(x,t,c) in enumerate([(31,'SSSS',teal),(21,'SGSG',gold)]):
        y=207+137*ii
        text(653,y+19,'x = '+str(x),21,c,700)
        text(783,y+19,t,18,c,600,sp=2)
        strip(653,y+32,digits(x),53,42)
        text(655,y+102,'d = '+str(runs(digits(x))),18,c,600)
    finish('For m = 4 there are three gaps. Choosing exactly d − 1 of them fixes the entire word.')

def decoder():
    head(4,'Why the first block adds two powers of two','The reduced word VA ends at 3. Restore the root loop C once to read the full blocks.',
         'The uncharged root loop C followed by V accounts for 3 times 5 plus 1 equals 16. The final A accounts for 3 times 3 plus 1 equals 2 times 5.')
    label(42,170,'FORWARD   /   ODD x')
    for x,n in zip([115,344,576,841],[1,1,5,3]):
        ring(x,240,30,navy,2)
        center(x,248,n,24,navy,700)
    for i,(l,r,t,c) in enumerate([(147,312,'C',teal),(376,544,'V',violet),(608,809,'A',blue)]):
        if i==0:
            line(l,240,r,240,c,2,'5 4')
            arrow(r-11,240,r,c)
        else:arrow(l,240,r,c)
        center((l+r)/2,223,t,20,c,700)
    center(230,291,'restored at 1',16,teal,600)
    center(595,291,'charged letters',16,grey,600)
    line(40,313,960,313)
    label(42,343,'BACKWARD   /   FIRST HIT')
    for x,t,note,c,bg in [(42,'3  →  5','3 × 3 + 1  =  2 × 5',blue,pale),(515,'5  →  1','3 × 5 + 1  =  16 × 1',teal,mint)]:
        rect(x,359,442,111,bg,9)
        text(x+21,403,t,24,c,700)
        right(x+411,403,'ν = '+('1' if x==42 else '4'),20,c,700)
        text(x+21,444,note,20,c)
    finish('One X gives two odd steps. The reduced cost e = 3 gives total valuation 3 + 2 = 5.')

def route():
    w=address(27)
    path=[1]
    for b in w:path.append(apply(path[-1],b))
    require((len(w),max(path),path[14],path[46:])==(48,3077,3077,[31,41,27]))
    head(5,'The route to 27 passes through 31','Every action is shown. Height is logarithmic so that doubling always moves up by the same distance.',
         'Both reduced words begin with the same 46 letters. The maximum is 3077 at action 14. The last two letters C and A lead from 31 through 41 to 27.')
    X=lambda i:105+i*17.3
    Y=lambda v:440-22.1*log2(v)
    for power in range(0,13,2):
        y=Y(2**power)
        line(97,y,948,y,rule,1)
        right(82,y+6,str(2**power),14,grey)
    for i in range(0,49,6):center(X(i),470,i,15,grey,500)
    for i in range(48):line(X(i),Y(path[i]),X(i+1),Y(path[i+1]),navy,1.8)
    for i,x in enumerate(path):
        c={'A':blue,'C':teal,'V':violet,'':navy}[w[i-1] if i else '']
        dot(X(i),Y(x),4,c)
    for i,dx,dy in [(0,13,-16),(9,-14,34),(14,0,-15),(19,18,-16),(30,0,28),(42,3,-17),(46,-19,30),(48,6,31)]:
        center(X(i)+dx,Y(path[i])+dy,path[i],16,navy,700)
    for j,(q,c) in enumerate([('A',blue),('C',teal),('V',violet)]):
        dot(590+j*103,409,5,c)
        text(603+j*103,415,q+'  ×  '+str(w.count(q)),16,c,700)
    label(109,158,'x',grey)
    right(941,443-15,'action',13,grey)
    finish('The peak comes at letter 14. The last six steps start at 161 and use A A A A C A.')

def section():
    rows=[[(1,0)]]
    for _ in range(8):
        row=[]
        for x,k in rows[-1]:
            x=apply(x,'V')
            while True:
                require(k<=40)
                row.append((x,k))
                if not x%3:break
                x=apply(x,'A' if x%3==2 else 'C')
                k+=1
        rows.append(row)
    require(sum(map(len,rows))==5374)
    head(6,'How far can eight vertical actions take us?','Every row uses exactly v vertical actions. Bar length measures the greatest horizontal depth.',
         'At seven vertical actions the greatest X count is 34 at 4719. At eight the greatest count is 40 at 27. All nine maxima are attained uniquely.')
    for x,t in [(54,'v'),(124,'MAXIMUM X COUNT'),(688,'WINNER x'),(836,'ROW SIZE')]:label(x,164,t,grey)
    for i,row in enumerate(rows):
        k=max(q for _,q in row)
        vals=[x for x,q in row if q==k]
        require(len(vals)==1)
        y=195+i*34
        col=gold if i==8 else teal
        center(59,y+6,i,17,navy,700)
        line(122,y,639,y,rule,1,'4 4')
        rect(122,y-8,k*11.8,16,col,3)
        text(134+k*11.8,y+6,k,17,col,700)
        right(766,y+6,f'{vals[0]:,}',17,col,600)
        right(911,y+6,f'{len(row):,}',17,grey)
    finish('Only three points reach depth 38 or higher. They are 31 at 38, 41 at 39 and 27 at 40.')
def tails():
    p=(4**5-1)//3
    xs=[p,apply(p,'A'),apply(apply(p,'A'),'A')]
    require(xs==[341,227,151] and [runs(digits(x)) for x in xs]==[8,3,5])
    head(7,'Two more A moves, three fewer binary runs','Start on the vertical ray at 341. Read each binary address in z = (x − 1) / 2.',
         'The SG run count goes from eight through three to five while the ACV dimension increases from one to three. Every path begins at the same root.')
    for x,t in [(48,'WORD'),(210,'ODD x'),(324,'BINARY ADDRESS'),(747,'SG'),(876,'ACV')]:label(x,174,t,grey)
    for i,x in enumerate(xs):
        y=207+i*92
        text(49,y+32,['V⁴','V⁴ A','V⁴ AA'][i],23,blue,700)
        right(263,y+32,x,23,navy,600)
        strip(322,y,digits(x),44,48)
        for cx,n,c,bg in [(761,runs(digits(x)),teal,mint),(895,charge(x),gold,sand)]:
            rect(cx-30,y,60,48,bg,9)
            center(cx,y+32,n,22,c,700)
        if i<2:line(44,y+68,954,y+68)
    text(46,477,'The last two binary ones force both final A actions.',18,ink,500)
    finish('The two endpoints are ordered oppositely by the two dimensions. The construction works for every r ≥ 1.')

def allowance():
    H=runpy.run_path(str(ROOT/'Certificates/ch03_blocks.py'))['H']
    def choices(r):
        for b in range(1,7):
            F=2**b*r-1
            if F%9 in (3,6) and 2*b+H[F//3%81]<=5+H[r%81]:return b
        raise ArithmeticError
    stats=[choices(r) for r in range(243) if r%3]
    counts=[stats.count(b) for b in range(1,7)]
    require(counts==[47,47,27,27,7,7])
    head(8,'A local rule that always continues','Each of the 162 allowed residue classes modulo 243 has a legal move within its allowance.',
         'The chosen costs 1 through 6 have frequencies 47,47,27,27,7,7. From 41 the A move reaches 27 and AV reaches 109. Only 109 permits another immediate horizontal move.')
    label(45,170,'LEAST WORKING EXPONENT',navy)
    for i,(name,count) in enumerate(zip(['A','C','AV','CV','AVV','CVV'],counts)):
        y=211+i*46
        col=blue if i%2==0 else teal
        text(47,y+5,i+1,17,grey)
        text(96,y+5,name,17,col,700)
        rect(156,y-11,5.25*count,21,col,3)
        text(167+5.25*count,y+6,count,17,col,700)
    line(487,160,487,463)
    label(530,170,'ONE HORIZONTAL STEP',navy)
    for x,n,c in [(565,41,navy),(730,27,gold),(899,109,teal)]:
        ring(x,245,34,c)
        center(x,253,n,22,c,700)
    for x,n,c in [(602,'A',blue),(767,'V',violet)]:
        arrow(x,245,x+88,c)
        center(x+44,228,n,18,c,700)
    text(534,329,'A stops at a multiple of 3.',19,gold,600)
    text(534,364,'AV leaves the next X available.',19,teal,600)
    rect(530,395,410,62,'#E7ECEC',7)
    center(735,432,'2 × 3 + H(109) = 8 ≤ 5 + H(41) = 11',18,navy,600)
    finish('Odd exponents begin with A. Even exponents begin with C. At most two V actions follow each X.')

def gaps():
    head(9,'The dimension gap grows in either direction','The left panel counts exact dimensions. On the right even the full SG length lies below the blue line.',
         'On the pure V ray SG grows as two t while ACV stays at one. From 31, ACV grows as 39 plus n and the binary length is below 8 plus (5/2 minus log base two of 3) times n.')
    for a,title,xt,xmax,ymax in [(87,'On the initial V ray','t',10,20),(583,'On the path from 31','n',100,150)]:
        label(a-16,166,title.upper(),navy)
        X=lambda u:a+341*u/xmax
        Y=lambda v:413-v*210/ymax
        for v in ([0,5,10,15,20] if a==87 else [0,50,100,150]):
            y=Y(v)
            line(a,y,X(xmax),y,rule)
            right(a-11,y+5,v,15,grey)
        for v in ([1,4,7,10] if a==87 else [0,25,50,75,100]):
            center(X(v),439,v,15,grey)
        text(X(xmax)+25,438,xt,17,navy,600)
        if a==87:
            for i in range(1,11):
                require(charge((4**(i+1)-1)//3)==1)
                for q,c in [(2*i,teal),(1,gold)]:
                    if i>1:line(X(i-1),Y(2*(i-1) if c==teal else 1),X(i),Y(q),c,2)
                    dot(X(i),Y(q),4,c)
            text(a+5,241,'SG = 2t',18,teal,700)
            right(X(xmax)-10,387,'ACV = 1',18,gold,700)
            text(89,475,'Gap = 2t − 1',18,navy,600)
        else:
            c0=2.5-log2(3)
            for n in range(101):
                if n%10==0:line(X(n),Y(n+39),X(n),Y(8+c0*n),'#E8C8B2',2)
            line(a,Y(39),X(100),Y(139),gold,3)
            line(a,Y(8),X(100),Y(8+100*c0),blue,3)
            text(a+1,235,'ACV = n + 39',17,gold,700)
            right(X(xmax)-4,377,'SG length bound',17,blue,700)
            text(a,475,'Gap > 31 + n log₂(3 / √8)',18,navy,600)
    line(504,159,504,473)
    finish('All points used in these comparisons have finite reduced addresses from 1 in both arithmetics.')

def clocks():
    head(10,'One exponent forces both suffixes','At four digits, the two return periods are 27 and 2. Their joint period is 54.',
         'The ternary target occurs at j equal to 10 or 37 over the common period. The binary target occurs at odd j. Their simultaneous solution is j equal to 37 and E equal to 74.')
    label(43,170,'j FROM 1 TO 54',grey)
    for j in range(1,55):
        x=196+13.8*(j-1)
        if j in (1,10,19,28,37,46,54):center(x,172,j,15,navy,600)
        a=(pow(4,j,81)-1)%81==30
        b=(pow(9,j,16)-1)%16==8
        require(a==(j%27==10) and b==(j%2==1))
        if a and b:rect(x-9,184,18,99,sand,4)
        for y,match,c in [(210,a,teal),(257,b,blue)]:
            dot(x,y,5.2 if match else 2.6,c if match else rule)
        if a and b:
            for y,c in [(210,teal),(257,blue)]:
                ring(x,y,7.3,gold,1.3)
                dot(x,y,4.6,c)
    text(42,216,'j ≡ 10 mod 27',17,teal,600)
    text(42,263,'j ≡ 1 mod 2',17,blue,600)
    line(42,302,956,302)
    for x,q,t,c,bits in [(46,'TERNARY SUFFIX','4³⁷ − 1 mod 81',teal,'1010'),(650,'BINARY SUFFIX','9³⁷ − 1 mod 16',blue,'1000')]:
        label(x,342,q,c)
        text(x,380,t,20,navy,500)
        strip(x,398,bits,51,50)
    rect(345,332,236,117,sand,10)
    center(463,378,'j = 37',24,gold,700)
    center(463,418,'E = 2j = 74',23,gold,600)
    finish('In u the two inputs are powers of 3 and 2. Exactly 74 legal A actions carry 3⁷⁴ to 2⁷⁴.')

def budget():
    data=runpy.run_path(str(ROOT/'Certificates/ch03_blocks.py'))
    row=[None,(0,0),(0,0)]
    for _ in range(9):row=data['next_level'](row)
    counts=[sum(q is not None and q[0]==v for q in row) for v in range(9,24)]
    require(tuple(counts)==data['HIST9'] and sum(counts)==39366)
    head(11,'The cost of nine horizontal moves','Every unit class modulo 59,049 contributes once at its minimum total exponent.',
         'There are 39,366 starting classes. The mode is 18 with 7,780 starts. Exactly nine classes require the largest minimum of 23.')
    for y in range(0,8001,2000):
        Y=433-0.030*y
        line(95,Y,953,Y,rule)
        right(87,Y+5,f'{y:,}',14,grey)
    for i,c in enumerate(counts):
        X=128+56.6*i
        h=c*0.030
        col=gold if i==14 else teal
        rect(X-17,433-h,34,h,col,1)
        if h<1.6:dot(X,433-h,2,col)
        center(X,425-h,f'{c:,}',14,col,600)
        center(X,457,i+9,15,ink,600)
    label(97,161,'NUMBER OF STARTING CLASSES',grey)
    center(520,483,'Total exponent',15,grey,600)
    finish('Nine classes need 23. This still gives a growth factor below 512 for every group of nine moves.')

def main():
    for gen in (pairs,atlas,pascal,decoder,route,section,tails,allowance,gaps,clocks,budget):gen()
    require(len(files)==11)
    for name,val in files.items():
        p=ROOT/'Figures'/'Original'/name
        if '--write' in sys.argv:p.write_text(val,encoding='utf-8')
        require(p.read_text(encoding='utf-8')==val)
    print('PASS | 11 Chapter 3 figures reproduced from the data')
if __name__=='__main__':main()
