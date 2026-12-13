"""Exact phase multiplicities. Zeros at r=0,v>0 enforce a final X.
Inputs in this recurrence use the original x coordinate. Requires NumPy.
"""
import numpy as np
from math import comb
def rows(q,K,V):
    # table[c,a,z] counts exact C budget c from a modulo 3^r to phase z.
    if comb(V+K,K)>=2**32: raise OverflowError("row too large")
    empty=np.zeros((1,1,q),dtype=np.uint32)
    empty[0,0,0]=1
    tab=[None]*(K+1)
    for v in range(V+1):
        prev=empty if v==0 else None
        for r in range(1,K+1):
            n=3**r
            t=np.zeros((r+1,n,q),dtype=np.uint32)
            def add(old,inputs,c0,series,den,bits):
                if old is None:return
                idx=series%den
                for d in range(4):
                    select=np.where(series//den==d)[0]
                    if not select.size: continue
                    u=idx[select]
                    loc=inputs[select]
                    for c in range(len(old)):
                        shift=d*pow(2,bits+c,q)%q
                        t[c+c0,loc]+=np.roll(old[c,u],shift,axis=1)
            a=np.arange(n)
            add(tab[r],a,0,4*a+1,n,2*v+r-2)
            a=a[2::3]
            add(prev,a,0,(2*a-1)//3,n//3,2*v+r-1)
            a=a-1
            add(prev,a,1,(4*a-1)//3,n//3,2*v+r-1)
            tab[r]=t
            prev=t
        yield v,prev


TESTS={3:(8,4,2,9),9:(10,4,1,8),27:(12,2,1,5),81:(15,3,1,3),
       243:(18,3,1,3),729:(23,5,3,6)}
def direct(q,v,x):
    # Independent forward scan, no reduction of intermediate integers.
    t=np.zeros((9,q),dtype=np.int64)
    def visit(x,r,c,left):
        if not r:
            if not left:t[c,x%q]+=1
            return
        for i in range(left+1):
            b=x%3
            if b and (r>1 or left==i):
                y=((4 if b==1 else 2)*x-1)//3
                visit(y,r-1,c+(b==1),left-i)
            x=4*x+1
    visit(x,8,0,v)
    return t

def verify(q):
    v,m4,m5,mnext=TESTS[q]
    for b,T in rows(q,8,v+1):
        m=T.min(axis=(1,2))
        if b==v-1:
            if any(int(u)*int(z) for u,z in zip(m[:-1],m[1:])):
                raise ValueError('earlier pair works')
            print(q,'at',b, 'minima',m.tolist(),flush=True)
        if b==v:
            if (m[4],m[5])!=(m4,m5):raise ValueError('wrong minima')
            print(q,'at',b,'minima',m.tolist(),flush=True)
            for x in (21845, 19683, 123456789):
                a=x%6561
                exp=direct(q,b,x)
                for c in range(9):
                    delta=(pow(2,8+2*b+c,q)*(x//6561))%q
                    if not np.array_equal(exp[c],np.roll(T[c,a],delta)):
                        raise ValueError('integer replay mismatch')
        if b==v+1:
            if min(m[4],m[5])!=mnext:raise ValueError('higher multiplicity mismatch')
            print(q,'at',b,'minima',m.tolist(),flush=True)

def pascal(n,j):
    # All actual reduced endpoints. An alternate scan uses the u simplex.
    bag={}
    def rec(x,level,trace,w):
        h=x.bit_length()-1
        if h>n+j-level:return
        if level==j:
            if h==n:
                assert x not in bag
                bag[x]=(trace+(x%3,),w)
            else: rec(4*x+1,level,trace,w+'V')
            return
        rec(4*x+1,level,trace,w+'V')
        if x>1 and x%3:
            b=x%3==1
            y=((4 if b else 2)*x-1)//3
            rec(y,level+1,trace+(y%3,) if level+1<j else trace,w+('C' if b else 'A'))
    rec(1,0,(),'')
    def enum(x,i,left,trace,w):
        if i==j:
            s=n-(x.bit_length()-1)
            if s>=0 and s%2==0:
                for _ in range(s//2):x=4*x+1
                assert bag.pop(x)==(trace+(x%3,),w+'V'*(s//2))
            return
        for b in (1,2):
            a=x
            r=0
            while a==1 or a%3!=(2 if b==1 else 1):
                a=4*a+1
                r+=1
            for u in range(left+1):
                y=((1<<b)*a-1)//3
                enum(y,i+1,left-u,trace+(y%3,) if i+1<j else trace,w+'V'*(r+3*u)+('A' if b==1 else 'C'))
                a=64*a+21
    size=len(bag)
    enum(1,0,(n+j-2)//6,(),'')
    assert not bag
    return size

if __name__=='__main__':
    count=sum(pascal(n,j) for n in (19,35,48,62) for j in (1,2,3,4))
    print("Pascal match",count,"distinct endpoints",flush=True)
    for q in TESTS:verify(q)
