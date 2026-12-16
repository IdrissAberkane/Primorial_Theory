"""Finite checks for the sharp conditioning and moving-resolution claims in Chapter 23."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def require(ok):
    if not ok:
        raise ArithmeticError('Resolution test failed')


def triples(n):
    return [(u, a-u, n-a) for a in range(1,n+1) for u in range(a+1)]


def slice_test():
    count = 0
    for n in range(1,21):
        for (u,v,r),(x,y,w) in product(triples(n), repeat=2):
            a,b = u+v,x+y
            tv = max(abs(u-x),abs(v-y),abs(r-w))
            require(tv==sum(max(t,0) for t in (u-x,v-y,r-w)))
            require(tv*a*b >= max(a,b)*abs(u*b-x*a))
            require(tv >= abs(a-b))
            count += 1
    for n in range(1,20):
        for a,b,v in product(range(1,n+1),range(1,n+1),range(n+1)):
            a,b = max(a,b),min(a,b)
            require(max(a*v,0)+max(a*(n-v)-b*n,0)==max((a-b)*n,a*v))
    return count


def grid(m,s,a,e):
    return [min(1-F(k,m),(e-max(0,a-s)+(a-s)*F(k,m))/s) for k in range(1,m)]


def grid_test():
    count=0
    for m in range(2,14):
        for A,S in product(range(1,8),range(1,9)):
            a,s=F(A,8),F(S,8)
            for E in range(abs(A-S),9):
                e=F(E,8)
                vals=grid(m,s,a,e)
                x=m*(1-e/a)
                k0=x.numerator//x.denominator
                choices=[1] if s>=a else [max(1,min(m-1,h)) for h in (k0,k0+1)]
                require(max(vals)==max(vals[k-1] for k in choices))
                # Direct maximization over the three merged cells after clearing 8m.
                best=F(0)
                for k in range(1,m):
                    # An extremal vote count is on the integer grid in units of 1/(8m).
                    for t in range(m*S,k*S-1,-1):
                        excess=(t-A*k,S*m-t-A*(m-k),(A-S)*m)
                        if sum(max(0,z) for z in excess)<=E*m:
                            best=max(best,F(t,m*S)-F(k,m))
                            break
                require(best==max(vals) and best*max(a,s)<=e)
                count+=1
    require([max(grid(m,F(1,4),F(1,2),F(5,16))) for m in (4,8)]==[F(1,2),F(5,8)])
    return count


def share(M,n):
    return F(3**n,4*3**n+(M-4)*2**n)


def transfers():
    count=0
    for M in (2,4,10,100,1000,10000):
        a,b=M-1,1
        for n in range(81):
            require(share(M,n)==F(b,a+b))
            a,b=2*a+3*b,3*b
    for u,v,w,z in product(range(4),repeat=4):
        lo,hi=sorted((u+v,w+z))
        if not lo:
            continue
        r=F(hi,lo)
        delta=abs(F(u,u+v)-F(w,w+z))
        output=[F(i*u+(12-i)*w,i*(u+v)+(12-i)*(w+z)) for i in range(13)]
        for i,j in product(range(13),repeat=2):
            d=F(abs(i-j),12)
            require(abs(output[i]-output[j])<=delta*r*d/(1+(r-1)*d))
            count+=1
    return count


def changes():
    count=0
    for q in (3,5,7,9):
        for H,h,s,t in product((4,10,22,58),range(1,7),(1,2),(F(0),F(1,4),F(2,3),F(1))):
            if gcd(q,h)!=1:
                continue
            weights=[F(H,H+6*h*i)**s for i in range(q)]
            nom=[(1-t)*w/q for w in weights]
            totals=[sum(nom[:k])+t for k in range(1,q+1)]
            pred=max(totals[k-1]/totals[-1]-F(k,q) for k in range(1,q))
            observed=[]
            for j in range(q):
                out=[0]*q
                for i in range(q):
                    out[h*i%q]=nom[i]+int(i==j)*t*weights[j]
                mass=sum(out)
                observed.append(sum(max(0,x/mass-F(1,q)) for x in out))
            require(max(observed)==observed[0]==pred and pred>=t*F(q-1,q))
            count+=1
    return count


def bracket(x,power):
    """Enclose the positive inverse power x^(-1/power), x >= 1."""
    l,r=F(0),F(1)
    for _ in range(60):
        h=(l+r)/2
        if x*h**power<=1:
            l=h
        else:
            r=h
    return l,r


def integral(x):
    l,r=bracket(1+6*x,8)
    return F(4,3)*(1-r),F(4,3)*(1-l)


def physical_limit():
    a,b=integral(1)
    # x_* = (I(1)^(-8/9)-1)/6. Compare ninth powers before division.
    l,r=F(0),F(1)
    for _ in range(50):
        h=(l+r)/2
        if (1+6*h)**9*b**8<1:
            l=h
        elif (1+6*h)**9*a**8>1:
            r=h
        else:
            break
    d0=integral(l)[0]/b-r
    d1=integral(r)[1]/a-l
    require(F(260966,10**6)<d0<d1<F(260967,10**6))
    return l,r,d0,d1


if __name__=='__main__':
    print('Three-cell pairs',slice_test(),'row tests',grid_test())
    print('Two-state transfers',transfers(),'weighted digit cases',changes())
    physical_limit()
    print('Limiting distance at s=9/8 strictly between 0.260966 and 0.260967')
