"""Finite exact checks for (33)–(40). Uses no estimates for the CCT constant."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, prod, perm, factorial
from random import Random


def cycles(k):
    for p in permutations(range(k)):
        seen=set()
        partition=[]
        for i in range(k):
            if i in seen:
                continue
            c=[]
            while i not in seen:
                c.append(i)
                seen.add(i)
                i=p[i]
            partition.append(c)
        yield (-1)**(k-len(partition)), partition


def majorant(b,d,k):
    u=[1,d]
    for j in range(1,k):
        u.append((d+j)*u[-1]+j*(b-d)*u[-2])
    return u[k]


def delete():
    rng=Random(18536)
    cases=0
    for b in range(1,9):
        for k in range(1,min(6,b)+1):
            cs=list(cycles(k))
            for _ in range(10):
                a=[[rng.randrange(-1,2) for _ in range(b)] for _ in range(k)]
                s=sum(prod(a[i][p[i]] for i in range(k)) for p in permutations(range(b),k))
                d=max(abs(sum(row)) for row in a)
                z=u=0
                for sign,part in cs:
                    c=sign
                    v=1
                    for block in part:
                        c*=sum(prod(a[i][q] for i in block) for q in range(b))
                        v*=d if len(block)==1 else b
                    z+=c
                    u+=v
                assert z==s and abs(z)<=u==majorant(b,d,k)
                cases+=1
    return cases


def grid():
    cases=0
    for qs in ((3,5),(5,7),(3,5,7)):
        Q=prod(qs)
        for cut in (F(1,2),F(1,3),F(3,5)):
            # Use scaled centred indicators. Integer drift and residual comparisons.
            A,B=cut.numerator,cut.denominator
            def factor(n,q):
                return B*int(B*(n%q)<A*q)-A
            data=[prod(factor(n,q) for q in qs) for n in range(Q)]
            g=prod(sum(factor(n,q) for n in range(q)) for q in qs)
            assert sum(data)==g
            osc=max(data)-min(data)
            for start in range(Q):
                h=0
                for L in range(1,2*Q+1):
                    h+=data[(start+L-1)%Q]
                    r=L%Q
                    assert abs(Q*h-L*g)<=osc*r*(Q-r)
                    cases+=1
    return cases


def signs():
    cases=0
    for b in range(2,42,2):
        v=[1]+[0]*b
        for sign in [1,-1]*(b//2):
            for j in range(b,0,-1):
                v[j]+=v[j-1]*sign
        for k in range(1,b+1):
            val=0 if k%2 else (-1)**(k//2)*comb(b//2,k//2)
            assert v[k]==val
            assert abs(val)*factorial(k)<=majorant(b,0,k)
            cases+=1
    return cases


def mask():
    cases=0
    for m in range(2,13):
        b=2*m
        pairs=[(i,j) for i in range(b) for j in range(b) if i!=j and i//m==j//m]
        for j in range(b):
            assert sum(i==j for i,_ in pairs)==sum(i==j for _,i in pairs)==m-1
        assert F(len(pairs),perm(b,2))==F(m-1,b-1)
        for p in range(b+1):
            for n in range(b-p+1):
                s=[1]*p+[0]*(b-p-n)+[-1]*n
                x=sum(s[i]*s[j] for i,j in pairs)
                assert 0<=b*(len(pairs)-x)<=2*len(pairs)*(abs(p-m)+abs(n-m))
                cases+=1
    return cases


def regions():
    # Simultaneous comparison of actual row and column costs for half-circle boxes.
    cases=0
    qs=(3,5,7,11,13,17,19,23)
    for k in (2,3):
        for N in range(50,600,13):
            for L in (1,9,47):
                for inclusive in (True,False):
                    columns={}
                    actual=horizontal=M=0
                    for n in range(N,N+L):
                        band=[q for q in qs if q*q<n+int(inclusive)]
                        b=len(band)
                        if b<k:
                            continue
                        yes=sum(2*(n%q)<q for q in band)
                        d=abs(2*yes-b)
                        horizontal+=sum(comb(k,j)*majorant(b,d,j)*perm(b-j,k-j)
                                        for j in range(1,k+1))
                        for tup in permutations(band,k):
                            columns[tup]=columns.get(tup,0)+1
                            M+=1
                            actual+=2**k*all(2*(n%q)<q for q in tup)-1
                    if not M:
                        continue
                    bias=error=tally=0
                    for tup,t in columns.items():
                        Q=prod(tup)
                        r=t%Q
                        bias+=F(t*(prod(q+1 for q in tup)-Q),Q)
                        error+=F(2**k*r*(Q-r),Q)
                        # All these columns are suffixes of this integer window.
                        tally+=sum(2**k*all(2*(n%q)<q for q in tup)-1
                                   for n in range(N+L-t,N+L))
                    assert tally==actual and abs(actual)<=horizontal and abs(actual-bias)<=error
                    cases+=1
    return cases


if __name__=='__main__':
    print('PASS | CH18 tuples:',delete(),'permutation sums,',grid(),'CRT runs,',
          signs(),'balanced products,',mask(),'pair masks,',regions(),'tuple volumes')
