"""Legal gap-pair boxes, lexicographic cuts and disjoint complete lines at x=5."""
from collections import defaultdict
from itertools import product
from math import comb, prod

def require(test):
    if not test:
        raise ValueError('exchange box certificate failed')


def advance(y,t):
    return ((3*y+1) * (1 << (2*t))-1)//3


def forward(w,g):
    y=5
    for b,t in zip(w,g):
        y,r=divmod(b*advance(y,t)-1,3)
        if r:
            return None
    return advance(y,g[-1])


def legal(w,v,y=5):
    if not w:
        yield (v,),advance(y,v)
        return
    for t in range(v+1):
        next_y,r=divmod(w[0]*advance(y,t)-1,3)
        if not r:
            for tail,z in legal(w[1:],v-t,next_y):
                yield (t,)+tail,z


def split(g,k,m):
    low=list(g)
    coords=[]
    for i in range(k+2-2*m,k+1,2):
        step=3**(k+1-i)
        j=low[i-1]//step
        coords.append(j)
        low[i-1]-=step*j
        low[i]+=step*j
    return tuple(low),tuple(coords)


def build(w,v,m):
    k=len(w)
    boxes=defaultdict(dict)
    seen=set()
    for g,y in legal(w,v):
        key,j=split(g,k,m)
        require(j not in boxes[key] and y not in seen)
        boxes[key][j]=y
        seen.add(y)
    require(len(boxes)<=3**(m*(m-1))*comb(v//3+k-m,k-m))
    if v>=2*k:
        require(len(seen)>=comb((v-2*k)//3+k,k))
    for base,Y in boxes.items():
        side=tuple(1+base[i]//3**(k+1-i) for i in range(k+2-2*m,k+1,2))
        pts=tuple(product(*(range(n) for n in side)))
        require(len(Y)==len(pts) and all(t in Y for t in pts))
        require([Y[t] for t in pts]==sorted(Y.values()))
        yield side,Y


def clip(a,b,side):
    # Inclusive bounds. A one-sided subproblem needs at most one rectangle per axis.
    if len(side)==1:
        yield (range(a[0],b[0]+1),)
        return
    if a[0]==b[0]:
        for r in clip(a[1:],b[1:],side[1:]):
            yield (range(a[0],a[0]+1),)+r
        return
    lo,hi=a[0],b[0]
    zero=(0,)*(len(side)-1)
    last=tuple(s-1 for s in side[1:])
    if a[1:]!=zero:
        for r in clip(a[1:],last,side[1:]):
            yield (range(lo,lo+1),)+r
        lo+=1
    if b[1:]!=last:
        for r in clip(zero,b[1:],side[1:]):
            yield (range(hi,hi+1),)+r
        hi-=1
    if lo<=hi:
        yield (range(lo,hi+1),)+tuple(range(n) for n in side[1:])


def section(Y,side,q,a,b):
    # Peel complete lines in the last direction first, using only unused settings.
    pieces=list(clip(a,b,side))
    require(len(pieces)<=2*len(side)-1)
    cells=set()
    residual=0
    count=0
    for rect in pieces:
        remaining=list(rect)
        for i in reversed(range(len(side))):
            start=remaining[i].start
            cut=remaining[i].stop-len(remaining[i])%q
            for t in range(start,cut,q):
                remaining[i]=range(t,t+1)
                for root in product(*remaining):
                    line=[root[:i]+(t+h,)+root[i+1:] for h in range(q)]
                    require(len({Y[u]%q for u in line})==q)
                    cells.update(line)
                    count+=1
            remaining[i]=range(cut,rect[i].stop)
        for u in product(*remaining):
            cells.add(u)
            residual+=1
    require(len(cells)==q*count+residual)
    require(cells=={u for u in Y if a<=u<=b})
    require(residual<=len(pieces)*(q-1)**len(side))
    return count,residual


def constructed(w,side):
    # Choose the least legal launch at each step. Add slack after each moving seat.
    y=5
    g=[]
    for b in w:
        j=next(t for t in range(3) if b*advance(y,t)%3==1)
        g.append(j)
        y=(b*advance(y,j)-1)//3
    g.append(0)
    Y={}
    for coords in product(*(range(n) for n in side)):
        v=list(g)
        for z,(j,n) in enumerate(zip(coords,side)):
            step=3**(len(w)-2*z)
            v[2*z]+=step*j
            v[2*z+1]+=step*(n-1-j)
        Y[coords]=forward(w,v)
    require(None not in Y.values() and list(Y.values())==sorted(set(Y.values())))
    return Y


def study():
    nbox=visits=lines=windows=0
    for k in range(1,6):
        for w in product((2,4),repeat=k):
            for m in range(1,(k+1)//2+1):
                for v in (0,2*k-1,2*k,13,22):
                    for side,Y in build(w,v,m):
                        nbox+=1
                        visits+=len(Y)
                        pts=sorted(Y)
                        for q in (3,9):
                            paid,tail=section(Y,side,q,pts[0],pts[-1])
                            require(tail==prod(s%q for s in side))
                            lines+=paid
    for side in ((5,), (4,5), (4,5,6), (9,10), (3,4,3,3)):
        w=tuple(2 if i%2==0 else 4 for i in range(2*len(side)-1))
        Y=constructed(w,side)
        for q in (3,9):
            for a in Y:
                for b in Y:
                    if b>=a:
                        paid,tail=section(Y,side,q,a,b)
                        lines+=paid
                        windows+=1
    return nbox,visits,lines,windows


def aca():
    boxes=list(build((2,4,2),94,2))
    require(len(boxes)==246 and sum(len(Y) for _,Y in boxes)==5629)
    require(sum(s*(t%3) for (s,t),_ in boxes)==523)
    require(sum((s%3)*(t%3) for (s,t),_ in boxes)==256)
    direct={(i,j):forward((2,4,2),(27*i,82-27*i,3*j,12-3*j))
            for i,j in product(range(4),range(5))}
    require(any(Y==direct for _,Y in boxes))
    require([y%3 for y in direct.values()]==[int(x) for x in '21021021021021021021'])
    require(section(direct,(4,5),3,(0,0),(3,4))==(6,2))
    require(section(direct,(4,5),3,(0,3),(3,1))==(2,8))
    # Independent shell sweep using all first and second waits, then every third wait.
    rows=[]
    for v in (47,94,188,376,752,1504):
        mass=one=two=0
        for a in range(0,v+1,3):
            y=(2*advance(5,a)-1)//3
            for b in range((1-y)%3,v-a+1,3):
                z=(4*advance(y,b)-1)//3
                c=(2-z)%3
                n=(v-a-b-c)//3+1
                mass+=n
                one+=n%3
                if a<27:
                    two+=((1+b//27)%3)*(n%3)
        rows.append((mass,one,two))
    require(rows==[(769,151,151),(5629,523,256),(43001,1988,527),(336028,7861,1123),
                   (2656556,31514,2219),(21126280,126364,4513)])


if __name__=='__main__':
    a,b,c,d=study()
    aca()
    print(f'PASS CH19 exchange | {a} boxes, {b} legal visits, {c} line checks, {d} clips and six ACA budgets')
