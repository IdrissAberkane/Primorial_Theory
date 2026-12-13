"""Recompute the nine-cell complementation and the physical AC square."""
from decimal import Decimal as D, localcontext
from itertools import product
from ch19_plate import head, finish, verify, text, line, require, navy, teal, grey, rect, cells
from ch04_geometry import center, right, mint, gold, sand, pale, blue, rule, lilac, violet

head(7,'Fifty-six visits reduce to two',
     'Add the row and column indices modulo 9. Complementing both lists preserves their centred counts.',
     'The first eight columns and seven rows give six visits to each residue plus one extra at 6 and 7. The bottom two cells of the last column give 6 and 7 once each.')
large=[0]*9
small=[0]*9
for j,i in product(range(9),repeat=2):
    t=(i+j)%9
    fg,bg=grey,'#EAF0F2'
    if i<8 and j<7:
        fg,bg=teal,mint
        large[t]+=1
    if i>=8 and j>=7:
        fg,bg=gold,sand
        small[t]+=1
    x=71+33*i
    y=169+33*j
    rect(x,y,30,30,bg,4)
    center(x+15,y+21,t,16,fg,650)
    if i==0:
        center(51,y+21,j,14,grey,500)
    if j==0:
        center(x+15,160,i,14,grey,500)
require([a-b for a,b in zip(large,small)]==[6]*9 and sum(large)==56 and sum(small)==2)
line(394,158,394,469)
for i,(label,vals,fg,bg) in enumerate([('Residue',range(9),grey,'#EAF0F2'),('8 × 7',large,teal,mint),('1 × 2',small,gold,sand)]):
    y=165+64*i
    text(418,y+29,label,18,fg,650)
    cells(501,y,460,vals,[(fg,bg)]*9,45)
line(418,364,960,364)
text(418,402,'Subtract six from every residue count.',21,navy,650)
text(418,436,'The two excess visits remain at 6 and 7.',19,grey,500)
finish('The short list is a translate of two different residues. Its unnormalized TV cost is 2 × (1 − 2/9) = 14/9.')

head(8,'The cost of one missing vertex',
     'From 5, use A then C with 25 Vs. Columns give the wait before A and rows the cumulative wait before C.',
     'At each of the nine legal settings the letter marks the final colour. Removing the earliest A endpoint lowers its share to about 24.5 percent. Both B and C exceed 37 percent.')
def advance(x,n):
    return ((3*x+1)*4**n-1)//3

def apply(x,b):
    require(b*x%3==1)
    return (b*x-1)//3

palette={2:('A',blue,pale),0:('B','#A02E3E','#FBE0E3'),1:('C',teal,mint)}
x0=112
letters=[]
with localcontext() as ctx:
    ctx.prec=55
    all_mass={r:D(0) for r in palette}
    for j,i in product(range(3),repeat=2):
        a,b=9*i,19+3*j
        y=advance(apply(advance(apply(advance(5,a),2),b-a),4),25-b)
        r=y%3
        letters.append(r)
        w=D(3*y+1)**(-D(9)/8)
        all_mass[r]+=w
        if not (i or j):
            removed=w
        name,fg,bg=palette[r]
        x,y1=x0+85*i,203+75*j
        if j==0:
            center(x+39,187,a,18,grey,600)
        if i==0:
            right(92,y1+40,b,18,grey,600)
        rect(x,y1,77,67,bg,6)
        center(x+39,y1+42,name,25,fg,700)
        if i==0 and j==0:
            line(x+10,y1+58,x+67,y1+9,navy,3)
    require(letters[0]==2 and all(letters.count(r)==3 for r in palette))
    center(233,467,'Crossed cell removed',18,navy,600)
    line(403,157,403,471)
    text(430,177,'Physical share at exponent 9/8',21,navy,650)
    center(713,216,'All nine',17,grey,600)
    center(886,216,'Eight retained',17,grey,600)
    total=sum(all_mass.values())
    for i,r in enumerate(palette):
        y1=240+67*i
        name,fg,bg=palette[r]
        full=all_mass[r]/total
        cut=(all_mass[r]-removed*(r==2))/(total-removed)
        require(abs(full-D(1)/3)<D('4.044e-15') and (cut>D('.37'))==(r!=2))
        rect(429,y1,50,45,bg,6)
        center(454,y1+30,name,22,fg,700)
        text(495,y1+29,f'Residue {r}',17,grey,500)
        center(713,y1+30,f'{100*full:.3f}%',21,navy,600)
        rect(813,y1,147,45,bg,6)
        center(886,y1+30,f'{100*cut:.3f}%',21,fg,700)
    text(430,471,f'The deleted vertex holds {100*removed/total:.3f}% of the mass.',18,navy,600)
finish('The three full shares agree to the precision shown. Their total variation from thirds is about 4.04 × 10⁻¹⁵.')
verify()
