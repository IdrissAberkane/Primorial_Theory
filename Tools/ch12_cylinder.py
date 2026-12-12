"""Reproduce the two ACV spin-history plates."""
from collections import Counter
import sys
from ch12_plate import head, finish, verify, ROOT
from ch04_geometry import (paper, teal, grey, navy, pale, mint, blue, gold,
                            sand, rule, rect, text, center, line, require)
sys.path.insert(0,str(ROOT/'Certificates'))
from ch12_cylinder import walk, spins, half_bit, cell


def tables():
    head(9, 'One word, two prime observations',
         'The word AV sends   5 + 6t   to   3 + 4t   and then to   13 + 16t.   Each column follows one start.',
         'All spin histories modulo 5 and 7. The highlighted columns give t = 9 modulo 35, '
         'hence 59 to 39 to 157. Only five histories occur modulo 5 and seven modulo 7.')
    mids = ((5,151,4),(7,564,2))
    for q,start,mark in mids:
        tx = start-108
        text(tx,171,'MODULO '+str(q),15,teal,700,sp=1)
        text(tx,202,'t  mod  '+str(q),16,grey,500)
        rows = [spins(walk('AV',5+6*j),q) for j in range(q)]
        require(len(set(rows))==q)
        center(start+60*mark,171,'t = 9',16,blue,700)
        for i,s in enumerate(('Start','After A','After V')):
            text(tx,252+55*i,s,17,navy,600)
        for j,row in enumerate(rows):
            x = start+60*j
            if j == mark:
                rect(x-30,180,60,205,blue,7)
            center(x,202,str(j),18,paper if j==mark else grey,700)
            for i,v in enumerate(row):
                fg,bg,label = {1:(teal,mint,'+'),-1:(gold,sand,'−'),0:(grey,'#E6E9EA','0')}[v]
                rect(x-26,221+55*i,52,48,bg,4)
                center(x,253+55*i,label,24,fg,700)
    line(427,155,427,386)
    rect(40,405,920,73,pale,6)
    text(55,433,'THE MARKED PAIR',14,blue,700,sp=1)
    text(55,461,'t = 9  mod  35',19,navy,600)
    text(312,452,'59   →   39   →   157',24,navy,700)
    text(647,433,'mod 5      −     −     +',19,navy,600)
    text(647,461,'mod 7      +     −     +',19,navy,600)
    require(spins((59,39,157),5)==(-1,-1,1) and spins((59,39,157),7)==(1,-1,1))
    finish('Any left column can pair with any right column. Exactly 35 combined histories occur as t runs from 0 to 34.')


def bits():
    head(10, 'Four independent bits on a single circle',
         'One half-turn of the phase is enough. On the other half, these four rows repeat exactly.',
         'Bits from the AV slopes 6, 4 and 16. The second bit at A has frequency 8. '
         'Each of the sixteen four-bit patterns fills three of the forty-eight equal cells.')
    text(40,161,'AV  /  CONTINUOUS PHASE',14,teal,700,sp=1)
    rect(708,146,15,15,teal,3)
    text(735,160,'Bit 0',16,navy,500)
    rect(838,146,15,15,gold,3)
    text(865,160,'Bit 1',16,navy,500)
    cols = Counter()
    for i,(label,b) in enumerate((('Start   ·   6',6),('A   ·   4',4),('A   ·   8',8),('V   ·   16',16))):
        y = 176+31*i
        text(40,y+20,label,16,navy,600)
        for j in range(48):
            v = half_bit(b,j,96)
            rect(140+17*j,y,16,26,gold if v else teal,1)
    for j in range(48):
        code = sum(half_bit(b,j,96)*power for b,power in zip((6,4,8,16),(8,4,2,1)))
        cols[code] += 1
        center(148+17*j,317,format(code,'X'),12,navy,600)
    require(cols==Counter({i:3 for i in range(16)}))
    text(40,317,'Code',15,grey,500)
    text(40,350,'Each code from 0 to F fills 3 of 48 cells. Read the bits from top to bottom.',17,navy,500)
    line(40,367,960,367)
    text(40,397,'SAMPLE AT q = 101',14,teal,700,sp=1)
    text(40,428,'98 active starts',18,navy,600)
    text(40,457,'3 neutral starts',18,grey,500)
    counts=cell('AV',101,(2,4,2))
    require(Counter(counts)==Counter({6:14,7:2}))
    for j,c in enumerate(counts):
        x=257+j*44
        rect(x,448-10*c,38,10*c,blue if c==7 else pale,3)
        center(x+19,438,c,18,paper if c==7 else navy,700)
        center(x+19,471,format(j,'X'),15,grey,500)
    finish('Finite prime sampling leaves a trace. Codes 3 and E occur seven times each, the other fourteen six times each.')


if __name__ == '__main__':
    tables()
    bits()
    verify()
    print('PASS | 35 spin histories, 48 phase cells and 101 prime samples')
