"""Finite checks for Chapter 23, Part L. Arithmetic is exact except log diagnostics."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm, log2, factorial, fsum
from itertools import product
from ch09_rowphases import rows_through, launches


def divisors(M):
    return [d for d in range(1,M+1) if M%d==0]


def layers(m):
    count=distinct=0
    q=2
    while q<=m:
        if m%q==0:
            distinct+=1
        while m%q==0:
            count+=1
            m//=q
        q+=1
    return distinct,count


def entries(M,S):
    """Retained variance, escape probability and unseen bits at each divisor."""
    beta=F(len(S),M)
    V,B,K,E={},{},{},{}
    for d in divisors(M):
        t=M//d
        cells=Counter(n%d for n in S)
        ss=sum(k*k for k in cells.values())
        V[d]=F(ss,M*t)-beta**2
        B[d]=1-F(ss,t*len(S))
        K[d]=fsum(k*log2(t/k) for k in cells.values())/len(S)
        E[d]=V[d]-sum(v for c,v in E.items() if d%c==0)
        assert E[d]>=0
    return V,B,K,E


def wheel_tests():
    masks=cuts=pairs=0
    for M in (2,3,4,5,6,8,9,10,12):
        ds=divisors(M)
        for mask in range(1,(1<<M)-1):
            S={i for i in range(M) if mask>>i&1}
            H=len(S)
            beta=F(H,M)
            V,B,K,E=entries(M,S)
            masks+=1
            for d in ds:
                t=M//d
                r=H%d
                assert V[d]>=F(r*(d-r),M*M)
                assert B[d]==F(sum((x+d*j)%M not in S for x in S
                                     for j in range(t)),H*t)
                assert beta*B[d]+V[d]==beta*(1-beta)
                assert K[d]>=-1e-12
            weights={c:len(divisors(M//c)) for c in ds}
            assert sum(V.values())==sum(weights[c]*E[c] for c in ds)
            assert beta*sum(B.values())==sum((len(ds)-weights[c])*E[c] for c in ds)
            for d in ds:
                for e in ds:
                    g,l=gcd(d,e),lcm(d,e)
                    assert K[d]+K[e]+1e-12>=K[g]+K[l]
                    assert K[g]+1e-12>=K[d]>=K[l]-1e-12
                    pairs+=1
            # All cyclic intervals, via the largest and smallest hit counts per length.
            for h in range(1,M):
                samples=[sum((x-a)%M<h for x in S) for a in range(M)]
                cuts+=M
                for d in ds:
                    t=M//d
                    assert F(max(samples),H)<=F((h+d-1)//d,t)+B[d]
                    assert F(min(samples),H)>=F(h//d,t)-B[d]
    return masks,cuts,pairs


def generator_tests():
    count=0
    for M in (2,3,5,6,7,10):
        for mask in range(1,2**M):
            S={i for i in range(M) if mask>>i&1}
            V,B,_,_=entries(M,S)
            defect={p:F(sum((x+M//p)%M not in S for x in S),len(S))
                    for p in V if layers(p)[1]==1}
            for d in V:
                assert B[d]<=sum(F(p*p//4,p)*err for p,err in defect.items()
                                 if (M//d)%p==0)
                count+=1
    return count


def spectrum_tests():
    count=0
    for M in (6,12,30,36,60,72,210):
        ds=divisors(M)
        for h in range(1,M):
            V,B,_,E=entries(M,range(h))
            for d in ds:
                r=h%d
                assert V[d]==F(r*(d-r),M*M)
            for mode in (0,1):
                for ell in range(1,layers(M)[mode]+1):
                    bad=sum(E[c] for c in ds if layers(M//c)[mode]>=ell)
                    factors=[d for d in ds if layers(d)[mode]==ell and
                             (mode or layers(d)[1]==ell)]
                    cover=sum(V[M//d] for d in factors)
                    top=F(1,4*2**ell*factorial(ell)) if mode==0 else F(3,4**(ell+1))
                    assert bad<=cover<=top
                    count+=1
    return count


def family_tests():
    # The cheapest quadratic bound uses both the event and its complement.
    # Enumerate all families of a three-bit table, and every interval.
    words=[tuple(int(2*(n%q)<q) for q in (13,11,7)) for n in range(14,170)]
    letters=sorted(set(words))
    L=len(words)
    assert len(letters)==8
    Z=[i*13//L for i in range(L)]
    joint=Counter(zip(words,Z))
    cw,cz=Counter(words),Counter(Z)
    info=fsum((v/L)*log2(v*L/(cw[w]*cz[z])) for (w,z),v in joint.items())
    count=0
    for mask in range(1,255):
        indices=[i for i,w in enumerate(words) if mask>>letters.index(w)&1]
        m=len(indices)
        hits=Counter(Z[i] for i in indices)
        tv=sum(abs(F(hits[z],m)-F(cz[z],L)) for z in cz)/2
        diffs=[0]+[(j+1)*L-(i+1)*m for j,i in enumerate(indices)]
        diffs.extend(j*L-i*m for j,i in enumerate(indices))
        delta=F(max(diffs)-min(diffs),L*m)
        assert delta<=tv+2*F(max(cz.values()),L)
        from math import log
        assert 2*m*float(tv)**2 <= (L-m)*log(2)*info+1e-10
        count+=1
    return count


def phase_grid(t,r):
    q=3**r
    grid={}
    for w,x in rows_through(t)[t].items():
        for letter in 'AC':
            grid[w,letter]=[]
        u=(x+1)//2
        for d in range(3*q):
            if u%3!=2:
                letter,y=('A',2*u//3) if u%3==0 else ('C',(4*u-1)//3)
                grid[w,letter].append((d,y%q))
            u=4*u-1
    return grid


def grid_tests():
    count=0
    for t,r in product(range(1,5),range(5)):
        q=3**r
        src=rows_through(t)[t]
        table=phase_grid(t,r)
        check=launches(src,q)
        assert len(check)==2*q*len(src)
        for (w,letter),cells in table.items():
            assert sorted(z for _,z in cells)==list(range(q))
            for d,z in cells:
                x=check[w+'V'*d+letter]
                # Check in the original odd variable by executing the complete address.
                y=1
                for ch in w+'V'*d+letter:
                    if ch=='V':
                        y=4*y+1
                    elif ch=='A':
                        assert y%3==2
                        y=(2*y-1)//3
                    else:
                        assert y%3==1
                        y=(4*y-1)//3
                assert y==x and (x+1)//2%q==z
                count+=1
    return count


if __name__=='__main__':
    print("Parking | families, cyclic intervals, divisor pairs",wheel_tests())
    print("Parking | compound generator bounds",generator_tests())
    print("Parking | missing layer bounds",spectrum_tests())
    print("Parking | public families",family_tests())
    print("Parking | complete ACV births",grid_tests())
    V,B,K,E=entries(30,range(6))
    assert sum(B.values())==F(463,90)
    print("Parking | escapes at 30",B)
