"""Reproduce the two ACV trajectory plates for Chapter 21."""
from fractions import Fraction as F
import sys
from ch04_geometry import ROOT, center, text, line, dot, rect, require
from ch04_geometry import mint, teal, blue, pale, violet, lilac, sand, gold, navy, grey, rule, paper
from ch21_plate import head, finish, verify

sys.path.insert(0,str(ROOT/'Certificates'))
from ch21_directions import selected, table


def joint():
    t=table()
    counts=[sum(t[i,j] for j in range(5))//8 for i in range(5)]
    require(counts==[2,1,2,1,2])
    require(all(t[i,j]==counts[i]*counts[j] for i in range(5) for j in range(5)))
    excess=sum(max(F(c,64)-F(1,25),0) for c in t.values())
    require(excess==F(81,400))
    head(11,'Two readings from one path',
         'Each block has three pairs of waits, each pair either (1, 2) or (2, 1). The input is fixed modulo five.',
         'The two offsets have the same counts, two, one, two, one, two. The joint table has nine cells with '
         'four votes each out of sixty-four, giving a total variation distance of eighty-one over four hundred.')
    text(40,166,'ONE BLOCK    /    8 SETTINGS',14,teal,700,sp=1)
    for i,c in enumerate(counts):
        x=76+i*75
        for j in range(c):
            rect(x-26,270-j*43,52,39,teal if c==2 else blue,5)
            center(x,296-j*43,1,17,paper,650)
        center(x,340,i,18,navy,600)
    line(40,315,412,315)
    center(226,370,'Offset modulo five',16,grey,550)
    rect(40,397,370,78,mint,8)
    center(225,427,'Nine cells exceed 1 / 25',18,teal,650)
    center(225,456,'9 × (4 / 64 − 1 / 25) = 81 / 400',19,navy,650)
    line(447,159,447,474)
    text(482,166,'TWO BLOCKS    /    64 SETTINGS',14,teal,700,sp=1)
    text(493,207,'B₁',17,grey,600)
    for i in range(5):
        center(575+i*77,207,i,17,grey,600)
        center(504,248+i*46,i,17,grey,600)
        for j in range(5):
            n=t[i,j]
            fg,bg={1:(navy,sand),2:(blue,pale),4:(paper,teal)}[n]
            rect(539+77*j,222+46*i,72,41,bg,5)
            center(575+77*j,249+46*i,n,19,fg,650)
    center(727,476,'Columns give the second offset B₂',16,grey,550)
    finish('With the input fixed, recovering the two offsets from the two later residues just relabels these 25 cells.')


def packet():
    sel=selected()
    require(len(sel)==16 and [i for i,z in sel if i>=4000]==[4084])
    counts=[sum(z==j for i,z in sel) for j in range(5)]
    require(counts==[3,4,3,3,3])
    head(12,'Sixteen votes at twelve bits',
         'For y = 1 + 10t, retain four unordered pairs {1, 2}. Each of the sixteen orientations occurs once in 4,096 slots.',
         'A four by four table lists the selected indices and their terminal residues. The row at index 4084 is '
         'lost if the window ends before four thousand. The five terminal counts are three, four, three, three, three.')
    colors=[(blue,pale),(teal,mint),(gold,sand),(violet,lilac),(navy,rule)]
    text(40,166,'SELECTED INDEX   /   FINAL RESIDUE',14,teal,700,sp=1)
    for i,(t,z) in enumerate(sel):
        y=193+(i//4)*61
        x=40+(i%4)*131
        fg,bg=colors[z]
        rect(x,y,120,51,bg,6)
        text(x+10,y+32,t,18,navy,600)
        dot(x+95,y+25,15,fg)
        center(x+95,y+31,z,16,paper,650)
        if t>=4000:
            line(x,y+54,x+120,y+54,gold,3)
    text(40,466,'The cut t < 4,000 removes the underlined entry.',17,gold,600)
    line(587,155,587,477)
    text(616,166,'COUNTS MODULO FIVE',14,teal,700,sp=1)
    for i,c in enumerate(counts):
        fg,bg=colors[i]
        y=207+i*43
        center(634,y+5,i,17,fg,650)
        for j in range(c):
            rect(665+58*j,y-16,52,32,fg,5)
        center(932,y+6,c,18,navy,650)
    rect(616,418,342,58,mint,7)
    center(787,454,'TV = 4 / 16 − 1 / 5 = 1 / 20',19,teal,700)
    finish('The input residue is always one. The final votes are as evenly spread as sixteen observations allow.')


if __name__=='__main__':
    joint()
    packet()
    verify()
