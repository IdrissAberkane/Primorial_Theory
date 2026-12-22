"""Exact simultaneous inequalities at a small physical row."""
from fractions import Fraction as F
from math import ceil, log


def instance(z):
    qs=[n for n in range(5,z+1) if all(n%p for p in range(2,n))]
    P=1
    while P*qs[0]<=z:
        P*=qs.pop(0)
    x=max(int(z**(200/427)),max(p for p in range(5,z+1)
                                   if P%p==0 and all(p%d for d in range(2,p))))
    def pass_at(a,q):return all(a%p for p in range(5,q) if all(p%d for d in range(2,p)))
    k=[v for v in range(1,z*z) if z<6*v-1<6*v+1<=z*z]
    H=len(k)
    base=sum(pass_at(6*v-1,x+1) and pass_at(6*v+1,x+1) for v in k)
    B=[F(base)]*2
    K=[{t:F(0) for t in range(-z,z+1)} for _ in range(2)]
    cells=[]
    counts=[base]
    for q in qs:
        if q<=x:continue
        L=[0]*q
        U=[0]*q
        G=[0]*q
        for v in k:
            l,r=6*v-1,6*v+1
            if pass_at(l,q):L[l%q]+=1
            if pass_at(r,q):U[r%q]+=1
            if pass_at(l,q) and pass_at(r,q):
                G[l%q]+=1
                G[r%q]+=1
        R=sum(G)//2
        N=sum(L)+sum(U)
        assert R==counts[-1]
        counts.append(R-G[0])
        assert counts[-1]>=ceil(H*log(q)/q)
        col=[]
        for e in range(2):
            c=[F(2*(L[j]+U[j]),N) for j in range(q)]
            d=[e*(F(2*(L[j-2]+U[(j+2)%q]),N)-F(2,q)) for j in range(q)]
            tau=1-c[0]-d[0]
            B[e]*=tau
            f=[G[j]-R*(c[j]+d[j]) for j in range(q)]
            for t in K[e]:
                K[e][t]+=f[t%q]/B[e]
            col.append((tau,max(f),-min(f),max(d)))
        cells.append((q,col))
    horizon=[ceil(B[e]*(1-max(K[e].values()))) for e in range(2)]
    if z==43:
        assert counts==[127,104,88,76,66,60,55,53,51,51,50]
        assert horizon==[45,47]
    print('z',z,'x',x,'truth',counts,'terminal minimum from each range',horizon)
    for laws in [[0],[1],[0,1]]:
        minima=[base]+[ceil(H*log(q)/q) for q,_ in cells]
        minima[-1]=max([minima[-1]]+[horizon[e] for e in laws])
        assert all(m<=r for m,r in zip(minima,counts))
        lower=minima[:]
        changed=True
        while changed:
            old=lower[:]
            for i,(q,col) in enumerate(cells):
                for e in laws:
                    tau,A,C,delta=col[e]
                    lower[i+1]=max(lower[i+1],ceil(tau*lower[i]-A))
                    lower[i]=max(lower[i],lower[i+1],ceil((lower[i+1]-C)/tau))
            assert all(m<=r for m,r in zip(lower,counts))
            changed=(old!=lower)
        # Exact projection on each coordinate by a separate finite reachability calculation.
        def nexts(i,r):
            lo,hi=minima[i+1],r
            for e in laws:
                tau,A,C,_=cells[i][1][e]
                lo=max(lo,ceil(tau*r-A))
                hi=min(hi,int(tau*r+C))
            return set(range(lo,hi+1))
        allowed=[{base}]
        for i in range(len(cells)):
            allowed.append(set.union(*(nexts(i,r) for r in allowed[-1])))
        for i in reversed(range(len(cells))):
            allowed[i]={r for r in allowed[i] if nexts(i,r)&allowed[i+1]}
        assert lower==list(map(min,allowed))
        def cost(history):
            return sum(min(col[e][3]+col[e][1]/history[i] for e in laws)
                       for i,(_,col) in enumerate(cells))
        ub=cost(lower)
        if z==43:
            if len(laws)==2:
                assert lower==[127,104,87,75,65,57,52,49,47,47,47]
                assert float(ub)/log(z)<0.093050
            else:
                assert float(ub)/log(z)<[0.097616,0.132985][laws[0]]
        print(laws,lower,float(ub),float(ub)/log(z),'actual',float(cost(counts))/log(z))


if __name__=='__main__':
    instance(43)
    instance(97)
