"""CH07. Integer comparisons for two kinds of transport and the window profile."""
from math import gcd, comb
from itertools import product
from fractions import Fraction as F

def check(test):
    if not test: raise ArithmeticError('CH07 identity failed')

def v(z,p):
    check(z!=0)
    k=0
    while z%p==0:
        k+=1
        z//=p
    return k

def wait(B,u,t):
    return B**t*u-(B**t-1)//(B-1)

def row(B,M,D,d,T,u):
    check((M*u-d)%D==0)
    ys=[]
    for j in range(T//D+1):
        a=M*wait(B,u,j*D)-d
        check(a%D==0)
        ys.append(wait(B,a//D,T-j*D))
    return ys

def swaps():
    n=pairs=samples=constant=0
    for B,primes,ds in [(4,(3,),[1,3,9]),(16,(3,5),[1,3,5,15]),(13,(2,3),[1,2,3,4,6,12])]:
        q=1
        for p in primes:q*=p
        for D,M in product(ds,[1,2,4,8,13,16,25,32,49,B]):
            if gcd(M,q)>1:continue
            for d in set([0,1,-1,M-1,-3,2,5]):
                u=d*pow(M,-1,D)%D+10*D
                T=q*D+2
                ys=row(B,M,D,d,T,u)
                c=M-D-(B-1)*d
                check(len(set(y%q for y in ys[:q]))==q//gcd(q,c))
                n+=1
                if c==0:
                    constant+=1
                    check(len(set(ys))==1)
                    continue
                for j,y in enumerate(ys):
                    samples+=1
                    check(D*((B-1)*y-1)==M*B**T*((B-1)*u-1)+c*B**(T-j*D))
                    for i,x in enumerate(ys[:j]):
                        pairs+=1
                        delta=y-x
                        check(delta*c<0)
                        check(D*delta*(B-1)==-c*B**(T-j*D)*(B**((j-i)*D)-1))
                        for p in primes:
                            check(v(delta,p)==v(c,p)+v(j-i,p))
                            check((delta+c*(j-i))%p**(1+v(j-i,p))==0)
    print('PASS | whole-word shifts',n,'rows',constant,'constant',samples,'positions',pairs,'pairs')
    for M in (2,8):
        print('B=16, M=',M,[y%15 for y in row(16,M,3,0,42,3)])

def prefixes():
    letters={'A':(2,0,3),'C':(4,1,3),'V':(4,1,1)}
    nw=ni=0
    for k in range(7):
        for w in product('ACV',repeat=k):
            M=D=1
            d=0
            for ch in w:
                m,t,b=letters[ch]
                d=m*d+D*t
                M*=m
                D*=b
            a=(d*pow(M,-1,D)-1)%D+1
            z=(M*a-d)//D
            check(1<=z<=M and (D*z+d)%M==0)
            nw+=1
            for j in range(36):
                x=a+D*j
                y=x
                for ch in w:
                    m,t,b=letters[ch]
                    check((m*y-t)%b==0)
                    y=(m*y-t)//b
                    check(y>=1)
                check(y==z+M*j)
                check(D*(6*y-2)==M*(6*x-2)+2*(M-D-3*d))
                for ch in reversed(w):
                    check(ch==('A' if y%2==0 else 'C' if y%4==1 else 'V'))
                    m,t,b=letters[ch]
                    y=(b*y+t)//m
                check(y==x)
                ni+=1
    print('PASS | direct ACV lifts and backward decoding',nw,'words',ni,'paths')

def survival(m,h):
    return F(sum(comb(m,j) for j in range(max(h+1,0),m+1)),2**m)

def profile():
    n=0
    for m in range(1,141):
        ps=[F(comb(m,j),2**m) for j in range(m+1)]
        peak=max(ps)
        check(peak**2*(m+1)<=1)
        left=F()
        right=sum(p/F(3**j) for j,p in enumerate(ps))
        for h in range(m+1):
            left=left/3+ps[h]
            right=3*(right-ps[h])
            check(left<=3*peak/2 and right<=3*peak/2)
            n+=1
    for m in [16,64,256]:
        print('m',m,'tails at centre −2..2 standard deviations',
              [float(survival(m,m//2+j*{16:2,64:4,256:8}[m])) for j in range(-2,3)])
    print('PASS | exact binomial boundary comparisons',n)

if __name__=='__main__':
    prefixes()
    swaps()
    profile()
