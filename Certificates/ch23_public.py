"""Public prime clocks for Chapter 23. The selection rule uses integer counts only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import fsum, isqrt, log2


def primes(Q):
    if Q<3:
        return []
    flags=bytearray([1])*(Q+1)
    for i in range(3,isqrt(Q)+1,2):
        if flags[i]:
            flags[i*i::2*i]=bytes(1+(Q-i*i)//(2*i))
    return [q for q in range(3,Q+1,2) if flags[q]]


def signs(first, length, q):
    plus=(q+1)//2
    word=bytes([1])*plus+bytes(q-plus)
    a=first%q
    return (word*((a+length+q-1)//q))[a:a+length]


def squared_charge(bits, labels, sizes):
    """Sum S^2/c over occupied prefix classes. Divide by L for the score."""
    counts=[0]*len(sizes)
    for i,b in zip(labels,bits):
        counts[i]+=b
    by_size=Counter()
    for c,m in zip(sizes,counts):
        if c:
            by_size[c]+=(2*m-c)**2
    return sum((F(v,c) for c,v in by_size.items()),F(0))


def entropy(sizes):
    total=sum(sizes)
    return fsum(c*log2(total/c) for c in sizes if c)/total


def select(first,L,bands,tiles=1):
    """Each band is (inclusive lower prime bound, inclusive upper bound, votes).
    Return the public tuple, its exact charges, and all prefix records.
    No tie or choice depends on the integer that will be read.
    """
    assert L>0 and 1<=tiles<=L
    labels=[i*tiles//L for i in range(L)]
    sizes=[0]*tiles
    for i in labels:
        sizes[i]+=1
    selected=[]
    details=[]
    for lo,hi,h in bands:
        choices=[q for q in primes(hi) if lo<=q and q not in selected]
        assert len(choices)>=h
        for _ in range(h):
            cost,q=min((squared_charge(signs(first,L,r),labels,sizes),r) for r in choices)
            choices.remove(q)
            selected.append(q)
            labels=[2*i+b for i,b in zip(labels,signs(first,L,q))]
            sizes=[0]*(2*len(sizes))
            for i in labels:
                sizes[i]+=1
            d=1<<len(selected)
            hist=[sum(sizes[x::d]) for x in range(d)]
            details.append((q,cost/L,entropy(hist),sum(c>0 for c in hist),min(hist),max(hist)))
    return tuple(selected),details


def schedule(L,A=2):
    """The asymptotic construction, using integer operations even at large L."""
    assert A>=1 and L>1
    T=(L-1).bit_length()
    Q=isqrt(L-1)+1
    bands=[]
    while Q>=max(3,T**(A+3)):
        pool=primes(Q)
        M=len(pool)//2
        h=max(0,(M//T**(A+1)).bit_length()-1)
        if h:
            bands.append((pool[-M],Q,h))
        Q=isqrt(Q//T)
    return bands


def log_bounds(n):
    # ln(n)=a*ln(2)+2*atanh(t), 0<=t<=1/3. Bound the omitted
    # tail by the first omitted power and a geometric progression.
    def series(t):
        s=sum(2*t**(2*i+1)/(2*i+1) for i in range(14))
        return s,s+2*t**29/(29*(1-t*t))
    a=n.bit_length()-1
    t=F(n-(1<<a),n+(1<<a))
    lo,hi=series(t)
    low,high=series(F(1,3))
    return a+lo/high,a+hi/low


def entropy_bounds(hist):
    N=sum(k*v for k,v in hist.items())
    lo,hi=log_bounds(N)
    for k,v in hist.items():
        a,b=log_bounds(k)
        lo-=F(k*v,N)*b
        hi-=F(k*v,N)*a
    return lo,hi


def recount(first,L,qs):
    # Independent formula, no packed bit strings and no selector.
    return Counter(tuple(int(2*(n%q)<q) for q in qs)
                   for n in range(first,first+L))


def direct_score(rows,words,q):
    parts=Counter(words)
    charge=Counter()
    for n,w in zip(rows,words):
        charge[w]+=1 if 2*(n%q)<q else -1
    return sum(F(charge[w]**2,m) for w,m in parts.items())/len(rows)


def small_tests():
    from itertools import permutations, product
    count=steps=coarse=0
    for first in (-33,0,14,109):
        for L in (1,2,7,23,52,156):
            ns=range(first,first+L)
            pool=primes(13)
            for qs in permutations(pool,2):
                words=[tuple(2*(n%q)<q for q in qs) for n in ns]
                refined=[]
                run=-1
                for i,w in enumerate(words):
                    if i==0 or words[i-1]!=w:
                        run+=1
                    refined.append(run)
                assert run<=sum(2+2*L//q for q in qs)
                remaining=[q for q in pool if q not in qs]
                total=0
                for q in remaining:
                    a=direct_score(ns,words,q)
                    b=direct_score(ns,refined,q)
                    assert 0<=a<=b<=1
                    total+=b
                    coarse+=1
                assert L*total<=5*(L+(run+1)*13**2)
            for tiles in (1,min(4,L)):
                labels=[(j*tiles//L,) for j in range(L)]
                qs,records=select(first,L,[(3,13,3)],tiles)
                left=pool[:]
                for i,(q,score,*_) in enumerate(records):
                    candidates=[(direct_score(ns,labels,r),r) for r in left]
                    assert min(candidates)==(score,q)
                    assert sum(z for z,_ in candidates)*L<=5*(2**i)*(L+tiles*13**2)
                    left.remove(q)
                    labels=[w+(2*(n%q)<q,) for n,w in zip(ns,labels)]
                    steps+=1
                count+=1
    # Exhaust every subset of these small intervals in the dual estimate.
    masks=0
    for first in (-16,1,7,59):
        ns=range(first,first+10)
        for mask in product((False,True),repeat=10):
            sums=[sum(1 if 2*(n%q)<q else -1 for n,on in zip(ns,mask) if on)
                  for q in primes(13)]
            assert sum(v*v for v in sums)<=5*(10+13**2)*sum(mask)
            masks+=1
    return count,steps,coarse,masks


def adaptive_tests():
    # Exhaust all full adaptive orders on a four-bit cube. Split each
    # subcube on any remaining index, independently on each branch.
    from itertools import product
    def trees(indices):
        if not indices:
            yield None
        for i in indices:
            rest=tuple(j for j in indices if j!=i)
            for left in trees(rest):
                for right in trees(rest):
                    yield (i,left,right)

    def transcript(tree,w):
        out=[]
        while tree:
            bit=w[tree[0]]
            out.append(bit)
            tree=tree[1+bit]
        return tuple(out)

    table=recount(14,156,(13,11,7,5))
    cube=set(product((0,1),repeat=4))
    total=0
    for tree in trees(tuple(range(4))):
        words={transcript(tree,w):table[w] for w in cube}
        assert set(words)==cube
        assert sorted(words.values())==sorted(table.values())
        total+=1
    assert total==576
    return total


def tile_example():
    qs,rec=select(1,4*31**2,[(3,31,5)],tiles=8)
    assert qs==(29,31,19,17,23)
    values=[]
    for p in range(31,63):
        c=recount(p+1,p*p-p,qs)
        values.append((5-entropy(c.values()),p))
    return qs,min(values),max(values)


def verify_tiles():
    qs,small,big=tile_example()
    assert (small[1],big[1])==(57,31)
    bounds={}
    for p in range(31,63):
        c=recount(p+1,p*p-p,qs)
        lo,hi=entropy_bounds(Counter(c.values()))
        bounds[p]=(5-hi,5-lo)
    assert all(bounds[57][1]<bounds[p][0] for p in bounds if p!=57)
    assert all(bounds[31][0]>bounds[p][1] for p in bounds if p!=31)
    assert F(7935,10**6)<bounds[57][0]<=bounds[57][1]<F(7945,10**6)
    assert F(19275,10**6)<bounds[31][0]<=bounds[31][1]<F(19285,10**6)
    return qs,small,big


PANEL=(257,241,197,163,127,223,79,41,29,13,7,19)
BANDS=((100,257,6),(25,99,3),(7,24,3))

def interval_prices(p,qs):
    """Integer prefix extrema for the difference between posterior and prior."""
    L=p*p-p
    groups=defaultdict(list)
    for n in range(p+1,p*p+1):
        groups[tuple(int(2*(n%q)<q) for q in qs)].append(n)
    data={}
    for word,rows in groups.items():
        m=len(rows)
        high,right=max(((i+1)*L-(n-p)*m,n) for i,n in enumerate(rows))
        low,left=min((i*L-(n-p-1)*m,n-1) for i,n in enumerate(rows))
        loss=F(high-low,m*L)
        a,b=sorted((left,right))
        assert loss==abs(F(sum(a<n<=b for n in rows),m)-F(b-a,L))
        data[word]=(rows,loss,a,b)
    return data


def test_location():
    qs=(29,31,19,17,23)
    L=62**2-62
    groups=interval_prices(62,qs)
    assert len(groups)==32
    assert max(len(r) for r,*_ in groups.values())==143
    mean=sum(len(r)*d for r,d,*_ in groups.values())/L
    assert mean==F(1635093,14303524)
    rows,d,a,b=groups[(1,1,1,0,0)]
    assert (len(rows),d,a,b)==(118,F(25005,223138),382,2362)
    assert sum(a<n<=b for n in rows)==75
    # Compare every interval directly in a smaller four-column example.
    checks=0
    for rows,d,*_ in interval_prices(13,(13,11,7,5)).values():
        C=[sum(x<=i for x in rows) for i in range(13,170)]
        top=0
        for i in range(156):
            for j in range(i+1,157):
                top=max(top,abs(156*(C[j]-C[i])-(j-i)*len(rows)))
                checks+=1
        assert F(top,156*len(rows))==d
    return checks,mean


if __name__=='__main__':
    assert primes(257)==[q for q in range(3,258,2)
                         if all(q%d for d in range(3,isqrt(q)+1,2))]
    assert schedule(2)==schedule(65792)==[]
    bands=schedule(2**44,A=1)
    assert len(bands)==1 and bands[0][1:]==(2**22,6)
    print("Adaptive four-bit orders:",adaptive_tests())
    print("Interval checks and mean discrepancy at 62:",test_location())
    print("Trees, exact choices, refinements, subsets:",small_tests())
    a,d=select(14,156,[(3,13,4)])
    assert a==(13,11,7,5) and d[1][1]==F(2,189)
    assert recount(14,156,a[:2])=={(0,0):32,(0,1):40,(1,0):38,(1,1):46}
    print('Shared panel over 32 windows:',verify_tiles())
    L=257**2-257
    qs,records=select(258,L,BANDS)
    assert qs==PANEL and len(set(qs))==12
    c=recount(258,L,qs)
    assert sum(c.values())==L and len(c)==4096 and min(c.values())==3 and max(c.values())==40
    lo,hi=entropy_bounds(Counter(c.values()))
    assert F(1192421960,10**8)<lo<=hi<F(1192421961,10**8)
    assert 12-lo<sum(r[1] for r in records)
    tv=F(sum(abs(x*4096-L) for x in c.values()),2*L*4096)
    assert tv==F(135689,1052672)
    print("Confirmed",qs,"words",len(c),"H in",float(lo),float(hi),"TV",tv)
