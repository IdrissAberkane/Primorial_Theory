"""Finite tests for (85)–(96). Counts and moments are integers or Fractions.
Logarithms use floating arithmetic and test the finite identities only.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, exp, fsum, gcd, isqrt, log, prod


def primes(p):
    return [q for q in range(3, p+1, 2) if all(q % d for d in range(2, isqrt(q)+1))]


def deficit(c, q):
    n = sum(c)
    return fsum(x*log(x*q/n) for x in c if x)/n


def tree():
    tested = 0
    axes = (2,3,5,7)
    for L in range(1,48):
        for d in (1,11,13,-17):
            xs = [9+d*i for i in range(L)]
            for qs in permutations(axes):
                # Stop on some first answers. On others choose the next
                # prime from the residue, then occasionally a third.
                def visit(rows, todo, Q, h):
                    if h and (sum(h)%4==0 or len(h)==3):
                        assert len(rows) in {L//Q,(L+Q-1)//Q}
                        return [(len(rows),Q)]
                    q = todo[sum(h)%len(todo)]
                    return [leaf for j in range(q) for leaf in visit(
                        [x for x in rows if x%q==j], [u for u in todo if u!=q], Q*q, h+[j])]
                c = visit(xs,qs,1,[])
                assert sum(n for n,Q in c)==L and sum(F(1,Q) for n,Q in c)==1
                B = max(Q for n,Q in c)
                assert all(abs(n*Q-L)<Q for n,Q in c)
                assert sum(n*n*Q for n,Q in c)-L*L <= B*B
                tested += 1
    return tested


def rounded(L,q):
    b,j=divmod(L,q)
    return deficit([b+1]*j+[b]*(q-j),q)


def pairs(p):
    L=p*p-p
    axes=[2]+primes(p)
    fixed=max((rounded(L,q*r),q,r) for q,r in combinations(axes,2))
    opt=[]
    for q in axes:
        a,j=divmod(L,q)
        tmp=rounded(L,q)
        for c,h in ((a,q-j),(a+1,j)):
            if not h:
                continue
            assert c>=max(r for r in axes if r!=q)
            tmp+=h*c/L*max(rounded(c,r) for r in axes if r!=q)
        opt.append((tmp,q))
    return fixed,max(opt)


def spins(p):
    qs=primes(p)
    return [[1 if 2*(n%q)<q else -1 for q in qs] for n in range(p+1,p*p+1)]


def info(hist,K,k):
    total=sum(hist.values())
    def xlog(x):
        return x*log(x) if x else 0
    def loss(a):
        return log(2)+xlog(a/K)+xlog(1-a/K)
    J=k*fsum(c*loss(a) for a,c in hist.items())/total
    # Conditional entropy and word law by aggregating actual integer addresses.
    counts=[sum(c*a**j*(K-a)**(k-j) for a,c in hist.items()) for j in range(k+1)]
    den=total*K**k
    assert sum(comb(k,j)*v for j,v in enumerate(counts))==den
    D=fsum(comb(k,j)*v/den*log(2**k*v/den) for j,v in enumerate(counts) if v)
    I=0
    for a,c in hist.items():
        for j,v in enumerate(counts):
            w=a**j*(K-a)**(k-j)
            if w:
                I+=comb(k,j)*c*w/den*log(total*w/v)
    s2=F(sum(c*(2*a-K)**2 for a,c in hist.items()),total*K*K)
    e2=F(sum(comb(k,j)*v*(2*j-k)**2 for j,v in enumerate(counts)),den*k)
    assert e2==1+(k-1)*s2
    b=(float(e2)-1-log(float(e2)))/2
    assert abs(D+I-J)<1e-10 and D>=b-1e-10 and I>=-1e-10
    assert k*s2/2-1e-10<=J<=k*log(2)*s2+1e-10
    lam=float((e2-1)/(2*e2))
    mass=fsum(comb(k,j)*exp(lam*(2*j-k)**2/k) for j in range(k+1))/2**k
    assert mass<=float(e2)**0.5+1e-10
    tilted=fsum(comb(k,j)*v/den*(log(v*2**k/den)-lam*(2*j-k)**2/k+log(mass))
                for j,v in enumerate(counts) if v)
    assert tilted>=-1e-10 and abs(D-tilted-lam*float(e2)+log(mass))<1e-10
    return float(K*s2),J,D,I,b


def trapezoids():
    cases=0
    for L in range(2,31):
        for m in range(1,L+1):
            lo=Counter(a+b for a in range(L-m+1) for b in range(m))
            hi=Counter(a+b for a in range(1-m,L) for b in range(m))
            assert all(lo[t]<=m*int(0<=t<L)<=hi[t] for t in range(-m,L+m))
            assert sum(lo.values())==m*(L-m+1) and sum(hi.values())==m*(L+m-1)
            cases+=1
    return cases


def sweep():
    # Compare clock-square counts to the independent expansion by pairs.
    checks = 0
    for p in (5,7,11,13,17):
        qs=primes(p)
        K=len(qs)
        for start,H in [(p+1,p*p-p),(-p,p*p//3),(211,2*p*p)]:
            for shift in (0,1,2):
                rows=[[1 if 2*((n-shift*q//3)%q)<q else -1 for q in qs]
                      for n in range(start,start+H)]
                gram={(i,j):sum(r[i]*r[j] for r in rows)
                      for i,j in combinations(range(K),2)}
                for eps in product((-1,1),repeat=K):
                    v=sum(sum(x*y for x,y in zip(row,eps))**2 for row in rows)
                    assert v==H*K+2*sum(eps[i]*eps[j]*z for (i,j),z in gram.items())
                    if p==13 and shift==0 and start==p+1 and min(eps)==1:
                        assert v==868
                    checks+=1
    return checks


def visible_table():
    # Literally enumerate the five-name lists in the opening question.
    rows=spins(13)
    counts=Counter(tuple(row[i] for i in word) for row in rows
                   for word in product(range(5),repeat=5))
    assert len(counts)==32 and sum(counts.values())==487500
    assert abs(deficit(counts.values(),32)-0.22593898185837136)<1e-12
    for word,n in counts.items():
        j=word.count(1)
        assert n==sum(h*a**j*(5-a)**(5-j) for a,h in enumerate((1,13,42,53,34,13)))
    return sum(counts.values())


if __name__=='__main__':
    print('Pair expansions',sweep(),'listed addresses',visible_table())
    print('Adaptive trees',tree(),'kernel sandwiches',trapezoids())
    for p in (5,7,13,31,53,97):
        f,a=pairs(p)
        star=2*log(2)-1-log(2*log(2))
        assert f[0]<=a[0]+1e-12 and a[0]<=star+1/(8*(p-1)**2)
        print('Two primes',p,f,a)
    cases=0
    for p in (3,5,7,11,13,17,19,23):
        rows=spins(p)
        K=len(rows[0])
        for signs in product((-1,1),repeat=K):
            hist=Counter(sum(u==v for u,v in zip(row,signs)) for row in rows)
            sh=sum(c*(2*a-K)**2 for a,c in hist.items())
            assert 4*sh<=49*K*len(rows)
            for k in sorted({1,2,3,K,2*K}):
                out=info(hist,K,k)
                cases+=1
                if p==13 and min(signs)==1 and k==K:
                    print('Unflipped at 13',out)
    print('Entropy splits, second moments, tilted comparisons',cases)
