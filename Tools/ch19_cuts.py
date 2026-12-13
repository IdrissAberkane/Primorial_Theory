"""Periodic prefix heights and ACV leaf packets, reconstructed from votes."""
from itertools import accumulate
from ch19_plate import head, finish, verify, text, line, require, navy, teal, grey
from ch04_geometry import center, gold, sand, blue, pale, mint, paper, rect, right, violet, lilac, rule

head(9,'Where the repeated holes go',
     'Keep 400 and 404 in the interval from 400 to 407. Heights use units of one quarter.',
     'Two copies of the heights 3, 2, 1, 0 add to 5, 3, 1, 0, 3 on clock five. Ticks 4 and 0 collect the full excess of five quarters.')
w=[int(j%4==0) for j in range(8)]
p=list(accumulate(4*x-1 for x in w))
g=[sum(p[t::5]) for t in range(5)]
require(g==[5,3,1,0,3])
for b,c,bg in [(0,teal,mint),(1,blue,pale)]:
    x=180+b*394
    center(x+184,164,'Block '+str(b+1),16,c,650)
    for t in range(4):
        i=4*b+t
        l=x+t*93
        rect(l,178,87,36,c if w[i] else bg,5)
        center(l+43,202,400+i,18,paper if w[i] else c,700)
        center(l+43,244,p[i],20,c,700)
text(40,202,'Integer',17,navy,600)
text(40,243,'Height × 4',17,navy,600)
line(40,262,960,262)
text(40,297,'After folding  /  modulo 5',17,navy,650)
for t,v in enumerate(g):
    x=102+108*t
    y=423
    if t in (4,0):
        rect(x-49,307,98,173,sand,6)
    for i in range(t,8,5):
        h=16*p[i]
        y-=h
        if h:
            rect(x-32,y,64,h-1,teal if i<4 else blue,2)
    center(x,y-9,v,18,navy,700)
    center(x,449,'Tick '+str(t),15,navy,550)
    delta=v-g[t-1]
    center(x,472,('+' if delta>0 else '')+str(delta).replace('-','−'),17,gold if t in (4,0) else grey,700)
line(607,289,607,472)
text(636,317,'Signed change × 4',18,navy,650)
text(636,350,'Subtract the previous pile.',17,grey)
text(636,379,'Ticks 4 and 0 gain together.',17,grey)
text(636,433,'3 + 2 = 5',30,gold,700)
finish('The largest sector excess is (5 − 0) / 4 = 5/4. The zero pile at tick 3 fixes the starting edge.')

head(10,'Ancestry and ternary phase in one window',
     'Odds from 401 to 495. Keep leaves C and VA after reading at least two binary digits.',
     'Three dyadic positions appear in each block. Every group of three on a row visits all three trits. The six integers in trit zero recur at spacing 48.')
def label(n):
    u=(n+1)//2
    word=''
    bits=0
    while bits<2:
        if u%2==0:
            b,u='A',3*u//2
        elif u%4==1:
            b,u='C',(3*u+1)//4
        else:
            b,u='V',(u+1)//4
        bits+=1 if b=='A' else 2
        word=b+word
    return word

classes=[(label(n),n-400) for n in range(401,416,2) if label(n) in ('C','VA')]
require(classes==[('C',1),('VA',3),('C',9)])
for x,title in [(153,'First 48 integers'),(579,'Next 48 integers')]:
    rect(x,149,383,36,lilac,5)
    center(x+191,173,title,17,violet,650)
text(40,173,'Leaf',17,navy,650)
for row,(word,j) in enumerate(classes):
    y=204+98*row
    text(40,y+31,word,22,navy,700)
    text(40,y+57,'Offset '+str(j),14,grey)
    for b in (0,1):
        nums=[400+j+16*(3*b+i) for i in range(3)]
        require(all(label(n)==word for n in nums) and sorted(n%3 for n in nums)==[0,1,2])
        for i,n in enumerate(nums):
            c,bg=[(teal,mint),(blue,pale),(gold,sand)][n%3]
            x=153+b*426+i*130
            rect(x,y,123,74,c if n%3==0 else bg,6)
            center(x+61,y+32,n,22,paper if n%3==0 else c,700)
            center(x+61,y+57,'Trit '+str(n%3),15,paper if n%3==0 else c,500)
line(558,152,558,473)
finish('Each row contains two complete triples. The dark cells select trit zero within the chosen leaves.')
verify()
print('PASS | Chapter 19 · Figures 9 and 10')
