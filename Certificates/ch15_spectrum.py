"""Exact checks for Chapter 15, equations 25-32. No external packages."""
from fractions import Fraction as F
from itertools import product, permutations, combinations_with_replacement
from math import gcd, prod
from collections import Counter


def check(ok):
    if not ok:
        raise ValueError('spectral survival identity failed')


def vectors(total, n):
    if n == 1:
        yield (total,)
    else:
        for t in range(total+1):
            for rest in vectors(total-t,n-1):
                yield (t,)+rest


def tv(v):
    q, n = len(v), sum(v)
    return F(sum(abs(q*x-n) for x in v), 2*n*q)


def es(v):
    q, n = len(v), sum(v)
    return F(q*sum(x*x for x in v), n*n) - 1


def sums(v):
    s = 0
    for i in sorted(v,reverse=True):
        s += i
        yield s


def balanced(m,q):
    k,r = divmod(m,q)
    return (k+1,)*r + (k,)*(q-r)


def pooling():
    n=0
    for q in range(2,7):
        for v in vectors(6,q):
            for shift in range(q):
                images = [v, v[shift:]+v[:shift], tuple(reversed(v))]
                w = tuple(map(sum,zip(*images)))
                loss = sum(sum((a-b)**2 for a,b in zip(u,z))
                           for i,u in enumerate(images) for z in images[:i])
                check(es(v)-es(w)==F(q*loss,9*36))
                n+=1
    check(es((1,0,0,0,0,0))==5 and es((1,0,0,1,0,0))==2)
    return n


def radices():
    n = 0
    for Q in range(2,50):
        for ms in product(range(2,6),repeat=3):
            if gcd(Q,prod(ms))!=1:
                continue
            for x0 in [0,Q-1]:
                labels = [x0]
                M=1
                for m in ms:
                    M *= m
                    labels = [(m*x+z)%Q for x in labels for z in range(m)]
                    check(labels==[(M*x0+j)%Q for j in range(M)])
                    for q in range(2,Q+1):
                        if Q%q==0:
                            a=Counter(x%q for x in labels)
                            count=tuple(a[i] for i in range(q))
                            check(tuple(sorted(count,reverse=True))==balanced(M,q))
                            r=M%q
                            check(tv(count)==F(r*(q-r),q*M))
                            check(es(count)==F(r*(q-r),M*M))
                            n+=1
    check(tv(balanced(9,7))==F(10,63) and tv(balanced(9,5))==F(4,45))
    return n


def minimax():
    trials=0
    for q in range(2,9):
        for m in range(1,11):
            a=balanced(m,q)
            b=list(sums(a))
            best_score=prod(x**x for x in a)
            for v in vectors(m,q):
                # This integer product orders negentropies at a fixed total.
                check(best_score<=prod(x**x for x in v))
                check(all(x>=y for x,y in zip(sums(v),b)))
                check(tv(v)>=tv(a) and es(v)>=es(a))
                trials+=1
    return trials


def permutations_test():
    n=flat=0
    for q in range(2,5):
        for m in range(1,5):
            k,r=divmod(m,q)
            for ps in combinations_with_replacement(permutations(range(q)),m):
                columns = [tuple(row.count(i) for i in range(q)) for row in zip(*ps)]
                small = F(r*(q-r), m*m*(q-1))
                check(all(es(v)>=small*(q-1) for v in columns))
                # Test every entry of the Gram matrix against the desired one.
                gram=True
                support=[{i for i,y in enumerate(c) if y>k} for c in columns]
                exact=all(tuple(sorted(c,reverse=True))==balanced(m,q) for c in columns)
                for i,c in enumerate(columns):
                    for j,u in enumerate(columns[:i]):
                        gram &= sum((x-y)**2 for x,y in zip(c,u))==2*m*m*small
                        exact &= (q-1)*len(support[i]&support[j])==r*(r-1)
                check(exact==gram)
                flat+=int(exact)
                n+=1
    return n,flat


def squares():
    n=0
    for q in range(3,350,4):
        if any(q%p==0 for p in range(2,q) if p*p<=q):
            continue
        shifts = {x*x%q for x in range(1,q)}
        h = Counter((x-y)%q for x in shifts for y in shifts)
        check(h[0]==(q-1)//2 and all(h[i]==(q-3)//4 for i in range(1,q)))
        v=[1+x*x%19 for x in range(q)]
        for t in range(1,4):
            w=[sum(v[(i-z)%q] for z in shifts) for i in range(q)]
            check(es(w)==es(v)*F(q+1,(q-1)**2))
            v=w
        n+=1
    return n


def tilt():
    # 9 words have weights in units of 1/180.
    c=[25 if z%7<2 else 16 for z in range(9)]
    w=[sum(c[i::7]) for i in range(7)]
    check(sum(w)==180 and w==[50,50,16,16,16,16,16])
    check(tv(w)==F(17,63))
    # exp(180 D) = (5/4)^20 exactly.
    check(prod(F(a*9,180)**a for a in c)==F(5,4)**20)
    other=max(F(y,9)-F(x+1,7) for x,y in enumerate(sums(balanced(9,7))) if x!=1)
    check(other==F(8,63) and F(1,72)<F(1,8)**2 and other+F(1,8)<tv(w))


if __name__=='__main__':
    tilt()
    print('CH15 spectrum OK | pooled laws, radix projections, histograms, permutation families (total, flat), prime cycles',
          pooling(),radices(),minimax(),permutations_test(),squares())
