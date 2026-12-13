"""Finite exact checks for Chapter 21 A. Every comparison uses rational numbers."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod


def require(ok):
    if not ok:
        raise ArithmeticError('Projection check failed')


def subsets(pool):
    for k in range(1,len(pool)+1):
        yield from combinations(pool,k)


def projection():
    cases=masks=slices=0
    for Q in (1,2,3,5,6,7,10,15):
        for d in (-6,-1,0,1,2,3,5,6):
            R=Q//gcd(d,Q)
            for a in (-2,1,5):
                for L in range(1,2*R+2):
                    b,j=divmod(L,R)
                    votes=[(a+d*t)%Q for t in range(L)]
                    C={(a+d*t)%Q for t in range(R)}
                    J=set(votes[:j])
                    tally={u:votes.count(u) for u in range(Q)}
                    require(len(C)==R and len(J)==j)
                    require(sum(abs(R*tally[u]-L) for u in C)==2*j*(R-j))
                    if R<Q:
                        require(sum(abs(Q*c-L) for c in tally.values())==2*L*(Q-min(R,L)))
                    cases+=1
                    if R>7:
                        continue
                    for choice in subsets(sorted(C)):
                        S=set(choice)
                        w,h=len(S),len(S&J)
                        N=sum(tally[u] for u in S)
                        require(N==b*w+h)
                        gap=j*(R-j)-(R*N-w*L)
                        require(gap==(R-j)*len(J-S)+j*len(S-J))
                        require(bool(gap)==bool(j and S!=J))
                        masks+=1
                        if N:
                            require(sum(abs(w*tally[u]-N) for u in S)==2*h*(w-h))
                            slices+=1
    return cases,masks,slices


def cost(L,R):
    j=L%R
    return F(j*(R-j),L*R)


def root_lower(z):
    den=10**22
    return F(isqrt(z*den*den),den)


def passes(t,e):
    # Compare the continuum envelope to e using its two possible peaks.
    m=int(t)
    h=m if t*t <= m*(m+1) else m+1
    return ((1-e)**2<=4*h*e and cost(t.numerator,t.denominator)<=e)


def beyond(t,e):
    # Last crossing, including exact tangencies.
    x=(1-e)**2/(4*e)
    b=(x.numerator-1)//x.denominator
    y=2*t-(2*b+1-e)
    return y>=0 and y*y >= (1-e)**2-4*b*e


def envelope():
    profiles=tests=clusters=0
    for primes in subsets([2,3,5,7,11,13,17]):
        previous=[1]
        for k in range(1,len(primes)+1):
            products=[prod(S) for S in combinations(primes,k)]
            B=max(products)
            q=primes[-k]
            scaled=[F(r,q) for r in primes if r<=q and 6*r*r>=q*q]
            # A lower bound on the covering radius. Upper bound the left endpoint.
            left=F(1,1)/root_lower(6)
            radius=max([scaled[0]-left]+[(v-u)/2 for u,v in zip(scaled,scaled[1:])])
            require(radius>=0)
            for L in sorted({max(1,B*t//12) for t in (1,5,9,10,11,12,13,16,17,18,23,24,30,47,51,60,97,360)}):
                t=F(L,B)
                w=max(cost(L,R) for R in products)
                require(max(cost(L,R) for R in previous)<=w)
                single=max(cost(L,B//q*r) for r in primes if r<=q and 6*r*r>=q*q)
                m=int(t)
                h=m if t*t<=m*(m+1) else m+1
                top=max(cost(L,B),2*h+1-2*root_lower(h*(h+1)))
                require(single<=w<=top)
                require(top-single<=6*(t+2)*radius*radius)
                require(top>=1/(4*(t+1)))
                require(w<=1/(4*t))
                if (t+2)**2<=8:
                    require(w==1-t)
                D=max(F(min(L%R,(-L)%R),L) for R in products)
                require(D/2<=w<=D)
                if w<F(1,2):
                    A=max(t,1)
                    for R in products:
                        y=F(R,B)
                        if 2*y<1:
                            continue
                        n=int(F(L,R)+F(1,2))
                        require(1<=n<=int(2*A+F(1,2)))
                        require(abs(y-t/n)<=2*A*w)
                        clusters+=1
                for e in (F(1,2),F(1,6),F(1,10),F(1,17),F(1,80)):
                    require(passes(t,e)==beyond(t,e))
                    if passes(t,e):
                        require(w<=e)
                    tests+=1
                profiles+=1
            previous=products
    return profiles,tests,clusters


def examples():
    triples=list(combinations((2,3,5,7,11,13,17,19,23,29,31),3))
    require(len(triples)==165)
    require(max((cost(20677,prod(T)),T) for T in triples)==(F(66,391),(17,29,31)))
    require(max(cost(11021,prod(T)) for T in combinations((53,103,107),2))==F(150,5459))
    require(max(cost(11021,prod(T)) for T in combinations((53,73,103,107),2))==F(1290,7519))


if __name__=='__main__':
    a,b,c=projection()
    e,f,h=envelope()
    examples()
    print(f'CH21 projections: {a} cosets, {b} masks, {c} slices, {e} profiles, {f} thresholds, {h} clustered products')
