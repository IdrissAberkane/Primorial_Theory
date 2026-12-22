"""Independent spot check for SCAN.PROP002."""
from itertools import product
from collections import Counter

def top(q, caps):
    # At depth l, retain every possible vector of counts of live descendants
    # at l,l+1,...,n. The zero vector represents an unused prefix.
    n=len(q)
    options={(0,), (1,)}
    for l in reversed(range(n)):
        sums={(0,)*(n-l)}
        for _ in range(q[l]):
            sums={tuple(x+y for x,y in zip(a,b)) for a in sums for b in options}
        options={(int(any(v)),)+v for v in sums
                 if all(v[r-l-1]<=s for u,r,s in caps if u==l)}
    return max(v[-1] for v in options)

def all_subsets(q, intervals):
    # Directly enumerate every subset of words. Each event can be chosen
    # as the projection of the retained set onto its required prefix.
    words=list(product(*(range(k) for k in q)))
    d=Counter()
    for mask in range(1,1<<len(words)):
        selected=[w for i,w in enumerate(words) if mask>>i & 1]
        charges=[]
        for l,r in intervals:
            prefixes={w[:r] for w in selected}
            charges.append(max(Counter(w[:l] for w in prefixes).values()))
        key=tuple(charges)
        d[key]=max(d[key],len(selected))
    return d

if __name__ == '__main__':
    q=(2,2,2,2)
    intervals=[(0,2),(1,3),(2,4)]
    d=all_subsets(q,intervals)
    different=[]
    for s in product(range(1,5),repeat=3):
        brute=max(val for key,val in d.items() if all(a<=b for a,b in zip(key,s)))
        exact=top(q,[(l,r,t) for (l,r),t in zip(intervals,s)])
        a,b,c=s
        allowed=min(4*a,4*b,4*c,2*a*b,2*b*c,a*c,a*b*c)
        assert exact==brute and allowed/8<=exact<=allowed
        if exact<allowed: different.append((s,exact,allowed))
    assert different == [((3,2,3),7,8), ((3,3,3),8,9), ((3,3,4),10,12), ((4,3,3),10,12)]
    print('PASS | 65535 nonempty subsets, 64 positive caps and four strict cases.')
    matches=0
    for a,b,c in ((2,3,5),(3,2,4),(2,5,2),(4,2,2)):
        for s,t in product(range(a*b+1),range(b*c+1)):
            u,v=divmod(s,a)
            assert top((a,b,c),[(0,2,s),(1,3,t)])==(a-v)*min(c*u,t)+v*min((u+1)*c,t)
            matches+=1
    assert matches == 341
    print('PASS |',matches,'three-clock caps by prefix counts.')
