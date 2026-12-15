"""Finite conditional sign paths. Recompute cuts, tilted distance bounds and bridge counts."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb, prod
from fractions import Fraction as F
from ch12_row import primes, signs, band_stats, equal_bands, variation, require


def minimum_path(spins, k):
    """Scan all final segments. Update the segment's binomial when a sign is added."""
    n = len(spins)
    best = [[None]*(n+1) for _ in range(k+1)]
    best[0][0] = (1,0,())
    for i in range(n):
        pos = 0
        count = 1
        for j in range(i+1,n+1):
            pos += spins[j-1] == 1
            r = j-i
            count = count*r//(pos if spins[j-1]==1 else r-pos)
            for b in range(1,min(k,i+1)+1):
                prev = best[b-1][i]
                if prev is None:
                    continue
                W,V,_ = prev
                y = best[b][j]
                if y is None or count*W<=y[0]:
                    z = count*W,V+abs(2*pos-r),prev[2]+(j,)
                    best[b][j] = z if y is None else min(y,z)
    return best[k][-1]


def bridge():
    # Eight spins, two positive. Check W and exp(A) separately.
    counts=Counter(sum(j<2 for j in pair) for pair in combinations(range(8),2))
    def cost(n,p):
        return F((2*p)**p*(2*(n-p))**(n-p),n**n)
    actions=[cost(2,j)*cost(6,2-j) for j in range(3)]
    require(counts=={0:15,1:12,2:1})
    require(actions[0]/actions[1]==F(4096,3125) and actions[2]>actions[0])
    contacts=Counter()
    for pos in combinations(range(12),7):
        path=list(accumulate(1 if i in pos else -1 for i in range(12)))
        if 4 in path:
            contacts[path.index(4)+1]+=1
    require(contacts[8]==56 and sum(contacts.values())==220)
    for t in range(4,13,2):
        require(t*contacts[t]==4*comb(t,(t+4)//2)*comb(12-t,(10-t)//2) if t<=10 else not contacts[t])
    return [counts[i] for i in range(3)],actions


def distance_polynomial(m,p,a):
    # The target has a pluses. A word with j common pluses has p+a-2j mismatches.
    return {p+a-2*j:comb(a,j)*comb(m-a,p-j) for j in range(max(0,p+a-m),min(p,a)+1)}


def tilted(m,p,s,t):
    weights=[s**d*t**(m-d) for d in range(m+1)]
    best=atom=0
    for a in range(m+1):
        poly=distance_polynomial(m,p,a)
        require(sum(poly.values())==comb(m,p))
        row=[v*weights[d] for d,v in poly.items()]
        best=max(best,sum(row))
        atom=max(atom,max(row))
    return best,atom


def checks():
    bridge()
    for n in range(1,10):
        for p,a in product(range(n+1),repeat=2):
            enumerated=Counter(sum((j<a)!=(j in subset) for j in range(n))
                               for subset in combinations(range(n),p))
            require(enumerated==distance_polynomial(n,p,a))
    for n in range(1,129):
        for k in range(n//2+1):
            L=n-k
            B=4*L**2*sum(F(1,j*j) for j in range(L,n))
            require(B<=F(4*k*(L+1),n)<=n+2)
    xs=signs(100000001,primes(10000))
    stats=band_stats(equal_bands(xs,4))
    bands=[(n,(n+d)//2) for n,d in stats]
    require(bands==[(306,150),(307,144),(307,147),(307,147)])
    xs=[x for x in xs if x]
    opt,v,cuts=minimum_path(xs,4)
    require(cuts==(664,674,754,1227) and v==71 and variation(xs,4)[-1]==113)
    require(opt==comb(664,316)*comb(80,26)*comb(473,236))
    require(2**1195<opt<2**1196)
    require(prod(primes(29)[:9])>2*10**8)
    return bands


def radius(bands,s,t,r):
    m=sum(n for n,p in bands)
    W=prod(comb(n,p) for n,p in bands)
    values=[tilted(n,p,s,t) for n,p in bands]
    top=prod(a for a,b in values)
    base=F(2*10**8*top,W*t**(m-r)*s**r)
    correction=min(F(b*t*t,a*(t*t-s*s)) for a,b in values)
    return base,base*correction


def grids():
    # Check all choices of disjoint bit lengths by taking the largest at each time.
    for n in range(6):
        for word in product('ACV',repeat=n):
            e=0
            k=word.count('A')+word.count('C')
            products=[]
            for x in word:
                cost=1 if x=='A' else 2
                products.append(2**(e+1+cost)*3**k)
                e+=cost
                k-=int(x!='V')
            products.append(2**(e+2))
            N=products[-1]*3**(n-word.count('V'))
            require(all(N%z==0 for z in products) and sum(products)<2*N)
    for m in range(1,15):
        N=48*4**(m-1)
        products=[12]+[d*4**j for j in range(m) for d in (16,48)]
        require(all(N%z==0 for z in products) and sum(products)<2*N)
        weights=Counter()
        for w in product(range(2),repeat=m):
            k=sum(w)
            h=sum(u<v for u,v in zip(w,w[1:]+w[:1]))
            weight=(2,1)[w[0]]*prod(((3,1),(2,2))[u][v] for u,v in zip(w,w[1:]))
            weights[k,h]+=weight
        require(sum(weights.values())==3*4**(m-1))
        for (k,h),w in weights.items():
            mult=m*comb(k-1,h-1)*comb(m-k-1,h-1)//h if h else 1
            cyclic=3**(m-k-h)*2**k
            require(12*m*w==mult*cyclic*(8*m-2*k+10*h))


if __name__=='__main__':
    bands=checks()
    base,bound=radius(bands,2,3,483)
    require(bound<F(95,10**6)<F(1,10**4))
    grids()
    print('PASS | 28 bridges, 220 contacts, 1227 active signs, four optimal cuts including endpoint')
    print('PASS | radius 483, probability below 95/1000000, 364 legal patterns, 14 Markov lengths')
