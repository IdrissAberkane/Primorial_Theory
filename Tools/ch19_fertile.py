"""Reproduce the two joint-packet plates using suffix decoding and exact binomials."""
from math import comb
from ch19_plate import head, finish, verify, text, line, require, navy, teal, grey
from ch04_geometry import center, blue, mint, pale, rect, dot, right, gold, sand, rule, paper


def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0


def decode(beta,m):
    left=m
    w=''
    while left>0:
        if beta%2==0:
            w='A'+w
            beta=3*beta//2
            left-=1
        elif beta%4==1:
            w='C'+w
            beta=(3*beta+1)//4
            left-=2
        else:
            w='V'+w
            beta=(beta+1)//4
            left-=2
    return w


def layers():
    words=[sorted({decode(i,3),decode(i+8,3)}) for i in range(8)]
    sizes=[[choose(7-len(w)+w.count('V'),2-w.count('C')) for w in W] for W in words]
    counts=[sum(row) for row in sizes]
    low=min(counts)
    require(counts==[6,7,15,27,14,5,5,15] and low==5)
    head(11,'Five layers cross all eight binary cells',
         'Fix one trit and read u modulo 8. Each horizontal bar represents one reached endpoint.',
         'The eight pile heights are 6, 7, 15, 27, 14, 5, 5 and 15. Equalizing them to five keeps 40 endpoints for each of the three trits.')
    for x,col,label in ((48,teal,'Selected'),(213,pale,'Surplus')):
        rect(x,149,25,11,col,2)
        text(x+33,161,label,16,navy,550)
    right(948,161,'m = 3      r = 1      g = 4      t = 2',16,grey,600)
    for i,(ws,ns,h) in enumerate(zip(words,sizes,counts)):
        x=155+104*i
        for j in range(h):
            rect(x-32,389-7.5*j,64,6,teal if j<low else pale,1)
        center(x,385-7.5*(h-1),h,17,navy,700)
        center(x,421,i,18,navy,700)
        center(x,452,' + '.join(ws),15,blue if len(ws)==2 else grey,600)
        center(x,477,' + '.join(str(n) for n in ns),15,blue if len(ws)==2 else grey,550)
    line(112,358,929,358,teal,1.3,'4 4')
    right(95,363,'5',17,teal,700)
    line(42,399,954,399)
    text(42,421,'u mod 8',15,navy,600)
    text(42,452,'Suffix',15,grey,600)
    text(42,477,'Count',15,grey,600)
    finish('One complete layer on all three trits contains 24 endpoints. Five layers use 120 of 282 endpoints.')


def quotas():
    m,g=3,16
    f,p=m//2,(m-1)//2
    data=[]
    for t in range(g+1):
        a=choose(g,t)
        b=min(a,choose(g+f,t-f))
        c=2*min(b//2,choose(g,t-1),choose(g+p,t-1-p))
        data.append((a,b,c))
    totals=list(map(sum,zip(*data)))
    require(totals==[65536,60045,57070])
    head(12,'What a common C count can supply',
         'Each group compares the three capacities at one value of t. The requested precision is three bits, with g = 16.',
         'Over all seventeen C counts, the all-A suffix has 65,536 choices per trit, the balanced capacity is 60,045 packets and the exact label capacity is 57,070.')
    colors=(blue,teal,gold)
    for x,col,label,n in zip((50,350,658),colors,('All-A suffix','Joint packets','Exact label shares'),totals):
        rect(x,152,15,15,col,2)
        text(x+22,166,label,16,navy,600)
        text(x+22,197,f'{n:,}',25,col,650)
    for h in range(0,12001,3000):
        y=427-h/65
        line(104,y,953,y,rule if h else grey)
        right(93,y+5,f'{h:,}',15,grey,500)
    for t,triple in enumerate(data):
        x=128+50*t
        center(x,450,t,15,navy,600)
        for j,n in enumerate(triple):
            h=n/65
            rect(x-17+12*j,427-h,10,h,colors[j],1)
    center(529,479,'Number of C actions in the extension',16,grey,550)
    finish('At t = 7 through 15 all three capacities coincide. Across the whole range, 57,070 packets preserve the labels.')


layers()
quotas()
verify()
print('PASS | Chapter 19.11–12 · complete joint packets and labelled quotas')
