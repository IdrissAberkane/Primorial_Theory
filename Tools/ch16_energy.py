"""Exact counts for the Fourier examples."""
from itertools import product
from ch16_plate import head,finish,verify,text,line,require,navy,teal,grey,cells
from ch04_geometry import center, gold,sand,blue,pale,mint,paper,rect,violet,lilac

def hist(h,L,q):
    visits=[sum(a*b for a,b in zip(h,t))%q for t in product(*(range(v) for v in L))]
    return [visits.count(i) for i in range(q)]

head(3,'Which frequencies survive?',
     'Six addresses reach six even residues. Two binary steps on a smaller clock leave a different pattern.',
     'Even positions modulo twelve have one visit each. The order-four coefficients of two binary unit steps have squared magnitude four and the order-two coefficient vanishes.')
text(40,172,'STEPS  4, 6      /      LENGTHS  3, 2      /      MODULO  12',15,teal,700,sp=1)
n=hist((4,6),(3,2),12)
require(n==[1,0]*6)
cells(40,188,920,list(range(12)),[(teal,mint) if i else (grey,'#EDF0EF') for i in n])
text(41,267,'Teal cells receive one visit each. On the six-cell coset only the constant mode survives.',18,navy,500)
line(40,294,960,294)
text(40,328,'STEPS  1, 1      /      LENGTHS  2, 2      /      MODULO  4',15,teal,700,sp=1)
n=hist((1,1),(2,2),4)
w=[(1,0),(0,1),(-1,0),(0,-1)]
e=[sum(sum(n[j]*w[i*j%4][k] for j in range(4))**2 for k in range(2)) for i in range(4)]
require(e==[16,4,0,4])
for j,(name,row) in enumerate([('Index',range(4)),('Visits at this index',n),('Squared Fourier sum',e)]):
    y=339+48*j
    text(41,y+28,name,18,navy,600)
    cells(330,y,630,list(row),[(grey,paper) if not j else (blue,pale) if j==1 else (gold,sand) if i%2 else (grey,'#EDF0EF') for i in range(4)],40)
finish('At indices 1 and 3 the order is four. Together they account for all eight units of nonconstant energy.')
head(4,'One vote decides the shape of the histogram',
     'Three binary digits give eight addresses. A signed permutation leaves one exceptional residue.',
     'Binary steps one two and three on seven residues produce a second vote at three. Steps one two and four on nine residues leave eight empty.')
for j,(h,m) in enumerate([((1,2,3),7),((1,2,4),9)]):
    y=167+176*j
    n=hist(h,(2,2,2),m)
    require(n==([1,1,1,2,1,1,1] if j==0 else [1]*8+[0]))
    text(40,y,'Steps   '+', '.join(map(str,h))+'     /     modulo '+str(m),20,navy,650)
    text(957,y,'One surplus at 3' if not j else 'One vacancy at 8',18,gold,650,'end')
    for i,v in enumerate(n):
        cx=round(500+(i-(m-1)/2)*100)
        center(cx,y+130,i,18,grey,600)
        for k in range(max(1,v)):
            rect(cx-41,y+63-39*k,82,35,(teal if not k else gold) if v else sand,5)
            center(cx,y+87-39*k,'1' if v else '0',18,paper if v else gold,650)
    if not j: line(40,315,960,315)
finish('Eight visits achieve the integer minimum for both clocks. Folding to any divisor preserves this property.')
verify()
