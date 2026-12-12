"""Reproduce the two opening figures of Chapter 9 from exact budget rows."""

import sys
from ch09_plate import ROOT, head, finish, verify
from ch04_geometry import (paper, navy, grey, teal, gold, blue, violet, rule, mint,
                           pale, sand, center, text, line, rect, right, require)
sys.path.insert(0, str(ROOT / 'Certificates'))
from ch09_mountain import rows, levels, counts


def launches():
    data = sorted(rows(2, 1, 3), key=lambda row: (row[0][0][0], row[1], row[0][0][1]))
    require(len(data) == 8)
    head(1, 'Eight births in every ternary phase',
         'Two X actions from 1. Spend at most one extra packet of three Vs before the first X.',
         'Each row contains one blue zero, one green one and one red two. '
         'At right, the launch giving zero has a total V cost of at most 11 in all eight rows.')
    for x, label in ((70,'X pair'),(150,'Packets'),(236,'First Vs'),(320,'First u')):
        center(x, 183, label, 15, grey, 600)
    center(511, 160, 'FINAL TRIT BY LAUNCH', 13, navy, 700)
    for i in range(3):
        center(431+80*i, 183, 'n = '+str(i), 15, grey, 500)
    center(818, 160, 'CHOOSING PHASE ZERO', 13, blue, 700)
    for x,label in ((718,'Last Vs'),(802,'Total Vs'),(912,'Final u')):
        center(x,183,label,15,grey,600)
    line(40,193,960,193)
    line(370,148,370,480)
    line(652,148,652,480)
    out = []
    for i, (plan, a, u, paid, seq) in enumerate(data):
        y = 214 + 35*i
        (first, packet), = plan
        if i and i % 2 == 0:
            line(40,y-18,960,y-18)
        for x,value in ((70,first+a),(150,packet),(236,paid),(320,f'{u:,}')):
            center(x,y+5,value,16,navy,600 if x == 70 else 400)
        require(sorted(z % 3 for z,*_ in seq) == [0,1,2])
        for j,(z,total,word,t) in enumerate(seq):
            b=z % 3
            x=431+80*j
            rect(x-32,y-13,64,26,[blue,mint,sand][b],5)
            center(x,y+6,b,17,[paper,teal,gold][b],700)
            if b == 0:
                center(718,y+5,t,16,grey)
                center(802,y+5,total,16,navy,600)
                right(953,y+5,f'{z:,}',16,blue,600)
                out.append((z,total))
    require(len(set(z for z,_ in out)) == 8 and max(cost for _,cost in out) == 11)
    require(max(cost for *_,seq in data for _,cost,_,_ in seq) == 14)
    finish('The initial V is included. A cap of 14 covers every target. The eight blue entries need at most 11.')


def fibonacci():
    vals = counts(10)
    layers = levels(10)
    require(vals == [2,2,6,6,14,18,34,50,86,134,222])
    require(layers == [2,12,48,64,32,64])
    colors = [navy,teal,blue,gold,violet,'#C79722']
    head(2,'How 222 births arise in one phase',
         'Reserve the last launch and the initial V. The free budget B pays for all earlier X actions.',
         'Bars from B zero to ten show 2, 2, 6, 6, 14, 18, 34, 50, 86, 134, 222. '
         'At ten the six depths contribute 2, 12, 48, 64, 32 and 64 births.')
    text(40,161,'GUARANTEED BIRTHS PER PHASE',13,teal,700,sp=1)
    line(625,148,625,478)
    for tick in (0,50,100,150,200):
        y = 437 - tick*1.10
        line(72,y,601,y,rule,1,'4 4' if tick else '')
        right(65,y+5,tick,13,grey)
    for i,num in enumerate(vals):
        x=95+i*48
        y=437
        for j,cnt in enumerate(levels(i)):
            y -= cnt*1.10
            rect(x-17,round(y,3),34,round(cnt*1.10,3),colors[j])
        center(x, round(y,3)-9,num,16,navy,700)
        center(x,462,i,15,grey,500)
    center(50,462,'B',15,navy,700)
    text(655,161,'DEPTHS AT B = 10',13,teal,700,sp=1)
    center(707,195,'X count',15,grey,600)
    center(823,195,'Packet cap',15,grey,600)
    right(957,195,'Births',15,grey,600)
    line(655,205,958,205)
    for i,n in enumerate(layers):
        y=229+34*i
        rect(658,y-13,17,17,colors[i],3)
        center(707,y,i+1,17,navy,600)
        center(823,y,(10-2*i)//3,17,grey)
        right(957,y,n,17,navy,600)
    line(655,415,958,415)
    text(655,445,'All six depths',17,navy,600)
    right(957,445,sum(layers),21,teal,700)
    finish('With one target trit, B = 10 means at most 19 Vs. The recurrence gives 2 × 86 + 50 = 222.')


if __name__ == '__main__':
    launches()
    fibonacci()
    verify()
    print('PASS | 24 legal last launches and eleven Fibonacci budget columns')
