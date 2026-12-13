"""Exact Legendre zero tests. All survival and TV comparisons use integers."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt, prod


def require(test):
    if not test:
        raise ArithmeticError('Legendre sieve check failed')


def primes(x):
    return [q for q in range(2,x+1) if all(q%i for i in range(2,isqrt(q)+1))]


def subsets(row):
    for k in range(len(row)+1):
        yield from combinations(row,k)


def band_check(p,qs,data,u,v,upper):
    L=p*p-p
    band=[q for q in qs if q**v>p**u]
    cap=(2*v-1)//u
    active=set(band)
    counts=[Counter() for _ in range(3)]
    lengths=[Counter() for _ in range(3)]
    for n,lists in enumerate(data,p+1):
        for i,vals in enumerate(lists):
            selected=tuple(q for q in vals if q in active)
            require(len(selected)<=cap)
            counts[i][selected]+=1
            lengths[i][len(band) if not i else sum(q*q<=n-(i==2) for q in band)]+=1
    # Invert the multiple counts to recover the exact law of labelled subsets.
    reconstructed=Counter()
    eligible=Counter()
    checks=0
    for k in range(cap+1):
        for row in combinations(band,k):
            d=prod(row)
            visits=p*p//d-p//d
            require(abs(visits*d-L)<d)
            if d>p*p:
                require(visits==0)
            if visits:
                eligible[k]+=visits
                for subset in subsets(row):
                    reconstructed[subset]+=(-1)**(k-len(subset))*visits
            checks+=1
    require(all(c>=0 for c in reconstructed.values()))
    require(+reconstructed==counts[0])
    for k in range(cap+1):
        require(eligible[k]==sum(comb(len(h),k)*n for h,n in counts[0].items()))
    # Active Haar coordinates are independent. Inactive ones cannot be zeros.
    P=prod(band)
    laws=[]
    for dist,length in zip(counts,lengths):
        overlap=0
        for row,hits in dist.items():
            expectation=0
            for m,occ in length.items():
                if row and (not m or row[-1]>band[m-1]):
                    continue
                votes=prod(q if j>=m else (1 if q in row else q-1) for j,q in enumerate(band))
                expectation+=occ*votes
            overlap+=min(P*hits,expectation)
        laws.append(1-F(overlap,L*P))
    for j in (1,2):
        require(abs(laws[j]-laws[0])<=upper[j-1])
    if (p,u,v)==(13,2,3):
        require(band==[7,11,13])
        require(laws[0]==F(5,364))
        require(Counter({0:111,1:41,2:4})==Counter(len(r) for r,n in counts[0].items() for _ in range(n)))
    return checks


def verify(p):
    qs=primes(p)
    P=prod(qs)
    f=prod(q-1 for q in qs)
    running=P
    delta={}
    for q in qs:
        delta[q]=running//q
        running-=delta[q]
    require(running==f)
    data=[]
    survivors=[0]*3
    predictions=[0]*3
    prime_count=squares=removed=0
    for n in range(p+1,p*p+1):
        x=tuple(q for q in qs if n%q==0)
        z=(x,tuple(q for q in x if q*q<=n),tuple(q for q in x if q*q<n))
        data.append(z)
        root=isqrt(n)
        prime_count+=int(all(n%i for i in range(2,root+1)))
        squares+=int(root*root==n and root in qs)
        removed+=len(z[0])-len(z[1])
        require(len(z[0])-len(z[2])<=1)
        for i in range(3):
            survivors[i]+=int(not z[i])
            predictions[i]+=prod(q-1 if not i or q*q<=n-(i==2) else q for q in qs)
        require(survivors==[prime_count,prime_count,prime_count+squares])
        require(predictions[0]==(n-p)*f)
        require(predictions[2]-predictions[1]==sum(delta[q] for q in qs if p<q*q<=n))
    L=p*p-p
    upper=[]
    for i in (0,1):
        missing=sum(q-1-p//q+i for q in qs if q*q>p)
        require(missing==removed+squares*i)
        require(predictions[i+1]-predictions[0]==sum((q*q-p-1+i)*delta[q] for q in qs if q*q>p))
        upper.append(F(missing,L)+sum(F(q*q-p-1+i,q*L) for q in qs if q*q>p))
    if p==13:
        require(survivors==[33,33,37] and removed==27)
        require([F(x,P) for x in predictions]==[F(2304,77),F(110179,3003),F(2836,77)])
        require([sum(len(z[i]) for z in data) for i in range(3)]==[210,183,179])
    return sum(band_check(p,qs,data,u,v,upper) for u,v in [(2,5),(1,2),(2,3),(3,4)])


if __name__=='__main__':
    cutoffs=[*range(2,41),53,73,97]
    checks=sum(verify(p) for p in cutoffs)
    print(f'PASS | CH20 sieve, {sum(p*p-p for p in cutoffs)} prefixes, {checks} subset counts, '
          f'{len(cutoffs)*4} labelled comparisons across three cutoffs')
