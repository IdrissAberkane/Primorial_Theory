"""Finite digit checks. Exact box arithmetic and numerical character diameters."""
from cmath import exp
from itertools import product
from math import cos, sin, pi, prod, sqrt
from fractions import Fraction as F

def require(test):
    if not test:
        raise ValueError('digit verification failed')

def digits(q, a, n):
    return tuple(n//q**i%q for i in range(a))

def wave(q,h,n):
    return exp((2j*pi/q)*(sum(z*d for z,d in zip(h,digits(q,len(h),n)))%q))

def box_test(q,a,starts):
    p=q**a
    choices=[(0,0)]+[(lo,hi) for hi in range(1,q+1) for lo in range(hi)]
    # Enumerate admissible limits using actual neighbouring ticks.
    for l,u in choices:
        right = u if u>l else 1
        left = max(0,l-1)
        require(right-left==u-l+1-int(l==0 and u>0))
    boxes=[]
    for box in product(choices,repeat=a):
        hit=[all(l<=x<u for x,(l,u) in zip(digits(q,a,n),box)) for n in range(p)]
        h=prod(u-l for l,u in box)
        lo=prod(max(0,u-l-1) for l,u in box)
        hi=prod((u-l+1-int(l==0 and u>0)) for l,u in box)
        require(sum(hit)==h and max(h-lo,hi-h)<=p-(q-1)**a)
        boxes.append((hit,h,lo,hi))
    count=0
    for start in starts:
        for r in range(p):
            length=p+r
            z=sum(0 in digits(q,a,n) for n in range(start,start+length))
            g=length*(p-(q-1)**a)
            t=r*(p-r)
            plus=minus=0
            for hit,h,lo,hi in boxes:
                visits=sum(hit[n%p] for n in range(start,start+length))
                b=sum(hit[n%p] for n in range(start,start+r))
                require(visits==h+b and abs(p*b-r*h)<=t)
                plus=max(plus, p*visits-length*lo)
                minus=max(minus, length*hi-p*visits)
                count+=1
            require(g-t<=z*p<=max(plus,minus)<=g+t)
            if (q,a,start,r)==(5,2,6,10):
                require((plus,minus)==(345,325))
    return count

def wave_test(q,a):
    count=0
    for h in product(range(q),repeat=a):
        active=[i for i,x in enumerate(h) if x]
        if not active:
            continue
        j=active[0]
        pref=[0j]
        for n in range(q**a):
            pref.append(pref[-1]+wave(q,h,n))
            if (n+1)%q**(j+1)==0:
                require(abs(pref[-1])<1e-10)
        diameter=max(abs(x-y) for x in pref for y in pref)
        bound=(1 if len(active)==1 else 2)*q**j*cos(pi/(2*q))/sin(pi*h[j]/q)
        require(abs(bound-diameter)<1e-10)
        count+=1
    return count

if __name__=='__main__':
    cases=[(3,1),(3,2),(3,3),(5,2),(7,2)]
    boxes=sum(box_test(q,a,range(q**a)) for q,a in cases)
    diameters=sum(wave_test(q,a) for q,a in cases+[(5,3),(11,2)])
    require(sum(0 in digits(q,2,n) for q in (3,5) for n in range(125,350))==206)
    require(abs(abs(sum(wave(5,(1,1),n) for n in range(2,13))) - (1+sqrt(5))) < 1e-10)
    moving=[(n,q) for n in range(200,350) for q in (3,5,7,11) if q**3<=n]
    require(len(moving)==307 and sum(0 in digits(q,2,n) for n,q in moving)==144)
    require(sum(1-F(q-1,q)**2 for n,q in moving)==F(250,3)+54+F(13,7))
    require(abs(sum(wave(q,(1,1),n) for n,q in moving)+1j*sqrt(3))<1e-10)
    print(f'PASS | {boxes} exact box tests, {diameters} diameters within 1e-10, pooled and moving examples')
