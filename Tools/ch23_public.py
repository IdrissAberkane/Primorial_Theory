"""Recompute the public prime-clock illustrations (Chapter 23, Part K)."""
from collections import Counter
import sys
from ch04_geometry import ROOT, center, text, line, dot, rect, require, navy, grey, teal, mint, blue, pale, gold, sand, rule, paper
from ch23_plate import head, finish, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch23_public import PANEL, recount, direct_score, entropy, tile_example, interval_prices


def selection():
    head(27,'Choose a clock before disclosing the integer',
         'At p = 13 the first clock has split 156 integers into two classes. Score each candidate on both classes.',
         'The smaller squared imbalance of clock 11 makes it the next common choice after 13.')
    text(43,172,'TWO CLASSES, ONE CHOICE',15,teal,700,sp=.7)
    text(548,172,'MEAN SQUARED BIAS',15,teal,700,sp=.7)
    line(503,158,503,475,rule)
    c=recount(14,156,(13,11))
    for j in range(2):
        x=145+216*j
        center(x,223,'13 says '+('yes' if j else 'no'),17,grey,600)
        rect(x-87,238,174,52,pale if j else sand,6)
        center(x,272,str(sum(c[j,m] for m in (0,1)))+' integers',19,navy,700)
        for k in range(2):
            a=x-47+94*k
            line(x,290,a,347,grey,1.8)
            rect(a-39,347,78,50,mint if k else pale,6)
            center(a,380,c[j,k],23,teal if k else blue,700)
            center(a,424,'11 '+('yes' if k else 'no'),15,grey,600)
    ns=range(14,170)
    tags=[(2*(n%13)<13,) for n in ns]
    for j,q in enumerate((3,5,7,11)):
        y=221+j*60
        cost=direct_score(ns,tags,q)
        center(568,y+4,q,18,navy,700)
        rect(601,y-14,round(244*9*float(cost),3),21,teal if q==11 else blue,3)
        text(950,y+3,f'{float(cost):.5f}',17,navy,600,'end')
    center(744,469,'Minimum at 11     ·     2 / 189',18,teal,700)
    finish('The integer can be in either class. Both classes use the same second prime.')


def histogram():
    head(28,'Twelve public clocks, one concealed integer',
         'All 65,792 integers from 258 through 66,049 are read on the same twelve prime clocks.',
         'The histogram counts how often each word is repeated. All 4,096 words occur. Entropy is 11.92422 bits.')
    for j,q in enumerate(PANEL):
        fg,bg=(teal,mint) if j<6 else (blue,pale) if j<9 else (gold,sand)
        x=44+j*76.5
        rect(x,149,69,40,bg,5)
        center(x+34.5,176,q,19,fg,700)
    h=recount(258,65792,PANEL)
    c=Counter(h.values())
    require(len(h)==4096 and abs(entropy(h.values())-11.92421960024586)<1e-10)
    text(44,229,'NUMBER OF WORDS',14,teal,700,sp=.65)
    for n in (0,100,200,300):
        y=436-n*.55
        line(87,y,677,y,rule)
        text(76,y+4,n,13,grey,500,'end')
    for j in range(1,41):
        x=81+j*14.6
        rect(round(x,2),round(436-.55*c[j],2),12,round(.55*c[j],2),teal if j==16 else blue)
        if j%5==0:
            center(x+6,454,j,14,grey)
    center(389,481,'Integers giving the same word',16,navy,600)
    rect(708,217,248,241,mint,8)
    for j,(label,val) in enumerate([('WORDS SEEN','4,096 / 4,096'),('ENTROPY IN BITS','11.92422 / 12'),('RANGE OF COUNTS','3 to 40')]):
        y=249+74*j
        text(729,y,label,13,teal,700,sp=.5)
        text(729,y+33,val,23,navy,700)
    finish('The colours above mark the three prime ranges. The green bar counts words seen exactly sixteen times.')


