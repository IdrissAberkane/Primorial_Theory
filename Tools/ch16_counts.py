"""Address counts and disjoint intervals, calculated directly from the displayed inputs."""
from ch16_plate import head, finish, verify, text, rect, line, require, navy, teal, grey, cells
from ch04_geometry import center, gold, sand, pale, mint, blue, paper, rule

def projection(values,m):
    return [sum(x%m==r for x in values) for r in range(m)]

head(1,'Nine addresses, seven integers, five residues',
     'The step-two translates overlap at 2 and 4. Each coloured square carries one address.',
     'Three rows of length three yield nine addresses, seven different integers and five residues. The two histograms differ at two and four.')
vals=[i+2*j for j in range(3) for i in range(3)]
for j in range(3):
    text(43,177+48*j,'j = '+str(j),18,grey,600)
    for i in range(3):
        a=i+2*j
        x=238+a*102
        rect(x-46,151+48*j,92,38,sand if vals.count(a)>1 else mint,6)
        center(x,177+48*j,a,20,gold if vals.count(a)>1 else teal,700)
line(40,303,960,303)
for j,(name,values) in enumerate([('Residue',range(5)),('All addresses',projection(vals,5)),('Distinct integers',projection(set(vals),5))]):
    y=315+56*j
    text(41,y+29,name,18,navy,600)
    cells(245,y,706,list(values),[(grey,paper) if not j else (gold,sand) if i in (2,4) else (blue,pale) for i in range(5)])
require(projection(vals,5)==[2,2,2,1,2])
finish('The two repeated integers increase the counts at residues 2 and 4. Every residue occurs under both laws.')
head(2,'One step opens a hole',
     'Hold the first interval at 0 through 3. Move the second interval from 9 through 12 to 10 through 13.',
     'Each half shows the four teal observations of the first interval and four blue observations of the second, by residue modulo five. The second choice leaves four empty.')
line(500,156,500,473)
for x,a in [(40,9),(530,10)]:
    counts=projection(list(range(4))+list(range(a,a+4)),5)
    text(x,176,f'Second start   {a}',20,navy,650)
    for r,n in enumerate(counts):
        cx=x+45+84*r
        center(cx,407,r,18,grey,600)
        for t in range(n):
            rect(cx-34,311-t*67,68,61,teal if r<4 and not t else blue,5)
            v=r if r<4 and not t else a+(r-a)%5
            center(cx,349-t*67,v,22,paper,600)
        if not n:
            rect(cx-34,311,68,61,sand,5)
            center(cx,349,'0 hits',16,gold,600)
    line(x,380,x+424,380)
    from fractions import Fraction
    d=Fraction(sum(abs(5*k-8) for k in counts),80)
    text(x,457,f'Counts   {"   ".join(map(str,counts))}       TV = {d}',18,navy,600)
finish('Equal weights, eight integers each. Starting at 9 attains the best possible split among five cells.')
verify()
