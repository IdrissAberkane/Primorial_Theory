"""Finite integer and rational checks of (17)–(24), separate from the limit proofs."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt, prod


def primes(y):
    table=bytearray([1])*(y+1)
    for p in range(2,isqrt(y)+1):
        if table[p]:
            table[p*p::p]=bytes((y-p*p)//p+1)
    return [p for p in range(2,y+1) if table[p]]


def R0(t):
    return t-t//2-t//3-t//5+t//30


def chebyshev():
    assert [i for i in range(30) if R0(i)]==[1,2,3,4,5,7,8,9,11,13,14,17,19,23,29]
    for i in range(3000):
        assert R0(i) in (0,1) and R0(i+30)==R0(i)
    for t in range(1,6):
        assert R0(t)==1
    # Compare exponentials of the weighted prime-power sums without logarithm error.
    powers={}
    for p in primes(300):
        u=p
        while u<=300:
            powers[u]=p
            u*=p
    for y in range(1,301):
        value=prod(p for u,p in powers.items() if R0(y//u))
        assert value*factorial(y//2)*factorial(y//3)*factorial(y//5)==factorial(y)*factorial(y//30)
        assert prod(p for u,p in powers.items() if y//6<u<=y)<=value<=prod(p for u,p in powers.items() if u<=y)
    band=[q for q in primes(isqrt(20000)) if q>100]
    assert band==[101,103,107,109,113,127,131,137,139] and sum(band)==1067


def spin(n,q):
    r=n%q
    return 0 if r==0 else (1 if 2*r<q else -1)


def G(n,q):
    r=n%q
    return min(r,q-r)-int(0<2*r<q)


def primitive_test():
    count=0
    for q in range(3,260,2):
        accum=0
        assert G(q*q,q)==G(q*q+1,q)==0
        for n in range(2*q):
            assert G(n,q)==accum and 0<=accum<=(q-1)//2
            accum+=spin(n,q)
            count+=1
        assert accum==0
    return count


SMALL=primes(40)[1:]


@lru_cache(maxsize=None)
def H(n,s):
    # All consecutive bands and one-sided angular endpoints, including tied ticks.
    row=[F(n%q,q) for q in SMALL if q*q+s<=n]
    top=F(0)
    for a in range(len(row)):
        for b in range(a+1,len(row)+1):
            partial=[i-(b-a)*t for i,t in enumerate(sorted(row[a:b]))]
            top=max(top,1+max(partial)-min(partial))
    return top


def residuals(N,L,s):
    b=N+L
    active=[q for q in SMALL if q*q+s<b]
    R=len(active)
    Q=max(active,default=0)
    new=[q for q in active if q*q+s>N]
    k,T=len(new),sum(new)
    gamma=0
    atoms=defaultdict(F)
    for q in active:
        a=max(q*q+s,N)
        total=sum(spin(n,q) for n in range(a,b))
        assert total==G(b,q)-G(a,q)
        gamma+=total
        # The signed measure of the observations less their complete-turn prediction.
        for r in range(q):
            count=(b-1-r)//q-(a-1-r)//q
            atoms[F(r,q)]+=count-F(b-a,q)
    hs=H(N,s)+H(b,s)
    assert abs(gamma-F(T-2*k,4))<=(F(Q,2)+1)*hs
    excess=F(0)
    prefixes=[excess]
    for x in sorted(atoms):
        excess+=atoms[x]
        prefixes.append(excess)
    assert excess==0
    bound=2*R+F(Q,4)*hs
    assert abs(max(prefixes)-min(prefixes)-F(T,8))<=bound
    for a in (F(0),F(1,3),F(1,2),F(2,3),F(1)):
        z=sum(v for x,v in atoms.items() if x<a)
        assert abs(z-T*a*(1-a)/2)<=2*R+Q*a*(1-a)*hs
    for d in (1,2,3,7):
        z=sum(v*x**d for x,v in atoms.items())
        assert abs(z+F(d*T,2*(d+1)*(d+2)))<=bound
    return gamma


def profile_test():
    count=0
    for N in list(range(1,101))+list(range(105,701,17)):
        for L in sorted({1,(N+1)//2,N}):
            assert residuals(N,L,0)==residuals(N,L,1)
            count+=2
    return count


def examples():
    # Independently count the two halves of each incomplete final lap.
    def net(t,q):
        r=t%q
        h=q//2
        return min(h,max(0,r-1))-max(0,r-h-1)
    qs=primes(isqrt(2*10**12-1))[1:]
    for j in range(2,13):
        N=10**j
        old=new=T=k=M=0
        for q in qs:
            if q*q>=2*N:
                break
            a=max(q*q,N)
            M+=2*N-a
            delta=net(2*N,q)-net(a,q)
            if a==N:
                old+=delta
            else:
                new+=delta
                T+=q
                k+=1
        if j==2:
            assert (M,T,k,old,new)==(410,24,2,3,5)
            assert [net(200,q)-net(max(100,q*q),q) for q in qs[:5]]==[1,0,2,1,4]
            assert F(T,8)==3 and F(-T,12)==F(-2*T,24)==-2
        if j==3:
            assert F(4*(old+new),T-2*k)==F(88,115)
        if j==6:
            assert (M,T,k,old,new)==(198142185,65549,55,-190,16395)
            assert old+new==16205 and F(T-2*k,4)==F('16359.75')
        if j==12:
            assert (T,k,old+new)==(35712749886,29610,8947034002)
        assert T>2*k and F(3,5)<=F(4*(old+new),T-2*k)<=F(8,5)


if __name__=='__main__':
    chebyshev()
    cnt=primitive_test()
    profiles=profile_test()
    examples()
    print('PASS | CH18 births: 3000 floor phases, 300 prime-power products,',
          cnt,'primitive values,',profiles,'moving windows with ten profile tests each,',
          '11 doubling examples through 10^12')
