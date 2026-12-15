"""Generate Figures 13.5a and 14.1a from the finite checks."""
import sys
import ch13_plate as digits
import ch14_plate as turns
from ch04_geometry import ROOT, navy, teal, grey, paper, pale, mint, sand, gold, label, center, text, line, rect, dot
sys.path.insert(0,str(ROOT/'Certificates'))
from ch13_repairs import exchange
from ch14_turns import hole, potential


def swap():
    flip,keep = exchange(3)
    digits.head('5a','How many entries survive a digit exchange?',
                'Modulo nine, exchanging the two ternary digits sends each input class to all three output classes.',
                'Each row contains one point for each output class. The identity map keeps the three diagonal entries. '
                'Any repair preserving congruence modulo three changes at least six entries.')
    label(47,174,'INPUT',navy)
    center(294,174,'Output class modulo 3',18,navy,600)
    for i in range(3):
        center(176+118*i,208,str(i),18,grey)
        center(70,254+78*i,str(i),18,grey)
    for x,y in enumerate(flip):
        i,j = x%3,y%3
        u,v = 176+j*118,247+i*78
        rect(u-55,v-33,110,66,teal if x in keep else pale,5)
        center(u,v+7,f'{x} → {y}',22,paper if x in keep else navy,600)
    line(506,164,506,466)
    label(559,185,'ONE ROW  ·  NINE ORDERED PAIRS',navy)
    for i in range(9):
        ok = i//3 == i%3
        rect(560+42*i,212,34,41,teal if ok else sand,4)
        center(577+42*i,239,'=' if ok else '≠',20,paper if ok else gold,700)
    text(559,291,'3 agree',20,teal,600)
    text(749,291,'6 disagree',20,gold,600)
    label(559,352,'ALL ROWS  ·  NINE ENTRIES',navy)
    for i in range(9):
        rect(560+42*i,374,34,34,teal if i in keep else sand,3)
        center(577+42*i,398,str(i),18,paper if i in keep else gold,600)
    text(559,447,'3 retained',20,teal,600)
    text(749,447,'6 repaired',20,gold,600)
    digits.finish('A repair can keep at most one entry per row. The identity keeps 0, 4 and 8, attaining both bounds.')
    digits.verify()


def clockwise():
    values = hole()
    turns.head('1a','A switch on the clockwise boundary',
               'The missing cell has spin +1. Either primitive alone gives its clockwise circulation of −1.',
               'Only the upper right vertex has nonzero potential. Switching the top edge alone gives minus two, '
               'the right edge alone gives zero. Making the same choice at both edges restores minus one.')
    label(44,175,'VERTEX POTENTIAL',navy)
    rect(130,234,196,171,pale,6)
    for i,(u,v,x,y) in enumerate([(130,405,51,2),(130,234,51,3),(326,234,52,3),(326,405,52,2)]):
        h = potential((x,y))
        a,b = [(130,234),(326,234),(326,405),(130,405)][i]
        col = [grey,teal,gold,grey][i]
        line(u,v,a,b,col,3)
        dx,dy = (a-u)/max(abs(a-u),abs(b-v)),(b-v)/max(abs(a-u),abs(b-v))
        px,py = (u+a)/2+7*dx,(v+b)/2+7*dy
        for sign in (-1,1):
            line(px,py,px-11*dx+sign*7*dy,py-11*dy+sign*7*dx,col,3)
        text(u+(22 if x==52 else -22),v+6,str(h),22,navy,700,'start' if x==52 else 'end')
    for u,v in [(130,405),(130,234),(326,234),(326,405)]:
        dot(u,v,6,navy)
    center(228,215,'Top',17,teal,700)
    text(347,326,'Right',17,gold,700)
    center(228,312,'(51, 5)',24,navy,600)
    center(228,342,'removed',17,grey)
    center(228,459,'Kept cells lie to the left.',17,grey)
    line(455,160,455,470)
    for x,t,c in [(535,'TOP',teal),(655,'RIGHT',gold),(847,'CIRCULATION',navy)]:
        center(x,180,t,15,c,700)
    for i,(top,right) in enumerate([('G','G'),('H','G'),('G','H'),('H','H')]):
        y=227+i*60
        if i in (0,3):
            rect(486,y-27,465,52,mint,4)
        for x,t,c in [(535,top,teal),(655,right,gold),(847,str(values[i]).replace('-','−'),navy)]:
            center(x,y+7,t,22,c,600)
    center(714,462,'G uses vertical edges. H uses horizontal edges.',17,grey)
    turns.finish('Only the change at the upper right corner contributes. Its sign is the outgoing choice minus the incoming one.')
    turns.verify()


if __name__ == '__main__':
    swap()
    clockwise()
    print('PASS | Figures 13.5a and 14.1a, digit repair and clockwise circulation')
