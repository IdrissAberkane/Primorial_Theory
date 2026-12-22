"""Independent integer checks for every binary period up to length ten."""
from math import gcd
from collections import Counter

def check(f):
    m=len(f)
    # D is multiplied by m. Tabulate each start and all possible remainders.
    v=sum(f)
    prefix=[0]
    for x in f+f: prefix.append(prefix[-1]+x)
    hit=[i for i,x in enumerate(f) if x]
    gaps=[y-x for x,y in zip(hit,hit[1:]+[hit[0]+m])] if hit else []
    void=Counter()
    for a in range(m):
        D=[m*(prefix[a+h]-prefix[a])-v*h for h in range(m)]
        C=[m*(2*prefix[a+h]-prefix[a]-prefix[a+2*h]) if a+2*h<=2*m
           else m*(2*prefix[a+h]-prefix[a]-prefix[a+2*h-m]-v) for h in range(m)]
        for h in range(m):
            assert 2*D[h]==C[h]+D[2*h%m]
            assert abs(D[h])<=v*(m-v)
            if D[h]==-v*h:void[h]+=1
            r=h
            orbit=set()
            while r not in orbit:
                orbit.add(r)
                r=2*r%m
            cs=[C[r] for r in orbit]
            assert min(cs)<=D[h]<=max(cs)
    if hit:
        for h in range(1,m):assert void[h]==sum(max(g-h,0) for g in gaps)
    return gaps

def twin(x):return gcd(x*(x+2),210)==1
def S(a,h):return sum(twin(x) for x in range(a,a+h))
if __name__=='__main__':
    tests=0
    for m in range(1,11):
        for mask in range(1<<m):
            check([(mask>>i)&1 for i in range(m)])
            tests+=m*m
    assert Counter(check(list(map(twin,range(210)))))=={6:3,12:8,18:2,30:2}
    assert [S(72,18<<j)-S(72+(18<<j),18<<j) for j in range(3)]==[-2,1,-3]
    starts=[x for x in range(8,48) if twin(x)]
    assert starts==[11,17,29,41] and sorted(x%11 for x in starts)==[0,6,7,8]
    assert sum(S(a,18)==0 for a in range(210))==24
    print('PASS', tests, 'binary window cases plus all 210 twin phases and lengths modulo 210.')
