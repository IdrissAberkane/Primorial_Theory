"""Recompute the equal-cost swap tree and the aligned sibling contrast."""
from itertools import product
import sys
from ch19_plate import head, finish, verify, text, line, require, navy, teal, grey, rect, cells, ROOT
from ch04_geometry import center, right, mint, gold, sand, pale, blue, rule, lilac, violet
sys.path.insert(0,str(ROOT/'Certificates'))
from ch19_cooperation import affine, example, tv

head(15,'Three swaps at the same expenditure',
     'Each pair is either (1, 2) or (2, 1). The six exponents always sum to 9. Read the resulting offsets modulo 5.',
     'The eight settings produce counts two, one, two, one, two at the five residues. Each row on the right opens one further independent swap.')
a,b=(1,2),(2,1)
for x,name in zip((86,181,276,361,437),('Pair 1','Pair 2','Pair 3','B₆','mod 5')):
    center(x,165,name,16,grey,650)
for i,choices in enumerate(product((a,b),repeat=3)):
    y=180+38*i
    v,e=affine(sum(choices,()))
    require(e==9)
    for x,p in zip((86,181,276),choices):
        fg,bg=(teal,mint) if p==a else (blue,pale)
        rect(x-43,y,86,32,bg,4)
        center(x,y+22,f'{p[0]}, {p[1]}',17,fg,650)
    center(361,y+22,v,17,navy,550)
    center(437,y+22,v%5,18,gold,650)
line(480,153,480,479)
text(508,165,'Extra choice',16,grey,650)
for r in range(5):
    center(680+62*r,165,r,16,grey,650)
base=affine(3*a)[0]
for j in range(4):
    ys=183+64*j
    values=[affine(sum(t,())+a*(3-j))[0] for t in product((a,b),repeat=j)]
    counts=[sum(v%5==r for v in values) for r in range(5)]
    if not j:
        label='No swap'
    else:
        inc=affine(a*(j-1)+b+a*(3-j))[0]-base
        label=f'+{inc}  (≡ {inc%5})'
    text(508,ys+26,label,17,navy,600)
    cells(649,ys,310,counts,[(grey,'#EFF3F3') if not n else (gold,sand) if j==3 else (teal,mint) for n in counts],39)
require(counts==[2,1,2,1,2])
line(508,428,960,428)
text(508,463,'TV from fifths',18,navy,600)
right(953,463,str(tv([u%5 for u in values],5)),23,gold,700)
finish('Each new row adds a shifted copy of the preceding counts. The eight offsets occupy all five residues.')
head(16,'How much spin cancels inside sibling triples?',
     'Odd inputs from 2²⁰ to 2²¹, with eight accelerated steps. Select ancestors congruent to 1 modulo 3.',
     'Among 728 selected triples the absolute terms of the spin contrast total 15,828. Taking differences first reduces that to 4,132 and summing with signs gives 1,368. The two uncovered groups contribute 62,701 and 55,076.')
d,sample=example()
lo,z,e,tri,spins=sample
text(40,173,f'{d["labeltriples"]} selected triples',21,navy,700)
text(40,204,'The contrast uses coefficients 0, +1, −1.',17,grey,500)
for i,(label,key,fg) in enumerate([('Separate magnitudes','tpre',blue),('Paired magnitudes','tmag',teal),('Signed total','tsum',gold)]):
    y=235+70*i
    v=d[key]
    text(40,y,label,17,navy,600)
    right(456,y,f'{v:,}',19,fg,700)
    rect(40,y+11,416,17,'#EDF2F3',4)
    rect(40,y+11,round(416*v/d['tpre'],2),17,fg,4)
line(490,153,490,473)
text(517,173,f'One ancestor   ·   {z:,}',21,navy,700)
text(517,204,f'Same total exponent {e} in the first block.',17,grey,500)
for x,name in zip([563,677,797,913],['Residue','Input','Spin','Term']):
    center(x,244,name,16,grey,650)
for r,(y,v) in enumerate(zip(tri,spins)):
    row=259+43*r
    fg,bg=[(grey,'#EDF2F3'),(teal,mint),(gold,sand)][r]
    rect(517,row,442,36,bg,4)
    for x,u in zip([563,677,797,913],[r,f'{y:,}',v,v*[0,1,-1][r]]):
        center(x,row+24,str(u).replace('-','−'),17,fg,650)
text(518,421,'Triple contrast',17,navy,600)
right(943,421,str(spins[1]-spins[2]).replace('-','−'),20,gold,700)
line(40,440,960,440)
text(40,475,'Full contrast',17,navy,650)
right(960,475,f"{d['tsum']:,} from triples   +   {d['unpaired']:,} unmatched   +   {d['highsum']:,} above 16   =   {d['contrast']:,}",18,navy,650)
finish('Each block holds 65,536 odd inputs. Match by rank within each residue at fixed ancestor and exponent.')
verify()
