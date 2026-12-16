"""Positive lower test for the full late population, at s=9/8. Integer arithmetic."""
from fractions import Fraction
from itertools import product

FACTORS = (4912, 6305, 6910, 7298, 7531, 7880, 8055, 8192, 8318, 8431, 8518)

S = 10**6
R, C, A = 210224, 723508, 1577984


def certify(m=11):
    for k,p,q in ((R,1,4),(C,3,4),(A,3,2)):
        assert k**8*q**9 <= p**9*S**8 < (k+1)**8*q**9
    n = 3**m
    M = 3*n
    orbit = []
    x = 0
    for _ in range(M):
        orbit.append(x)
        x = (4*x+1)%M
    assert x==0 and len(set(orbit))==M
    steps = []
    for r in reversed(orbit+orbit[:12]):
        t = r%3
        z = (r*(0,4,2)[t]-1)//3%n
        steps.append((r,(0,C,A)[t],z))
    def lower(v):
        tail = 0
        out = [0]*M
        for r,k,z in steps:
            tail = (R*tail+k*v[z])//S
            out[r] = tail
        return [min(out[r],out[r+n],out[r+2*n]) for r in range(n)]
    v = [S]*n
    for _ in range(39):
        b = lower(v)
        smallest = min(b)
        assert smallest>0
        v = [S*x//smallest for x in b]
    # Recheck from the original affine formulas, only for the first 12 waits.
    # This comparison no longer needs the reverse scan, a period claim or its rounding.
    b = [None]*n
    for start in range(M):
        x = start
        t = 0
        power = S
        for _ in range(12):
            num = 4*x-1 if x%3==1 else 2*x-1
            if num%3==0:
                t += (C if x%3==1 else A)*v[num//3%n]*power//(S*S)
            power = power*R//S
            x = 4*x+1
        b[start%n] = min(t,b[start%n]) if b[start%n] is not None else t
    index = min(range(n),key=lambda j:Fraction(b[j],v[j]))
    ratio = 10**4*b[index]//v[index]
    assert ratio==FACTORS[m-1]
    if m==11:
        assert (min(v),max(v))==(1000000,2602838648)
        assert min(20*x-17*y for x,y in zip(b,v))==73040
        assert (index,b[index],v[index])==(16766,777611894,912882630)
        assert 1+Fraction(163,1000)+Fraction(163,1000)**2/2+Fraction(163,1000)**3/6>Fraction(20,17)
    return ratio


def cubes():
    for m in range(2,10):
        b = [(-1)**i.bit_count()*i.bit_count() for i in range(2**m)]
        assert sum(b)==0 and sum(abs(x) for x in b)==m*2**(m-1)
        # Blocks in the subcube partition indexed by each mask of read bits.
        for mask in range(2**m-1):
            counts = {}
            for x,v in enumerate(b):
                counts[x&mask]=counts.get(x&mask,0)+v
            assert set(map(abs,counts.values()))=={int(mask.bit_count()==m-1)}
    # Every signed binary table of dimension three with entries in {-1,0,1}.
    for b in product((-1,0,1),repeat=8):
        n = sum(map(abs,b))
        if n==0:
            continue
        for t in (1,2):
            if n>=2**(t+1):
                continue
            err=max(abs(sum(v for i,v in enumerate(b) if i&mask==j))
                    for mask in range(8) if mask.bit_count()<=t
                    for j in range(8) if j&mask==j)
            assert max(map(abs,b))<=(t+1)**(3-t)*err
            if t==2:
                assert sum(map(abs,b))<=12*err
    print('CH24. Hidden corner, face readings and binary stability checked.')


def arrivals():
    for mass in product(range(3),repeat=6):
        tails=[sum(mass[k+1:]) for k in range(len(mass))]
        for z in (Fraction(20,17),Fraction(9,8),2):
            assert sum(a*z**k for k,a in enumerate(mass))==sum(mass)+(z-1)*sum(d*z**k for k,d in enumerate(tails))


if __name__=='__main__':
    cubes()
    arrivals()
    print('CH24. Exact lower factors in units of 1/10000', [certify(m) for m in range(1,12)])
