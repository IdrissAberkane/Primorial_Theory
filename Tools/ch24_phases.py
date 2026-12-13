"""Reproduce the two ACV budget diagrams of Chapter 24."""
from fractions import Fraction as F
from ch04_geometry import center, text, line, dot, rect, require
from ch04_geometry import mint, teal, blue, pale, violet, lilac, sand, gold, navy, grey, rule, paper
from ch24_plate import head, finish, verify


def ancestry():
    labels=[]
    points=[14]
    bits=[0]
    while bits[-1]<9:
        u=points[-1]
        if u%2==0:
            action,n,c='A',3*u//2,1
        elif u%4==1:
            action,n,c='C',(3*u+1)//4,2
        else:
            action,n,c='V',(u+1)//4,2
        labels.append(action)
        points.append(n)
        bits.append(bits[-1]+c)
    require(points[-1]==61 and len(labels)==7 and 'V' not in labels)
    head(11,'The last nine bits can miss all eight Vs',
         'Read backwards from the odd integer 27, whose half-coordinate is 14. The letters show the actions undone.',
         'The seven backwards steps from 14 to 61 use nine bits and no V. The numerical count in the proof '
         'also charges the path to the ancestor. The two exponents shown are at the limiting proportions.')
    text(40,166,'HALF-COORDINATE',14,teal,700,sp=.7)
    text(960,166,'ANCESTOR',14,teal,700,'end',.7)
    for i,n in enumerate(points):
        x=85+118*i
        fg,bg=(teal,mint) if i in (0,7) else (navy,pale)
        rect(x-32,186,64,43,bg,6)
        center(x,215,n,22,fg,700)
        center(x,254,str(bits[i])+(' bit' if i==1 else ' bits'),15,grey,600)
        if i<len(labels):
            a=labels[i]
            c=blue if a=='A' else gold
            center(x+59,202,a,17,c,700)
            line(x+34,212,x+83,212,c,1.8)
            for s in (-1,1):
                line(x+77,212+s*4,x+83,212,c,1.8)
    line(40,276,960,276)
    text(40,309,'COUNT EXPONENT PER BIT AT  k / H = 1/2  AND  t / H = 1/6',14,teal,700,sp=.7)
    a=1.214/2+2.396/30
    b=.095/2+1.585/6
    require(a+b<.999)
    for x,w,c,bg,s in [(40,532,teal,mint,'Ancestors'),(584,376,blue,pale,'Suffixes')]:
        rect(x,332,w,65,bg,7)
        text(x+17,371,s,19,c,700)
        text(x+w-16,371,f'{(a if c==teal else b):.6f}',21,c,700,'end')
    rect(40,412,920,52,'#EDEDE8',7)
    text(57,445,'Combined upper exponent',19,navy,700)
    text(942,445,f'{a+b:.6f}  <  1',21,navy,700,'end')
    finish('The full proof allows deviations on both sides of these proportions and counts the exceptional rows separately.')


def packets():
    words=('AA','C','CA','V')
    t=11
    L=2*((6740*29**t+46512*10**t-1)//(46512*10**t))
    require(L==35360 and 11+3*27-1+2==465//5)
    head(12,'Twelve cells with the same number of votes',
         'Select reached half-coordinates through 2⁴⁶⁵ with at most 93 Vs. Every output cell receives 35,360 votes.',
         'Each row selects a binary residue by a suffix. Each column selects the output trit. The '
         'entries give one possible input phase modulo 27 in each case.')
    text(40,168,'INPUT PHASE MODULO 27',14,teal,700,sp=.7)
    text(960,168,'OUTPUT TRIT',14,teal,700,'end',.7)
    for i,(x,name) in enumerate([(126,'Suffix'),(297,'Output mod 4'),(510,'0'),(690,'1'),(870,'2')]):
        center(x,202,name,18,navy,650)
    for i,word in enumerate(words):
        y=215+63*i
        rect(40,y,171,54,pale,6)
        center(126,y+34,word,22,blue,700)
        center(297,y+34,i,22,navy,700)
        for a in range(3):
            values=[]
            for j in range(27):
                u=27+j
                for s in word:
                    if s=='V':
                        u=4*u-1
                    elif s=='A' and u%3==0:
                        u=2*u//3
                    elif s=='C' and u%3==1:
                        u=(4*u-1)//3
                    else:
                        break
                else:
                    require(u%4==i)
                    if u%3==a:
                        values.append(j)
            require(len(values)==3**(2-sum(s!='V' for s in word)))
            x=510+180*a
            fg,bg=[(teal,mint),(gold,sand),(violet,lilac)][a]
            rect(x-86,y,172,54,bg,6)
            center(x,y+34,values[0],22,fg,700)
    finish('For example, phase 25 followed by CA gives residue 2 modulo 4 and residue 1 modulo 3.')


if __name__=='__main__':
    ancestry()
    packets()
    verify()
    print('PASS CH24 phase plates | 24.11 and 24.12')
