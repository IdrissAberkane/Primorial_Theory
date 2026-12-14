"""Reproduce the Gödel diagonal reading figures in Part M."""
from math import log2
import sys
from ch04_geometry import ROOT, center, text, line, dot, rect, require, navy, grey, teal, mint, blue, pale, gold, sand, rule, paper
from ch23_plate import head, finish, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch23_diagonal import G30, WORD, K30, HITS, code, read, reverse


def marker():
    head(35,'The empty interval survives in the code',
         'The six selected residues of the wheel of 30 are encoded by V. Each of the other 24 residues contributes C.',
         'The last twenty-four letters determine the last forty-eight binary places of the marked Gödel number.')
    for j,ch in enumerate(WORD):
        x=44+j*30.5
        a,b=(gold,sand) if ch=='V' else (teal,mint)
        center(x+13,172,j,14,grey)
        rect(x,183,27,34,b,4)
        center(x+13,206,ch,17,a,700)
    line(227,230,955,230,teal,2)
    center(591,251,'24 consecutive C instructions',16,teal,600)
    text(44,297,'MARKED INTEGER',13,grey,700,sp=.7)
    text(44,339,f'{G30:,}',31,navy,700)
    bits=format(code(WORD),'b')
    require(len(bits)==61 and bits[-48:]=='0'*47+'1')
    for j,ch in enumerate(bits):
        x=44+15*j
        rect(x,369,14,29,mint if j>=13 else sand,2)
        center(x+7,389,ch,13,teal if j>=13 else gold,600)
    line(239,410,957,410,teal,2)
    center(598,438,'48 forced binary places',17,teal,700)
    center(598,465,'Remainder 1 modulo 2⁴⁸',16,grey,600)
    finish('The marked integer retains the entire membership table. The long suffix follows from 3C(u) − 3 = 4(u − 1).')


def cone():
    head(36,'Which numbers can execute their own word?',
         'The word VVCV has marked integer 483. Every number shown has the same final eight binary digits.',
         'Among nine lifts, three can execute VVCV once and one can execute it twice. The marked integer fails a third execution.')
    w='VVCV'
    g=code(w)
    require(g==483 and reverse(g,w)==6)
    for i,desc in enumerate(('Carries VVCV','One execution','Two executions')):
        text(44,202+88*i,desc,17,navy,600)
    for j in range(9):
        x=234+j*85
        n=g+j*256
        center(x,161,'+'+str(256*j),12,grey)
        for i in range(3):
            y=195+i*88
            active=read(n,w*i) is not None
            if i<2 and read(n,w*(i+1)) is not None:
                line(x,y,x,y+88,teal,2)
            rect(x-37,y-22,74,45,(pale if not i else mint) if active else '#F0F0EE',6)
            center(x,y+6,n if active else '×',16,(blue if not i else teal) if active else grey,700)
    rect(44,421,911,51,sand,6)
    center(500,453,'483 − 6 = 477 = 9 × 53.   The code pays for two ternary divisions, then stops.',18,gold,600)
    finish('All nine decode to the same word. Forward reading selects one residue at each new ternary level.')


def synergy():
    head(37,'When the two requirements reinforce each other',
         'One execution. Compare the joint frequency to the product of the parking and execution frequencies.',
         'Each compulsory empty site multiplies the ratio by one half when empty means C, or by three halves when empty means V.')
    for j in range(5):
        h=4-2*j
        y=248-24*h
        line(106,y,666,y,grey if not h else rule,1.3 if not h else 1)
        text(91,y+5,('1' if not h else str(2**h) if h>0 else '1/'+str(2**(-h))),14,grey,500,'end')
    for j in range(5,7):
        h=4-2*j
        y=248-24*h
        line(106,y,666,y,rule)
        text(91,y+5,'1/'+str(2**(-h)),14,grey,500,'end')
    for i,(base,col) in enumerate(((.5,teal),(1.5,gold))):
        for j in range(9):
            x=106+70*j
            y=round(248-24*j*log2(base),2)
            if j:
                line(px,py,x,y,col,2.4)
            dot(x,y,4.2,col)
            px,py=x,y
            if i==0:
                center(x,463,j,15,grey)
    center(389,486,'Compulsory empty sites',15,navy,600)
    for i,(bg,fg,t,v) in enumerate(((sand,gold,'Empty means V','25.63 ×'),(mint,teal,'Empty means C','1 / 256'))):
        y=173+144*i
        rect(699,y,253,115,bg,8)
        text(720,y+27,t,18,fg,700)
        text(720,y+53,'After eight empty sites',15,grey)
        text(720,y+95,v,29,fg,700)
    finish('A ratio of one would mean independence. The convention matters when the number of selected sites can vary.')


def own():
    head(38,'Read the same six sites on the code’s own primes',
         'All 73,218,622 primes through the square root of the code, in 30 consecutive groups of nearly equal size.',
         'Each point reports the fraction in the first six angular bins. All thirty values are between 19.96 and 20.07 percent.')
    vals=[]
    for i,k in enumerate(HITS):
        n=((i+1)*K30+29)//30-(i*K30+29)//30
        vals.append(100*k/n)
    require(min(vals)>19.96 and max(vals)<20.07 and sum(HITS)==14641780)
    text(44,167,'SHARE IN THE SELECTED SECTOR',13,teal,700,sp=.6)
    y=lambda v: round(339-2080*(v-20),2)
    rect(118,181,108,264,sand,3)
    for z in (19.96,19.98,20,20.02,20.04,20.06):
        line(118,y(z),658,y(z),teal if z==20 else rule,1.4 if z==20 else 1)
        text(108,y(z)+4,f'{z:.2f}%',14,grey,500,'end')
    for j,v in enumerate(vals):
        x=127+18*j
        c=gold if j<6 else blue
        line(x,y(20),x,y(v),c,1.6)
        dot(x,y(v),4,c)
        if j in (0,5,9,14,19,24,29):
            center(x,462,j,14,grey)
    center(389,486,'Prime rank group',15,navy,600)
    for j,(label,share,fg,bg) in enumerate((('FIRST SIX GROUPS',100*sum(HITS[:6])/14643725,gold,sand),
            ('OTHER GROUPS',100*sum(HITS[6:])/(K30-14643725),blue,pale),
            ('ALL PRIMES',100*sum(HITS)/K30,teal,mint))):
        h=178+95*j
        rect(690,h,266,82,bg,7)
        text(708,h+24,label,13,fg,700,sp=.6)
        text(708,h+63,f'{share:.5f}%',28,navy,700)
    finish('The first six rank groups carry the old selection. The target sector occupies exactly one fifth of a turn.')


if __name__=='__main__':
    marker()
    cone()
    synergy()
    own()
    verify()
