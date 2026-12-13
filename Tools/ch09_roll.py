"""Recompute the four Chapter 9 plates on repeated phase folding."""
import sys
from ch04_geometry import (ROOT, arrow, blue, center, dot, grey, line, mint, navy,
    pale, paper, rect, require, right, rule, teal, text, gold, sand, violet, lilac)
from ch09_plate import finish, head, verify
sys.path.insert(0,str(ROOT/'Certificates'))
from ch09_fold import hor, clock


def lifts():
    head(27,'One path tests all three values of the next trit',
         'All three launches have tick 40 modulo 729. The last column gives the launch tick modulo 2,187.',
         'The three launches 3077, 1619 and 161 take four As each. Modulo 2187 they occupy the three lifts of one phase.')
    p = clock(2187)
    for x,label in [(96,'Vs used'),(229,'Launch'),(382,'A'),(502,'A²'),(622,'A³'),(742,'A⁴'),(897,'Launch tick')]:
        center(x,166,label,16,grey,600)
    line(817,149,817,406,rule)
    for j,(v,op,x,c,bg) in enumerate([(6,'V',3077,gold,sand),(7,'A',1619,blue,pale),(8,'C',161,teal,mint)]):
        y=213+j*76
        rect(40,y-31,757,62,bg,8)
        center(96,y+8,v,24,c,700)
        dot(162,y,16,c)
        center(162,y+6,op,16,paper,700)
        center(228,y+8,x,25,c,700)
        require(p[x%2187]==40+729*j)
        center(897,y+8,p[x%2187],24,c,700)
        for t in range(1,5):
            require(x%3==2)
            x=hor(x)
            xp=262+t*120
            arrow(xp-88 if t>1 else xp-105,y,xp-47,c)
            center(xp,y+8,x,23,navy,600)
        require(x==607-288*j)
    rect(40,417,919,63,navy,8)
    text(64,456,'At eight Vs',20,paper,600)
    for xp,num in [(313,31),(501,41),(689,27)]:center(xp,458,num,26,paper,700)
    for xp,letter,tint in [(407,'C','#8CF0CD'),(595,'A','#A9D2FF')]:
        arrow(xp-53,455,xp+53,tint)
        center(xp,446,letter,17,tint,700)
    right(934,456,'No extra V',20,paper,600)
    finish('The launch values decrease by 1,458 each time. After four As, the difference has fallen to 288.')


def coverage():
    head(28,'How fast the 243 phases fill',
         'Each column counts distinct phases reached from 1. The panels hold different budgets fixed.',
         'With eight Vs and zero through seven X moves the counts rise from nine to 243. All X depths suffice at seven Vs.')
    row=[(1,0)]
    points=[(1,0,0)]
    for v in range(1,9):
        nxt=[]
        for x,k in row:
            x=4*x+1
            while x is not None:
                require(k<=40)
                nxt.append((x,k))
                points.append((x,k,v))
                x,k=hor(x),k+1
        row=nxt
    left=[len({x%243 for x,k,v in points if k<=j}) for j in range(8)]
    rightcols=[len({x%243 for x,k,v in points if v<=j}) for j in range(8)]
    require(left==[9,33,74,128,187,221,236,243])
    require(rightcols==[1,3,9,27,68,161,235,243])
    line(500,156,500,473,rule)
    for x0,bars,caption,label,col in [(49,left,'At most eight Vs','X ceiling',teal),(529,rightcols,'All legal X depths','V ceiling',blue)]:
        center(x0+208,181,caption,20,navy,700)
        for y in (237,417):line(x0,y,x0+417,y,rule)
        for j,num in enumerate(bars):
            x=x0+26+52*j
            ht=180*num/243
            rect(x-17,417-ht,34,ht,col if num<243 else gold,1)
            center(x,408-ht,num,16,col if num<243 else gold,700)
            center(x,440,j,17,grey,600)
        center(x0+208,474,label,16,navy,600)
    finish('Both panels allow a final V run. At the six-V ceiling exactly eight phases are absent.')


def signed():
    head(29,'Two horizontal letters and a signed base-four count',
         'At modulus 243 the C then A pattern gives the three coefficients −16, −4 and +1.',
         'The sixty-four triples of digits zero through three give every integer from minus sixty to three once.')
    vals=[]
    for a in range(4):
        for b in range(4):
            for c in range(4):
                z=-16*a-4*b+c
                require(z+60==16*(3-a)+4*(3-b)+c)
                vals.append(z)
    require(sorted(vals)==list(range(-60,4)))
    text(50,175,'First wait',17,grey,600)
    text(248,175,'Second wait',17,grey,600)
    text(481,175,'Tail',17,grey,600)
    text(689,175,'After adding 60',17,grey,600)
    for x,t,c,bg in [(42,'−16a',teal,mint),(243,'−4b',blue,pale),(460,'+ c',violet,lilac),(657,'16(3 − a) + 4(3 − b) + c',navy,'#EAF0F2')]:
        w=301 if x==657 else 137
        rect(x,190,w,60,bg,7)
        center(x+w/2,228,t,22,c,700)
    for x in (186,398,604):arrow(x,220,x+40,grey)
    text(44,297,'One interval for each choice of a',18,navy,600)
    for i,c in enumerate([blue,teal,violet,gold]):
        xx=43+i*232
        a=3-i
        seq=sorted(vals[16*a:16*a+16])
        for j,v in enumerate(seq):
            rect(xx+13*j,333,11,51,c,2)
            if j%4==0:line(xx+13*j,319,xx+13*j,329,c,2)
        text(xx,409,seq[0],16,c,700)
        right(xx+206,409,seq[-1],16,c,700)
        center(xx+103,453,'a = '+str(a),20,navy,600)
    finish('Each run of 27 coefficients covers all 243 phases when the final wait ranges over nine consecutive values.')


def blocks():
    head(30,'Three controls for fifteen trits',
         'Each control sets its own block. The later controls preserve every trit already set.',
         'At n=3, d=5 and L=5 the starting positions are 0, 6, 13. The block lengths are 6, 7 and 2.')
    labels=[(0,6,'First wait',teal,mint),(6,13,'One moving position',blue,pale),(13,15,'A pair',violet,lilac)]
    require(sum(b-a for a,b,*_ in labels)==15)
    for a,b,tag,c,bg in labels:
        x=50+60*a
        center(x+30*(b-a)-4,188,tag,18,c,700)
        for j in range(a,b):
            rect(50+60*j,207,52,61,bg,5)
            center(76+60*j,245,j,21,c,700)
        center(x+30*(b-a)-4,298,str(b-a)+' trits',17,c,600)
    for j,(expr,val) in enumerate([('First wait','3⁶ choices'),('One position','3⁷ choices'),('Matched pair','3² choices')]):
        x=51+j*308
        c=labels[j][3]
        rect(x,346,275,104,c,8)
        center(x+138,385,expr,18,paper,600)
        center(x+138,424,val,24,paper,700)
    finish('Trit 0 is the least significant. The 14,348,907 schedules all use the same number of Vs.')

lifts()
coverage()
signed()
blocks()
verify()
print('PASS | CH09 9.27–30, three lifts, two counts, signed digits and three controls')
