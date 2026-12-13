"""Finite exact orientation, translation classes and noisy examples of CH22 B."""
from itertools import product, combinations
from math import gcd
from fractions import Fraction as F


def require(cond):
    if not cond:
        raise ArithmeticError('Phase check failed')


def triples(B,q):
    counts=[0]*q
    for x,y,z in product(B,repeat=3):
        counts[(x+y-2*z)%q]+=1
    return tuple(counts)


def pairs(B,q):
    out=[0]*q
    for x,y in product(B,repeat=2):
        out[(x-y)%q]+=1
    return tuple(out)


def canonical(B,q):
    return min(tuple(sorted((x-y)%q for x in B)) for y in B)


def count(q):
    seen={}
    scans=0
    for b in range(1,q+1):
        for B in combinations(range(q),b):
            r=triples(B,q)
            den=b**3
            # The single complex reading is represented by the degree
            # < q-1 coefficient list modulo the prime cyclotomic polynomial.
            divisor=gcd(den,*[k-r[-1] for k in r[:-1]])
            beta=(den//divisor,)+tuple((k-r[-1])//divisor for k in r[:-1])
            shape=canonical(B,q)
            require(seen.setdefault(beta,shape)==shape)
            require(sum(r)==den and max(r)<=b*b)
            require((r.count(r[0])==q)==(b==q))
            scans+=1
    require(len(seen)==(2**q-2)//q+1)
    return scans,len(seen)


def tilted(q):
    U=(0,1,3)
    r=triples(U,q)
    require(sum(s*s for s in r)==71)
    seen=set()
    for a in range(1,q):
        T=tuple(a*x%q for x in U)
        sub=canonical(T,q)
        require(sub not in seen)
        seen.add(sub)
        v=triples(T,q)
        require(all(v[(i*a)%q]==x for i,x in enumerate(r)))
        w=[q*q-9*q+27-k for k in v]
        require(q*sum(x*x for x in w)-(q-3)**6==71*q-729)
        if q<=23:
            require(tuple(w)==triples([x for x in range(q) if x not in T],q))
    return len(seen)


def run():
    scans=shapes=hits=tests=0
    for q in (2,3,5,7,11,13):
        n,m=count(q)
        scans+=n
        shapes+=m
    for q in (13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        hits+=tilted(q)
    A=(0,1,2,3,6,10)
    B=(0,1,2,4,5,8)
    require(pairs(A,13)==pairs(B,13)==(6,3,2,3,3,2,2,2,2,3,3,2,3))
    require(triples(A,13)==(18,18,15,18,18,15,15,15,15,18,18,15,18))
    require(triples(B,13)==(18,16,19,16,16,19,19,15,15,16,16,15,16))
    for L,d in product(range(1,40),range(13)):
        def power(C):
            u=[sum((x+d*j)%13 in C for j in range(L)) for x in range(13)]
            return tuple(sum(i**j for i in u) for j in (1,2,3))
        v,w=power(A),power(B)
        require(v[:2]==w[:2])
        tests+=1
        if (L,d)==(3,1):
            require(v==(18,34,78) and w==(18,34,72))
    # Exact integer comparison for the logarithmic sample threshold at 13.
    require(3*1000194**8629 < 16*1000000**8629)
    require(3*1000194**8630 >= 16*1000000**8630)
    # Check global C_3 to local second differences for a complete period.
    survivors=[x for x in range(30) if x%2==1 and x%5 in (0,1)]
    for q in (2,3,5):
        rt=[0]*q
        for u,v in product(range(30),repeat=2):
            rt[(u+v)%q]+=sum((z+u)%30 in survivors and (z+v)%30 in survivors for z in survivors)
        require(tuple(rt)==triples(survivors,q))
        local={x%q for x in survivors}
        require([F(k,len(survivors)**3) for k in rt]==
                [F(k,len(local)**3) for k in triples(local,q)])
    print(f'PASS CH22 phases | {scans} nonempty masks, {shapes} exact classes, '
          f'{hits} dilations, {tests} step and length comparisons, 2700 CRT lag pairs')


if __name__=='__main__':
    run()
