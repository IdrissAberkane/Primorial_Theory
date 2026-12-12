"""Reproduce the two constrained ACV exchange plates of Chapter 11."""
from math import exp, log, log1p
import sys
from ch11_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, navy, grey, teal, gold, blue, rule, mint, pale,
                           sand, center, text, line, rect, right, require, dot)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch11_exchange import step,packet,shares9

def geometry():
    head(3,'Equal height, different occupations',
         'The multiplier counts every bit of expenditure. The physical coordinate also remembers the order of the moves.',
         'CVC and VAVA from 7 have the same multiplier, reaching 49 and 51. From 5, moving A within 24 Vs '
         'produces nine distinct cells modulo nine. Physical shares on the trit wheel depart from equal thirds.')
    text(40,162,'TWO WORDS FROM 7',13,teal,700,sp=1)
    text(512,162,'NINE TIMINGS FROM 5',13,teal,700,sp=1)
    line(487,149,487,480)
    for word,y,col,bg in (('CVC',224,teal,mint),('VAVA',333,blue,pale)):
        a=7
        for i in range(len(word)+1):
            x=66+92*i
            if i:
                a=step(a,word[i-1])
                line(x-68,y,x-26,y,col,2)
                center(x-47,y-8,word[i-1],15,col,700)
            rect(x-24,y-20,48,40,bg,6)
            center(x,y+6,a,18,col,700)
        require(2*word.count('V')+word.count('C')==4)
        text(41,y+48,f"k = 2      v = {word.count('V')}      c = {word.count('C')}      Z = {3*a+1}",16,navy,600)
    rect(40,415,417,58,sand,6)
    center(248,439,'Common multiplier  16 / 9',18,gold,700)
    center(248,462,'Physical coordinates  148  and  154',15,gold,500)
    vals=packet(5,'A',24)
    text(513,192,'Place one A after t of the 24 vertical steps.',16,grey)
    for j,key in enumerate(('t','x mod 9','x mod 3')):
        y=224+j*41
        text(513,y+5,key,15,navy,600)
        for i,v in enumerate(vals):
            x=605+42*i
            val=(3*i,v%9,v%3)[j]
            c,bg=((gold,sand),(teal,mint),(blue,pale))[v%3]
            rect(x-18,y-16,36,32,bg,5)
            center(x,y+6,val,16,c,700)
    text(512,358,'PHYSICAL SHARES AT s = 9/8',13,teal,700,sp=1)
    text(512,383,'Three placements per cell, with unequal weights.',15,grey)
    for i,share in enumerate(shares9()):
        c,bg=((gold,sand),(blue,pale),(teal,mint))[i]
        x=512+151*i
        rect(x,406,142,67,bg,6)
        center(x+71,427,f'Residue {vals[i]%3}',15,c,600)
        center(x+71,454,f'{share/10000:.4f}%',19,c,700)
    finish('Moving the horizontal action keeps the multiplier fixed. Earlier positions receive more physical mass.')

def first(N,t):
    # Shift all logs by the initial value for stable summation.
    a=log(N)+t
    require(a>=0)
    d=-log1p(-1/16)
    return 1/sum(exp(a*(-log1p(-64.0**(-j)/16)/d-1)) for j in range(N))

def crossing():
    head(4,'When the first placement takes half the mass',
         'Place A among vertical steps from 5. The number of legal timings is N. The first is favoured as s increases.',
         'The horizontal coordinate is s log(16/15) minus log N. The first placement probability tends to the '
         'logistic curve. At the centre of the scaling window the limiting share is one half.')
    text(40,161,'SHARE OF THE FIRST TIMING',13,teal,700,sp=1)
    text(699,161,'AT THE CENTRE',13,teal,700,sp=1)
    line(672,148,672,480)
    def xy(x,y):return round(94+135*(x+2),3),round(421-202*y,3)
    for i in range(5):
        _,y=xy(0,i/4)
        line(94,y,634,y)
        right(84,y+5,f'{25*i}%',14,grey)
    for i in range(-2,3):
        x,_=xy(i,0)
        line(x,219,x,421,grey if i==0 else rule,1,'4 4')
        center(x,442,str(i).replace('-','−'),15,grey,500)
    for j,(N,col) in enumerate(((9,gold),(27,blue),(81,teal),(0,navy))):
        x=87+144*j
        line(x,190,x+25,190,col,3,'5 3' if not N else '')
        text(x+33,195,f'N = {N}' if N else 'Limit',15,col,600)
        pts=[]
        for i in range(-60,61):
            t=i/30
            pt=xy(t,first(N,t) if N else 1/(1+exp(-t)))
            if pts:line(*pts[-1],*pt,col,2.1,'2 2' if not N else '')
            pts.append(pt)
        dot(*pts[60],3.5,col)
    center(365,475,'s log(16/15)  −  log N',17,navy,600)
    text(699,195,'N',15,grey,600)
    right(831,195,'s',15,grey,600)
    right(959,195,'Share',15,grey,600)
    line(699,207,959,207)
    for j,N in enumerate((9,27,81,243,729)):
        y=234+33*j
        c=(gold,blue,teal,navy,navy)[j]
        text(699,y,N,16,c,700)
        right(831,y,f'{log(N)/log(16/15):.2f}',16,navy)
        right(959,y,f'{first(N,0):.3%}',16,c,600)
    rect(696,389,264,83,mint,6)
    center(828,418,'Limiting share',16,teal,600)
    center(828,452,'50%',26,teal,700)
    finish('At fixed s the share tends to zero. To sustain half the mass, s must grow like log N divided by log(16/15).')

if __name__=='__main__':
    geometry()
    crossing()
    verify()
    print('PASS | two equal-height paths, nine timings and the scaling curves')
