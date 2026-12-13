"""Exact dyadic sibling and prime-spin checks for Chapter 19."""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import isqrt, comb, prod
from fractions import Fraction as F

def require(test):
    if not test:
        raise ValueError('cooperation check failed')

def odd_primes(bound):
    return [p for p in range(3,bound+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]

def spin(y,primes):
    return sum(0 if y%p==0 else (1 if 2*(y%p)<p else -1) for p in primes if p*p<=y)

def traces(n):
    # The change from x-1 to x is +1 at ticks 0 and 1 and -2 just after a half-turn.
    dif=[0]*n
    primes=odd_primes(isqrt(2*n))
    for p in primes:
        start=max(p*p+1,n+1)
        for t,weight in [(0,1),(1,1),((p+1)//2,-2)]:
            for x in range(start+(t-start)%p,2*n,p):
                dif[x-n]+=weight
    dif[0]=spin(n,primes)
    budget=(4*n).bit_length()-1
    for i in range(1,n):
        require(abs(dif[i])<=budget)
        dif[i]+=dif[i-1]
    for i in range(0,n,113):
        require(dif[i]==spin(n+i,primes))
    return dif

def step(y):
    n=3*y+1
    e=(n&-n).bit_length()-1
    return n>>e,e

def ancestor(y,k):
    total=0
    for _ in range(k):
        y,e=step(y)
        total+=e
    return y,total

def packets(n,k,E,S):
    width=2**(E+1)
    require(n%width==0)
    stats=Counter()
    sample=None
    for lo in range(n,2*n,width):
        groups=defaultdict(lambda:[[],[],[]])
        for y in range(lo+1,lo+width,2):
            z,e=ancestor(y,k)
            phi=[0,1,-1][y%3]
            active=z%3==1
            if active:
                stats['label']+=1
                stats['raw']+=S[y-n]
                stats['contrast']+=phi*S[y-n]
            if e>E:
                stats['high']+=1
                if active:
                    stats['highsum']+=phi*S[y-n]
            else:
                groups[z,e][y%3].append(y)
        for (z,e),rows in groups.items():
            copies=min(map(len,rows))
            stats['triples']+=copies
            for tri in zip(*rows):
                left,right=min(tri),max(tri)
                span=right-left
                require(span<width and 3**k*span<=(2**(e-k)-1)*(3**k-2**k))
                variation=max(S[y-n] for y in tri)-min(S[y-n] for y in tri)
                require(variation<=span*((4*n).bit_length()-1))
            if z%3!=1:
                continue
            stats['labeltriples']+=copies
            for r,row in enumerate(rows):
                stats['unpaired']+=[0,1,-1][r]*sum(S[y-n] for y in row[copies:])
            for tri in zip(*rows):
                y0,y1,y2=tri
                a,b,c=[S[y-n] for y in tri]
                d=max(tri)-min(tri)
                require(d<width)
                require(max(a,b,c)-min(a,b,c)<=d*((4*n).bit_length()-1))
                if sample is None and b!=c and len({a,b,c})==3:
                    sample=(lo,z,e,tri,(a,b,c))
                stats['traw']+=a+b+c
                stats['tsum']+=(b-a)-(c-a)
                stats['tmag']+=abs(b-c)
                stats['tpre']+=abs(b)+abs(c)
                stats['maxspan']=max(stats['maxspan'],d)
                stats['maxvariation']=max(stats['maxvariation'],max(a,b,c)-min(a,b,c))
    require(stats['contrast']==stats['tsum']+stats['unpaired']+stats['highsum'])
    require(stats['high']==n//width*sum(comb(E,j) for j in range(k)))
    return stats,sample

def affine(g):
    b=e=0
    for v in g:
        b=3*b+2**e
        e+=v
    return b,e

def compositions(k,e):
    for cuts in combinations(range(1,e),k-1):
        times=(0,)+cuts+(e,)
        yield tuple(b-a for a,b in zip(times,times[1:]))

def tv(lst,m):
    count=Counter(lst)
    return F(sum(abs(m*count[i]-len(lst)) for i in range(m)),2*m*len(lst))

def swaps():
    tests=0
    for k in (2,4,6):
        for e in range(k,k+7):
            groups=defaultdict(list)
            for g in compositions(k,e):
                b,total=affine(g)
                require(total==e)
                # Reconstruct the unique odd input class and replay the prescribed orbit.
                z=((2**e-b)*pow(3**k,-1,2**(e+1)))%2**(e+1)
                x=z
                for v in g:
                    x,t=step(x)
                    require(t==v)
                require(3**k*z+b==2**e*x)
                pairs=tuple(tuple(sorted(g[i:i+2])) for i in range(0,k,2))
                groups[pairs].append(b)
            for m in (5,7,25,35):
                full=[]
                budget=F(0)
                for pairs,observed in groups.items():
                    base=affine(sum(pairs,()))[0]
                    choices=[base%m]
                    used=0
                    for i,(l,r) in enumerate(pairs):
                        step_size=3**(k-2*i-2)*2**used*(2**r-2**l)
                        used+=l+r
                        if l!=r:
                            choices+=[(v+step_size)%m for v in choices]
                    exact=[v%m for v in observed]
                    require(Counter(exact)==Counter(choices))
                    # An affine inverse transport for any fixed ancestor phase is a permutation.
                    require(tv(exact,m)==tv([((2**e*7-v)*pow(3**k,-1,m))%m for v in choices],m))
                    full.extend(exact)
                    budget+=len(exact)*tv(exact,m)
                    tests+=1
                require(len(full)==comb(e-1,k-1) and len(full)*tv(full,m)<=budget)
                if (k,e,m)==(6,9,5):
                    require(len(groups)==19 and tv(full,m)==F(3,20) and budget/56==F(57,140))
                    require([full.count(i) for i in range(m)]==[14,10,14,4,14])
                    values=groups[((1,2),)*3]
                    require(sorted(values)==[1085,1213,1229,1247,1357,1375,1391,1519])
                    require([sum(v%5==i for v in values) for i in range(5)]==[2,1,2,1,2])
    return tests

def entropy_ratio(pairs):
    """exp(n H(value | key)), exactly, for n equally weighted rows."""
    def multiset_score(seq):
        counts=Counter(seq)
        return prod(c**c for c in counts.values())
    return F(multiset_score(key for key,_ in pairs),multiset_score(pairs))

def joint_entropy():
    """Count the chain inequality in (59) at fixed early and late expenditures."""
    tests=lifts=0
    for j,k in product([2,4],[1,2,3,4]):
        d=3**(j+k)
        for e1,e2 in product([j+2,j+4,j+6],[k+1,k+3,k+5]):
            early=[(tuple(tuple(sorted(g[i:i+2])) for i in range(0,j,2)),affine(g)[0])
                   for g in compositions(j,e1)]
            late=[affine(g)[0] for g in compositions(k,e2)]
            a=2**(e1+e2)
            inv=pow(a,-1,d)
            n=len(early)*len(late)
            pairs=[]
            for (_,first),last in product(early,late):
                offset=3**k*first+2**e1*last
                b=offset*inv%d
                if b%2==0:
                    b+=d
                y,rem=divmod(a*b-offset,d)
                require(not rem and 0<y<2*a and ancestor(y,j+k)==(b,e1+e2))
                pairs.append((offset%d,y))
                lifts+=1
            for m,r in product([5,7],[1,2]):
                # Clearing denominators and exponentiating avoids rounded logarithms.
                q=m*3**r
                target=entropy_ratio([(base,y%q) for base,y in pairs])
                first=entropy_ratio([(w,b%m) for w,b in early])
                last=entropy_ratio([((b%3**k,b%m),b//3**k%3**(j+r)) for b in late])
                require(target*3**(j*n)>=first**len(late)*last**len(early))
                tests+=1
    return tests,lifts


def verify_crossings(n,S):
    # Independent factor sieve for omega restricted to old prime columns.
    def active_count(t,u):
        p=3
        v=0
        while t%2==0:
            t//=2
        while p*p<=t:
            if t%p==0:
                v+=int(p*p<=u)
                while t%p==0:
                    t//=p
            p+=2
        return v+int(t>1 and t*t<=u)
    for x in range(n,2*n-1):
        a,b,c=(active_count(t,x) for t in (x,x+1,2*x+1))
        require(S[x+1-n]-S[x-n]==a+b-2*c)
    return n-1

def example():
    n=2**20
    S=traces(n)
    data,sample=packets(n,8,16,S)
    expect={'label':175138,'raw':4695,'high':210664,'contrast':119145,
            'triples':4864,'labeltriples':728,'traw':1451,'tmag':4132,'tsum':1368,
            'tpre':15828,'unpaired':62701,'highsum':55076,'maxspan':28,'maxvariation':46}
    require(data==expect)
    require(sample==(1048576,105097,16,(1049751,1049749,1049741),(0,-4,11)))
    return data,sample

if __name__=='__main__':
    comparisons,lifts=joint_entropy()
    print(f"PASS | {comparisons} exact conditional entropy inequalities, {lifts} CRT lifts")
    tests=swaps()
    S=traces(2**15)
    crossings=verify_crossings(2**15,S)
    base,_=packets(2**15,7,14,S)
    require(base['contrast']==3668 and base['triples']==66)
    data,sample=example()
    print(f"PASS | {tests} conditional swap laws, {crossings} prime crossings, {data['triples']+base['triples']} sibling triples")
    print(f"Contrast {data['contrast']} = {data['tsum']} + {data['unpaired']} + {data['highsum']}")
