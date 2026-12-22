"""Finite exact checks for the two-slope bounds and sample thresholds in CH10.

Run with Python 3 and assertions enabled. No data downloads or file writes.
The largest test wheel has 3^10 labels. The r=120 and r=400 results
evaluate the proved inequalities using rational arithmetic alone.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd


def require(condition):
    if not condition:
        raise ArithmeticError("CH10 finite bound failed")


def unit_part(letter, j):
    return 2*(3**j - 2**j) if letter == "A" else 4*(4**j - 3**j)


def line(letter, j, h):
    return 3**(j+1), 3**j + 4**h * unit_part(letter, j)


def line_checks():
    roots = 0
    triples = list(product("AC", (1, 2, 3, 5), (0, 1, 3)))
    for (x, j, h), (y, k, t) in combinations(triples, 2):
        a,b = line(x,j,h)
        c,d = line(y,k,t)
        determinant = a*d-c*b
        require(determinant != 0 and b%3 != 0 and d%3 != 0)
        if j != k:
            require(gcd(determinant,3**10)==3**(min(j,k)+1))
        else:
            require(abs(determinant)<3**(j+1)*4**(j+max(h,t)+1))
        for u,v in product((1,-1,2,-2,3,-3,9,-9),repeat=2):
            slope, offset = u*c+v*a, u*d+v*b
            for modulus in (3,9,27,81,243,729):
                common = gcd(slope,modulus)
                count = common if offset%common==0 else 0
                require(count<=gcd(u*determinant,modulus))
                if modulus<=27:
                    require(count==sum((slope*z+offset)%modulus==0 for z in range(modulus)))
                roots+=1
    return roots


def repeated_shift_checks():
    # 3^min(ell,nu_3(0)) is 3^ell, including identical indicators.
    checks = 0
    for j,x,y,h in product(range(1,10),"AC","AC",range(7)):
        b=unit_part(x,j)*4**h
        for ell in (1,2,4,7):
            M=3**ell
            total=largest=0
            for t in range(128):
                factor=gcd(b-unit_part(y,j)*4**t,M)
                total+=factor
                largest=max(largest,factor)
                require(total-largest<=(1+2*ell)*(t+1))
                checks+=1
    return checks


def A(r):
    return r*(1+2*r)**2


def square_part(r,a):
    ell=r//2
    return 16*r**4*(1+2*ell)*A(r)*F(3)**(a+1-ell)


def short_error(r,a,T,d):
    return (4*r*r*(A(r)*F(3)**(a+d+1-r//2)*4**(a+d+T)+F(1,3**d))
            + F(4*r+2,3**r))


def launches(root,k):
    # Direct legal odd steps. The extra k trits cover all divisions.
    q=3**k
    x=root
    yield x
    for _ in range(q):
        x=(4*x+1)%(q*q)
        factor=(0,4,2)[x%3]
        z=x
        for _ in range(k):
            z,rem=divmod(factor*z-1,3)
            if rem:
                break
            yield z%q


def signed_windows():
    tests=0
    for k in range(1,11):
        for root in (1,-1):
            values=list(launches(root,k))
            require(len(values)==3**k)
            for r in range(1,k+1):
                m=3**r
                a=k-r
                counts=[0]*m
                for x in values:
                    counts[x%m]+=1
                # Tick order changes consecutive waits to circular sums.
                tick=1
                sums=[0]
                for _ in range(m):
                    sums.append(sums[-1]+counts[tick]-3**a)
                    tick=(4*tick+1)%m
                require(tick==1 and sums[-1]==0)
                for T in (1,2,3,7,10,m-1,m,m+1,2*m+5):
                    s=T%m
                    energy=F(sum((sums[(i+s)%m]-sums[i])**2 for i in range(m)),m*T*T)
                    # energy is 3^(2a)*E in the chapter.
                    require(energy <= 3)
                    if T==m:
                        require(energy==0)
                    if r>=2:
                        difference=energy-F(3,2*T)-F(4*r+1,m)
                        require(difference<=0 or difference**2<=square_part(r,a))
                        for depth in (1,r):
                            require(abs(energy-F(3,4*T))<=short_error(r,a,T,depth))
                    tests+=1
    return tests


def finite_thresholds():
    # Full precision, r=120 and T=256. Compare exactly after squaring.
    r,T=120,256
    diff=F(1,160)-F(3,2*T)-F(4*r+1,3**r)
    require(diff>0 and square_part(r,0)<diff**2)
    require(F(1,4*160)<F(1,25**2))
    # Uniformly for r=400, a<=20, T<=20 and d=20.
    bound=short_error(400,20,20,20)
    require(bound<F(1,5000))
    require(F(3,4*14)-F(1,5000)>F(1,19))
    require(F(3,4*15)+F(1,5000)<F(1,19))
    return 'r=120, T=256, E<1/160 and TV<1/25. r=400, a<=20, first T for 3^(2a) E<=1/19 is 15.'


if __name__=="__main__":
    print("PASS | linear congruence bounds",line_checks())
    print("PASS | exceptional-shift bounds",repeated_shift_checks())
    print("PASS | signed wheels and consecutive windows",signed_windows())
    print("PASS |",finite_thresholds())
