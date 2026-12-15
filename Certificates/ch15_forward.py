"""Independent exact legal address, carrier, discrepancy and affine tilt checks."""
from fractions import Fraction as F
from collections import Counter
import math

def require(test):
    if not test:
        raise ArithmeticError('forward packet test failed')

def apply(x, letter):
    if letter=='V': return 4*x+1
    a = 2 if letter=='A' else 4
    return (a*x-1)//3 if (a*x-1)%3==0 else None

def leaves(m):
    if m<=0:
        yield '', ''
    else:
        for i,bits in [('A','0'),('C','10'),('V','11')]:
            for w,x in leaves(m-len(bits)):
                yield w+i,bits+x

def errors(m,r,p,b):
    # Bound (21), with s=9/8. For T>255, bound the small term by using T>=m+100.
    T=3**(m+r+1)-2
    R=F(3,4)*(F(3,2)**m-1)/4**min(T,m+100)
    s=9/8
    return s*(8/7)**(s+1)*(4*max(b,1/b)/(21*3**r)*((1+2*p)/3)**m+float(R))

def packet(m,r):
    Q=3**r
    N=Q*3**m
    T=3*N-2
    M=F(8*4**T,3)
    y=[]
    # Enumerate placements from the root, using the exact V iterate.
    for i in range(T+1):
        a=apply((4**(i+1)-1)//3,'A')
        if a is not None:
            v=(4**(T-i)*(3*a+1)-1)//3
            require(3*v+1==M*(1-F(1,16*64**len(y))))
            y.append(v)
    require(len(y)==N and sorted((v+1)//2%N for v in y)==list(range(N)))
    if N==9:
        require([(v+1)//2%N for v in y]==[5,3,1,8,6,4,2,0,7])
        # Cutting off the last placement can leave every output trit active.
        active=[(i,((apply(v,'A')+1)//2)%3) for i,v in enumerate(y[:8]) if apply(v,'A') is not None]
        require(active==[(1,2),(4,1),(7,0)])
    coords=set()
    bycode={}
    actual=Counter()
    ideal=Counter()
    for w,bits in leaves(m):
        k=bits.count('0')
        J=F(3**k,2**len(bits))
        C=Counter()
        key=bits[:m]
        for j,v in enumerate(y):
            x=v
            d=F(0)
            gain=F(1)
            for letter in w:
                x=apply(x,letter)
                if x is None:
                    break
                if letter!='V': d+=1/gain
                gain*=F(2,3) if letter=='A' else F(4,3) if letter=='C' else 4
            if x is None: continue
            require(x not in coords)
            coords.add(x)
            u=(x+1)//2
            C[u%Q]+=1
            bycode.setdefault(key,u%2**m)
            require(bycode[key]==u%2**m)
            err=F(1,16*64**j)+d/M
            require(err<=F(1,8) and (3*x+1)*J==M*(1-err))
            ideal[key,u%Q]+=J
            actual[key,u%Q]+=J**2
        require(set(C.values())=={3**(m-k)} and len(C)==Q)
    require(len(set(bycode.values()))==2**m)
    require(len(ideal)==Q*2**m and set(ideal.values())=={F(N,Q*2**m)})
    require(all(v==N*F(3**z.count('0'),Q*4**m) for (z,a),v in actual.items()))
    return N,len(coords)

def prefixes(m):
    """Split binomial counts by incomplete final codeword, using integer identities."""
    total=1
    above=0
    for z in range(m,-1,-1):
        complete=total-2*above
        above=complete
        total=(total*(z+1))//(m+1-z)
        # Now total = binom(m+1,z). Number of all prefixes = total*(m+1-z)/(m+1).
        allwords=total*(m+1-z)//(m+1)
        require(0<=complete<=allwords)
        yield z,complete,allwords-complete

def curve(m,t):
    b=(1+3**(t-1))/2**t
    p=3**(t-1)/(1+3**(t-1))
    vector=[]
    for z,a,c in prefixes(m):
        v=math.exp(z*math.log(2*p)+(m-z)*math.log(2-2*p))
        vector.extend([(a/2**m,v),(c/2**m,b*v)])
    H=math.fsum(a*v for a,v in vector)
    tv=.5*math.fsum(a*abs(v/H-1) for a,v in vector)
    return tv,errors(m,1,p,b)

if __name__=='__main__':
    runs=[packet(m,r) for m in range(1,6) for r in range(0,3) if m+r<=5]
    for m in range(1,15):
        tab={bits[:m]:len(bits)-m for w,bits in leaves(m)}
        obs=Counter((k.count('0'),d) for k,d in tab.items())
        require(all((obs[z,0],obs[z,1])==(a,c) for z,a,c in prefixes(m)))
    for m in (2**j for j in range(4,13)):
        for t in (1,9/8,1+2/(math.sqrt(m)*math.log(3))):
            tv,e=curve(m,t)
            require(e<.002 and 0<=tv<=1)
    print('CH15 forward ·',len(runs),'packets,',sum(n for n,v in runs),'seeds,',
          sum(v for n,v in runs),'distinct endpoints within packets, 14 prefix tables and 27 numerical TV samples')
