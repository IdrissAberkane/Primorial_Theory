"""Generate Chapter 8 height and final-band plates from the exact integer checks."""
from fractions import Fraction
import sys
from ch08_plate import head, finish, verify
from ch04_geometry import (ROOT, paper, navy, ink, grey, rule, teal, mint, gold,
                           blue, pale, violet, line, rect, text, center, right,
                           label, dot, require)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch08_heights import small_band, exchange_rows

def tenths(x):
    n=round(x*1000)
    return f'{n//10}.{n%10}%'

def correction():
    head(7,'How much height did the path to 51 lose?',
         'The six X launches are sorted by size. Each step retains a fraction (Z − 1) / Z of the ideal multiplier.',
         'The sorted launch coordinates Z are 16, 34, 40, 52, 88 and 232. Their combined '
         'correction is 56133 over 65536. The ninth power exceeds the telescoping bound 2 over 29.')
    x,k,v,w,path=small_band(6,7)[5]
    require((x,k,v)==(51,6,4))
    data=sorted((u,c,3*u+1) for u,c in zip(path,w) if c!='V')
    require([z for _,_,z in data]==[16,34,40,52,88,232])
    label(41,163,'X LAUNCHES')
    label(362,163,'NINTH POWER OF RETAINED SHARE')
    for x0,t in ((56,'j'),(110,'x'),(165,'X'),(225,'Z'),(301,'9j + 4')):
        center(x0,196,t,17,grey,600)
    rect(363,183,17,13,teal,2)
    text(387,196,'Actual',16,ink,500)
    line(468,182,468,197,violet,3)
    text(478,196,'Lower bound',16,ink,500)
    right(740,196,'0 to 100%',15,grey,500)
    r=Fraction(1)
    for j,(u,c,z) in enumerate(data,1):
        y=189+j*43
        r*=Fraction(z-1,z)
        lb=Fraction(4,9*j+4)
        require(r**9>=lb)
        rect(40,y-17,295,35,pale if c=='A' else mint,5)
        for x0,t,col in ((56,j,grey),(110,u,ink),(165,c,blue if c=='A' else teal),
                         (225,z,navy),(301,9*j+4,grey)):
            center(x0,y+6,t,18,col,700)
        rect(363,y-12,304,24,'#E8EDEC',4)
        rect(363,y-12,round(30400*r**9)/100,24,teal,4)
        x0=363+round(30400*lb)/100
        line(x0,y-16,x0,y+16,paper,6)
        line(x0,y-16,x0,y+16,violet,3)
        right(741,y+6,tenths(r**9),17,teal,700)
    require(r==Fraction(56133,65536))
    line(761,152,761,477)
    label(784,170,'FINAL SHARE')
    text(784,208,'56,133 / 65,536',22,navy,700)
    text(784,238,'of the ideal Z',17,ink)
    line(784,258,958,258)
    label(784,286,'NINTH POWER',teal)
    text(784,323,tenths(r**9),29,teal,700)
    text(784,350,'observed',17,grey,500)
    text(784,399,'2 / 29',29,violet,700)
    text(784,426,'guaranteed',17,grey,500)
    text(784,454,'for six launches',17,grey,500)
    finish('The product retains '+tenths(r)+' of Z. Only the factors are reordered. The arithmetic path is unchanged.')

def band():
    head(8,'A binary band admits returns from above',
         'Left, the reduced path to 51. Right, an exact nine-phase row obtained by moving a single A.',
         'In the six-bit band with at most seven X actions, eight odd endpoints occur. '
         'The path to 51 crosses the upper cutoff at 77. In the 52-bit band with exactly one X, '
         'nine legal waits cover all odd-coordinate residues modulo nine once.')
    rows=small_band(6,7)
    x,k,v,w,path=rows[5]
    require(w=='VAVCAAVAVA' and [r[0] for r in rows if max(r[-1])>=64]==[51])
    label(41,165,'SIX BITS    /    AT MOST SEVEN X')
    text(42,193,'Odd endpoint x',16,grey,500)
    y=lambda a: 390-2.2*a
    rect(79,y(64),484,y(32)-y(64),mint,3)
    for val in (0,32,64):
        line(79,y(val),563,y(val),rule,1)
        right(69,y(val)+6,val,16,grey)
    for j in range(len(path)-1):
        line(91+46*j,y(path[j]),91+46*(j+1),y(path[j+1]),gold if j>=8 else blue,2.4)
    for j,a in enumerate(path):
        col=gold if a>=64 else teal if a>=32 else blue
        x0=91+46*j
        dot(x0,y(a),5,col)
        center(x0+7 if a==19 else x0,y(a)+21 if a==19 else y(a)-11,a,16,col,700)
        if j:
            center(x0-23,413,w[j-1],15,grey,600)
    for j,(a,*_) in enumerate(rows):
        x0=42+66*j
        rect(x0,437,59,39,gold if a==51 else mint,5)
        center(x0+29,463,a,20,paper if a==51 else teal,700)
    line(590,151,590,477)
    label(616,165,'52 BITS    /    ONE X')
    text(616,193,'26 V steps, split around A',17,ink,500)
    data=list(exchange_rows(52,1))
    require(len(data)==1)
    c,v,waits,hits=data[0]
    require((c,v,waits)==(0,26,()) and sorted(x%9 for _,x in hits)==list(range(9)))
    for j,t in enumerate(('Before A','After A','x mod 9')):
        center(665+j*116,230,t,16,grey,600)
    for j,(i,x) in enumerate(hits):
        y0=253+26*j
        rect(615,y0-14,214,24,pale if j%2==0 else '#F0F3F4',3)
        rect(843,y0-14,108,24,teal,3)
        for h,a in enumerate((i,v-i,x%9)):
            center(665+h*116,y0+4,a,16,paper if h==2 else navy,700)
    finish('Stopping at the first crossing of 64 would miss 51. The nine cells on the right each contain one endpoint.')

if __name__=='__main__':
    correction()
    band()
    verify()
    print('PASS | Chapter 8 height correction, excursion and 52-bit phase row')
