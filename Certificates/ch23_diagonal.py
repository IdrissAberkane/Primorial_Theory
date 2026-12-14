"""Finite Gödel self-readings. Integer division throughout the prime-band test."""
from fractions import Fraction as F
from itertools import product, compress
from math import comb, isqrt, gcd

WORD='V'*6+'C'*24
G30=2155535371650203649
K30=73218622
HITS=(488408,487220,489672,487889,488227,487887,487780,487751,487266,487842,
      488873,488183,487908,487304,488389,487424,487274,488430,487922,488544,
      488285,488349,488514,488457,487421,488186,487223,487992,488970,488190)


def parameters(w):
    A=B=1
    d=0
    for ch in w:
        u=2 if ch=='A' else 4
        v=1 if ch=='V' else 3
        c=0 if ch=='A' else 1
        A,B,d=u*A,v*B,u*d+c*B
    return A,B,d


def code(w):
    A,B,d=parameters(w)
    return A+(-d*pow(B,-1,A))%A


def read(n,w):
    for ch in w:
        if ch=='V':
            n=4*n-1
        elif ch=='A' and n%3==0:
            n=2*n//3
        elif ch=='C' and n%3==1:
            n=(4*n-1)//3
        else:
            return None
    return n


def reverse(n,w):
    for ch in reversed(w):
        if ch=='V' and n%4==3:
            n=(n+1)//4
        elif ch=='A' and n%2==0:
            n=3*n//2
        elif ch=='C' and n%4==1:
            n=(3*n+1)//4
        else:
            return None
    return n


def primes(X):
    """Segmented odd sieve, excluding the upper endpoint of each segment."""
    if X>=2:
        yield 2
    roots=[i for i in range(3,isqrt(X)+1,2)
           if all(i%d for d in range(3,isqrt(i)+1,2))]
    for first in range(3,X+1,1<<21):
        stop=min(X+1,first+(1<<21))
        good=bytearray([1])*((stop-first+1)//2)
        for q in roots:
            if q*q>=stop:
                break
            j=max(q*q,first+(-first)%q)
            if j%2==0:
                j+=q
            if j<stop:
                start=(j-first)//2
                good[start::q]=bytes(1+(len(good)-1-start)//q)
        yield from compress(range(first,stop,2),good)


def rank_matrix(G,n,K):
    """Use proposed total K as the denominator, then verify it by exhaustion."""
    counts=[[0]*n for _ in range(n)]
    i=0
    for q in primes(isqrt(G)):
        counts[i*n//K][n*(G%q)//q]+=1
        i+=1
    assert i==K
    return counts


def price_bits(a,b,c,d):
    from ch23_public import log_bounds
    L=a+b+c+d
    lo=hi=F(0)
    for v,row,col in ((a,a+b,a+c),(b,a+b,b+d),(c,c+d,a+c),(d,c+d,b+d)):
        x,y=log_bounds(v*L)
        u,w=log_bounds(row*col)
        lo+=F(v,L)*(x-w)
        hi+=F(v,L)*(y-u)
    return lo,hi


def verify_row():
    assert code(WORD)==G30 and G30-1==7658*4**24
    assert reverse(G30,WORD)==528038425384 and read(G30,WORD) is None
    mat=rank_matrix(G30,30,K30)
    assert tuple(sum(r[:6]) for r in mat)==HITS
    assert min(map(min,mat))==80467 and max(map(max,mat))==82409
    rows=[[F(v,sum(r)) for v in r] for r in mat]
    eta=max(sum(abs(a-b) for a,b in zip(u,v))/2 for u in rows for v in rows)
    assert eta==F(6788,2440621)
    assert sum(HITS)==14641780 and sum(HITS[:6])==2929303
    assert sum(map(sum,mat[:6]))==14643725
    a=sum(HITS[:6])
    b=sum(map(sum,mat[:6]))-a
    c=sum(HITS[6:])
    lo,hi=price_bits(a,b,c,K30-a-b-c)
    assert F(471268,10**14)<lo<=hi<F(471269,10**14)
    return mat


def word_tests():
    tests=0
    for m in range(1,6):
        for letters in product('ACV',repeat=m):
            w=''.join(letters)
            A,B,d=parameters(w)
            g=code(w)
            assert A<=g<2*A and read(reverse(g,w),w)==g
            for n in list(range(35))+[g,g+1,g-A,g+A,g+A*B]:
                D=(A-B)*n-d
                for s in (1,2):
                    for r in (1,2,3):
                        condition=reverse(n,s*w) is not None and read(n,r*w) is not None
                        assert condition==(D%(A**s*B**r)==0)
                        tests+=1
            if B>1:
                z=reverse(g,w)
                for r in (1,2,3):
                    assert (read(g,w*r) is not None)==((g-z)%B**r==0)
    return tests


def literal_tests():
    words=classes=0
    for m in range(1,13):
        seen=set()
        for letters in product("CV",repeat=m):
            w=''.join(letters)
            a,b,d=parameters(w)
            g=code(w)
            z=reverse(g,w)
            assert 0<z<g and g not in seen
            seen.add(g)
            left=m-len(w.lstrip("C"))
            right=m-len(w.rstrip("C"))
            assert (g-1)%4**right==0
            if read(g,w) is not None:
                assert (g-1)%(4**right*3**left)==0
            if m>=9 and 3*w.count("V")<=m:
                assert read(g,2*w) is None
            words+=1
            if m<=5:
                for r in (1,2):
                    hits=sum(read(g+a*t,w*r) is not None for t in range(b**r))
                    assert hits==1
                    classes+=1
        assert len(seen)==2**m
    return words,classes


def prices():
    total=0
    for m in range(1,9):
        for h in range(m+1):
            for r in (1,2,3):
                b=3**r
                joint=F(0)
                flipped=F(0)
                for letters in product("VC",repeat=m):
                    if 'V' not in letters[h:]:
                        joint+=F(1,2**m*b**letters.count("C"))
                        flipped+=F(1,2**m*b**letters.count("V"))
                base=F(1,2**(m-h))*F(b+1,2*b)**m
                assert joint==base*F(2,1+b)**(m-h)
                assert flipped==base*F(2*b,1+b)**(m-h)
                for k in range(h+1):
                    assert F(comb(h,k),comb(m,k))<=F(h,m)**k
                total+=1
    return total


def joint_tests():
    req=[]
    for m in (1,2):
        for w in product('VC',repeat=m):
            A,B,d=parameters(w)
            for s,r in product((1,2),repeat=2):
                t=A**s*B**r
                req.append((t,(d*pow(A-B,-1,t))%t))
    for a,x in req:
        for b,y in req:
            g=gcd(a,b)
            hits=sum(n%b==y for n in range(x,a*b//g,a))
            assert hits==int((x-y)%g==0)
    return len(req)**2


if __name__=='__main__':
    print("Diagonal | two-sided tests",word_tests())
    print("Diagonal | literal words and lift periods",literal_tests())
    print("Diagonal | price tables and joint systems",prices(),joint_tests())
    verify_row()
    print("Diagonal | full marked row",G30,K30,sum(HITS),"first six",sum(HITS[:6]))
