"""Reproduce the three entropy and stirring plates in Chapter 23."""
from collections import Counter
from math import log
import sys
from ch04_geometry import ROOT, center, text, line, dot, rect, require, navy, grey, teal, mint, blue, pale, gold, sand, rule
from ch23_plate import head, finish, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch23_stirring import primes, info, pairs

def segment(x,y,w,h,col):
    rect(round(x,3),y,round(w,3),h,col)

def capacity():
    head(24,'The cost of a second prime clock',
         'In the Legendre window the two clocks divide the row count L into Q cells. Put t = L / Q.',
         'Entropy lost relative to uniform peaks at two times the natural logarithm of two votes per cell.')
    text(48,170,'ENTROPY DEFICIT   /   NATS',15,teal,700,sp=.7)
    def loss(t):
        m=int(t)
        return ((m+1-t)*m*log(m)+(t-m)*(m+1)*log(m+1))/t-log(t)
    def xy(t):
        return round(88+172*(t-1),2),round(443-3800*loss(t),2)
    for i in range(4):
        y=443-76*i
        line(88,y,604,y,rule)
        text(77,y+5,f'{i*.02:.2f}',15,grey,500,'end')
        center(88+172*i,468,i+1,16,navy)
    for i in range(180):
        line(*xy(1+i/60),*xy(1+(i+1)/60),teal,3)
    t=2*log(2)
    x,y=xy(t)
    line(x,y,x,442,gold,1.5,'5 4')
    dot(x,y,5,gold)
    text(x+12,y+6,'0.05966',16,gold,700)
    text(x+10,416,'t = 2 log 2',16,gold,700)
    text(615,469,'t',16,navy,700)
    text(680,170,'LARGEST LOSS',15,teal,700,sp=.7)
    for j,(s,x) in enumerate([('p',696),('Fixed',790),('Adaptive',906)]):
        center(x,208,s,16,grey,700)
    for i,p in enumerate((5,13,31,53,97)):
        f,a=pairs(p)
        y=244+38*i
        for x,s,c in [(696,p,navy),(790,f'{f[0]:.5f}',blue),(906,f'{a[0]:.5f}',teal)]:
            center(x,y,s,17,c,650)
    rect(670,423,290,46,mint,5)
    center(815,452,'Same limit for both rules',17,teal,700)
    finish('One clock loses vanishing entropy. Two can retain a fixed loss, even when both fit inside the window.')


def hidden():
    head(25,'A record of unnamed prime readings',
         'Every integer is counted once. Each of the K odd primes gives a yes for a residue below half a turn.',
         'Exact counts for the ordinary cut give the energy of the row sums and the two terms in the entropy identity.')
    text(44,168,'ROW ENERGY',15,teal,700,sp=.7)
    text(363,168,'ENTROPY SPLIT AT k = K    /    NATS',15,teal,700,sp=.7)
    for x,label,col in [(58,'p',grey),(126,'K',grey),(235,'Mean of Z²',navy),(758,'Deficit',gold),(875,'Information',blue)]:
        center(x,206,label,16,col,700)
    rect(363,191,13,13,gold)
    text(383,204,'Record deficit',15,gold,600)
    rect(517,191,13,13,blue)
    text(538,204,'Row information',15,blue,600)
    for i,p in enumerate((13,31,53,97,157,251)):
        qs=primes(p)
        K=len(qs)
        hist=Counter(sum(2*(n%q)<q for q in qs) for n in range(p+1,p*p+1))
        v,J,D,I,_=info(hist,K,K)
        y=241+i*36
        segment(360,y-16,D*500,19,gold)
        segment(360+500*D,y-16,I*500,19,blue)
        for x,s,c in [(58,p,navy),(126,K,navy),(235,f'{v:.5f}',teal),(758,f'{D:.5f}',gold),(875,f'{I:.5f}',blue)]:
            center(x,y,s,16,c,650)
    line(610,218,610,432,grey,1,'4 4')
    text(43,471,'Row energy tends to 1.',17,teal,650)
    center(610,471,'The sum tends to 1/2 nat for the ordinary cut.',17,navy,600)
    finish('The two terms are computed from counts of prime lists on a shared row. Only the displayed decimals are rounded.')


def profile():
    head(26,'How much of a bias can a record hide?',
         'At k / K → c the smallest limiting entropy deficit is (c − log(1 + c)) / 2. All logarithms are natural.',
         'At the minimum, hidden row information and observable loss add up to half the number of reports per prime.')
    text(44,168,'MINIMIZING CASE    /    NATS',15,teal,700,sp=.7)
    text(710,168,'ONE DRAW PER PRIME',15,teal,700,sp=.7)
    for i in range(5):
        y=444-i*60
        text(78,y+5,str(i),15,grey,500,'end')
        line(90,y,644,y,rule)
        center(90+138*i,466,2*i,15,grey)
    for i in range(138):
        c=(i+.5)*8/138
        x=90+4*i
        a=30*(c-log(1+c))
        segment(x,round(444-a,3),4.12,a,gold)
        segment(x,round(444-30*c,3),4.12,30*log(1+c),blue)
    center(370,489,'Draws per prime',15,navy,650)
    for i,(name,col,x) in enumerate([('Visible deficit',gold,(1-log(2))/2),('Row information',blue,log(2)/2)]):
        y=198+101*i
        rect(706,y,248,86,sand if not i else pale,7)
        text(724,y+29,name,17,col,650)
        text(724,y+65,f'{x:.6f}',27,col,700)
    center(830,427,'Total     0.500000',20,navy,700)
    center(830,464,'c = 1',17,grey,600)
    finish('The split shown holds when the signed row sums have a standard normal limit after division by √K.')


if __name__=='__main__':
    capacity()
    hidden()
    profile()
    verify()
