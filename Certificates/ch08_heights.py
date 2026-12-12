"""Section counts for unbounded ACV heights, with only integer comparisons.

Coordinates are u=(x+1)/2 for the transitions. The observed bands use odd x.
The direct search has no upper barrier on intermediate values.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, prod

def check(test):
    if not test:
        raise ArithmeticError("CH08 height check failed")

def cap(upper_u, K, u=1):
    """Greatest v with u*2^K*3^v ≤ upper_u*3^K. A negative cap means no path."""
    a=u*2**K
    b=upper_u*3**K
    v=-1
    while a<=b:
        v+=1
        a*=3
    return v

def Z(u):
    return 6*u-2

def vertical(u,t):
    return ((3*u-1)*4**t+1)//3

def paths(K,V,u=1,k=0,v=0,w='',trail=()):
    """Reduced root-1 traversal of the entire rectangle, including every tail."""
    trail=trail+(u,)
    yield u,k,v,w,trail
    if v<V:
        yield from paths(K,V,4*u-1,k,v+1,w+'V',trail)
    if k<K:
        if u%3==0:
            yield from paths(K,V,2*u//3,k+1,v,w+'A',trail)
        elif u%3==1 and u>1:
            yield from paths(K,V,(4*u-1)//3,k+1,v,w+'C',trail)

def small_band(n,K):
    """List of odd endpoints, X depth, vertical cost, word and visited odd path."""
    v=cap(2**(n-1),K)
    return sorted((2*u-1,k,v,w,tuple(2*a-1 for a in trail))
                  for u,k,v,w,trail in paths(K,v) if (2*u-1).bit_length()==n)

def by_parents(x,K,V):
    """Independent parent test on odds. Stop on a budget failure."""
    k=v=0
    while x!=1:
        if x%4==3:
            x=(3*x+1)//2
            k+=1
        elif x%8==1:
            x=(3*x+1)//4
            k+=1
        else:
            x=(x-1)//4
            v+=1
        if k>K or v>V:
            return None
    return k,v

def residue_gap(xs,q):
    """q times the positive TV defect from uniform, before normalization."""
    h=Counter(x%q for x in xs)
    return sum(max(q*c-len(xs),0) for c in h.values())

def test_rails():
    stats=Counter()
    for K in range(10):
        for n in range(1,14):
            V=cap(2**(n-1),K)
            rows=small_band(n,K)
            candidates=range(max(1,2**(n-1)+1 if n>=2 else 1),2**n,2)
            matches=[]
            for x in candidates:
                h=by_parents(x,K,V)
                stats['parent tests']+=1
                if h is not None:
                    matches.append((x,*h))
            check(matches==[(x,k,v) for x,k,v,_,_ in rows])
            stats['bands']+=1
            stats['endpoints']+=len(rows)
            stats['excursions']+=sum(max(path)>=2**n for *_,path in rows)
            # Within a binary band each terminal V rail has at most one hit.
            check(len(set(w.rstrip('V') for _,_,_,w,_ in rows))==len(rows))
    # Cut longer rails between two genuine numerical bounds.
    top=2**14
    K=8
    groups=defaultdict(list)
    for u,k,v,w,_ in paths(K,cap(top,K)):
        if 19<=u<=top:
            groups[w.rstrip('V')].append(u)
    for xs in groups.values():
        check(all(b==4*a-1 for a,b in zip(xs,xs[1:])))
        for q in (1,3,9,27,81):
            j=len(xs)%q
            check(residue_gap(xs,q)==j*(q-j))
            check(4*j*(q-j)<=q*q-1)
            stats['rail tests']+=1
    print('PASS | exact bands by forward and parent tests',dict(stats))
    example=small_band(6,7)
    check([x for x,*_ in example]==[33,35,37,45,49,51,53,61])
    check([x for x,_,_,_,p in example if max(p)>63]==[51])
    print('EXACT | K=7, six bits:', [x for x,*_ in example], 'and',example[5])

def test_height():
    stats=Counter()
    seen=set()
    for u,k,v,w,trail in paths(10,11):
        check(u not in seen)
        seen.add(u)
        xs=[a for a,c in zip(trail,w) if c!='V']
        z=[Z(a) for a in xs]
        check(len(set(xs))==len(xs)==k and all(a>=3 and a%3<2 for a in xs))
        check(all(y>=9*j+4 and (9*j-5)*y**9<=(9*j+4)*(y-1)**9
                  for j,y in enumerate(sorted(z),1)))
        M=2**(k+w.count('C')+2*v)
        D=3**k
        A=Z(u)*D
        B=4*M
        check(A*prod(z)==B*prod(y-1 for y in z))
        check(A<=B and 4*B**9<=(9*k+4)*A**9)
        check(u*D<=M and (u*D)**9*(9*k+4)*3**9>=4*(2*M)**9)
        check(3**v*2**k<=u*D)
        stats['paths']+=1
        stats['X charges']+=k
    # Pascal lattice before X and the independent final run.
    lattice=Counter()
    for u,k,v,w,trail in paths(6,14):
        if k:
            pattern=w.replace('V','')
            lattice[pattern,v]+=1
    for pattern in {p for p,v in lattice}:
        k=len(pattern)
        for B in range(15):
            def free(W):
                return comb(W//3+k,k) if W>=0 else 0
            def lattice_all(W):
                if W<0:
                    return 0
                m,r=divmod(W,3)
                return (r+1)*comb(m+k,k)+3*comb(m+k,k+1)
            # Reserve the mandatory opening V.
            N=lattice[pattern,B]
            check(free(B-1-2*k)<=N<=free(B-1))
            C=sum(lattice[pattern,v] for v in range(B+1))
            check(lattice_all(B-1-2*k)<=C<=lattice_all(B-1))
            check(lattice_all(B)==sum(free(i) for i in range(B+1)))
            stats['lattice pairs']+=1
    print('PASS | physical loss and horizontal lattice',dict(stats))

def prefixes(u,k,V,t0=0,c=0,v=0,waits=()):
    """All legal k-move prefixes. Immediately stop at the last X."""
    if k==0:
        yield u,c,v,waits
        return
    z=vertical(u,t0)
    for t in range(t0,V-v+1):
        if z%3==0:
            yield from prefixes(2*z//3,k-1,V,0,c,v+t,waits+(t,))
        elif z%3==1:
            yield from prefixes((4*z-1)//3,k-1,V,0,c+1,v+t,waits+(t,))
        z=4*z-1

def exchange_rows(n,k):
    """Enumerate a band by fixing all waits except those adjacent to the last X.

    Sharp candidate v obtained from exact Z bounds, including the ninth power.
    Each result is one increasing row, with the last V allocation as the index.
    """
    check(k>=1 and n>=2)
    lo,hi=2**(n-1),2**n-1
    D=3**k
    candidates=[]
    for c in range(k+1):
        for v in range(1,cap(2**(n-1),k)+1):
            B=4*2**(k+c+2*v)
            if D*(3*(lo+1)+1)<=B and 4*B**9<=(9*k+4)*(D*(3*hi+1))**9:
                candidates.append((c,v))
    if not candidates:
        return
    for a,h,paid,waits in prefixes(1,k-1,max(v for c,v in candidates),int(k>1)):
        for c,v in candidates:
            T=v-paid
            if c-h not in (0,1) or T<0:
                continue
            t=(a-(c-h))%3
            if k==1 and t==0:
                t=3
            m=2 if c==h else 4
            direct=[]
            for i in range(t,T+1,3):
                u=vertical(a,i)
                z,r=divmod(m*u-(c-h),3)
                check(r==0)
                x=2*vertical(z,T-i)-1
                check(3*(3*x+1)==m*(4**T*Z(a)-4**(T-i)))
                direct.append((i,x))
            check(all(x<y for (_,x),(_,y) in zip(direct,direct[1:])))
            hits=[(i,x) for i,x in direct if lo<=x<=hi]
            check(all(j==i+3 for (i,_),(j,_) in zip(hits,hits[1:])))
            if hits:
                yield c,v,waits,hits

def band_counts(n,k,stats):
    rows=list(exchange_rows(n,k))
    xs=[x for _,_,_,row in rows for _,x in row]
    check(len(set(xs))==len(xs))
    stats['last-X rows']+=len(rows)
    stats['band cases']+=1
    stats['band hits']+=len(xs)
    if n<=12:
        expected=[x for x,h,*_ in small_band(n,k) if h==k]
        check(sorted(xs)==expected)
        stats['direct comparisons']+=1
    for q in (1,3,9,27,81):
        defect=0
        for _,_,_,row in rows:
            vals=[x for _,x in row]
            j=len(vals)%q
            rowdef=residue_gap(vals,q)
            check(rowdef==j*(q-j))
            defect+=rowdef
            stats['clipped row tests']+=1
        gap=residue_gap(xs,q)
        check(4*gap<=4*defect<=(q*q-1)*len(rows))
    return len(xs),len(rows),residue_gap(xs,9)

def test_bands():
    stats=Counter()
    for n in range(2,13):
        for k in range(1,9):
            band_counts(n,k,stats)
    for k in (1,2,3):
        data=[]
        for n in (16,24,32,48,52,64,96,128):
            N,M,gap=band_counts(n,k,stats)
            check(N>0)
            data.append((n,N,M,str(Fraction(gap,9*N))))
        print('EXACT | k =', k, '(n, hits, rows, TV mod 9)',data)
    for n in (24,32,48,64):
        band_counts(n,4,stats)
    print('PASS | terminal X exchanges and phase bounds',dict(stats))

if __name__=='__main__':
    test_height()
    test_rails()
    test_bands()
