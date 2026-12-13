"""Oriented edges, exact primitive checks and rational Poisson solves on prime tori."""
from fractions import Fraction as F
from itertools import product
from math import prod

def spin(n,q):
    return int(0<n%q<=q//2)-int(n%q>q//2)

def G(n,q):
    t=n%q
    return min(t-1,q-t) if t else 0

def var(q):
    return F((q*q-1)*(q*q+3),48*q*q)

def check(b):
    if not b:
        raise ValueError('spin or energy mismatch')

def mask():
    Q=(3,5,7)
    def H(n,j):
        return sum(spin(n,q) for q in Q[:j])
    def test(w):
        goal=sum(w[n,j]*spin(n,Q[j]) for n,j in w)
        def bd(m,orientation):
            edges={}
            for (n,j),a in m.items():
                for x,y,t,b in ((n,j,0,a),(n+1,j,1,a),(n,j+1,0,-a),(n,j,1,-a)):
                    e=x,y,t
                    edges[e]=edges.get(e,0)+b
            return sum(c*(G(n,Q[j]) if t else -H(n,j)) for (n,j,t),c in edges.items() if t==orientation)
        u={(n,j):(n+2*j)%5*a for (n,j),a in w.items()}
        v={k:3*w[k]-u[k] for k in w}
        check(bd(w,0)==bd(w,1)==goal and bd(u,0)+bd(v,1)==3*goal)
        return goal
    check(test({(n,j):1 for n in range(49,54) for j in range(3) if (n,j)!=(51,1)})==1)
    for a in product(range(-1,2),repeat=6):
        test({(k//3-1,k%3):x for k,x in enumerate(a)})
    return 3**6+1

def poisson(q,r):
    # Solve L u = s_q(n) 1_{j=0} with u(0,0)=0 by exact elimination.
    size=q*r
    mat=[]
    for n,j in product(range(q),range(r)):
        k=n*r+j
        if not k: continue
        row=[F(0)]*(size+1)
        row[k]=F(4)
        for a,b in [(n+1,j),(n-1,j),(n,j+1),(n,j-1)]:
            row[(a%q)*r+b%r]-=1
        row[-1]=F(spin(n,q)*(j==0))
        mat.append(row[1:])
    for i,line in enumerate(mat):
        pivot=line[i]
        check(pivot!=0)
        mat[i]=[x/pivot for x in line]
        for j,row in enumerate(mat):
            if i!=j and row[i]:
                mat[j]=[x-row[i]*y for x,y in zip(row,mat[i])]
    sol=[F(0)]+[row[-1] for row in mat]
    def u(n,j):return sol[(n%q)*r+j%r]
    cost=work=F(0)
    for n,j in product(range(q),range(r)):
        w=spin(n,q)*(j==0)
        check(4*u(n,j)-u(n+1,j)-u(n-1,j)-u(n,j-1)-u(n,j+1)==w)
        cost+=(u(n+1,j)-u(n,j))**2+(u(n,j+1)-u(n,j))**2
        work+=w*u(n,j)
    check(cost==work)
    return cost/size

def torus(Q):
    r=len(Q)
    M=prod(Q)
    B=sum(map(var,Q))/(r*r)
    R=F(r*r-1,12*r*r)*sum(F(q-1,q) for q in Q)
    def h(i,j):return F(r-1-2*((j-i-1)%r),2*r)
    def horiz(n,j):return -sum(spin(n,q)*h(i,j) for i,q in enumerate(Q))
    def vert(n):return sum(G(n,q)-F((q//2)**2,q) for q in Q)/r
    cost=F(0)
    for n in range(M):
        a,b=vert(n),vert(n+1)
        c=[horiz(n,j) for j in range(r)]
        for j,q in enumerate(Q):
            check(b-a-c[(j+1)%r]+c[j]==spin(n,q))
            cost+=a*a+c[j]**2
    check(cost/(M*r)==B+R)
    E=sum(poisson(q,r) for q in Q)
    check(B<=E<=min(r*B,B+R))
    print('Torus',Q,'floor, optimum, trial, single direction',*[str(x) for x in (B,E,B+R,r*B)])

if __name__=='__main__':
    count=0
    for q in range(3,44,2):
        check(sum(G(n,q)**2 for n in range(q))*q-sum(G(n,q) for n in range(q))**2==var(q)*q*q)
        for l in range(2*q+1):
            values=[sum(spin(n+t,q) for t in range(l)) for n in range(-q,0)]
            check(values==[G(n+l,q)-G(n,q) for n in range(-q,0)])
            check(max(values)==-min(values)==min(l%q,q-l%q))
            count+=q
    print('SpinCurl verified',count,'intervals and',mask(),'signed masks')
    for Q in ((3,),(3,5),(3,5,7),(3,5,7,11)):
        torus(Q)
