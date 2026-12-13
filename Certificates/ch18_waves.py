"""Finite tests for (41)–(48). Counts and endpoint sweeps exact, waves numerical."""
from collections import Counter
from fractions import Fraction as F
from cmath import exp
from math import comb, pi, tau
from itertools import product

B=[3,5,7,11,13,17,19,23,29,31]
def wave(n,q,h):
    return exp(1j*tau*((n*h)%q)/q)

def diff(w):
    return {i:w.get(i-1,0)-w.get(i,0) for i in range(min(w),max(w)+2)}

def check_near(x,y):
    assert abs(x-y) <= 1e-8*(1+abs(x)+abs(y)), (x,y)

def weighted(w,q,h):
    return sum(a*wave(n,q,h) for n,a in w.items())

transfers=bands=boxes=sectors=0
N=31**2
w={N+k:k**2-5*k+2 for k in range(10)}
v=w
for r in range(1,6):
    v=diff(v)
    assert min(v)==N and max(v)==N+9+r and sum(v.values())==0
    for h in [i for i in range(-38,39) if i]+[3*5*7,11*13*17]:
        groups={}
        for q in B:
            z=wave(1,q,h)
            if h%q==0:
                check_near(weighted(w,q,h),sum(w.values()))
                check_near(weighted(v,q,h),0)
            else:
                check_near(weighted(w,q,h)*(z-1)**r,weighted(v,q,h))
                groups.setdefault(abs(h)//q,[]).append(q)
            transfers+=1
        for js in groups.values():
            a=[1/(wave(1,q,h)-1) for q in js]
            A=max(map(abs,a))
            c=1 if min(js)>2*abs(h) else 2
            variation=sum(abs(u**r-t**r) for u,t in zip(a,a[1:]))
            assert variation+abs(a[-1])**r <= (1+c*r)*A**r+1e-8
            for q,t in zip(js,a):
                assert abs(t)<=q/(4*min(h%q,(-h)%q))+1e-12
            # The maximum measured prefix replaces the analytic CCT bound here.
            budget=0
            for n,x in v.items():
                m=max(abs(sum(wave(n,q,h) for q in js[:j])) for j in range(1,len(js)+1))
                budget+=abs(x)*min(len(js),(1+c*r)*m)
            assert abs(sum(weighted(w,q,h) for q in js)) <= A**r*budget+1e-8
            bands+=1

for L,r in product(range(1,16),range(1,6)):
    counts=Counter({N:1})
    for i in range(r):
        old=counts
        counts=Counter()
        for n,b in old.items():
            for j in range(L):
                counts[n+j]+=b
    assert sum(counts.values())==L**r
    v=counts
    for i in range(r):
        v=diff(v)
    assert {n:b for n,b in v.items() if b}=={N+i*L:(-1)**(r-i)*comb(r,i) for i in range(r+1)}
    for q in B:
        for h in (1,2,q-1,q,q+1):
            z=wave(1,q,h)
            expected=wave(N,q,h)*(sum(z**i for i in range(L))/L)**r
            check_near(weighted(counts,q,h)/L**r,expected)
            if 2*h<q:
                assert abs(expected)<=(q/(2*L*h))**r+1e-10
            boxes+=1

for q in B:
    points=sorted({F(j,q) for j in range(q+1)}|{F(j,9) for j in range(10)})
    basis={h:[wave(k,q,h) for k in range(q)] for h in range(1,(q+1)//2)}
    for i,u in enumerate(points):
        for v in points[i:]:
            obs=[int(u<=F(j,q)<v) for j in range(q)]
            rebuilt=[sum(obs)/q]*q
            for h,row in basis.items():
                discrete=sum(x*y.conjugate() for x,y in zip(obs,row))/q
                continuous=(exp(-1j*tau*h*float(u))-exp(-1j*tau*h*float(v)))/(1j*tau*h)
                assert abs(discrete-continuous)<=3*pi/(2*q)+1e-12
                rebuilt=[x+2*(y*discrete).real for x,y in zip(rebuilt,row)]
            assert all(abs(x-y)<1e-10 for x,y in zip(obs,rebuilt))
            sectors+=1

# Count the example by bounded compositions, independently of repeated convolution.
clocks=[5,7,11,13]
for r in range(1,8):
    counts=[sum((-1)**i * comb(r,i) * comb(t-13*i+r-1,r-1)
                for i in range(t//13+1)) for t in range(12*r+1)]
    assert sum(counts)==13**r
    hist=[[sum(counts[(k-169)%q::q]) for k in range(q)] for q in clocks]
    grid=Counter()
    for q,row in zip(clocks,hist):
        for j,c in enumerate(row):
            grid[F(j,q)]+=F(c,4*13**r)-F(1,4*q)
    prefix=[F(0)]
    for x in sorted(grid):
        prefix.append(prefix[-1]+grid[x])
    assert prefix[-1]==0
    error=max(prefix)-min(prefix)
    if r==4:
        assert max(counts)==1469 and [row[0] for row in hist]==[5710,4080,2595,2197]
        assert error==F(5449,43983940)
        ticks=sorted(F(j,q) for q,row in zip(clocks,hist) for j,m in enumerate(row) for _ in range(m))
        trace=[i-len(ticks)*x for i,x in enumerate(ticks)]
        assert (1+max(trace)-min(trace))/len(ticks)==F(7291,57122)
    if r==7:
        assert error<F(1,1000000)
print(f'PASS | CH18 waves · {transfers} transfers, {bands} band estimates, {boxes} box waves, {sectors} sector inversions and 7 exact packet laws.')
