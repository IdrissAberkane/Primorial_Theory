"""Reproduce the two fixed-height rows and the finite-window comparisons."""
from fractions import Fraction as F
import sys
from ch07_plate import head, finish, verify
from ch04_geometry import (paper,navy,ink,grey,rule,teal,mint,gold,sand,blue,pale,
                           violet,lilac,line,rect,text,center,right,label,dot,
                           arrow,ROOT,require)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch07_exchange import row,survival

def exchange():
    head(3,'One clock can disappear at fixed cost',
         'Start at u = 3. Move 3j of the 42 vertical steps before the letter Mu/3. Each entry is an output modulo 15.',
         'The row M = 2 gives a permutation. For M = 8 all outputs are 1 modulo 5. Their three residues modulo 3 still cycle.')
    label(42,172,'WAIT INDEX  j',grey)
    for j in range(15):
        center(224+50*j,173,j,17,grey)
    for i,(M,col,bg) in enumerate([(2,teal,mint),(8,violet,lilac)]):
        y=224+i*108
        ys=[n%15 for n in row(16,M,3,0,42,3)]
        require(len(set(ys))==[15,3][i])
        text(41,y+4,f'M = {M}',24,col,700)
        text(41,y+32,'c = −1' if i==0 else 'c = 5',17,grey,500)
        for j,r in enumerate(ys):
            x=224+50*j
            chosen=r%5==1
            rect(x-22,y-25,44,51,col if chosen else bg,6)
            center(x,y+9,r,23,paper if chosen else col,700)
            if chosen: dot(x,y+37,3,col)
    line(40,393,960,393)
    label(43,425,'REFERENCE CLASS',grey)
    text(43,461,'Dots mark 1 modulo 5.',18,ink,500)
    for i,(a,b,c) in enumerate([('M = 2','15 different phases',teal),('M = 8','3 different phases',violet)]):
        x=392+308*i
        label(x,425,a,c)
        text(x,461,b,22,c,700)
    finish('In the lower row, moving the letter changes the trit but preserves the entire residue modulo five.')

def window():
    head(8,'Five inputs through a two-bit partition',
         'Use u = 1 to 5 and retain the root loop. Entries are transported masses in eighths, before normalization.',
         'The first row AA and the second row CA are empty. Group CA with VA to read carrier class 2. '
         'Total mass is 28 eighths. Total variation falls from 43/84 to 3/7 on projection.')
    paths=['AA','CA','VA','C','V']
    lab=[]
    group=[[0]*3 for _ in range(4)]
    for w in paths:
        vals=[]
        M=D=1
        offset=0
        for c in w:
            b,d,q={'A':(2,0,3),'C':(4,1,3),'V':(4,1,1)}[c]
            M,offset,D=b*M,b*offset+D*d,q*D
        for u in range(1,6):
            y=u
            for c in w:
                b,d,q={'A':(2,0,3),'C':(4,1,3),'V':(4,1,1)}[c]
                y,a=divmod(b*y-d,q)
                if a:break
            else: vals.append(y)
        r=(-offset*pow(D,-1,4))%4
        require(all(y%4==r for y in vals))
        rowmass=[sum(y%3==j for y in vals)*(8*D//M) for j in range(3)]
        group[r]=[a+b for a,b in zip(group[r],rowmass)]
        lab.append((w,r,M,rowmass))
    require(group==[[0,0,0],[0,6,6],[0,3,3],[4,4,2]])
    total=sum(map(sum,group))
    tv1=sum(abs(F(c,total)-F(1,3*M)) for _,_,M,ms in lab for c in ms)/2
    tv2=sum(abs(F(c,total)-F(1,12)) for ms in group for c in ms)/2
    require((total,tv1,tv2)==(28,F(43,84),F(3,7)))
    label(42,165,'BY SUFFIX')
    label(561,165,'BY BINARY CELL')
    text(42,200,'Word',16,grey,600)
    text(118,200,'Cell',16,grey,600)
    text(562,200,'Cell',16,grey,600)
    for left in [219,713]:
        for j in range(3):center(left+83*j,200,'u ≡ '+str(j),16,grey,600)
    line(491,154,491,470)
    def entries(left,y,ms):
        for j,n in enumerate(ms):
            x=left+83*j
            col,bg=(teal,mint) if left==219 else (blue,pale)
            if n==0:col,bg=grey,'#EEF1F2'
            rect(x-39,y-18,78,36,bg,5)
            if n:rect(x-39,y+14,13*n,4,col,1)
            center(x,y+6,n,19,col,700)
    for i,(w,r,m,ms) in enumerate(lab):
        y=231+i*41
        col=violet if r==2 else navy
        text(42,y+6,w,19,col,700)
        center(133,y+6,r,18,col,600)
        entries(219,y,ms)
    for i,ms in enumerate(group):
        y=236+50*i
        text(568,y+6,i,19,violet if i==2 else navy,700)
        entries(713,y,ms)
    text(602,342,'CA + VA',15,violet,600)
    line(155,255,162,255,violet,2)
    line(162,255,162,289,violet,2)
    line(155,289,162,289,violet,2)
    text(42,464,'Labelled TV = 43/84',21,teal,700)
    text(559,464,'Grouped TV = 3/7',21,blue,700)
    finish('The transported mass totals 28 eighths, or 7/2. Grouping by the two requested bits merges CA and VA.')

def transition():
    head(9,'Where the window starts to cover most cells',
         'The curves count the fraction of carrier cells with more than h zero decisions, where h = floor(log₃(L/Q)).',
         'The threshold occurs at half the carrier precision m. The three binomial tails use the horizontal scale h divided by m.')
    X=lambda x:round(90+578*x,2)
    Y=lambda p:round(432-259*float(p),2)
    for j in range(5):
        h=j/4
        line(X(0),Y(h),X(1),Y(h))
        right(76,Y(h)+5,str(25*j)+'%',14,grey)
        line(X(h),Y(0),X(h),Y(1),grey if j==2 else rule,1,'4 4' if j==2 else '')
        center(X(h),458,['0','¼','½','¾','1'][j],17,navy,600)
    label(90,158,'HIGH FRACTION')
    center(380,483,'Budget per bit   h / m',15,grey,600)
    label(721,170,'AT HALF PRECISION',grey)
    for i,(m,c) in enumerate([(16,gold),(64,blue),(256,teal)]):
        tail=[survival(m,h) for h in range(m+1)]
        for h in range(m):
            x0,x1=X(h/m),X((h+1)/m)
            y0,y1=Y(tail[h]),Y(tail[h+1])
            line(x0,y0,x1,y0,c,2.4)
            line(x1,y0,x1,y1,c,2.4)
        y=212+90*i
        line(722,y-6,753,y-6,c,4)
        text(766,y,'m = '+str(m),17,navy,600)
        text(720,y+32,'%.3f%%'%(100*float(tail[m//2])),25,c,700)
    finish('These are exact binomial counts. Equation (29) states when the same transition governs joint discrepancy.')

if __name__=='__main__':
    exchange()
    window()
    transition()
    verify()
    print('PASS | 3 Chapter 7 plates, fixed budget, five-input mass and binomial tails')
