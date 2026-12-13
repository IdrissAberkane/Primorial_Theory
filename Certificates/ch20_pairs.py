"""Legendre subprimorial profiles and interval enclosures for the mean pair costs."""
from fractions import Fraction as Rat
from itertools import combinations, permutations
from math import prod, isqrt

def require(test):
    if not test:
        raise ArithmeticError('Legendre profile check failed')

def primes(p):
    return [r for r in range(2,p+1) if all(r%d for d in range(2,isqrt(r)+1))]

def cost(length,q):
    j=length%q
    return Rat(j*(q-j),q*length)

def counts():
    tests=slices=orders=0
    for p in range(2,20):
        L=p*(p-1)
        ps=primes(p)
        factors=[]
        for d in range(len(ps)+1):
            for subset in combinations(ps,d):
                q=prod(subset)
                h={}
                for n in range(p+1,p*p+1):
                    h[n%q]=h.get(n%q,0)+1
                require(sum(abs(q*a-L) for a in h.values())+(q-len(h))*L==2*q*L*cost(L,q))
                if d==2:
                    require(q<=L)
                    # E ≤ 3−2√2 by squaring the positive comparison.
                    require((3-cost(L,q))**2>=8)
                factors.append(q)
                tests+=1
        if p==13:
            require(len(factors)==64 and sum(q<=L for q in factors)==31)
            require(sum(10*cost(L,q)<=1 for q in factors)==28)
            require(max(cost(L,a*b) for a,b in combinations(ps,2))==Rat(5,42))
            require(143*7==1001 and 2*(L-143)*6==L)
            for order in permutations(ps):
                # exp(L times the conditional entropy) by exact multiplicities.
                prev=L**L
                mult=q=1
                for a in order:
                    q*=a
                    b,j=divmod(L,q)
                    cur=b**(b*(q-j))*(b+1)**((b+1)*j)
                    require(prev>=cur)
                    mult*=Rat(prev,cur)
                    prev=cur
                require(mult==L**L)
                orders+=1
    for p in range(3,60):
        L=p*(p-1)
        for q,r in permutations(primes(p),2):
            for n in {L//q,(L+q-1)//q}:
                require(abs(cost(n,r)-cost(L,q*r))<=Rat(1,p-1))
                require(abs(Rat(r,n)-Rat(q*r,L))<=Rat(p,(p-1)**2))
                slices+=1
    return tests,slices,orders

# Outward rounding on the grid 1/S. Interval endpoints are integer numerators.
S=10**24
class Iv:
    def __init__(self,a,b=None):
        self.a=a*S if b is None else a
        self.b=b if b is not None else a*S
    def __neg__(self):
        return Iv(-self.b,-self.a)
    def __add__(self,t):
        if isinstance(t,int):
            t=Iv(t)
        return Iv(self.a+t.a,self.b+t.b)
    __radd__=__add__
    def __sub__(self,t):
        return self+(-t)
    def __mul__(self,t):
        if isinstance(t,int):
            t=Iv(t)
        u=(self.a*t.a,self.b*t.a,self.a*t.b,self.b*t.b)
        return Iv(min(u)//S,-((-max(u))//S))
    __rmul__=__mul__
    def __truediv__(self,d):
        require(isinstance(d,int) and d>0)
        return Iv(self.a//d,-((-self.b)//d))

def log_ratio(a,b):
    # b ≤ a ≤ 2b. Use twice the atanh series with z=(a-b)/(a+b).
    require(b<=a<=2*b and 9*S<4*3**61)
    n,d=a-b,a+b
    lo=sum(2*S*n**k//(k*d**k) for k in range(1,60,2))
    return Iv(lo,lo+31)

lg2=log_ratio(2,1)

def primitives(t):
    j=t.bit_length()-1
    z=j*lg2+log_ratio(t,2**j)
    return z,z*z/2,-(1+z)/t,-(1+2*z)/(4*t*t),-(z*z+2*z+2)/t

def pair_means(N=2048):
    f=g=Iv(0)
    old=primitives(1)
    for b in range(1,N):
        nxt=primitives(b+1)
        l,m=old[0],nxt[0]
        u,v,w,h=[y-x for x,y in zip(old[1:],nxt[1:])]
        f+=(2*b+1)*v-u-b*(b+1)*w
        g+=((b+1)*m-b*l)*v+b*(b+1)*(l-m)*w-h
        old=nxt
    # F≤1/(4t), G≤1/(2t²), with the density log(t)/t² above N.
    ft=(1+2*old[0])/(16*N*N)
    gt=(3*old[0]+1)/(18*N**3)
    require(430074*S<f.a*10**7 and (f+ft).b*10**7<430078*S)
    require(97143802*S<g.a*10**10 and (g+gt).b*10**10<97143805*S)
    return (f.a,(f+ft).b),(g.a,(g+gt).b)

if __name__=='__main__':
    a,b,c=counts()
    print(f'PASS | {a} subprimorial profiles, {b} conditional lengths, {c} entropy orders')
    print(f'PASS | pair mean enclosures with denominator {S}: {pair_means()}')
