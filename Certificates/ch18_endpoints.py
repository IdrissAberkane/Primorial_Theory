"""Exact comparisons of (9)–(16) with raw counts and all-band row costs."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate
from math import isqrt
from random import Random

Q=(3,5,7,11,13,17,19,23,29,31)
interior=Random(1802)

def sector(u,v):
    a=v-u
    return (lambda x:int(u<=x<v),a,1,lambda x:max(0,min(v,x)-u)-a*x,
            a*(1-u-v)/2,a*(1-a))

spin=(lambda x:int(0<x<F(1,2))-int(x>F(1,2)),0,2,
      lambda x:min(x,1-x),F(1,4),F(1,2))
saw=(lambda x:x,F(1,2),1,lambda x:x*(x-1)/2,F(-1,12),F(1,8))
point=(lambda x:int(x==0),0,1,lambda x:F(0),0,0)
tests=[sector(F(0),F(1,2)),sector(F(1,7),F(4,5)),spin,saw,point]

@lru_cache(None)
def grid(q,test):
    f,_,_,_,_,_=test
    a=[f(F(i,q)) for i in range(q)]
    mean=F(sum(a),q)
    return a,mean,list(accumulate((x-mean for x in a),initial=F(0)))

def primitive(q,n,test):
    return grid(q,test)[2][n%q]

def check_primitives():
    count=0
    for q in Q:
        pts=[F(j,q) for j in range(q+1)]+[F(1,2),F(1,q*q)]
        for test in tests+[sector(u,v) for u in pts for v in pts if u<v]:
            f,bar,V,curve,mean,R=test
            values,avg,p=grid(q,test)
            assert p[0]==p[-1]==curve(F(0))==curve(F(1))==0
            assert R*4<=V
            for j in range(q):
                assert p[j+1]-p[j]==values[j]-avg
                assert abs(p[j]-q*curve(F(j,q)))<=V
                count+=1
        tiny=sector(F(0),F(1,q*q))
        assert primitive(q,1,tiny)-q*tiny[3](F(1,q))==F((q-1)**2,q*q)
    assert primitive(7,3,tests[0])==F(9,7)
    assert primitive(7,3,tests[0])-7*tests[0][3](F(3,7))==F(-3,14)
    return count

def J(row):
    x=[0]+row+[0]
    return F(sum(abs(a-b) for a,b in zip(x,x[1:])),2)

def row(n,s):
    assert isqrt(n-s)<37
    return [q for q in Q if q*q+s<=n]

@lru_cache(None)
def price(n,s):
    # Sort every band, evaluating the trace immediately before and after each jump.
    qs=row(n,s)
    best=F(0)
    for i in range(len(qs)):
        for j in range(i+1,len(qs)+1):
            t=sorted(F(n%q,q) for q in qs[i:j])
            d=[k-len(t)*x for k,x in enumerate(t)]
            best=max(best,max(d)+1-min(d))
    return best

def check_mask(w,s,test,kind):
    f,bar,V,curve,m,R=test
    cuts={}
    ticks={}
    S=D=A=B=L=C=F(0)
    rows=sorted({n for n,q in w})
    for n in rows:
        A+=price(n,s)*J([w.get((n,q),0) for q in row(n,s)])
    for (n,q),weight in w.items():
        assert n>=q*q+s
        values,avg,p=grid(q,test)
        S+=weight*(values[n%q]-bar)
        D+=weight*(avg-bar)
        ticks.setdefault(q,[0]*q)[n%q]+=weight
        for t,sign in ((n,-1),(n+1,1)):
            cut=cuts.setdefault(t,{})
            cut[q]=cut.get(q,0)+sign*weight
    for q,bins in ticks.items():
        avg=F(sum(bins),q)
        d=list(accumulate((x-avg for x in bins),initial=F(0)))
        B+=max(d)-min(d)
    assert abs(S)<=A*V and abs(S-D)<=B*V
    T=U=E=F(0)
    for n,cut in cuts.items():
        urow=[]
        for q in row(n,s):
            a=cut.get(q,0)
            u=a if kind in ('rectangle','ragged') else F((n+q)%7-2,3)*a
            v=a-u
            p=primitive(q,n,test)
            z=curve(F(n%q,q))
            T+=v*(p-q*m)
            U+=q*u*(z-m)
            E+=u*(p-q*z)
            L+=abs(u)
            urow.append(q*u)
        C+=J(urow)*price(n,s)
    assert S-D==T+U+E and abs(E)<=V*L and abs(U)<=R*C
    assert abs(S-D-T)<=V*L+R*C
    if kind=='rectangle':
        k=len(ticks)
        high=max(ticks)
        a,b=min(rows),max(rows)+1
        ha,hb=price(a,s),price(b,s)
        assert T==0 and L==2*k and C==high*(ha+hb)
        assert max(0,abs(S-D)-2*k*V)<=2*high*R*max(ha,hb)
    if kind=='ragged':
        assert V<=1
        cost=F(0)
        for n,cut in cuts.items():
            qs=row(n,s)
            # Charge a separate band at each end of a maximal constant nonzero run.
            c=sum(q for i,q in enumerate(qs) if cut.get(q,0)!=0 and
                  (i+1==len(qs) or cut.get(q,0)!=cut.get(qs[i+1],0)))
            assert J([q*cut.get(q,0) for q in qs])<=c
            cost+=c*price(n,s)
        assert 4*max(0,abs(S-D)-L)<=cost
    return S

tally=check_primitives()
counts={'rectangle':0,'ragged':0,'split':0}
for s in (0,1):
    for i in range(24):
        N=interior.choice((24,49,119,164,285,399,465))
        end=N+interior.randrange(1,14)
        qs=row(N,s)
        j=interior.randrange(len(qs))
        band=qs[j:interior.randrange(j+1,len(qs)+1)]
        for kind in counts:
            if kind=='rectangle':
                w={(n,q):1 for n in range(N,end) for q in band}
            elif kind=='ragged':
                w={(n,q):1 for n in range(N,end) for q in row(n,s) if interior.randrange(3)}
            else:
                w={(n,q):F(interior.randrange(-3,4),2) for n in range(N,end) for q in row(n,s)}
            w.setdefault((N,3 if kind!='rectangle' else band[0]),1)
            for test in tests:
                if kind=='ragged' and test==spin:
                    continue
                check_mask(w,s,test,kind)
                counts[kind]+=1
B0=Q[:7]
entry=[primitive(q,400,spin) for q in B0]
exit_heights=[primitive(q,465,spin) for q in B0]
assert sum(entry)==14 and sum(exit_heights)==20
assert [b-a for a,b in zip(entry,exit_heights)]==[0,0,2,-1,0,-3,8]
assert check_mask({(n,q):1 for n in range(400,465) for q in B0},0,spin,'rectangle')==6
print(f'PASS | CH18 endpoints · {tally} ticks, {counts}, seven-column example.')