def uniform():
    head(29,'The same five primes across 32 windows',
         'Choose once on 1 through 3,844 using eight equal or nearly equal tiles. Keep the list as p varies.',
         'For every integer from 31 through 62 the five-bit deficit is below 0.020 bits. This is a finite example.')
    qs,small,big=tile_example()
    for j,q in enumerate(qs):
        rect(43+j*96,154,85,43,pale,6)
        center(85+j*96,182,q,22,blue,700)
    text(953,181,'One public order throughout',19,teal,700,'end')
    text(44,232,'DEFICIT IN BITS',14,teal,700,sp=.65)
    for f in (0,0.005,0.010,0.015,0.020):
        y=443-9000*f
        line(102,y,940,y,rule)
        text(89,y+5,f'{f:.3f}',14,grey,500,'end')
    prev=None
    for p in range(31,63):
        loss=5-entropy(recount(p+1,p*p-p,qs).values())
        x,y=106+26.8*(p-31),443-9000*loss
        if prev is not None:
            line(*prev,x,y,teal,2)
        dot(x,y,4.2,gold if p in (small[1],big[1]) else teal)
        if p in (31,35,40,45,50,55,60,62):
            center(x,467,p,15,grey,600)
        prev=(x,y)
    text(957,467,'p',16,navy,700)
    finish('Only the interval changes. In every case the input is one of the integers in (p, p²], with equal weight.')


def posterior():
    qs=(29,31,19,17,23)
    rows,loss,a,b=interval_prices(62,qs)[(1,1,1,0,0)]
    m=len(rows)
    L=62**2-62
    require((m,a,b)==(118,382,2362))
    head(30,'What does the word 11100 reveal?',
         'At p = 62 the five public primes leave 118 of 3,782 integers possible. Each blue mark is a surviving integer.',
         'The empirical cumulative distribution after observing 11100 stays near the diagonal. The largest interval change occurs on (382, 2362].')
    def X(n):
        return round(88+(n-62)*562/L,3)
    def Y(v):
        return round(419-213*v,3)
    text(44,168,'FRACTION AT OR BELOW THE CUT',14,teal,700,sp=.7)
    line(355,163,377,163,grey,2)
    text(385,167,'Before',15,grey,600)
    line(498,163,520,163,blue,2.4)
    text(528,167,'After 11100',15,blue,600)
    rect(X(a),196,round(X(b)-X(a),3),226,mint)
    for i in range(5):
        h=Y(i/4)
        line(88,h,650,h,rule)
        text(77,h+4,f'{i*25}%',13,grey,500,'end')
    line(88,419,650,206,grey,2)
    prev=88
    for i,n in enumerate(rows):
        x=X(n)
        line(prev,Y(i/m),x,Y(i/m),blue,2.25)
        line(x,Y(i/m),x,Y((i+1)/m),blue,2.25)
        line(x,429,x,443,blue,1.3)
        prev=x
    line(prev,206,650,206,blue,2.25)
    for n in (a,b):
        x=X(n)
        line(x,196,x,421,teal,1.4,'4 4')
        dot(x,Y(sum(r<=n for r in rows)/m),3.7,gold)
    for n in (63,a,b,3844):
        center(X(n),465,str(n),14,teal if n in (a,b) else grey,600)
    rect(688,183,268,277,mint,8)
    text(706,212,'LARGEST INTERVAL CHANGE',13,teal,700,sp=.3)
    text(706,246,'383 through 2,362',22,navy,700)
    for i,(label,num,denom) in enumerate((('Before',b-a,L),('After',75,m))):
        y=284+46*i
        text(706,y,label,16,grey,600)
        text(934,y,f'{num:,} / {denom:,}',18,navy,600,'end')
        rect(706,y+9,228,7,paper,3)
        rect(706,y+9,round(228*num/denom,3),7,blue if i else grey,3)
    text(706,385,'PRICE DIFFERENCE',13,teal,700,sp=.3)
    text(706,424,f'{float(loss)*100:.2f} points',26,navy,700)
    finish('The answer excludes 96.88% of the rows. No interval changes in price by more than 11.21 percentage points.')


if __name__=='__main__':
    selection()
    histogram()
    uniform()
    posterior()
    verify()
