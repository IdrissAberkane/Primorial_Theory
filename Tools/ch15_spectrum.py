"""Reproduce the two Chapter 15 spectral diagrams from finite counts."""
from fractions import Fraction as F
from collections import Counter
from ch15_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, blue, pale, violet, lilac, mint, gold, sand, dot, rule

def radix():
    head(7,'Nine histories, two prime projections',
         'Start at zero modulo 35. Each ternary digit multiplies the current phase by three and adds its value.',
         'The labels zero through eight arise exactly once. Their counts modulo seven are two, two and five ones. Their counts modulo five are four twos and one one.')
    text(40,170,'TWO TERNARY DIGITS',14,teal,700,sp=1)
    text(405,170,'SAME LABELS, GROUPED BY RESIDUE',14,teal,700,sp=1)
    line(365,156,365,474)
    center(201,211,'Second digit',17,grey,600)
    colors=[(teal,mint),(blue,pale),(violet,lilac)]
    digits=[(a,b,3*a+b) for a in range(3) for b in range(3)]
    for j in range(3):
        center(120+j*83,240,j,16,grey,500)
        center(59,276+j*61,j,18,colors[j][0],700)
    for a,b,i in digits:
        x=120+b*83
        y=270+a*61
        color,bg=colors[a]
        rect(x-38,y-23,76,53,bg,8)
        center(x,y+12,i,24,color,700)
    center(190,459,'Colour gives the first digit.',17,navy,500)
    for q,Y in ((7,287),(5,435)):
        text(403,Y-64,'Mod '+str(q),18,navy,600)
        vals=Counter(i%q for _,_,i in digits)
        tv=F(sum(abs(vals[t]*q-9) for t in range(q)),18*q)
        require(tv=={7:F(10,63),5:F(4,45)}[q])
        text(404,Y-36,'TV',16,grey,500)
        text(404,Y-11,tv,20,navy,700)
        for t in range(q):
            x=543+t*63
            center(x,Y+26,t,16,grey,500)
            for k,(_,_,v) in enumerate(d for d in digits if d[2]%q==t):
                color,bg=colors[v//3]
                rect(x-28,Y-37-k*40,56,35,color,5)
                center(x,Y-13-k*40,v,18,'#FFFFFF',700)
        line(512,Y+1,512+q*63,Y+1,rule,1.4)
    line(401,335,959,335)
    text(859,386,'One or two',16,grey,500)
    text(859,407,'labels per',16,grey,500)
    text(859,428,'residue',16,grey,500)
    finish('At either prime, exchanging labels cannot make the final counts more even.')

def tilt():
    head(8,'The effect of overlap and digit bias',
         'The same seven phases allow two different tests. The left varies the shifts. The right varies the weights.',
         'For consecutive shifts the six nonzero differences occur two, one, zero, zero, one and two times. With square shifts each occurs once. The tilted distribution from two ternary digits moves mass into residues zero and one.')
    line(489,155,489,478)
    text(40,170,'01    DIFFERENCES OF SHIFTS',14,teal,700,sp=1)
    text(518,170,'02    WEIGHT OF THE NINE HISTORIES',14,teal,700,sp=1)
    text(40,206,'Difference modulo 7',17,navy,500)
    for i in range(6):
        center(82+i*65,239,i+1,16,grey,500)
    for a,(L,C,bg) in enumerate([([0,1,2],blue,pale),([1,2,4],teal,mint)]):
        Y=269+89*a
        counts=Counter((x-y)%7 for x in L for y in L)
        require([counts[i] for i in range(1,7)]==[[2,1,0,0,1,2],[1]*6][a])
        for i in range(6):
            x=82+i*65
            k=counts[i+1]
            rect(x-29,Y-19,58,43,bg if k<2 else C,6)
            center(x,Y+10,k,19,C if k<2 else '#FFFFFF',700)
        center(245,Y+48,'Shifts   '+', '.join(map(str,L)),17,C,600)
    center(248,462,'The squares give equal overlaps.',17,navy,600)
    text(518,207,'Mass in units of 1/180',17,grey,500)
    for i,(label,col) in enumerate([('Fresh',blue),('Tilted',gold)]):
        x=768+98*i
        rect(x,194,13,13,col,2)
        text(x+19,206,label,16,col,600)
    for y in [0,20,40]:
        Y=406-3*y
        line(552,Y,955,Y,rule,1)
        text(543,Y+6,y,14,grey,500,'end')
    for j,(col,m) in enumerate([(blue,[20]*9),(gold,[25 if i%7<2 else 16 for i in range(9)])]):
        require(sum(m)==180)
        c=[sum(m[i::7]) for i in range(7)]
        require(F(sum(abs(a*7-180) for a in c),2*7*180)==[F(10,63),F(17,63)][j])
        for i,k in enumerate(c):
            x=581+57*i
            xp=x-11+22*j
            rect(xp-9,406-3*k,18,3*k,col,2)
            center(xp,399-3*k,k,14,col,700)
            if j: center(x,428,i,15,grey,500)
    center(752,462,'Residues 0 and 1 gain a total of 1/9.',17,navy,600)
    finish('On the right the total variation from Haar rises from 10/63 to 17/63.')

if __name__=='__main__':
    radix()
    tilt()
    verify()
