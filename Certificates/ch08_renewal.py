"""Refinement, aligned blocks, physical cell and missing-set checks for CH08."""
from itertools import product
from math import comb
from fractions import Fraction as F
from collections import Counter

def check(ok):
    if not ok:
        raise ValueError('CH08 renewal mismatch')

def V(u):
    return 4*u-1

def births(pattern, P, u=3, Q=3):
    out=[[0]*Q for _ in range(P)]
    def walk(k,t,y):
        if k==len(pattern):
            out[t][y%Q]+=1
            return
        for j in range(t,P):
            z=2*y if pattern[k]=='A' else 4*y-1
            if z%3==0:
                walk(k+1,j,z//3)
            y=V(y)
    walk(0,0,u)
    return out

def blocks():
    tests=0
    for k in range(1,4):
        for w in product('AC',repeat=k):
            for u in (3,4,7):
                P=3**(k+1)
                rows=births(w,2*P,u)
                for j in range(P):
                    check(len(set(a-b for a,b in zip(rows[j],rows[j+P])))==1)
                    tests+=1
                check(len(set(map(sum,zip(*rows[:P]))))==1)
                for v,r in enumerate(rows):
                    delta=2*k+6
                    lo=comb(v-delta+k,k) if v>=delta else 0
                    hi=comb(v+delta+k,k)
                    for a in range(3):
                        check(lo<=P*sum(t[a] for t in rows[:v+1])<=hi)
    b=births('ACA',81)
    check(list(map(sum,zip(*b)))==[1175]*3)
    print('PASS | ACV signed block comparisons and simplex bounds',tests)

def step(u):
    if u%3==0:return 2*u//3,2
    if u%3==1:return (4*u-1)//3,5
    return None

def refinements():
    # Finite prefix weights 2 and 5, gap weights 3^t, t = 0,1,2.
    # This identity works for any nonnegative equal-in-the-lift weights.
    def K(u,k):
        if k==0:return 1
        z=step(u)
        if z is None:return 0
        y,w=z
        return w*(K(y,k-1)+3*K(V(y),k-1)+9*K(V(V(y)),k-1))
    n=0
    for k in range(5):
        d=3**k
        for u in range(1,d+1):
            check(sum(K(u+d*j,k+1) for j in range(3))==7*13*K(u,k))
            n+=1
    print('PASS | weighted one-trit refinements',n)

def cells():
    checks=0
    for n,m in product(range(8),repeat=2):
        U,W=4**(27*n),4**(9*m)
        u=(U*8+1)//3
        check(u%3==0)
        a=2*u//3
        v=(4*W*(3*a-1)+1)//3
        check(v%3==1)
        y=(4*v-1)//3
        check((6*y-2)*9==512*U*W-32*W-12 and y%3==0)
        checks+=1
    # Compare finite partial lifts and the finite binomial expansion at s=1.
    # Only geometric sums of finite length are used on both sides.
    for nmax,mmax in product(range(1,5),repeat=2):
        for L in range(7):
            a=F(1,16)
            b=F(3,128)
            direct=sum(sum((a/U+b/U/W)**h for h in range(L+1))/U/W
                       for U in [4**(27*n) for n in range(nmax)]
                       for W in [4**(9*m) for m in range(mmax)])
            def geo(p,n):
                z=F(1,4**p)
                return (1-z**n)/(1-z)
            kernel=sum(comb(h,j)*a**(h-j)*b**j*geo(27*(1+h),nmax)*geo(9*(1+j),mmax)
                       for h in range(L+1) for j in range(h+1))
            check(kernel==direct)
    print('PASS | two-run cells',checks,'exact truncated kernels',112)

def charge():
    def bounds(p,q):
        # Certified millionths for a ninth-eighth power.
        lo,hi=0,3000000
        while hi-lo>1:
            t=(lo+hi)//2
            if t**8*q**9<=p**9*10**48:lo=t
            else:hi=t
        check(lo**8*q**9<=p**9*10**48<hi**8*q**9)
        return F(lo,10**6),F(hi,10**6)
    (a,A),(c,C),(t,T),(z,Z)=map(lambda x:bounds(*x),[(3,2),(3,4),(1,4),(128,127)])
    low,high=(1-T)/(A+C),(1-t)/(a+c)
    check(F(343157,10**6)<low<high<F(343159,10**6))
    check(F(34,100)*(A+C)*Z/(1-T)<F(99959,100000))
    check(F(35,100)*(a+c)/(1-t)>F(10199,10000))
    # Every active odd launch with Z below 128 has entered by a finite depth.
    depths=[]
    for x in range(1,43,2):
        if x%3==0:continue
        y=x
        k=0
        while y!=1 and k<=100:
            y=3*y+1
            while y%2==0:y//=2
            k+=1
        check(y==1)
        depths.append((max(0,k-1),x))
    print('PASS | 9/8 critical share bounds',float(low),float(high),'maximum small depth and witness',max(depths))
    return (a,A,c,C,t,T,z,Z)

if __name__=='__main__':
    blocks()
    refinements()
    cells()
    charge()
