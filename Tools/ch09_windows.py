"""Reproduce Figure 9.3a and test the finite range estimate in CH09.THM002."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd, isqrt, lcm
import sys
import ch09_plate as plate
from ch04_geometry import ROOT, navy, grey, teal, gold, label, text, center, right, dot, line, require


def count_and_check(rows, stop=64):
    # Enumerate charges directly by the final block. Count the empty list once.
    L = lcm(*(p for _,p in rows))
    lags = [L]+[j for d,p in rows for j in range(d,d+L,p)]
    g = gcd(*lags)
    a = Counter(j//g for j in lags)
    b, U = min(a), max(a)
    c = [1]
    for n in range(1,stop*g+1):
        c.append(sum(c[n-j] for d,p in rows for j in range(d,n+1,p)))
        require(n%g == 0 or c[n] == 0)
    H, total = [], 0
    for v in c[::g]:
        total += v
        H.append(total)
    # Verify both the recurrence and the invariant as a polynomial identity
    # modulo 1-A. Sliding a whole row adds exactly the initial forcing.
    for n,h in enumerate(H):
        require(h == int(n < L//g)+sum(a[j]*H[n-j] for j in a if n>=j))
    # Coefficient counts before multiplying by rho^k. Start with one
    # designated entry and zeros at the earlier U-1 positions.
    P = max(1,b*(U-1))
    u = [1]
    for i in range(1,P+1):
        u.append(sum(a[j]*u[i-j] for j in a if j<=i))
    require(min(u[-U:]) >= 1)
    # Invariant in polynomial form. Entry i in the weighted sliding sum
    # contributes H[i] z^(i+j) for i in [n-j+1,n]. Subtract J(z).
    for n in {U-1,U,stop}:
        require(n <= stop)
        diff = Counter()
        for j in a:
            for i in range(n-j+1,n+1):
                diff[i+j] += H[i]*a[j]
        for j in range(L//g):
            diff[j] -= 1
        for i in range(n+1):
            diff[i] += H[i]
            for j in a:
                diff[i+j] -= H[i]*a[j]
        require(not any(diff.values()))
    return c, H


def test():
    cases = [(d,p) for d in range(1,6) for p in range(1,6)]
    for rows in combinations_with_replacement(cases,2):
        count_and_check(rows)
    _, H = count_and_check([(2,4)])
    require(H[:4] == [1,2,3,5])
    # phi^(-2) = 1 - phi^(-1). The difference of adjacent normalized
    # Fibonacci rows is multiplied by -phi^(-2). Verify with rho^2=1-rho.
    def times_rho(pair):
        u,v = pair
        return (v,u-v)
    def difference(x,y):
        return tuple(a-b for a,b in zip(x,y))
    power = (1,0)
    values = []
    for h in H:
        values.append(tuple(h*c for c in power))
        power = times_rho(power)
    for x,y,z in zip(values, values[1:], values[2:]):
        require(difference(z,y) == times_rho(times_rho(difference(x,y))))
    return H


def sqrt_interval(z):
    D = 10**32
    n = isqrt(int(z*D**2))
    require(n*n <= z*D**2 < (n+1)**2)
    return F(n,D),F(n+1,D)


def points(H):
    lo, hi = sqrt_interval(F(5))
    a, b = (1+lo)/2,(1+hi)/2
    g, G = sqrt_interval(a)[0],sqrt_interval(b)[1]
    def place(s,t):
        require(s <= t)
        # Exact rationals certify the nearest thousandth of a screen unit.
        y = lambda v: round(450000 - 540000*(v-F(3,4)))
        require(y(s)==y(t) and round(s*10000)==round(t*10000))
        return y(s)/1000, f'{round(s*10000)/10000:.4f}'
    limits=[place(a*a/(hi*G**k),b*b/(lo*g**k)) for k in (0,1)]
    dots=[place(H[i//2]/G**i,H[i//2]/g**i)[0] for i in range(22)]
    return limits,dots


def draw():
    H = test()
    limits,dots = points(H)
    plate.head('3a','One count, two limiting values',
         'One block costs 2, 6, 10, … vertical steps. Each dot gives the count divided by its exponential trend.',
         'The even budgets converge to '+limits[0][1]+' and the odd budgets to '+limits[1][1]+
         '. Every even budget and the following odd budget have identical unscaled counts.')
    label(42,163,'NORMALIZED COUNT')
    for k,color,title in [(0,teal,'Even budget'),(1,gold,'Odd budget')]:
        x=610+k*182
        dot(x,158,5,color)
        text(x+13,164,title,16,color,600)
    for t in (8,9,10,11,12):
        y=450-54*(t-7.5)
        line(95,y,810,y)
        right(80,y+6,f'{t/10:.1f}',16,grey)
    for k,col in enumerate((teal,gold)):
        y,val=limits[k]
        line(93,y,815,y,col,1.3,'5 6')
        text(831,y+6,val,18,col,700)
        for i in range(k+2,len(dots),2):
            line(100+(i-2)*33,dots[i-2],100+i*33,dots[i],col,2)
    for i,y in enumerate(dots):
        x=100+33*i
        dot(x,y,5,(teal,gold)[i%2])
        if i%2==0:
            center(x,471,i,16,grey)
    text(831,471,'Budget',17,navy,600)
    plate.number = "03a"
    plate.finish('At budgets 6 and 7 both counts are 5. The extra step changes only the denominator.')
    plate.verify()
    print('PASS | 325 double inventories plus Fibonacci, 22 points, two limiting values',limits)


if __name__ == '__main__':
    draw()
