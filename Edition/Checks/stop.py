"""Independent fixed-origin counts. Use --full for the five longer kernel grids (NumPy)."""
from fractions import Fraction as F
from math import ceil, floor, isqrt, log, prod
import sys


def primes(z):
    return [q for q in range(5,z+1) if all(q%p for p in range(2,isqrt(q)+1))]


def grid(z):
    qs=primes(z)
    P,w=1,3
    for q in qs:
        if P*q>z:
            break
        w,P=q,P*q
    x=max(w,int(z**(200/427)))
    assert x**427<=z**200<(x+1)**427 or x==w and z**200<(x+1)**427
    return qs,w,x,range(6*((z+1)//6+1)-1,z*z-1,6)


def fixed(z=1000):
    qs,w,x,sites=grid(z)
    H=len(sites)
    pairs=L=list(sites)
    U=[v+2 for v in pairs]
    early=[p for p in qs if p<=w]
    C=floor(2*H*prod(F(p-1,p) for p in early))+2*(2**len(early)-1)
    cuts=[14,18,23,33,47,77,125,218,354,616,1000] if z==1000 else [z]
    Xi=Lambda=F(0)
    P0=P2=F(1)
    photos=[]
    def hist(vs,q):
        counts=[0]*q
        for v in vs:
            counts[v%q]+=1
        return counts
    for q in early:
        L=[v for v in L if v%q]
        U=[v for v in U if v%q]
        pairs=[v for v in pairs if v%q and (v+2)%q]
    R0=len(pairs)
    stopped=False
    for end in cuts:
        part=[p for p in qs if w<p<=end]
        if not part:
            continue
        Rj,V=len(pairs),C-R0+len(pairs)
        V0=len(L)+len(U)
        frozen=pairs
        A=Z=0
        for q in part:
            N,R=len(L)+len(U),len(pairs)
            f=hist(frozen,q)
            A+=max(f[t]+f[t-2] for t in range(q))
            Z+=f[0]+f[-2]
            if not stopped:
                m=hist(pairs,q)
                e,u=hist(L,q),hist(U,q)
                nums=[N*(m[t]+m[t-2])-2*R*(e[t]+u[t]) for t in range(q)]
                assert sum(nums)==0
                Xi+=F(max(nums),R*N)
                Lambda+=F(nums[0],R*N)
            L=[v for v in L if v%q]
            U=[v for v in U if v%q]
            pairs=[v for v in pairs if v%q and (v+2)%q]
            stopped |= len(pairs)<H*log(q)/q
        assert Rj-len(pairs)<=Z<=A and 2*Rj<=V0<=V
        if A>=Rj:
            P0=P2=F(0)
        else:
            P0*=1-F(A,Rj)
            P2*=(1-F(A,Rj))/(1-F(A,V))**2
        photos.append((Rj,A))
        w=end
    assert P0<=P2<=1 and len(pairs)>=ceil(R0*P0)
    if P2:
        assert float(Xi)<=-log(float(P2))+1e-13
    if z==1000:
        assert H==166500 and C==207598 and len(pairs)==8134
        assert ceil(R0*P0)==5667 and z*P2.numerator**4>P2.denominator**4
        assert photos==list(zip([58382,49400,43588,35604,31017,25480,21091,17474,13777,11065,8896],
                                [8984,5817,8395,4781,6020,4970,4142,4029,2972,2625,2000]))
        print(z,'product',ceil(R0*P0),-log(float(P2))/log(z),'actual',float(Xi)/log(z))
    return len(pairs),float(Xi)/log(z)


def kernels(z):
    import numpy as np
    qs,w,x,sites=grid(z)
    H=len(sites)
    pairs=L=np.arange(sites.start,sites.stop,6,dtype=np.int32)
    U=pairs+2
    B=[None,None]
    width=z*z if z<=1000 else z
    shifts=np.arange(-width,width+1,dtype=np.int64)
    S=np.zeros((2,len(shifts)),dtype=np.int64)
    A=[0,0]
    D=Xi=0.0
    irr=0
    scale=2**59
    rows=0
    stopped=False
    for q in qs:
        l,r,v=L%q,U%q,pairs%q
        if q>w:
            R,N=len(pairs),len(L)+len(U)
            left,right,pair=[np.bincount(h,minlength=q) for h in (l,r,v)]
            E=left+right
            hits=pair+np.roll(pair,2)
            others=np.roll(left,2)+np.roll(right,-2)
            ordinary=N*hits-2*R*E
            if not stopped:
                Xi+=int(max(ordinary))/(R*N)
            if q>x:
                rows+=1
                D+=2*max(others)/N-2/q
                for e in range(2):
                    if B[e] is None:
                        B[e]=F(R)
                    den=(q if e else 1)*N
                    num=2*(int(E[0]) if not e else (int(E[0]+others[0])*q-N))
                    assert num<den
                    B[e]*=F(den-num,den)
                    m=ordinary if not e else q*(ordinary-2*R*others)+2*R*N
                    assert sum(m.tolist())==0 and max(abs(m))<2**65
                    mult=(scale<<70)*B[e].denominator//(den*B[e].numerator)
                    vals=np.array([(u*mult)>>70 for u in m.tolist()],dtype=np.int64)
                    irr=max(irr,max(abs(vals)))
                    S[e]+=vals[shifts%q]
                    A[e]+=int(max(vals))
        L=L[l!=0]
        U=U[r!=0]
        pairs=pairs[(v!=0)&(v!=q-2)]
        if q>w:
            stopped |= len(pairs)<H*log(q)/q
    T=len(pairs)
    assert rows*irr<2**63
    for e in range(2):
        assert abs(F(int(S[e,width]),scale)-(1-F(T)/B[e]))<=F(2*rows,scale)
        for size in sorted({z,width}):
            K=S[e,width-size:width+size+1]
            print('kernel',z,e,size,T,*(int(k)/scale for k in (min(K),max(K),K[size],K[size+2],K[size-2],A[e])),D,Xi/log(z),flush=True)


if __name__=='__main__':
    if '--full' in sys.argv:
        for z in [43,250,1000,5000,8192]:
            kernels(z)
    else:
        for z in range(5,70):
            fixed(z)
        fixed()
