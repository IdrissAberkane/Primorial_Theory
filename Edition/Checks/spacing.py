"""Finite verifications for the signed spacing and Palm corrections."""
from fractions import Fraction as F
from collections import Counter
from math import gcd, prod, factorial
from itertools import product


def law(primes):
    P=prod(primes)
    mark=[int(gcd(i,P)==1) for i in range(P)]
    rho=F(sum(mark),P)
    anchors=[a for a in range(P) if mark[a]]
    def N(x):
        return sum(mark[(x+j)%P] for j in range(1,6))
    def counts(starts):
        return Counter((N(a-6),N(a)) for a in starts)
    if P==30030:
        for starts,expected in [(range(P),(F(960,1001),-F(26385,2004002))),
                                (anchors,(F(33,64),-F(1609,36864)))]:
            hist=counts(starts)
            e=F(sum(i*c for (i,j),c in hist.items()),len(starts))
            assert e==F(sum(j*c for (i,j),c in hist.items()),len(starts))
            assert (e,F(sum(i*j*c for (i,j),c in hist.items()),len(starts))-e*e)==expected
        assert hist=={(0,0):1100,(1,0):1690,(0,1):1690,(1,1):1280}
    p=primes[-1]
    cp=prod(F(q*(q-2),(q-1)**2) for q in primes[1:])
    total=0
    for n in range(1,2*p+1):
        total+=sum(mark[(a+n)%P] for a in anchors)
        # Exact Palm first moment through the point where all small divisors are present.
        weighted=sum(F(n//(2*d),prod(q-2 for q in primes[1:] if d%q==0))
                     for d in range(1,n//2+1) if P//2%d==0)
        assert F(total,len(anchors))==2*cp*rho*weighted
    return 2*p


def covariance():
    # Variance of the hull plus gap minus two extensions, including an empty gap.
    P=210
    x=[int(gcd(i,P)==1) for i in range(P)]
    tested=0
    def A(j,k):
        return [sum(x[(a+j+h)%P] for h in range(k)) for a in range(P)]
    def inner(X,Y):
        return P*sum(a*b for a,b in zip(X,Y))-sum(X)*sum(Y)
    v=[inner(A(0,k),A(0,k)) for k in range(31)]
    for l,g,r in product(range(1,11),range(11),range(1,11)):
        assert 2*inner(A(0,l),A(l+g,r))==v[l+g+r]+v[g]-v[l+g]-v[g+r]
        tested+=1
    return tested


def signed():
    # Suppress the common positive exponential of the Poisson law.
    tests=0
    for h in range(1,21):
        t=F(h,5)
        def w(j):return t**j/factorial(j) if j>=0 else F(0)
        for j in range(33):
            d2=w(j)-2*w(j-1)+w(j-2)
            assert d2*t*t==w(j)*((j-t)**2-j)
            assert (d2<0)==((j-t)**2<j)
            tests+=1
        for anchor in (F(0),F(1,2)):
            d1=w(-1)-w(0)
            d2=w(0)-2*w(-1)+w(-2)
            assert -(anchor*d1+t*d2/2)==anchor-t/2
    return tests


if __name__=='__main__':
    ps=(2,3,5,7,11,13)
    print("SPACING",sum(law(ps[:k]) for k in range(1,7)),
          "Palm means,",covariance(),"gap identities,",signed(),"signed differences.")
