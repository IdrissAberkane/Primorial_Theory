"""The root-one, all-later physical guarantee in Chapter 15, (57)–(64).

The certificate uses only integers and rational arithmetic. NumPy (if
available) accelerates the finite induction. Use --scalar for an equivalent
standard-library loop, which takes substantially longer.
"""
from collections import defaultdict
from fractions import Fraction as F
import sys
try:
    if '--scalar' in sys.argv:
        raise ImportError
    import numpy as np
except ImportError:
    np = None

FLOORS = (164,180,196,212,228,249,265,281,357,358,360,363,371,378)
D = 15
Q = 1 << D
B = 1 << 31
N = 30
SCALE = 10**21

def check(ok):
    if not ok:
        raise ArithmeticError('Physical protection certificate failed')

def step(x):
    return (3*x+1)//2 if x&1 else x//2

def costs(x, cutoff):
    count=0
    while x>=cutoff:
        count+=x&1
        check(count<1500)
        x=step(x)
    return x,count

def verify_depth():
    check(costs(1674652263,2)==(1,378))
    exact=[0]*(1<<18)
    for x in range(2,len(exact)):
        y,c=costs(x,x)
        exact[x]=c+exact[y]
    check(max(exact)==FLOORS[0])
    triples=[]
    for r in range(Q):
        y=r
        c=0
        for _ in range(D):
            c+=y&1
            y=step(y)
        triples.append((3**c,y,c))
    check(max(z[1] for z in triples)<2**25)
    check(3**D*((1<<54)//Q)+2**25 < 2**64)
    if np is not None:
        a,b,k=np.array(triples,dtype=np.uint64).T.copy()
        exact=np.array(exact,dtype=np.uint64)
    for r in range(19,32):
        low=1<<(r-1)
        high=2*low
        goal=FLOORS[r-18]
        limit=[0]*2000
        for p in range(18,r):
            for i in range(goal-FLOORS[p-18]+1):
                limit[i]=1<<p
        if np is None:
            for rem in range(1,Q,2):
                ar,br,c=triples[rem]
                if ar*(high//Q-1)+br<limit[c]:
                    continue
                for z in range(low//Q,high//Q):
                    y,l=ar*z+br,c
                    for _ in range(82):
                        if y<limit[l]:
                            break
                        if y<len(exact):
                            check(l+exact[y]<=goal)
                            break
                        ay,by,cy=triples[y%Q]
                        y,l=ay*(y//Q)+by,l+cy
                    else:
                        raise ArithmeticError('depth')
            continue
        limit=np.array(limit,dtype=np.uint64)
        worst=0
        for lo in range(low,high,1<<21):
            hi=min(high,lo+(1<<21))
            # Affine images increase with z. Every excluded class passes
            # the induction test even at the last quotient in this batch.
            rs=np.flatnonzero(a*(hi//Q-1)+b>=limit[k])
            rs=rs[rs%2==1]
            z=np.arange(lo//Q,hi//Q,dtype=np.uint64)
            y=(z[:,None]*a[rs]+b[rs]).reshape(-1)
            l=np.tile(k[rs],len(z))
            keep=y>=limit[l]
            y,l=y[keep],l[keep]
            for _ in range(80):
                if not len(y):
                    break
                if int(y.max())>=1<<54:
                    big=y>=1<<54
                    for val,paid in zip(y[big],l[big]):
                        u,c=costs(int(val),len(exact))
                        worst=max(worst,int(paid)+c+int(exact[u]))
                    y,l=y[~big],l[~big]
                rem=y&(Q-1)
                l+=k[rem]
                y=a[rem]*(y>>D)+b[rem]
                small=y<len(exact)
                if np.any(small):
                    worst=max(worst,int((l[small]+exact[y[small]]).max()))
                keep=~small & (y>=limit[l])
                y,l=y[keep],l[keep]
            check(not len(y))
        check(worst<=goal)
    return FLOORS[-1]

def bracket(x):
    """Outward enclosure of x^(-9/8)."""
    x=F(x)
    p=x.numerator**9
    a=SCALE**8*x.denominator**9//p
    for _ in range(3):
        from math import isqrt
        a=isqrt(a)
    check(a**8*p<=SCALE**8*x.denominator**9<(a+1)**8*p)
    return F(a,SCALE),F(a+1,SCALE)

def ambient():
    out=[]
    for z in (16,10,4):  # A, B, C
        n=4096
        a=sum(bracket(z+18*i)[0] for i in range(n))
        t=z+18*n
        l,h=bracket(t)
        out.append((a+F(4*t,9)*l,a+F(n,SCALE)+(1+F(4*t,9))*h))
    return out

def counts(n):
    # State (odd steps so far, time of peak inverse slope, odds then).
    # Three seed words 101,110,111. The fourth, 100, belongs to a V child.
    d={(2,2,1):1,(2,0,0):1,(3,0,0):1}
    for t in range(4,n+1):
        m=defaultdict(int)
        for (c,j,h),v in d.items():
            for i in [c,c+1]:
                key=(i,t,i) if (1<<t)*3**h>(1<<j)*3**i else (i,j,h)
                m[key]+=v
        d=m
    check(sum(d.values())==3*2**(n-3))
    return d

def parity_check():
    for n in range(3,14):
        seen=defaultdict(int)
        for x in range(1,2**n,2):
            if x%8==5:
                continue
            y=x
            c=j=h=0
            for t in range(1,n+1):
                c+=y&1
                y=step(y)
                if 2**t*3**h>2**j*3**c:
                    j,h=t,c
            seen[c,j,h]+=1
        check(seen==counts(n))

def cap(n=N):
    m=F(0)
    d=counts(n)
    for (_,j,h),v in d.items():
        check(h<=18)
        t=(B-F(n,3))*F(1<<j,3**h)
        m+=v*bracket(3*t)[1]*(1+8*t/(3*2**n))
    return m

def guarantee():
    parity_check()
    m=cap()
    check(m<F(1269,100000))
    R=ambient()
    H=sum(x for x,y in R)
    G=sum(y for x,y in R)
    check(F('1.2516')<H<=G<F('1.2517'))
    p=[(x/G,y/H) for x,y in R]
    check(all(F(a,1000)<x<=y<F(a+1,1000) for a,(x,y) in zip((272,304,423),p)))
    rl,ru=bracket(4)
    check(F('0.2102')<rl<=ru<F('0.2103'))
    # Use only the rounded outward data in the final test.
    lo,hi=F('0.2102'),F('0.2103')
    eps=F(86,10000)
    M=F(1269,100000)/(1-hi)
    bounds=[]
    for a in (272,304,423):
        low,high=F(a,1000),F(a+1,1000)
        for sign in [1,-1]:
            e=0
            for d in range(3):
                x=lo**d/(1+hi+hi**2)
                y=hi**d/(1+lo+lo**2)
                e+=max(0,(high-x if sign==1 else y-low)+eps)
            bounds.append(e*M)
            check(e*M<F('1.2516')*eps)
    check(3*M<F('1.2516')*F(39,1000))
    return m,bounds

if __name__=='__main__':
    m,W=guarantee()
    print('Seed cap scaled up at 10^9',-(-m*10**9//1),
          'six deletion bounds at 10^6',[-(-z*10**6//1) for z in W])
    check(verify_depth()==378)
    print('PASS | all odd inputs below 2^31, first-hit cap 378, X ceiling 395, ABC TV < 0.0086')
