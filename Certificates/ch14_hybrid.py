"""Exhaustive cut, array and signed-mask tests for (17)–(24)."""
from itertools import product,combinations
from fractions import Fraction as F
from math import floor

def check(ok):
    if not ok:
        raise ValueError('inconsistent boundary price')

def subsets(D):
    return [frozenset(s) for i in range(len(D)+1) for s in combinations(D,i)]

def feasible(D,A,B,d):
    constraints=[]
    for n,j in D:
        for x,y,cap in [(1,0,B[j]),(0,1,A[n])]:
            u,v=n,j
            I=[]
            while (u,v) in D:
                I.append(D.index((u,v)))
                constraints.append((tuple(I),cap))
                u+=x
                v+=y
    return [a for a in product(*(range(-d[z],d[z]+1) for z in D))
            if all(abs(sum(a[i] for i in I))<=p for I,p in constraints)]

def price(D,A,B,d):
    S=subsets(D)
    left={u:sum(A[n] for n,j in u if (n,j-1) not in u) for u in S}
    right={v:sum(B[j] for n,j in v if (n-1,j) not in v) for v in S}
    return min(left[u]+right[v]+sum(d[z] for z in D if (z in u)==(z in v))
               for u in S for v in S)

def cost(D,A,B,d,w,u,v):
    # Count both jumps via adjacent cells in the full rectangular hull.
    U,V=dict(zip(D,u)),dict(zip(D,v))
    p=sum(A[n]*abs(U.get((n,j),0)-U.get((n,j-1),0)) for n,j in set(D)|{(n,j+1) for n,j in D})
    p+=sum(B[j]*abs(V.get((n,j),0)-V.get((n-1,j),0)) for n,j in set(D)|{(n+1,j) for n,j in D})
    return F(p,2)+sum(d[z]*abs(x-y-t) for z,x,y,t in zip(D,w,u,v))

def signed():
    D=[(0,0),(0,1),(1,0),(1,1)]
    A=B={0:1,1:1}
    d={z:1 for z in D}
    samples=feasible(D,A,B,d)
    arrays=list(product([-1,0,1],repeat=4))
    # Enumerate small integral decompositions for all 81 signed masks.
    box=[(u,v,cost(D,A,B,d,[x+y for x,y in zip(u,v)],u,v)) for u in arrays for v in arrays]
    for w in arrays:
        primal=max(sum(x*y for x,y in zip(w,a)) for a in samples)
        dual=min(c+sum(abs(x-y-t) for x,y,t in zip(w,u,v)) for u,v,c in box if c<=4)
        check(primal==dual)
    for k,w in enumerate(arrays):
        u=[F(x+k%4,3) for x in w]
        v=[F(y-k%6,3) for y in reversed(w)]
        def rnd(i):
            return cost(D,A,B,d,w,[floor(x+F(i,3)) for x in u],[-floor(-x+F(i,3)) for x in v])
        check(sum(map(rnd,range(3)))==3*cost(D,A,B,d,w,u,v))
    return len(arrays)

def run():
    count=0
    for s in subsets(list(product(range(3),range(2)))):
        D=sorted(s)
        for j in range(5):
            A={n:1 if j==0 else (j*n+1)%3 for n in range(3)}
            B={i:1 if j==0 else (j+2*i)%3 for i in range(2)}
            d={z:int(j!=4 or sum(z)%2!=0) for z in D}
            check(price(D,A,B,d)==max(map(sum,feasible(D,A,B,d))))
            count+=1
    D=[(0,0),(-1,0),(1,0),(0,-1),(0,1)]
    A=B={n:1 for n in range(-1,2)}
    d={z:1 for z in D}
    check(price(D,A,B,d)==3 and (-1,1,1,1,1) in feasible(D,A,B,d))
    D=[(-1,0),(0,0),(1,0)]
    d={z:abs(z[0]) for z in D}
    check(max(a+c for a,b,c in feasible(D,A,B,d))==cost(D,A,B,d,(1,0,1),(0,0,0),(1,1,1))==1)
    D=[(126,q) for q in range(3)]+[(n,0) for n in range(127,131)]
    A={n:1 for n in range(126,131)}
    B={i:i+1 for i in range(3)}
    d={z:1 for z in D}
    def spin(n,q):
        return int(0<n%q<=q//2)-int(n%q>q//2)
    a=tuple(spin(n,2*j+3) for n,j in D)
    check(a==(0,1,0,1,-1,0,1) and a in feasible(D,A,B,d))
    check(price(D,A,B,d)==sum(a)==2)
    print('HybridCut verified',count,'mask and capacity choices,',signed(),'signed objectives with rounding, cross, gap and actual spin example')
if __name__=='__main__':
    run()
