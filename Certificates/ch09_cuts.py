"""Small exact checks for (20), (43)-(48). No numerical root limit used."""
from fractions import Fraction as F
from math import ceil, comb
from ch09_rank import V, hit, observe, test

def cuts(u,j,K):
    if not j:
        return ['']
    a=[]
    for i in range(K+1):
        a.extend('X'*i+'V'+w for w in cuts(V(u),j-1,K-i))
        u=hit(u)
        if u is None:
            break
    return a

def read(u,w):
    for x in w:
        u=hit(u) if x=='X' else V(u)
        test(u is not None)
    return u

def small():
    n=m=0
    for j in (1,2):
        K=3**j-1
        L=3**K
        vals=[]
        for u in range(2,L+2):
            rows=cuts(u,j,K)
            vals.append(len(rows))
            test(len(rows)==len(set(rows)))
            test(len({w.rstrip('V') for w in rows})==len(rows))
            test(not any(t.startswith(s) for s,t in zip(sorted(rows),sorted(rows)[1:])))
            if len(rows)<K+1:
                test(all(w.count('X')<K for w in rows))
            n+=len(rows)
            m+=1
        test(min(vals)==j)
        test(sum(vals)==L*sum(comb(k+j-1,k)*F(2,3)**k for k in range(K+1)))
    test(cuts(8,2,8)==['VV','VCV'.replace('C','X')])
    test(cuts(3,1,1)==['V','XV'])
    r=cuts(3,2,8)
    test(len(r)==6 and {read(3,w) for w in r}=={read(read(3,l),p) for l in cuts(3,1,8)
         for p in cuts(read(3,l),1,8-l.count('X'))})
    print('PASS | cutoff rows, cut words',m,n)

def S(f,u,M):
    res=0
    for _ in range(M):
        res+=f(V(u))
        u=hit(u)
        if u is None:
            break
    return res

def variational():
    N=0
    for M,j in [(2,2),(2,3),(2,4),(3,2),(3,3),(4,2)]:
        P=3**((M-1)*j)
        starts=range(2,P+2)
        def T(F0):
            return lambda u:S(F0,u,M)
        G=[lambda u:1]
        for _ in range(j):
            G.append(T(G[-1]))
        test(sum(G[j](u) for u in starts)==P*sum(F(2,3)**i for i in range(M))**j)
        L=F(7,5)
        if min(G[j](u) for u in starts)<L**j:
            L=F(11,10)
        test(min(G[j](u) for u in starts)>=L**j)
        def h(u):
            return sum(L**(-i)*G[i](u) for i in range(j))
        def f(u):
            return S(h,u,M)/L
        tab=[f(a+2) for a in range(P)]
        for u in starts:
            test(L*(f(u)-h(u))==L**(1-j)*G[j](u)-L)
            test(f(u)>=h(u)>=1)
            for x in (u,u+P,u+2*P):
                X=hit(x)
                test(L*tab[u-2]<=tab[(V(x)-2)%P]+(L*tab[(X-2)%P] if X is not None else 0))
                N+=1
    print('PASS | finite transform lifted inequalities',N)

def counts(j):
    f0,f1=0,1
    t0,t1,t2=1,2,4
    for _ in range(j):
        f0,f1=f1,f0+f1
        t0,t1,t2=t1,t2,t0+t1+t2
    return (4*f0+2*(-1)**j,2*t0,2*ceil(F(9,4)**j/2),2*ceil(F(6740,46512)*F(29,10)**j))

def price(N):
    j=0
    while 6740*29**j<=(N-1)*46512*10**j:
        j+=1
    return j

def tables():
    a=[]
    for u in [V(3),V(hit(3))]:
        a.append([[2*z-1 for _,(_,z) in sorted(observe(y,3).items())]
                  for _,(_,y) in sorted(observe(u,3).items())])
    return a

def verify():
    small()
    variational()
    test(counts(20)==(27062,446634,11057334,512961578))
    test(counts(14)[-1]==2*431189 and counts(15)[-1]==2*1250446)
    test(3*(1-F(2,3)**19)<F(1035,1000)*F(29,10))
    for N in list(range(1,1001))+[10**i for i in range(1,31)]:
        j=price(N)
        test(counts(j)[-1]>=2*N and (not j or counts(j-1)[-1]<2*N))
    test(price(10**6)==15 and 1+15+2*7==30 and 18*15+2==272)
    test(len({b for a in tables() for l in a for b in l})==18)
    print('PASS | 1030 minimum prices, 18 distinct transcript endpoints')
if __name__=='__main__':
    verify()
