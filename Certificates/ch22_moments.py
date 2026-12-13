"""Finite correlations, labelled factorial moments, cyclic spans and the complete 13# census."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, prod
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]


def require(test):
    if not test:
        raise ArithmeticError('Taboo count mismatch')


def good(n,menu):
    return int(all(n%q not in T for q,T in menu.items()))


def crt_count(events,primes,G=1,b=0):
    answer=1
    for q in primes:
        taboo={(x-h)%q for menu,h in events for x in menu[q]}
        answer*=q-len(taboo) if G%q else int(b%q not in taboo)
    return answer


def moments():
    ps=(2,3,5)
    menus=({2:{0},3:{0},5:{0}},
           {2:set(),3:{1},5:{2,4}},
           {2:{1},3:{0,1},5:set()},
           {2:{0,1},3:set(),5:{0}})
    tests=joint=mixtures=0
    for g in (1,2,3,5,6,10,15,30):
        for b in range(g):
            starts=range(b,30,g)
            for i,j in product(range(4),repeat=2):
                for h in (-6,0,1,3,5):
                    events=((menus[i],0),(menus[j],h),(menus[i],2*h))
                    val=sum(prod(good(a+k,m) for m,k in events) for a in starts)
                    require(crt_count(events,ps,g,b)==val)
                    tests+=1
    for i,j in product(range(4),repeat=2):
        for d in (-5,0,1,2,6,30):
            # Two windows share the start. Repeated positions have separate labels.
            w=[(menus[i],d*t) for t in range(4)]
            v=[(menus[j],2-2*t) for t in range(3)]
            obs=[(sum(good(a+h,m) for m,h in w),sum(good(a+h,m) for m,h in v))
                 for a in range(30)]
            for r,s in product(range(5),range(4)):
                total=sum(crt_count(J+K,ps) for J in combinations(w,r) for K in combinations(v,s))
                require(total==sum(comb(x,r)*comb(y,s) for x,y in obs))
                joint+=1
            g=gcd(d,30)
            active={q:T for q,T in menus[i].items() if g%q}
            frozen={q:T for q,T in menus[i].items() if not g%q}
            active_law=Counter(sum(good(a+h,active) for _,h in w) for a in range(30//g))
            mix=Counter()
            for b in range(g):
                local=Counter(obs[a][0] for a in range(b,30,g))
                expected=active_law if good(b,frozen) else Counter({0:30//g})
                require(local==expected)
                mix+=local
                mixtures+=1
            require(mix==Counter(x for x,y in obs))
    return tests,joint,mixtures


def slide(seq,L):
    n=len(seq)
    k,r=divmod(L,n)
    current=k*sum(seq)+sum(seq[:r])
    for i,val in enumerate(seq):
        yield current
        current+=seq[(i+r)%n]-val


def spans(xs,n,j):
    h=len(xs)
    turns,r=divmod(j,h)
    return [xs[(i+r)%h]+n*(turns+(i+r>=h))-x for i,x in enumerate(xs)]


def span_law(xs,n,L):
    if not xs:
        return Counter({0:n})
    T=[L*len(xs)]
    j=1
    while T[-1]:
        T.append(sum(L-h for h in spans(xs,n,j) if h<L))
        j+=1
    T.append(0)
    tails=[n]+[a-b for a,b in zip(T,T[1:])]
    return Counter({j:a-b for j,(a,b) in enumerate(zip(tails,tails[1:])) if a!=b})


def inverse():
    laws=tests=0
    for n in range(1,8):
        for seq in product((0,1),repeat=n):
            xs=[i for i,b in enumerate(seq) if b]
            hist=[Counter(slide(seq,L)) for L in range(2*n+2)]
            for L,h in enumerate(hist):
                require(h==span_law(xs,n,L))
                laws+=1
            for j in range(1,2*len(xs)+1):
                T=[sum(max(k-j,0)*c for k,c in h.items()) for h in hist]
                exact=Counter(spans(xs,n,j))
                for L in range(1,2*n+1):
                    require(T[L-1]-2*T[L]+T[L+1]==exact[L])
                    tests+=1
    return laws,tests


def rounds_square(x,label):
    # Test positive standard deviations without floating-point square roots.
    eps=F(1,2*10**len(label.split('.')[1]))
    a=F(label)
    require((a-eps)**2<x<(a+eps)**2)


def census():
    ps=(2,3,5,7,11,13)
    P=prod(ps)
    zero={q:{0} for q in ps}
    seq=[int(gcd(n,P)==1) for n in range(P)]
    # Construct the cyclic survivor list independently by lifting allowed residues.
    xs=[0]
    D=1
    for q in ps:
        xs=[x+j*D for j in range(q) for x in xs if (x+j*D)%q]
        D*=q
    require(P==30030 and len(xs)==sum(seq)==5760)
    expected={156:(26,33,'29.922078','1.209597'),169:(27,37,'32.415584','1.264220'),
              390:(71,78,'74.805195','1.166556'),1000:(187,197,'191.808192','1.412177')}
    for L,(lo,hi,mean,sd) in expected.items():
        counts=list(slide(seq,L))
        hist=Counter(counts)
        require(hist==span_law(xs,P,L))
        require((min(hist),max(hist))==(lo,hi))
        mu=F(sum(counts),P)
        require(mu==F(L*len(xs),P) and abs(mu-F(mean))<F(1,2000000))
        var=F(sum(u*u for u in counts),P)-mu**2
        second=L*len(xs)+2*sum((L-h)*crt_count(((zero,0),(zero,h)),ps) for h in range(1,L))
        require(second==sum(u*u for u in counts))
        rounds_square(var,sd)
        if L==156:
            require(counts[14]==33)
            survivors=[n for n in range(14,170) if seq[n]]
            require(survivors==[17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,
                                89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167])
            require(var==F(338320,231231))
            rounds_square(10000*var/mu**2,'4.0425')
            require(F(33,1)/mu==F(847,768) and F(hist[33],P)==F(58,5005))
            for name in ('ISO-041','GEN-009'):
                doc=ET.parse(ROOT/'Figures'/'Source'/(name+'.svg'))
                nums=[int(t.text) for t in doc.iter() if t.tag.endswith('text')]
                data=list(zip(nums[::2],nums[1::2]))
                if name.startswith('ISO'):
                    data=[(b,a) for a,b in data]
                require(data==sorted(hist.items()))
            total=sum((L-v)*crt_count(((zero,0),(zero,u),(zero,v)),ps)
                      for u,v in combinations(range(1,L),2))
            require(total==sum(comb(u,3) for u in counts)==121576516)
    maxima=[max(spans(xs,P,j)) for j in (25,26,27)]
    minima=[min(spans(xs,P,j)) for j in (32,33,34)]
    require(maxima==[150,154,164] and minima==[150,156,158])
    require(span_law(xs,P,153)[25]==6 and span_law(xs,P,157)[34]==68)
    return len(expected)*P,comb(155,2)


if __name__=='__main__':
    a,b,c=moments()
    d,e=inverse()
    f,g=census()
    print(f'CH22 taboo moments: {a} mixed correlations, {b} joint coefficients, {c} coset laws, '
          f'{d} span laws, {e} second differences, {f} windows, {g} triple patterns')
