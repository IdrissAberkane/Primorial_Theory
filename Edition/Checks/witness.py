"""Finite witness checks. Python standard library, no external data."""
from fractions import Fraction as F
from math import gcd, isqrt, prod
from itertools import combinations


def primes(y):
    sieve = bytearray([1])*(y+1)
    for i in range(2,y+1):
        if sieve[i]:
            yield i
            for j in range(i*i,y+1,i):
                sieve[j] = 0


def recurrence(a,p):
    x,y,v,w = 0,1,2,a
    for _ in range(p):
        x,y,v,w = y,a*y+x,w,a*w+v
    return x,v


def check_recursions():
    assert 8191%79 == 54 and recurrence(2,7) == (169,478)
    count = 0
    for a in range(1,9):
        D = a*a+4
        prior = 1
        for p in primes(113):
            if p<=max(5,D):
                continue
            u,v = recurrence(a,p)
            assert v%a == 0 and gcd(v//a,u) == gcd(u*v//a,prior) == 1
            prior *= u*v//a
            for r in primes(1800):
                if u*v//a%r:
                    continue
                count += 1
                assert (2*a*D)%r
                split = pow(D,(r-1)//2,r) == 1
                if u%r == 0:
                    assert r%4==1 and (r-(1 if split else -1))%(2*p)==0
                else:
                    assert split and r%(2*p)==1
    return count


P = (25,35)
Q = [(-12,-72),(-8,64),(48,-288),(72,576)]


def add(R,S):
    if R is None:
        return S
    if S is None:
        return R
    x,y = R
    u,v = S
    if x==u and y==-v:
        return None
    slope = (y-v)/(x-u) if x!=u else (3*x*x-576)/(2*y)
    z = slope*slope-x-u
    return z,slope*(x-z)-y


def multiples(S,n):
    S = tuple(map(F,S))
    R = None
    out = [None]
    for _ in range(n):
        R = add(R,S)
        x,y = R
        assert y*y==x**3-576*x
        out.append(R)
    return out


def den(R):
    b = R[0].denominator
    assert isqrt(b)**2==b
    return isqrt(b)


def check_halves():
    assert {x for x in range(-23,0) if isqrt(x**3-576*x)**2==x**3-576*x} == {-12,-8}
    assert [24+d for d in range(1,1153) if 1152%d==0 and
            3*isqrt((24+d)//3)**2==24+d] == [27,48]
    n = 41
    base = multiples(P,n)
    halves = [multiples(S,n) for S in Q]
    assert all(H[2]==P for H in halves)
    seen = []
    for i in range(5,n+1):
        if gcd(i,6)!=1:
            continue
        bs = [den(H[i]) for H in halves]
        N = den(base[i])
        assert all(gcd(a,b)==1 for a,b in combinations(bs,2))
        assert N == prod(bs) and sum(b>1 for b in bs)>=3
        assert (halves[2][i][0]-24)*(halves[3][i][0]-24)==1152
        if i==5:
            assert bs==[40573,44897,52487,23183]
            assert N==2216541307731009701 and N%13==0
        if i in primes(n):
            assert all(gcd(N,T)==1 for T in seen)
            seen.append(N)
    return len(seen)


def norm_list(p,ell):
    if p%4==3:
        a,b = p,0
    else:
        a,b = next((i,isqrt(p-i*i)) for i in range(1,isqrt(p)+1)
                   if isqrt(p-i*i)**2==p-i*i)
    bound = isqrt((isqrt(ell)+2)**2//(4*(a*a+b*b)))+1
    return any((2*(a*s-b*t)-1)**2+(2*(a*t+b*s))**2==ell
               for s in range(-bound,bound+1) for t in range(-bound,bound+1))


def check_finite_fields():
    # Count the curve directly, then test every prime index permitted by its order.
    checks = [0,0,0]
    for ell in primes(1500):
        if ell<=3:
            continue
        cnt = 1+sum(1 if (x**3-576*x)%ell==0 else
                    2 if pow(x**3-576*x,(ell-1)//2,ell)==1 else 0
                    for x in range(ell))
        assert cnt%4 == 0
        if ell%4==3:
            assert cnt == ell+1
        for p in primes(cnt//4):
            if p<=3 or cnt%p:
                continue
            if ell%4==3:
                assert (ell+1)%(4*p)==0
                checks[0]+=1
            else:
                assert norm_list(p,ell)
                checks[1+(p%4==3)]+=1
    assert all(checks)
    return checks


if __name__ == '__main__':
    print("Recurrence prime tests",check_recursions())
    print("Prime denominator rows",check_halves())
    print("Progression, ordinary split and inert-index norm checks",check_finite_fields())
