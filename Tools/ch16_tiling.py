"""Bijection, residual period and two different minimum costs."""
from ch16_plate import head,finish,verify,text,line,require,navy,teal,grey,cells
from ch04_geometry import center,gold,sand,blue,pale,mint,paper,rect,violet,lilac
head(5,'Two incomplete directions tile a clock of twelve',
     'The entry in row i and column j is 8i + 3j modulo 12. Every cell has exactly one address.',
     'Step three chooses a column modulo four. Step eight then visits all three members of that column. The highlighted solution to target eleven is row one column one.')
rows=[[(8*i+3*j)%12 for j in range(4)] for i in range(3)]
require(sorted(sum(rows,[]))==list(range(12)))
colors=[(teal,mint),(blue,pale),(violet,lilac),(gold,sand)]
for j in range(4):
    center(183+101*j,180,f'j = {j}',18,grey,600)
    center(183+101*j,424,'≡ '+str(3*j%4),18,colors[j][0],700)
for i,row in enumerate(rows):
    text(40,237+66*i,'i = '+str(i),18,grey,600)
    cells(132,202+66*i,404,row,[(paper,navy) if v==11 else colors[j] for j,v in enumerate(row)],56)
text(40,424,'mod 4',17,grey,600)
line(566,166,566,460)
text(606,181,'TARGET  11',16,teal,700,sp=1.5)
for y,t,c in [(230,'First choose the column',navy),(269,'3j ≡ 11 ≡ 3  (mod 4)',blue),(310,'This gives j = 1.',grey),(367,'Then choose the row',navy),(406,'8i ≡ 11 − 3 ≡ 8  (mod 12)',teal),(447,'Only i = 1 fits.',grey)]:
    text(606,y,t,21,c,650 if c!=grey else 400)
finish('The successive moduli are 12, 4 and 1. Their ratios 3 and 4 prescribe the dimensions of the tile.')
head(6,'The shortest repeat and the cheapest cover',
     'Shorten the preceding rectangle to two columns. Below, change the target clock to seven.',
     'The pattern one zero zero one repeats three times. On seven cells a three by three box with steps one and three costs four. Balanced visits cost six.')
text(40,175,'MODULO 12     /     STEPS  8, 3     /     LENGTHS  3, 2',15,teal,700,sp=1)
vals=[(8*i+3*j)%12 for i in range(3) for j in range(2)]
counts=[vals.count(r) for r in range(12)]
require(counts==[1,0,0,1]*3)
for j in range(3):
    cells(40+310*j,196,300,counts[4*j:4*j+4],[(teal,mint) if k else (grey,'#EDF0EF') for k in counts[4*j:4*j+4]])
    center(190+310*j,270,'Residues '+str(4*j)+' to '+str(4*j+3),17,grey)
line(40,293,960,293)
text(40,330,'MODULO 7     /     STEPS  1, 3     /     COST  (L₁ − 1) + (L₂ − 1)',15,teal,700,sp=1)
for j,(a,b,goal) in enumerate([(3,3,'Cover'),(7,1,'Balance')]):
    y=357+j*65
    vals=[(i+3*k)%7 for i in range(a) for k in range(b)]
    n=[vals.count(i) for i in range(7)]
    text(40,y+29,goal,19,navy,700)
    text(150,y+29,f'{a} × {b}',18,grey)
    cells(227,y,580,n,[(blue,pale) if k==1 else (gold,sand) for k in n])
    text(955,y+29,f'Cost   {a+b-2}',19,navy,650,'end')
finish('Each number in a cell is a visit count. At a prime modulus exact balance requires a complete turn.')
verify()
