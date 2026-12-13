"""Independent counts for terminal waiting and binary decoding, CH15 (33)–(40)."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def require(condition):
    if not condition:
        raise ArithmeticError('polarization check')


def val(u):
    v = 3*u-1
    return (v & -v).bit_length()-1


def walk(K,H):
    """Prune only if the greatest possible remaining X descent cannot help."""
    B = 1 << H
    def step(u,k,l,delta):
        if u <= B:
            require(val(u) == 2*l+delta)
            yield (u,l,k)
        if u*2**(K-k) > B*3**(K-k):
            return
        yield from step(4*u-1,k,l+1,delta)
        if k<K:
            if u%3==0:
                yield from step(2*u//3,k+1,0,0)
            elif u%3==1 and u>1:
                yield from step((4*u-1)//3,k+1,0,1)
    return list(step(1,0,0,1))


def by_shell(K,B):
    """Use only the exact quotient formula (37), with one C padding at the root."""
    if K==0:
        u=1
        while u<=B:
            yield u
            u=4*u-1
        return
    d=1
    while d+1<=3*B:
        C=((3*B-1)//d+1)//2
        for b in by_shell(K-1,C):
            z=d*(2*b-1)+1
            if z%3==0:
                yield z//3
        d*=2


def decode(u,m):
    i=0
    S=[]
    while i<m:
        h=val(u)
        if i+h>=m:
            break
        i+=h+1
        S.append(i)
        u=(((3*u-1)>>h)+1)//2
    return tuple(S)


def encode(S,m):
    u=pow(3,-1,1<<m)
    for i in reversed(range(len(S))):
        h=S[i]-(S[i-1] if i else 0)-1
        u=(((2*u-1)<<h)+1)*pow(3,-1,1<<m)%(1<<m)
    return u


def grid(K,H,m,q):
    rows=walk(K,H)
    return Counter((u%(1<<m),u%q) for u,_,_ in rows)


def test():
    count=0
    codes=0
    for m in range(13):
        for j in range(m+1):
            values=[encode(S,m) for S in combinations(range(1,m+1),j)]
            require(len(set(values))==comb(m,j))
            for u,S in zip(values,combinations(range(1,m+1),j)):
                require(decode(u+(1<<m),m)==S)
                codes+=1
    for K in range(5):
        for H in range(1,19):
            rows=walk(K,H)
            actual=[u for u,l,k in rows]
            require(len(set(actual))==len(actual))
            require(sorted(actual)==sorted(by_shell(K,1<<H)))
            for u,l,k in rows:
                require(decode(u,8)==decode(256+u%256,8))
            count+=len(rows)
    for H,N,M,Y in [(60,2490,225,819),(120,17878,848,5594),(240,135355,3295,41229)]:
        rows=walk(2,H)
        require(len(rows)==N and sum(l==0 for _,l,k in rows)==M)
        require(sum(6*l>=H for _,l,k in rows)==Y)
        require(sorted(u for u,l,k in rows)==sorted(by_shell(2,1<<H)))
        count+=N
    g=grid(2,12,4,3)
    require(sum(g.values())==43 and len(g)==18)
    require(sum(min(Fraction(n,43),Fraction(1,48)) for n in g.values())==Fraction(3,8))
    require((encode((),4),encode((1,),4),encode((2,4),4))==(11,2,1))
    require((96**2,108**2,96-25,108-25)==(9216,11664,71,83))
    print('CH15 binary | 93 sections |',count,'endpoints |',codes,'binary codes | 18 occupied cells')


if __name__=='__main__':
    test()
