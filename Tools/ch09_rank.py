"""Compute the sorted ACV menus and the two launch marks of each output phase."""

import sys
from ch09_plate import ROOT, head, finish, verify
from ch04_geometry import (paper, navy, grey, teal, gold, blue, rule, mint, pale,
                           sand, center, text, line, rect, right, require, dot)
sys.path.insert(0, str(ROOT / 'Certificates'))
from ch09_rank import launch, hit, ranked, bound, gap_table
from ch09_mountain import levels


def menus():
    head(5, 'Paying for the first available direction',
         'One of the first two positions always allows an X. Choosing the other legal position costs at most two Vs.',
         'The ordered waits for the three possible input trits are (0, 2), (0, 1) and (1, 2). '
         'At free budget ten the guaranteed birth count increases from 222 to 1,008 per phase.')
    text(40,162,'LEGAL LETTER AFTER EACH WAIT',13,teal,700,sp=1)
    line(490,148,490,482)
    for x,label in zip((78,164,232,300,386,452),('u mod 3','0 Vs','1 V','2 Vs','First','Later')):
        center(x,201,label,15,grey,600)
    line(40,213,472,213)
    ticks = []
    for trit in range(3):
        y = 247 + trit * 55
        u = 3 + trit
        center(78,y+6,trit,19,navy,700)
        choices = []
        for t in range(3):
            z = launch(u,t)
            symbol = ('A','C','–')[z%3]
            bg,fg = ((pale,blue),(mint,teal),(paper,grey))[z%3]
            x = 164 + 68*t
            rect(x-28,y-19,56,38,bg,5)
            center(x,y+7,symbol,19,fg,700)
            if hit(z) is not None:
                choices.append(t)
        require(choices == [ranked(u,j)[0] for j in (0,1)])
        ticks.append(choices)
        for j,t in enumerate(choices):
            center(386+66*j,y+6,t,19,navy,600)
    require(ticks == [[0,2],[0,1],[1,2]])
    line(40,387,472,387)
    text(40,416,'Maximum wait by rank',17,navy,600)
    for j in (0,1):
        center(386+66*j,416,max(row[j] for row in ticks),20,teal,700)
    text(40,455,'A later group of three positions adds',16,grey)
    text(40,476,'three Vs to each cost.',16,grey)

    text(518,162,'GUARANTEED BIRTHS PER PHASE',13,teal,700,sp=1)
    center(529,201,'B',15,grey,600)
    right(624,201,'Both at 2',15,grey,600)
    right(719,201,'In order',15,teal,700)
    text(749,201,'Earlier plans + gains',15,navy,600)
    line(518,213,960,213)
    pairs=[]
    for B in range(11):
        old = sum(levels(B))
        new = 2*sum(bound(i,B) for i in range(B+1))
        require(old <= new)
        pairs.append((old,new))
    require(pairs[-1] == (222,1008))
    for B,(old,new) in enumerate(pairs):
        y=227 + B*24
        if B==10:
            rect(514,y-12,450,25,mint,4)
        center(529,y+5,B,15,navy,600)
        right(624,y+5,old,15,grey,600)
        right(719,y+5,f'{new:,}',15,teal,700)
        w0,w1 = (round(209*c/pairs[-1][1],4) for c in (old,new))
        rect(749,y-6,w0,12,grey)
        rect(round(749+w0,4),y-6,round(w1-w0,4),12,teal)
    finish('One target trit reserves 9 Vs. At B = 10 the same cap of 19 Vs gives 1,008 births per phase instead of 222.')


def gaps():
    q=9
    P=3*q
    head(6,'Two ways to reach each output trit pair',
         'Each row begins at its C mark. After 27 ticks the same mark returns. The A mark divides this cycle in two.',
         'For targets b = 0 to 8, the waits from C to A are 1, 7, 13, 19, 25, 4, 10, 16, 22. '
         'The maximum time from any start to either mark is 13 for b = 2 and 25 for b = 0.')
    x0,step=251,18
    center(73,161,'OUTPUT',13,navy,700)
    center(164,161,'INPUT u',13,navy,700)
    center(x0+P*step/2,161,'TICKS FROM THE C MARK',13,teal,700)
    center(828,161,'GAPS',13,navy,700)
    center(930,161,'WORST',13,navy,700)
    for x,label,col in ((73,'b mod 9',navy),(140,'C',teal),(188,'A',blue),
                        (800,'C to A',blue),(860,'A to C',grey),(930,'wait',navy)):
        center(x,187,label,15,col,600)
    for i in range(0,P+1,3):
        x=x0+i*step
        center(x,187,i,14,grey)
        line(x,200,x,484,rule,1,'2 4')
    line(40,197,960,197)
    distances = gap_table(q)
    require(distances == [1,7,13,19,25,4,10,16,22])
    waits=[]
    for b,d in enumerate(distances):
        y=215+31*b
        c=(3*b+1)*pow(4,-1,P)%P
        a=3*b*pow(2,-1,P)%P
        require(c%3 == 1 and a%3 == 0 and hit(c)%q == hit(a)%q == b)
        require(launch(c,d)%P == a)
        require((9*(2*4**(d-1)-1)*b - 2*(4**(d-1)-1))%(9*q)==0)
        worst=max(min((-start)%P,(d-start)%P) for start in range(P))
        require(worst == max(d,P-d)-1)
        waits.append(worst)
        for x,value,col in ((73,b,navy),(140,c,teal),(188,a,blue),(800,d,blue),(860,P-d,grey)):
            center(x,y+6,value,16,col,600)
        line(x0,y,x0+d*step,y,blue,3.8)
        line(x0+d*step,y,x0+P*step,y,grey,2.4)
        for i in range(1,P):
            if i != d:
                dot(x0+i*step,y,1.5,paper)
        for tick,color in ((0,teal),(d,blue),(P,teal)):
            dot(x0+tick*step,y,8,paper)
            dot(x0+tick*step,y,6.6,color)
        bg,col = {0:(sand,gold),2:(mint,teal)}.get(b,(paper,navy))
        rect(907,y-12,46,25,bg,5)
        center(930,y+6,worst,16,col,700)
    require((min(waits),max(waits)) == (13,25))
    finish('Input marks use u modulo 27. Subtract one from the longer gap to get the worst wait for target b.')


if __name__ == '__main__':
    menus()
    gaps()
    verify()
    print('PASS | three menus, eleven growth comparisons and nine target pairs modulo nine')
