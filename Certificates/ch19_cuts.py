"""Periodic masks, harmonic costs and disjoint ACV landing classes. Exact integer or rational arithmetic."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product,accumulate
from math import gcd,isqrt

B=(3,5,7,11,13,17,19)
N=400

@lru_cache(None)
def H(n):
    qs=[q for q in range(3,isqrt(n)+1,2) if all(q%j for j in range(2,isqrt(q)+1))]
    a=F(0)
    for i in range(len(qs)):
        for b in range(i+1,len(qs)+1):
            angles=sorted(F(n%q,q) for q in qs[i:b])
            trace=[j-x*len(angles) for j,x in enumerate(angles)]
            a=max(a,1+max(trace)-min(trace))
    return a

@lru_cache(None)
def harmonic(b):
    return sum((F(1,j) for j in range(1,b//2+1)),F(0))

def spin(n,q):
    return 0 if n%q==0 else 1 if 2*(n%q)<q else -1

def folded(w,L,q):
    d=len(w)
    m=sum(w)
    # Multiply all heights by d.
    p=list(accumulate(d*x-m for x in w))
    assert p[-1]==0
    return [sum(p[s%d] for s in range(t,d*L,q)) for t in range(q)]

def arcmax(a):
    assert sum(a)==0
    return max(max(accumulate(a[i:]+a[:i])) for i in range(len(a)))

tests=cols=bad=0
for d in range(1,8):
    for w in [list(v) for v in product((0,1),repeat=d) if any(v)]+[[1+i*i%5 for i in range(d)]]:
        m=sum(w)
        eta=min(sum(abs(v-c) for v in w) for c in set(w))
        if max(w)<=1:
            assert eta==min(m,d-m)
        for L in (1,2,5,11):
            T=d*L
            total=charged=good=exc=rectangle=0
            for q in B:
                g=folded(w,L,q)
                counts=[sum(d*w[s%d]-m for s in range(t,T,q)) for t in range(q)]
                assert counts==[g[t]-g[t-1] for t in range(q)]
                assert max(g)-min(g)==arcmax(counts)
                raw=sum(w[s%d]*spin(N+s,q) for s in range(T))
                allsum=sum(spin(N+s,q) for s in range(T))
                total+=raw
                rectangle+=allsum
                if d%q:
                    charged+=max(g)-min(g)
                    good+=1
                else:
                    assert allsum==0 and raw==L*sum(w[j]*spin(N+j,q) for j in range(d))
                    exc+=raw
                    bad+=1
                cols+=1
            assert charged<=d*eta*(good+(max(B)+d)*harmonic(d)**2)
            assert abs(d*(total-exc)-m*rectangle)<=2*charged
            assert abs(d*(total-exc))<=2*(m*(2*len(B)+F(max(B),4)*(H(N)+H(N+T)))+charged)
            tests+=1

freq=0
for d in range(2,54):
    for h in range(1,d):
        b=d//gcd(h,d)
        for limit in (9,25,97):
            cost=F(0)
            for x in range(1,limit+1):
                if gcd(x,d)==1:
                    a=(x*h)%d
                    cost+=F(d,min(a,d-a))
            assert cost<=2*(limit+b)*harmonic(b)
            freq+=1

def leaf(n,e):
    y=(n+1)//2
    word=''
    bits=0
    while bits<e:
        if y%2==0:
            b,y='A',3*y//2
        elif y%4==1:
            b,y='C',(3*y+1)//4
        else:
            b,y='V',(y+1)//4
        word=b+word
        bits+=1 if b=='A' else 2
    for b in word:
        if b=='A':
            assert y%3==0
            y=2*y//3
        elif b=='C':
            assert y%3==1
            y=(4*y-1)//3
        else:
            y=4*y-1
    assert 2*y-1==n
    return word,bits

packets=groups=slices=0
for e in range(1,7):
    d=2**(e+2)
    for start in [400,401]:
        bucket=defaultdict(list)
        for j in range(d):
            if (start+j)%2:
                bucket[leaf(start+j,e)].append(j)
        for (word,bits),js in bucket.items():
            assert len(js)==2**(e+1-bits)
            for P in [1,3,9]:
                for L in [2*P,3*P+2]:
                    pop=[]
                    for j in js:
                        rail=[start+j+d*i for i in range(L)]
                        assert all(leaf(n,e)==(word,bits) for n in rail)
                        for off in range(0,L-L%P,P):
                            assert sorted(n%P for n in rail[off:off+P])==list(range(P))
                            packets+=1
                        pop.extend(rail)
                    assert len(set(pop))==len(js)*L
                    groups+=1
                    if L%P==0:
                        for c in range(P):
                            nums=[n for n in pop if n%P==c]
                            assert len(nums)==len(js)*(L//P)
                            assert len(set(n%(d*P) for n in nums))==len(js)
                            slices+=1

assert folded([1,0,0,0],2,5)==[5,3,1,0,3]
assert [max(folded([1,0,0,0],2,q))-min(folded([1,0,0,0],2,q)) for q in (3,5,7)]==[2,5,3]
sample=[n for n in range(401,496,2) if leaf(n,2)[0] in ('C','VA') and n%3==0]
assert sample==[417,435,441,465,483,489]
assert [sum(spin(n,q) for n in xs for q in B[1:]) for xs in ([400,404],range(400,408),sample)]==[-1,1,-2]
print(f'PASS | CH19 cuts · {tests} masks, {cols} folds ({bad} exceptional), {freq} harmonic bounds, {groups} leaf tests, {packets} packets and {slices} slices.')
