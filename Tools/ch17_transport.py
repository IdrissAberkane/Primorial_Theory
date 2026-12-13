"""Signed charges on two output cells and the first ACV surplus at modulus nine."""
from fractions import Fraction as F
from ch17_plate import head, finish, verify, text, line, require, navy, teal, grey, cells, rect
from ch04_geometry import center, gold, sand, blue, pale, violet, lilac, mint, rule

def scalar(a, b):
    return sum(x*y for x,y in zip(a,b))

def signed(x):
    return ('+' if x>0 else '−' if x<0 else '')+str(abs(x))

head(3,'A hidden digit cancels two visible charges',
     'Signed density at output 0. The other cell has the same contributions with signs reversed.',
     'The inherited charge one eighth and generated charge one quarter cancel against the hidden charge minus three eighths. The next step halves them all and generates one half.')
mu=[F(i,8) for i in [0,1,6,1]]
k=[F(1),F(1),F(1,2),F(0)]
p=[sum(mu[i::2]) for i in range(2)]
lift=[p[i%2]/2 for i in range(4)]
g=sum(k)/2-1
f=2*scalar(k,lift)-1-g
z=2*(scalar(k,mu)-scalar(k,lift))
require([f,g,z]==[F(1,8),F(1,4),-F(3,8)])
colors=[blue,teal,gold,violet]
for j,(left,label,vals) in enumerate([(40,'First output',[f,g,z,0]),(520,'Second output',[f/2,g/2,z/2,F(1,2)])]):
    text(left,175,label,22,navy,700)
    mid=left+255
    line(mid,191,mid,396,grey)
    for i,(name,v) in enumerate(zip(['Inherited','Generated','Hidden','New charge'],vals)):
        y=215+50*i
        text(left,y+5,name,17,grey,600)
        if v:
            w=float(v*220)
            rect(mid+min(0,w),y-13,abs(w),26,colors[i],3)
        text(left+433,y+6,signed(v),18,colors[i] if v else grey,700,'end')
    line(left,408,left+433,408)
    text(left,453,'Total density defect',18,navy,650)
    text(left+433,454,signed(sum(vals)),24,navy,700,'end')
line(495,155,495,470)
finish('The second rule halves each earlier charge and sends half of cell 1 to cell 0.')
head(4,'The first new surplus on the nine-cell clock',
     'Read the three lifts of each residue modulo 3 together. Every entry is nine times its probability.',
     'Three triples of densities at hidden radii zero, one sixth and one third. The triple starting at 0 gains an excess when its first density crosses one.')
for j,name in enumerate(['0, 3, 6','1, 4, 7','2, 5, 8']):
    center(262+j*232,178,name,19,teal if j==1 else navy,700)
text(41,178,'Radius',18,grey,650)
text(958,178,'TV',18,grey,650,'end')
for i,r in enumerate([F(0),F(1,6),F(1,3)]):
    y=203+71*i
    text(41,y+30,str(r),21,navy,650)
    p=[F(1,3)+r,F(1,3)-r/2,F(1,3)-r/2]
    require(F(2,3)*sum((v-F(1,3))**2 for v in p)==r*r)
    vals=[[2*v for v in p],[F(5,3)]*3,[F(2,3)]*3]
    for j,triple in enumerate(vals):
        shades=[(teal,mint) if j==1 else (gold,sand) if x>1 else (violet,lilac) if x==1 else (blue,pale) for x in triple]
        cells(150+232*j,y,224,list(map(str,triple)),shades,46)
    tv=sum(max(0,x-1) for row in vals for x in row)/9
    require(tv==[F(2,9),F(2,9),F(7,27)][i])
    text(958,y+30,str(tv),20,gold if i==2 else navy,650,'end')
line(40,417,960,417,rule)
for x,col,label in [(42,blue,'Below one'),(228,violet,'Exactly one'),(427,gold,'New surplus'),(650,teal,'Compulsory V contribution')]:
    rect(x,448,14,14,col,3)
    text(x+24,461,label,17,navy,550)
finish('For this choice of lifts, the first cell reaches one at radius 1/6. Only a further increase raises TV.')
verify()
