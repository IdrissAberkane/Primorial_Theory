"""Independent finite tests for the eight Chapter 24 C and D results.
All numerical comparisons here are exact. No limit theorem is inferred.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod


def residual_layers():
    """Enumerate all residual pairs for the worst translation and mean square."""
    P, x = 30, 6
    row = [30*(gcd(a, P)==1)-8 for a in range(P)]
    T = [[sum((row*2)[a:a+n]) for a in range(P)] for n in range(P)]
    S = [Q(sum(y*y for y in t), P) for t in T]
    assert S[:7]==[0,176,224,324,296,320,216]
    assert max(S)==S[15]==480
    scores = [max(map(abs,t)) for t in T]
    assert scores.index(max(scores))==9 and max(scores)==48
    lo = min(map(min,T[:x+1]))
    hi = max(map(max,T[:x+1]))
    pair_max, count = [], 0
    for m in range(x):
        best = Q()
        for n in range(x+1,P):
            for j in range(P):
                nums=[(n-x)*T[m][a]+(x-m)*T[n][(a+j)%P] for a in range(P)]
                den=n-m
                lo = min(lo,Q(min(nums),den))
                hi = max(hi,Q(max(nums),den))
                best = max(best,Q(sum(y*y for y in nums),den*den*P))
                count += 1
        pair_max.append(best)
    assert pair_max==[Q(12384,49),286,Q(1344,5),Q(627,2),Q(838,3),Q(8302,27)]
    assert max(max(S[:x+1]),max(pair_max))==324
    assert (lo/(8*x),hi/(8*x))==(-Q(27,32),Q(7,8))
    # Lift length three with one extra turn in one layer out of ten.
    w=[10]*3+[1]*30
    assert sum(w)==60
    assert sum(abs(a-b) for a,b in zip(w+[0],[0]+w))==20
    z=[sum(u*(gcd(a+i,30)==1) for i,u in enumerate(w)) for a in range(30)]
    assert Q(sum((u-16)**2 for u in z),30*60**2)==Q(1,100)
    return count


def short_turns():
    """For every proper binary menu, saturate exactly at the shortest maximizer."""
    count=0
    for P in range(2,9):
        for mask in product((0,1),repeat=P):
            if sum(mask) in (0,P):
                continue
            row=[P*b-sum(mask) for b in mask]
            tab=[[sum((row*2)[j:j+n]) for j in range(P)] for n in range(P)]
            A=[(min(t),max(t)) for t in tab]
            D=max(max(-a,b) for a,b in A)
            first=next(i for i,(a,b) in enumerate(A) if max(-a,b)==D)
            assert first<=P//2
            for x in range(1,P+1):
                def extreme(s):
                    a=[s*(lo if s<0 else hi) for lo,hi in A]
                    return max([Q(max(a[:x+1]))]+[
                        Q((n-x)*a[m]+(x-m)*a[n],n-m)
                        for m in range(x) for n in range(x+1,P)])
                assert (max(extreme(-1),extreme(1))==D)==(x>=first)
                count+=1
    return count


def deletion():
    """Remove exact unit submasses among all available original rows in an interval."""
    count=0
    for M in range(2,13):
        for lo in range(M+1):
            for hi in range(lo,M+1):
                for d in range(M):
                    allowed=[Q(t-r,M-d) for t in range(lo,hi+1)
                             for r in range(d+1) if r<=t and d-r<=M-t]
                    assert min(allowed)==max(0,Q(lo-d,M-d))
                    assert max(allowed)==min(1,Q(hi,M-d))
                    assert (0 in allowed)==(d>=lo)
                    assert (1 in allowed)==(d>=M-hi)
                    count+=1
    return count


def cyclic_patterns():
    count=0
    for r in range(5):
        P=3**r
        for a in range(1,P+1):
            B,rem=divmod((4**P-1)*(3*a-1),3*P)
            assert rem==0
            bits=format(B,'0%db'%(2*P))
            assert sum(x!=y for x,y in zip(bits,bits[1:]+bits[:1]))==P+(-1)**r
            for h in range(1,10):
                copies=bits*(2+h//len(bits))
                vals=[0]*2**h
                for i in range(len(bits)):
                    vals[int(copies[i:i+h],2)]+=1
                for b,freq in enumerate(vals):
                    def C(D):
                        return ((b+1)*D)//2**h-b*D//2**h
                    assert freq==C(3*P)-C(P)
                    assert abs(freq*2**h-2*P)<2**(h+1)
                    count+=1
    return count


def digit_factors():
    """Direct reduced forward walk compared with the centred product formula."""
    frontier=[(3,2,(),Q(1))]
    count=0
    for _ in range(15):
        next_rows=[]
        for u,e,inputs,ratio in frontier:
            k=len(inputs)
            assert Q(3*u-1,2)==Q(2**e,3**k)*ratio
            assert u*3**k<=2**e
            assert len(set(inputs))==k
            assert all(y>=i+1 for i,y in enumerate(sorted(inputs),1))
            cost=sum((Q(1,6*y-3) for y in inputs),Q())
            assert cost<=sum((Q(1,6*i) for i in range(1,k+1)),Q())
            count+=1
            next_rows.append((4*u-1,e+2,inputs,ratio))
            for z,h in [(2*u,1),(4*u-1,2)]:
                if z%3==0:
                    next_rows.append((z//3,e+h,inputs+(u,),ratio*Q(6*u-3,6*u-2)))
        assert len({z for z,_,_,_ in next_rows})==len(next_rows)
        frontier=next_rows
    return count


def spline():
    """Compare the closed formula with recursive slicing at the extreme vertices."""
    from functools import lru_cache

    @lru_cache(None)
    def split(c,t):
        if t>=c[-1]:
            return Q(0)
        if t<c[0]:
            return Q(1)
        w=(t-c[0])/(c[-1]-c[0])
        return (1-w)*split(c[1:],t)+w*split(c[:-1],t)

    count=0
    for k in range(1,11):
        a=tuple(sorted((1+Q(-1,3)**j)/2 for j in range(k+1)))
        assert sum(a)/len(a)==Q(1,2)+Q(3,8*(k+1))*(1-Q(-1,3)**(k+1))
        for t in list(a)+[Q(i,31) for i in range(32)]:
            v=sum((b-t)**k/prod(b-u for u in a if b!=u) for b in a if b>t)
            assert v==split(a,t)
            count+=1
    return count


def tails():
    """Geometric moments and the exact integrations of the exponential error terms."""
    q=Q(-1,3)
    assert Q(1,2)/(1-q)==Q(3,8)
    assert Q(1,4)/(1-q*q)==Q(9,32)
    assert Q(1,2)*abs(q)**3/(1-abs(q))==Q(1,36)
    # For L(t)=E R(3t+3E/2), integrate exp(-r*3E/2) for Exp(1) variable E.
    def left(r):
        return 1/(1+Q(3,2)*r)
    assert left(2)==Q(1,4)
    for n in range(1,16):
        r=2*9**(n-1)
        # Integrate the derivative of exp(2u/3) times the left tail of rate 3r.
        gain=Q(2,3)/(3*r-Q(2,3))
        assert gain==Q(1,9**n-1)
        if n==1:
            assert left(r)*gain==Q(1,32)
            assert left(r)*gain*left(9*r)==Q(1,896)
    return 15


if __name__=='__main__':
    print('Chapter 24 residual layers, saturation, deletion:',residual_layers(),short_turns(),deletion())
    print('Cyclic bins, centred products, simplex slices, tail integrations:',
          cyclic_patterns(),digit_factors(),spline(),tails())
