"""Independent counts and local inequalities for the prefix price estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd, prod


def wheel():
    def values(p,h):
        # Direct sums across the seam use the literal integer endpoints.
        f=[int(gcd(i*(i+2),p)==1) for i in range(p+h)]
        return [sum(f[u:u+h]) for u in range(p)]
    wheel=30030
    for h,void in ((18,8592),(40,880),(65,12),(66,0)):
        v=values(wheel,h)
        assert v.count(0)==void and sum(v)==1485*h
        if h!=65:continue
        assert Counter(v)==dict(enumerate((12,1322,7257,9976,7246,3545,652,20)))
        assert v.index(0)==732
        for p,m,n in ((210,2,1),(2310,1,6)):
            t=values(p,h)
            assert min(t)==m and t.count(m)==n
            for i,y in enumerate(t):
                lifts=v[i::p]
                assert F(sum(lifts),len(lifts))==y*prod(F(q-2,q) for q in (11,13) if p%q)
            if p==210:
                assert t.index(2)==72
                assert Counter(v[72::p])=={0:8,1:72,2:63}
                assert Counter(t[i%p] for i,a in enumerate(v) if not a)=={2:8,3:4}
                assert v[72::p].index(0)*p+72==3852
        for u,w in [(732,[(737,11),(767,13),(779,11)]),(3852,[(3881,11),(3887,13)])]:
            assert [(i,next(q for q in (11,13) if i*(i+2)%q==0))
                    for i in range(u,u+h) if gcd(i*(i+2),210)==1]==w
    return 4*wheel


def steps():
    # For every order and history the normalized deviation is the sum of
    # innovations. At one prime the two forbidden residues move together.
    tested=0
    for h in (1,9,23):
        for order in permutations((2,3,5)):
            def visit(j,E,V,total,u):
                nonlocal tested
                if j==len(order):
                    p=prod(order)
                    assert len(E)==sum(gcd(i*(i+2),p)==1 for i in range(u,u+h))
                    assert F(len(E),h)/V-1==total
                    tested+=1
                    return
                q=order[j]
                n=len({0,2%q})
                nxt=V*F(q-n,q)
                p=prod(order[:j])
                change=[]
                for b in range(q):
                    v=u+p*b
                    new=[i for i in E if (v+i)*(v+i+2)%q]
                    y=len(E)-len(new)
                    diff=(F(len(E)*n,q)-y)/(h*nxt)
                    change.append(diff)
                    visit(j+1,new,nxt,total+diff,v)
                assert sum(change)==0
            visit(0,list(range(h)),F(1),F(0),0)
    return tested


def bad_classes():
    # Condition on arbitrary current sets. The next prime is uniformly
    # chosen from a sublist. Use the actual union over shifts of the menu.
    qs=(5,7,11,13)
    tests=0
    for mask in range(1,1<<10):
        E=[j for j in range(10) if mask>>j&1]
        m=len(E)
        for q in qs:
            cnt=Counter(j%q for j in E)
            bad={r for r in range(q) if abs(q*cnt[r]-m)*2>m}
            assert m*m*len(bad)<=4*sum((q*cnt[r]-m)**2 for r in range(q))
            for t in (0,1,2):
                taboo={0,t}
                shifts={u for u in range(q) if {(r-u)%q for r in taboo}&bad}
                assert len(shifts)<=len(taboo)*len(bad)
                tests+=1
    # Summation over prescribed failure times without independence.
    for n in range(1,12):
        rates=[F(1,i) for i in range(1,n+1)]
        for j in range(1,n+1):
            lhs=sum(prod(c) for c in combinations(rates,j))
            assert lhs*prod(range(1,j+1))<=sum(rates)**j
    return tests


if __name__=='__main__':
    for f in (wheel,steps,bad_classes):
        print('PRICE',f.__name__,f())
