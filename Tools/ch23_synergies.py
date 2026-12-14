"""Reproduce the Chapter 23, Part O plates from their finite experiments."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isclose, isqrt, log2, prod, sqrt

from ch04_geometry import (center, dot, line, polygon, rect, require, right, text,
                           blue, gold, grey, mint, navy, pale, paper, rule, sand, teal)
from ch23_plate import head, finish, verify


def tv(p, q):
    require(len(p) == len(q) and sum(p) == sum(q) == 1)
    return sum(abs(x-y) for x,y in zip(p,q))/2


def hellinger2(p, q):
    return 1-sum(sqrt(x*y) for x,y in zip(p,q))


def box(x, y, w, h, value, fg=navy, bg=pale, size=17):
    rect(x-w/2,y-h/2,w,h,bg,6)
    center(x,y+size*.33,value,size,fg,700)


def tree():
    p = [F(n,8) for n in (3,1,1,3)]
    q = [F(1,4)]*4
    first = [sum(p[:2]),sum(p[2:])]
    fair = [F(1,2)]*2
    require(first == fair and tv(p,q) == F(1,4))
    h = hellinger2(p,q)
    costs = []
    for i,weight in enumerate(first):
        child = [x/weight for x in p[2*i:2*i+2]]
        costs.append(sqrt(weight*fair[i])*hellinger2(child,fair))
    require(isclose(h,1-(sqrt(3)+1)/sqrt(8)))
    require(isclose(h,sum(costs)) and all(isclose(v,h/2) for v in costs))
    head(44,'A fair first split can hide a biased second split',
         'Compare four leaf masses with a uniform tree. At the first split both laws give each branch half the mass.',
         'The four masses are 3/8, 1/8, 1/8 and 3/8. Each of the two second splits contributes half '
         'the squared Hellinger distance. The first split contributes zero.')
    for x,label in ((89,'ROOT'),(241,'FIRST SPLIT'),(428,'LEAF'),(538,'UNIFORM')):
        center(x,173,label,14,grey,700)
    line(607,155,607,479,rule)
    for i,y in enumerate((253,395)):
        line(89,324,241,y,blue,2)
        for j in (0,1):
            k = 2*i+j
            y2 = y-35+70*j
            large = p[k]>q[k]
            fg,bg = (teal,mint) if large else (gold,sand)
            line(241,y,428,y2,fg,3 if large else 1.5)
            box(333,(y+y2)/2,43,23,str(p[k]/first[i]),fg,paper,14)
            box(428,y2,80,40,str(p[k]),fg,bg,19)
            box(538,y2,78,40,str(q[k]),navy,pale,18)
        box(241,y,74,40,'1/2',blue,pale,19)
    box(89,324,58,40,'1',navy,pale,19)
    text(636,175,'SQUARED HELLINGER DISTANCE',15,navy,700,sp=.4)
    for i,(label,v) in enumerate((('First split','0'),('Upper branch','½ × h'),('Lower branch','½ × h'))):
        y = 216+41*i
        text(636,y,label,18,grey)
        right(936,y,v,18,teal if i else grey,700)
    line(636,318,946,318,rule)
    text(636,349,'Total',18,navy,700)
    right(936,349,'h',19,teal,700)
    rect(628,372,326,91,mint,8)
    center(791,407,'h = 1 − (√3 + 1) / √8',22,teal,600)
    center(791,440,f'≈ {h:.6f}',18,teal,600)
    finish('The conditional splits are 3 to 1 and 1 to 3. Together they give a total variation distance of 1/4.')


def simplex():
    n = 4
    points = {(i,j):(3*i+2*j)%6 for i in range(2*n) for j in range(3*n) if 3*i+2*j<6*n}
    totals = Counter(points.values())
    counts = [totals[r] for r in range(6)]
    require(counts == [10,6,10,10,10,10])
    require(tv([F(c,len(points)) for c in counts],[F(1,6)]*6) == F(5,84))
    require(all(points[i+2,j-3] == r for (i,j),r in points.items() if j>=3))
    head(45,'The sloping edge preserves the residue',
         'At n = 4, take all nonnegative lattice points with 3i + 2j < 24. Each point shows its residue modulo 6.',
         'A shift of two steps right and three steps down preserves 3i + 2j. Among the 56 points, '
         'residue 1 occurs six times and each of the other residues occurs ten times.')
    X = lambda i: 82+45*i
    Y = lambda j: 449-24*j
    line(X(-.35),Y(0),X(8.35),Y(0),rule)
    line(X(0),Y(-.45),X(0),Y(12.4),rule)
    line(X(0),Y(12),X(8),Y(0),grey,1.7,'5 4')
    for i in range(0,9,2):
        center(X(i),478,i,13,grey)
    for j in range(0,13,3):
        right(58,Y(j)+5,j,13,grey)
    center(471,455,'i',17,navy,600)
    center(41,203,'j',17,navy,600)
    for (i,j),r in points.items():
        dot(X(i),Y(j),10.5,gold if r==1 else pale)
        center(X(i),Y(j)+4.5,r,13,paper if r==1 else blue,600)
    x,y = X(4),Y(6)
    line(x-90,y-72,x,y,teal,3)
    line(x-13,y-3,x,y,teal,3)
    line(x-6,y-12,x,y,teal,3)
    text(253,204,'Shift (2, −3)',18,teal,600)
    text(253,229,'3 × 2 + 2 × (−3) = 0',16,grey,500)
    line(500,156,500,476,rule)
    text(530,174,'RESIDUE',14,grey,700)
    text(647,174,'NUMBER OF POINTS',14,grey,700)
    for r,c in enumerate(counts):
        y = 210+39*r
        fg,bg = (gold,sand) if r==1 else (blue,pale)
        box(565,y,48,29,r,fg,bg,16)
        rect(645,y-9,c*26,18,fg,3)
        text(656+c*26,y+6,c,16,fg,700)
    box(740,458,419,41,'56 points     ·     Total variation  5/84',navy,mint,17)
    finish('Moving parallel to the edge leaves the residue unchanged. The six residue classes have unequal counts.')


def wait(u,t):
    return ((3*u-1)*4**t+1)//3


def schedules(T):
    phases = {}
    for i in range(T+1):
        a = wait(2,i)
        if a%3:
            continue
        u1 = 2*a//3
        for j in range(T-i+1):
            b = wait(u1,j)
            if b%3:
                continue
            u2 = 2*b//3
            phases[i,j] = (wait(u1,T-i)%3,wait(u2,T-i-j)%3)
    return phases


def tiling():
    T = 26
    phases = schedules(T)
    tiles = defaultdict(Counter)
    for (i,j),pair in phases.items():
        tiles[i//9,j//9][pair] += 1
    full = {tile for tile in tiles if 9*sum(tile)+16<=T}
    require(len(full) == 3 and len(tiles) == 6 and len(phases) == 39)
    pairs = list(product(range(3),repeat=2))
    for tile,counts in tiles.items():
        if tile in full:
            require(counts == Counter(pairs))
        else:
            require(sum(counts.values()) == 4)
    table = Counter(phases.values())
    require([table[pair] for pair in pairs] == [6]*3+[4]*3+[3]*3)
    require(tv([F(table[k],39) for k in pairs],[F(1,9)]*9) == F(5,39))
    head(46,'Nine phase pairs in every complete tile',
         'Start at u = 2. Two A steps share 26 vertical waits across three gaps. The last gap takes the remainder.',
         'The 39 legal schedules divide into three full tiles with nine schedules each and three cut tiles '
         'with four each. The compensated phase counts are 6, 4 and 3 in each column.')
    X = lambda i: 83+11.3*i
    Y = lambda j: 451-11.3*j
    for a,b in tiles:
        x,y = X(9*a-.5),Y(9*b-.5)
        w = 9*11.3
        if (a,b) in full:
            rect(x,y-w,w,w,mint)
        else:
            polygon([(x,y),(x+w,y),(x+w,y-w/9),(x+w/9,y-w),(x,y-w)],sand,sand,0)
    for i in range(27):
        for j in range(27-i):
            legal = (i,j) in phases
            fg = teal if (i//9,j//9) in full else gold
            dot(round(X(i),2),round(Y(j),2),4.4 if legal else 1.3,fg if legal else '#A8BDBE')
    for i in (0,9,18):
        line(X(i-.5),Y(-.5),X(i-.5),Y(26.5-i),paper,2)
        line(X(-.5),Y(i-.5),X(26.5-i),Y(i-.5),paper,2)
    for t in (0,9,18,26):
        center(round(X(t),2),478,t,13,grey)
        right(65,round(Y(t),2)+5,t,13,grey)
    center(404,458,'t₁',17,navy,600)
    center(46,205,'t₂',17,navy,600)
    text(251,187,'t₁ + t₂ ≤ 26',18,navy,600)
    text(251,212,'9 × 9 tiles',16,grey)
    line(433,152,433,478,rule)
    for i,(c,bg,title,val) in enumerate(((teal,mint,'COMPLETE TILES','3 × 9 = 27'),(gold,sand,'CUT TILES','3 × 4 = 12'))):
        x = 462+254*i
        rect(x,154,235,77,bg,7)
        dot(x+22,177,5,c)
        text(x+36,182,title,14,c,700)
        center(x+118,215,val,21,c,700)
    text(463,266,'COUNTS BY COMPENSATED PHASE MODULO 3',14,navy,700,sp=.25)
    for j in range(3):
        center(657+111*j,301,j,16,grey,600)
        center(560,330+39*j,j,16,grey,600)
        for k in range(3):
            box(657+111*k,330+39*j,102,34,table[j,k],blue,pale,18)
    center(561,301,'First / second',14,grey,500)
    center(706,465,'39 legal schedules     ·     Total variation  5/39',17,navy,600)
    finish('Large dots mark legal schedules. Each complete tile gives every pair once. The cut tiles cause all the bias.')


def bit_bill():
    p = 11
    N = 2**p-1
    moduli = (3,7,31,127)
    W = prod(moduli)
    require(23*89 == N and W == 82677 and W*W < N**3)
    orbit = set()
    for choices in product((23,89),repeat=4):
        z = sum(x*(W//m)*pow(W//m,-1,m) for x,m in zip(choices,moduli))%W
        require(all((z-x)%m == 0 for x,m in zip(choices,moduli)))
        orbit.add(z)
    early = [z for z in orbit if 1<=z<=isqrt(N)]
    require(early == [23] and len(orbit) == 8 and log2(len(orbit)/len(early)) == 3)
    prices = (F(1,2),F(1,8))
    tilted = [2*x/(1+x) for x in prices]
    require(tilted == [F(2,3),F(2,9)] and sum(tilted)/2 == F(4,9))
    head(47,'An early leaf costs three bits, paid once',
         'Give equal weight to the eight leaves of the factor orbit in Figure 23.41. Only 23 lies between 1 and 45.',
         'The event has price 1/8 and conditional price 1 on a second reading. In a separate two-fibre example, '
         'doubling the odds within each fibre changes prices 1/2 and 1/8 to 2/3 and 2/9.')
    text(43,173,'FACTOR ORBIT MODULO 82,677',15,navy,700,sp=.4)
    for i,z in enumerate(sorted(orbit)):
        fg,bg = (teal,mint) if z in early else (grey,pale)
        box(95+110*(i%4),215+49*(i//4),103,42,f'{z:,}',fg,bg,18)
    line(44,309,477,309,rule)
    for i,(title,price,cost) in enumerate((('Early leaf','1/8','3 bits'),('Same fact again','1','0 bits'))):
        y = 346+43*i
        text(45,y,title,17,grey,500)
        center(298,y,price,18,navy,600)
        right(461,y,cost,18,teal,700)
    box(261,448,434,49,'Information = −log₂(conditional price)',navy,mint,17)
    line(506,156,506,476,rule)
    text(536,173,'TWO EQUALLY WEIGHTED FIBRES',15,navy,700,sp=.4)
    text(536,206,'Double the odds within each fibre.',17,grey)
    for x,title in ((575,'FIBRE'),(730,'PRICE'),(890,'NEW PRICE')):
        center(x,250,title,14,grey,700)
    for i,(x,y) in enumerate(zip(prices,tilted)):
        yy = 285+57*i
        center(575,yy+6,'AB'[i],18,grey,700)
        box(730,yy,107,41,str(x),blue,pale,19)
        line(792,yy,826,yy,grey,2)
        for d in (-1,1):
            line(826,yy,819,yy+5*d,grey,2)
        box(890,yy,107,41,str(y),teal,mint,19)
    center(745,399,'New price = 2x / (1 + x)',18,navy,600)
    box(745,448,415,49,'Mean price    (2/3 + 2/9) / 2 = 4/9',gold,sand,18)
    finish('A repeated observation adds no information. In the two-fibre example each fibre keeps its original weight.')


if __name__ == '__main__':
    tree()
    simplex()
    tiling()
    bit_bill()
    verify()
