"""Recompute both packet examples for Chapter 19, part A."""
from fractions import Fraction as F
from itertools import combinations
from ch19_plate import head, finish, verify, text, rect, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, blue, mint, rule, pale


def overlap():
    head(1,'Two triples share the middle votes',
         'Each integer has one vote. Both packets take half a vote from each of their three positions.',
         'The triples zero to two and one to three each contribute one and a half. The two unused halves occupy integers zero and three, which have the same residue modulo three.')
    packets=[range(3),range(1,4)]
    price=[0,2,0,0]
    half=F(1,2)
    require(all(sum(price[i] for i in row)==2 for row in packets))
    require(all({x%3 for x in row}=={0,1,2} for row in packets))
    text(40,168,'ATOM CAPACITY',14,teal,700,sp=1)
    text(630,168,'MASS AT EACH RESIDUE',14,teal,700,sp=1)
    line(584,150,584,475)
    values=[[half if i in row else F(0) for i in range(4)] for row in packets]
    values.append([1-sum(row[i] for row in values) for i in range(4)])
    require(values[-1]==[half,0,0,half])
    palette=[(teal,mint),(blue,pale),(gold,sand)]
    for i in range(4):
        x=164+108*i
        center(x,208,f'n = {i}',16,grey,600)
        y=226
        for k,row in enumerate(values):
            if row[i]:
                fg,bg=palette[k]
                rect(x-48,y,96,79,bg,6)
                center(x,y+47,['A   ½','B   ½','Left   ½'][k],20,fg,650)
                y+=84
        center(x,447,price[i],20,navy,660)
    text(40,272,'First ½',16,grey,550)
    text(40,355,'Next ½',16,grey,550)
    line(40,411,545,411)
    text(40,447,'Price',17,navy,650)
    for r in range(3):
        center(791+64*r,208,r,17,grey,600)
    for k,row in enumerate(values):
        y=254+56*k
        fg,bg=palette[k]
        text(630,y+6,['Packet A','Packet B','Left over'][k],17,fg,610)
        for r in range(3):
            mass=sum(row[i] for i in range(4) if i%3==r)
            x=791+64*r
            rect(x-29,y-23,58,46,bg if mass else '#F0F2EF',6)
            center(x,y+6,'½' if mass==half else mass,20,fg if mass else grey,640)
    line(630,411,956,411)
    text(630,447,'Total',17,navy,650)
    for r in range(3):
        center(791+64*r,447,sum(i%3==r for i in range(4)),20,navy,660)
    finish('A price of two at integer 1 covers both packets. The three packed votes save exactly two units of error.')


def layers():
    head(2,'Keep drawing from the surviving labels',
         'Each colour marks one type of layer. The charge is its mass times its distance from uniform modulo three.',
         'The three labels hold one, two and four votes. The first draw uses all labels. The second uses two. The last two draws use one each, giving a total charge of two.')
    n=[1,2,4]
    palette=[(teal,mint),(blue,pale),(gold,sand),(gold,sand)]
    sizes=[sum(a>k for a in n) for k in range(max(n))]
    costs=[F(k*(3-k),3) for k in sizes]
    require(sum(costs)==F(sum(abs(x-y) for x,y in combinations(n,2)),3)==2)
    text(40,168,'VOTES BY RESIDUE',14,teal,700,sp=1)
    for j in range(3):
        for k in range(n[j]):
            x=119+122*j
            y=401-57*k
            fg,bg=palette[k]
            rect(x-57,y-24,114,49,bg,6)
            center(x,y+7,1,21,fg,680)
        center(119+j*122,462,f'Label {j}',16,grey,600)
    line(465,150,465,476)
    for x,label in [(500,'DRAW'),(679,'MASS'),(789,'TV'),(882,'CHARGE')]:
        text(x,168,label,14,teal,700,sp=1)
    for k in range(len(sizes)):
        y=401-k*57
        fg,bg=palette[k]
        text(500,y+6,['1   All three','2   Two labels','3   One label','4   One label'][k],17,fg,590)
        center(704,y+6,sizes[k],19,navy,570)
        center(802,y+6,F(3-sizes[k],3),19,navy,570)
        rect(875,y-22,80,44,bg,6)
        center(915,y+6,costs[k],19,fg,660)
    line(500,435,955,435)
    text(500,465,'Total',18,navy,650)
    center(704,465,sum(sizes),19,navy,650)
    center(915,465,sum(costs),19,navy,650)
    finish('The separate charges sum to two. The actual count error is 5/3 because some signed errors cancel.')


if __name__=='__main__':
    overlap()
    layers()
    verify()
    print('PASS CH19 cover figures | 19.1 and 19.2')
