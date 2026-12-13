"""Chapter 20 D. Finite tests for angular rows and the continuous edge law."""
from fractions import Fraction as F
from math import prod, isqrt

def require(test):
    if not test:
        raise ArithmeticError("fixed and moving row test failed")

def primes(p):
    ok=bytearray(b'\1')*(p+1)
    for i in range(2,isqrt(p)+1):
        if ok[i]:
            ok[i*i::i]=b'\0'*((p-i*i)//i+1)
    return [q for q in range(3,p+1,2) if ok[q]]

def row(n,Q):
    # The common trace is i/K - x_i at the jump, just before subtracting 1/K.
    orders=sorted((F(n%q,q) for q in Q))
    k=len(Q)
    values=[i-k*t for i,t in enumerate(orders)]
    D=(1+max(values)-min(values))/k
    C=sum(orders)/k if k<1000 else sum(orders,F(0))/k
    S=F(sum((x>0)-(x>F(1,2))*2 for x in orders),k)
    require(abs(C-F(1,2))<=D and abs(S)<=2*D)
    return D,C,S

def count(n,Q):
    # Use integer common denominators. Maximise over the actually observed arcs.
    K=len(Q)
    P=prod(Q)
    data=[n%q*(P//q) for q in Q]
    best=0
    cases=0
    for a in range(K):
        for b in range(a+1,K+1):
            values=sorted(data[a:b])
            k=b-a
            r=[i*P-k*v for i,v in enumerate(values)]
            trace=P+max(r)-min(r)
            values += [v+P for v in values]
            direct=max((j-i+1)*P-k*(values[j]-values[i])
                       for i in range(k) for j in range(i,i+k))
            require(trace==direct)
            cases+=1
            best=max(best,trace)
            if k==K:
                require(F(direct,K*P)==row(n,Q)[0])
    return F(best,K*P),cases

def turns(c,t,j):
    x=c+j
    gain=c*t*(1-t)/(x*(x+t)*(x+1))
    require(gain==c*(1/x-1/(x+t))-t*c*(1/x-1/(x+1)))
    return gain

def layer_tests():
    terms=optima=sweeps=0
    for h in range(1,13):
        # sqrt(c(c+1)) is rational at this family.
        c=F((h+1)**2,2*h+3)
        if c<1:
            continue
        r=F(h+1,2*h+3)
        require(c-2*c*r==r*r)
        for t in (F(i,40) for i in range(41)):
            require((1-2*r)*(c+t)-t*(1-t)==(t-r)**2)
            optima+=1
            for j in range(16):
                require(turns(c,t,j)>=0)
                terms+=1
        # Put a cyclic interval of length j/12 on a 12-tick grid.
        # Test all starting phases and all clipped bands across four turns.
        d=12
        vals=[c/(c+F(i,d))-c/(c+F(i+1,d)) for i in range(4*d)]
        for j in range(1,d):
            t=F(j,d)
            bound=t*(1-t)/(c+min(t,1-t))
            top=0
            for a in range(d):
                sums=[F(0)]
                for i,v in enumerate(vals):
                    sums.append(sums[-1]+v*(int((i-a)%d<j)-t))
                top=max(top,max(sums)-min(sums))
                sweeps+=1
            require(top==bound)
    return terms,optima,sweeps

def scaled(c,t,m=1024):
    # Bounds with outward rounding: the neglected sum of (c+j)^(-3)
    # is bounded by the integral starting at c+m-1.
    scale=10**14
    floor=sum(turns(c,t,j)*scale//1 for j in range(m))
    lo=F(floor,scale)
    return lo,lo+F(m,scale)+c*t*(1-t)/(2*(c+m-1)**2)

def features():
    p=100003
    Q=primes(p)
    for c in [1,2,4,8,16,32,64,128,512,2048,8192,32768,100003]:
        n=max(p+1,c*p)
        F0=row(n,Q)
        R0=row(n,[q for q in Q if q*q<=n])
        yield c,F0[0],R0[0]

def check():
    nrows=nbands=0
    for p in (5,7,9,13,16,19,23,29,31):
        Q=primes(p)
        for n in range(p+1,p*p+1):
            for R in [Q,[q for q in Q if q*q<=n]]:
                if not R:
                    continue
                d,cases=count(n,R)
                require(row(n,R)[0]<=d<=1)
                nrows+=1
                nbands+=cases
    Q=primes(13)
    require(row(29,Q)==(F(24,55),F(37187,75075),-F(1,5)))
    require(count(29,Q)[0]==F(129,275))
    require(row(29,Q[:2])==(F(13,15),F(11,15),-1))
    terms,optima,sweeps=layer_tests()
    lo,hi=scaled(F(1),F(1,2))
    require(F(22740,100000)<2*lo<=2*hi<F(22742,100000))
    print("PASS |",nrows,"prime rows,",nbands,"bands,",terms,"turns,",optima,"optimization identities,",sweeps,"edge sweeps")

if __name__=="__main__":
    check()
