"""Finite branch counts, exact lift permutations and renewal arithmetic."""
from collections import Counter
from fractions import Fraction as F
from html import escape
from math import comb
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'Figures/Original'
ink,slate,green,blue,red,cream='#102E46','#476379','#007863','#2163A3','#B03F46','#FAFBF7'


def v(x,t):
    return ((3*x+1)*4**t-1)//3


def branch(x):
    b=(0,4,2)[x%3]
    return (b*x-1)//3 if b else None


def lifts(x,q):
    return [branch(v(x,j*q))%q for j in range(3)]


def check():
    row=range(5,58,2)
    raw=[v(x,1) for x in row]+[branch(x) for x in row if x%3]
    assert len(set(raw))==45 and Counter(x%9 for x in raw)=={r:5 for r in range(9)}
    assert lifts(5,27)==[3,21,12] and lifts(85,27)==[5,14,23]
    for r in range(1,8):
        q=3**r
        for sign in (-1,1):
            # Cover every input trit with both signs and unrelated higher digits.
            parents=[sign*(2*j+5+2*q*((j*j+7*j+3)%23)) for j in range(q)]
            assert len({x%q for x in parents})==q
            for b in (2,4):
                c=Counter()
                for x in parents:
                    if b*x%3!=1:
                        continue
                    a=lifts(x,q)
                    assert a==[(a[0]+b*j*(q//3))%q for j in range(3)]
                    c.update(a)
                assert c=={j:1 for j in range(q)}
    parents=[v(1,t) for t in range(1,28)]
    for h in range(1,7):
        parents=[branch(v(x,j*27)) for x in parents if x%3 for j in range(3)]
        assert len(set(parents))==27*2**h
        assert Counter(x%27 for x in parents)=={i:2**h for i in range(27)}
    for k in range(1,97):
        assert 4*k*comb(2*k-1,k)>=4**k
        for d in range(121):
            p=F(comb(k+d-1,d),2**(k+d))
            assert p*F(k+d,2*k)==F(comb(k+d,d),2**(k+1+d))
            assert p*F(k+d,2*(d+1))==F(comb(k+d,d+1),2**(k+d+1))
    # Count compositions of d into k parts and test the exact affine formula.
    # An input for an admissible suffix with chosen end residue is unique mod 3^k q.
    for k in range(1,5):
        q=9
        for d in range(7):
            words=[()]
            for _ in range(k):
                words=[w+(i,) for w in words for i in range(d-sum(w)+1)]
            words=[w for w in words if sum(w)==d]
            assert len(words)==comb(d+k-1,d)
            for w in words:
                out=Counter()
                for j in range(3**k*q):
                    x=y=2*j+5
                    for a in w:
                        if y%3 != (1 if a%2 else 2):
                            break
                        y=v(branch(y),a//2)
                    else:
                        out[y%q]+=1
                        assert abs(F(y*3**k,2**(k+d))-x)<3*(F(3,2)**k)
                assert out=={i:1 for i in range(q)}
    assert F(1,4)+F(1,3)*(F(3,2)+F(3,4))==1


class Diagram:
    def __init__(self,num,title,desc,H):
        self.items=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1360" height="{H}" viewBox="0 0 1360 {H}" role="img" aria-labelledby="name{num} desc{num}">',
            f'<title id="name{num}">{escape(title)}</title>',f'<desc id="desc{num}">{escape(desc)}</desc>',
            '<g font-family="Helvetica Neue,Arial,sans-serif">']
        self.rect(0,0,1360,H,cream)
        self.txt(44,40,'PRIMORIAL THEORY     /     ACV',17,green,700)
        self.txt(1316,40,'CHAPTER 11     ·     FIG. 11.'+str(num),17,slate,600,'end')
        self.txt(42,96,title,43,ink,700)
    def rect(self,x,y,w,h,fill,r=0):
        self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')
    def txt(self,x,y,t,z=22,f=ink,b=500,pos='start'):
        self.items.append(f'<text x="{x}" y="{y}" text-anchor="{pos}" font-size="{z}" fill="{f}" font-weight="{b}">{escape(str(t))}</text>')
    def dot(self,x,y,r,f):
        self.items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>')
    def finish(self):
        return '\n'.join(self.items+['</g></svg>',''])


def wheels():
    p=Diagram(17,'How a 27-position wheel reproduces itself',
        'Each active parent is sampled at three waits. The two letters permute the missing digit in opposite orders. Every position gets one A and one C output.',790)
    p.txt(44,143,'Take one parent at each residue modulo 27. Use three V waits before the next A or C.',24,slate)
    for i,(l,x,color,fill) in enumerate((('A',5,blue,'#E7EFF7'),('C',85,green,'#E1F2EC'))):
        a=44+652*i
        p.rect(a,179,620,286,fill,16)
        p.txt(a+25,222,f'{l} from {x}',29,color,700)
        p.txt(a+25,267,'Extra V steps',21,slate,600)
        p.txt(a+25,326,'Input mod 81',21,slate)
        p.txt(a+25,405,'Output mod 27',21,color,700)
        for j,y in enumerate(lifts(x,27)):
            u=a+280+135*j
            p.txt(u,267,27*j,22,ink,650,'middle')
            p.txt(u,326,v(x,j*27)%81,26,ink,600,'middle')
            p.dot(u,396,34,color)
            p.txt(u,406,y,29,'#FFFFFF',700,'middle')
    p.txt(44,518,'All 27 parents together',28,ink,700)
    p.txt(1316,518,'9 A parents   +   9 C parents   +   9 inactive B parents',21,slate,500,'end')
    for j in range(27):
        u=127+44*j
        p.txt(u,570,j,17,slate,600,'middle')
        for i,col in enumerate((blue,green)):
            p.dot(u,606+42*i,14,col)
    for i,(letter,col) in enumerate((('A',blue),('C',green))):
        p.txt(60,614+42*i,letter,22,col,700)
    p.rect(44,693,1272,65,ink,12)
    p.txt(680,735,'27 parents     →     27 A launches + 27 C launches     →     2 launches per residue',25,'#FFFFFF',650,'middle')
    return p.finish()


def bands():
    p=Diagram(18,'How the three branches fill a binary band',
       'Conditional on asymptotic Haar in every fixed ternary precision, the three inverse sizes give one half A, one quarter C and one quarter V at high levels.',694)
    p.txt(44,143,'Assume the trits in high bands approach Haar at every fixed precision. Count every depth.',23,slate)
    for x,label in ((83,'LAST STEP'),(320,'LEGAL SHARE'),(627,'PARENT SIZE FACTOR'),(907,'PRODUCT'),(1175,'LIMITING SHARE')):
        p.txt(x,216,label,17,slate,700,'middle' if x!=83 else 'start')
    for i,(l,frac,size,eq,ratio,c) in enumerate((('A','1 / 3','3 / 2','1 / 2','50%',blue),('C','1 / 3','3 / 4','1 / 4','25%',green),('V','1','1 / 4','1 / 4','25%',slate))):
        y=271+i*76
        p.rect(44,y-36,1272,66,('#EBF0F3' if i%2==0 else '#F2F5F6'),10)
        for x,t in ((125,l),(320,frac),(474,'×'),(627,size),(787,'='),(907,eq),(1175,ratio)):
            p.txt(x,y+6,t,27,c if x in (125,1175) else ink,700 if x in (125,1175) else 500,'middle')
    for x,w,c,label in ((44,636,blue,'A    ·    1/2'),(680,318,green,'C    ·    1/4'),(998,318,slate,'V    ·    1/4')):
        p.rect(x,494,w,72,c)
        p.txt(x+w/2,539,label,26,'#FFFFFF',700,'middle')
    p.txt(44,618,'Fresh launches account for 3/4 of the band. The other 1/4 arrive along existing V-rays.',23,ink,600)
    p.txt(44,658,'The population of the next binary band is asymptotically twice as large.',23,ink,600)
    return p.finish()


def power_rows(q,h):
    two,four=pow(2,-1,q),pow(4,-1,q)
    rows=[]
    for b in range(q):
        row=[b]
        for _ in range(h):
            row=[(3*x+1)*inv%q for x in row for inv in (two,four)]
        assert len(set(row))==2**h
        rows.append(row)
    return rows


def memory():
    for r in range(1,8):
        q=3**r
        rows=power_rows(q,r)
        assert len({tuple(row) for row in rows})==1
        assert len({tuple(sorted(row)) for row in power_rows(q,r-1)})==3
        good=[]
        for x in range(q):
            a=x
            for _ in range(r):
                if a%3==0:
                    break
                a=branch(a)
            else:
                good.append(x)
        assert sorted(rows[0])==good
        # Directly compare every entry at the first power with the three forward waits.
        cols=[[] for _ in range(q)]
        for b,row in enumerate(power_rows(q,1)):
            for x in row:
                cols[x].append(b)
        for x,col in enumerate(cols):
            assert col==(sorted(lifts(x,q)) if x%3 else [])
    p=Diagram(19,'Three horizontal steps erase the phase bias',
       'Three matrix powers on the 27-wheel. Each row has two, four, then eight coloured entries. In the third matrix every row is identical.',775)
    p.txt(44,139,'Each column is a starting residue. Each row is an output residue. A coloured cell counts one path.',23,slate)
    for i,(tag,c) in enumerate((('One X',blue),('Two X actions','#7A53A4'),('Three X actions',green))):
        x0=67+436*i
        p.txt(x0+175,202,tag,26,c,700,'middle')
        rows=power_rows(27,i+1)
        p.rect(x0-1,243,352,352,'#D6E1E9')
        for b,entries in enumerate(rows):
            for x in range(27):
                p.rect(x0+13*x,244+13*b,12,12,c if x in entries else '#F6F9FC')
        for x in (0,4,8,12,16,20,24,26):
            p.txt(x0+13*x+6,234,x,14,slate,500,'middle')
            p.txt(x0-8,255+13*x,x,14,slate,500,'end')
        p.txt(x0+175,634,f'{2**(i+1)} paths per row',22,ink,650,'middle')
    assert sorted(rows[0])==[1,2,10,13,17,20,22,26]
    p.rect(42,669,1276,77,ink,12)
    p.txt(680,702,'All 27 final rows read the same eight inputs     ·     1, 2, 10, 13, 17, 20, 22, 26',23,'#FFFFFF',650,'middle')
    p.txt(680,730,'The permitted waits before each X are 0, 27 and 54. An empty third generation stays empty.',18,'#D2E5EF',500,'middle')
    return p.finish()


if __name__=='__main__':
    check()
    for i,fig in ((17,wheels()),(18,bands()),(19,memory())):
        dest=OUT/f'CH11-{i}.svg'
        if '--write' in sys.argv:
            dest.write_text(fig,encoding='utf-8')
        assert dest.read_text(encoding='utf-8')==fig
    print('PASS | 7 signed lift levels, 6 renewals, 11616 probability pairs, 329 suffixes, 7 matrix collapses and Figures 11.17–19')
