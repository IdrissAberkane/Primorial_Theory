"""Reproduce the two third-order inversion examples, CH22 B."""
import sys
from ch22_plate import ROOT, head, finish, verify, text, rect, line, require, navy, teal, grey, cells
from ch04_geometry import center, dot, gold, sand, blue, mint, rule, violet, pale, paper
sys.path.insert(0,str(ROOT/'Certificates'))
from ch22_phases import pairs,triples


def shifts():
    head(3,'Translation cancels in a second difference',
         'Take three independent draws X, Y, Z from each allowed set. The seven bins count X + Y − 2Z modulo 7.',
         'The two translated sets have identical counts 3, 5, 5, 3, 5, 3, 3. Reflection reverses the counts and preserves bin zero.')
    B=(0,1,3)
    ref=triples(B,7)
    for x,lab in [(41,'Allowed set'),(297,'Residues'),(619,'Counts by second difference')]:
        text(x,164,lab,17,navy,630)
    for j in range(7):
        center(306+35*j,196,j,14,grey,520)
        center(633+48*j,196,j,14,grey,520)
    for i,(tag,S,c,bg) in enumerate([('Original',B,teal,mint),
            ('Shift by two',tuple((x+2)%7 for x in B),blue,pale),
            ('Reflection',tuple(sorted((-x)%7 for x in B)),gold,sand)]):
        y=248+93*i
        line(42,y+44,960,y+44)
        text(41,y-3,tag,19,c,660)
        text(41,y+22,'{'+', '.join(map(str,S))+'}',17,navy,510)
        vals=triples(S,7)
        require(vals==ref if i<2 else all(vals[j]==ref[-j] for j in range(7)))
        for j,v in enumerate(vals):
            dot(306+35*j,y,11,c if j in S else rule)
            x=633+48*j
            rect(x-18,y-32,36,64,bg,5)
            rect(x-18,y+32-v*11,36,11*v,c,4)
            center(x,y+20,v,17,paper,660)
    finish('All 27 ordered triples count, including repeated draws. The reflection exchanges bins 1 and 6, 2 and 5, 3 and 4.')


def hidden():
    head(4,'Identical pair counts, two different triple profiles',
         'At thirteen, both allowed sets contain six residues. Their first difference appears when three draws enter.',
         'Pair counts agree on all thirteen residues. The triple counts have maximum 18 for the first set and 19 for the second. Every triple row totals 216.')
    A=(0,1,2,3,6,10)
    B=(0,1,2,4,5,8)
    require(pairs(A,13)==pairs(B,13) and max(triples(A,13))==18 and max(triples(B,13))==19)
    for y,tag,S,c in [(160,'A',A,teal),(191,'B',B,blue)]:
        text(43,y+5,'Allowed set '+tag,16,c,680)
        for j in range(13):
            x=round(199+760*(j+.5)/13)
            dot(x,y,13,c if j in S else rule)
            center(x,y+5,j,14,paper if j in S else grey,680)
    line(41,216,960,216)
    for j in range(13):
        center(round(199+760*(j+.5)/13),242,j,14,grey,540)
    text(42,242,'Bin',15,grey,650)
    text(42,283,'Pairs A and B',17,navy,620)
    cells(199,252,760,pairs(A,13),[(navy,'#E8EEEF')]*13,44)
    line(41,312,960,312)
    for i,(S,tag,c,bg) in enumerate([(A,'A',teal,mint),(B,'B',blue,pale)]):
        y=326+55*i
        t=triples(S,13)
        text(42,y+30,'Triples '+tag,17,c,650)
        cells(199,y,760,t,[(gold,sand) if x==max(t) else (c,bg) for x in t],46)
    center(579,465,'Highlighted bins attain the largest count in their own row.',16,gold,610)
    finish('Pairs use X − Z. Triples use X + Y − 2Z. An affine relabelling can only permute the bins.')


if __name__=='__main__':
    shifts()
    hidden()
    verify()
    print('PASS CH22 phases figures | 22.3 and 22.4')
