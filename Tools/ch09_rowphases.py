"""Reproduce the two legal launch rows of Figure 9.22 in odd coordinates."""
from ch04_geometry import center, text, rect, dot, line, arrow, navy, grey, rule, paper, teal, require
from ch09_plate import head, finish, verify

head(22, 'Two births per phase from each starting point',
     'After one V, both 5 and 3 are available. Each row tries one last horizontal move after 0 to 8 more Vs.',
     'The two starting words are V and VA. Each gives three A births and three C births. The four outputs in phase zero are 113, 227, 17 and 35.')
colors = ['#1763AA','#087567','#A84823']
lights = ['#E4EFFD','#D9F3EC','#FCE7D9']
center(96,174,'Start',17,grey,600)
center(311,174,'Extra Vs',17,grey,600)
for d in range(9):
    center(406+64*d,174,d,18,navy,600)

by_phase = [[],[],[]]
for j,start in enumerate((5,3)):
    y=226+j*92
    dot(75,y,24,navy)
    center(75,y+7,start,22,paper,700)
    text(117,y-1,('1 → 5','1 → 5 → 3')[j],19,navy,600)
    text(117,y+22,('V','V then A')[j],16,grey,500)
    arrow(254,y,353,grey)
    x=start
    seen=set()
    for d in range(9):
        col=406+64*d
        typ='–CA'[x%3]
        if x%3:
            z=((2 if typ=='A' else 4)*x-1)//3
            b=((z+1)//2)%3
            by_phase[b].append(z)
            seen.add((typ,b))
            rect(col-27,y-32,54,64,lights[b],8)
            center(col,y-9,typ,16,colors[b],600)
            center(col,y+21,b,27,colors[b],700)
        else:
            rect(col-27,y-32,54,64,'#EFF1F1',8)
            center(col,y+6,'–',21,grey)
        x=4*x+1
    require(len(seen)==6)
require(by_phase[0]==[113,227,17,35])
line(40,373,960,373,rule)
text(40,405,'Each cell gives the last letter and output phase  u mod 3.  A dash means X is blocked.',18,grey)
for b in range(3):
    left=40+b*312
    rect(left,427,295,49,lights[b],7)
    dot(left+27,451,16,colors[b])
    center(left+27,457,b,18,paper,700)
    text(left+55,458,f'{len(by_phase[b])} births in phase {b}',19,colors[b],600)
finish('Phase 0 gives 113 and 227 from 5, plus 17 and 35 from 3. All four admit an immediate A.')
verify()
print('PASS | CH09-22 · two rows, twelve distinct births, four per trit')
