"""Sharp universal first budgets for a complete row of birth phases."""

MODES=((True,True),(True,False),(False,True),(False,False))
# True permits smaller counts. Order is (horizontal, vertical).
TARGET={3:(4,5,5,6),9:(5,6,7,8),27:(7,9,9,10)}

def ok(test):
    if not test:
        raise ArithmeticError("universal row mismatch")

def mask(q,K,B,capx,capv):
    # Positive depth, final X. No V is available after the last X.
    n=q
    last=[[0]*q for _ in range(B+1)]
    for k in range(1,K+1):
        m=n
        n=3*m
        dest=[v for i in range(m) for v in ((2*i)%m,(4*i+1)%m,None)]
        single=[0 if z is None else 1 << (z%q) for z in dest]
        prev=[0]*n
        new=[]
        for v in range(B+1):
            grant=(capx or k==1) and (capv or v==0)
            before=last[v]
            cur=[prev[(4*i-1)%n] | (single[i] if grant else 0)
                 | (0 if y is None else before[y]) for i,y in enumerate(dest)]
            new.append(cur)
            prev=cur
        last=new
    return last

def replay(u,q,K,B,capx,capv):
    # Independently enumerate gaps in odd coordinates. No modular pruning.
    seen=set()
    def f(x,k,v):
        for t in range(v+1):
            if x%3!=0:
                y=(4*x-1)//3 if x%3==1 else (2*x-1)//3
                if (capx or k==1) and (capv or v==t):
                    seen.add(((y+1)//2)%q)
                if k>1:
                    f(y,k-1,v-t)
            x=4*x+1
    f(2*u-1,K,B)
    return sum(1<<z for z in seen)

def verify():
    N=0
    for q in (3,9,27):
        allbits=(1<<q)-1
        for (x,v),B in zip(MODES,TARGET[q]):
            rows=mask(q,8,B,x,v)
            N+=len(rows[-1])
            ok(min(rows[B])==max(rows[B])==allbits)
            a=next(i for i in range(2,len(rows[-1])) if rows[B-1][i]!=allbits)
            missing=next(b for b in range(q) if rows[B-1][a] & (1<<b)==0)
            for u in (3,a,a+3**8*q):
                for t in (B-1,B):
                    ok(replay(u,q,8,t,x,v)==rows[t][u%(3**8*q)])
            print('PASS | q, X cap?, V cap?, least V, adverse start and missing phase',q,x,v,B,a,missing)
    print('PASS | complete rows, independent odd scans',N,72)
if __name__=='__main__':
    verify()
