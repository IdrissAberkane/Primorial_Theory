"""Finite tests for the two entropy chapters. All comparisons use exact arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial
from ch10_occupancy import chronological


def check(ok):
    if not ok:
        raise ArithmeticError('Normalization or tail bound mismatch')


def observations():
    # The second draw is used only when the first is one.
    pairs = list(product(range(2),repeat=2))
    check(Counter(a and b for a,b in pairs) == {0:3,1:1})
    check(all(Counter(t[i] for t in pairs)=={0:2,1:2} for i in [0,1]))
    # Directly enumerate the reduced box K=B=2.
    box = []
    def walk(x,k,v):
        box.append((x,k,v))
        if v<2:
            walk(4*x+1,k,v+1)
        if k<2 and x!=1 and x%3:
            walk(((2 if x%3==2 else 4)*x-1)//3,k+1,v)
    walk(1,0,0)
    check(sorted(x for x,_,_ in box)==[1,3,5,13,17,21])
    check(Counter(v for _,_,v in box)=={0:1,1:2,2:3})
    for z in [F(1), F(2,3), F(1,2), F(1,3)]:
        total=sum(z**v for x,k,v in box)
        check(total==1+2*z+3*z*z and (1/total==F(1,2))==(z==F(1,3)))
    for k in range(1,10):
        for root in [-1,1]:
            data=chronological(root,k)
            for r in range(1,k+1):
                m=3**r
                heights=Counter(y%m for j,_,y in data if j==0 or j>k-r)
                check(sum(heights.values())==m)
                cost=sum(n*n for n in heights.values())-m
                bound=3*m-(9 if k%2 else 7)
                check(cost<=bound and (r!=1 or cost==bound))


def logarithm(x):
    w=F(x-1,x+1)
    lo=2*sum(w**(2*n+1)/(2*n+1) for n in range(20))
    return lo,lo+2*w**41/(41*(1-w*w))


def exponential(x):
    check(0<x<22)
    lo=sum(x**j/factorial(j) for j in range(21))
    return lo,lo+x**21/(factorial(21)*(1-x/22))


def moments(z,h):
    tail=z**h/(1-z)
    t=z/(1-z)
    return tail, tail*(h+t), tail*(h*h+2*h*t+t+2*t*t)


def tails():
    a,L,r,u,c=map(F,['0.6309298','1.2618596','0.5375003','0.3738181','1.6355728'])
    l2,h2=logarithm(2)
    l3,h3=logarithm(3)
    lower,upper=l2/h3,h2/l3
    s=F(9,8)
    check(upper<a and 2*a==L and exponential(s*upper*h2)[1]<c)
    check(1/exponential(2*s*lower**2*l2)[0]<r)
    check(1/exponential(2*s*lower*l2)[0]<u)
    def G(h,b):
        d0,d1,d2=moments(r,h)
        e0,e1,_=moments(u,b)
        return c*L*((d1+d0)*(a*e0+L*e1)+L**2*(d2+2*d1+d0)*e0)
    check(G(111,0)+G(0,91)<F('1.729e-25'))
    check(L*sum(moments(u,364)[:2])<F('2.1e-153'))


if __name__ == '__main__':
    observations()
    tails()
    print('Adaptive bit, six addresses, 90 signed layers and both historical omission estimates passed.')
