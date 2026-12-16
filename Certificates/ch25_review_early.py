"""Independent finite checks for Chapter 25 I–III, using only integers and rational numbers."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH25 early review")


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x)+1))


def primes(z):
    return [q for q in range(2, z+1) if prime(q)]


def scans():
    """Circular gaps, recurrences and local restrictions, including multiple periods."""
    twin = lambda x: gcd(x*(x+2), 210) == 1
    sophie = lambda x: gcd(x*(2*x+1), 210) == 1
    passes = [x for x in range(210) if twin(x)]
    check(len(passes) == 15)
    gaps = [b-a for a, b in zip(passes, passes[1:]+[passes[0]+210])]
    check(all(sophie(x) == twin(109*x) for x in range(210)))
    counts = [0]*210
    for h in range(1, 422):
        counts = [c+twin(x+h-1) for x, c in enumerate(counts)]
        check(counts.count(0) == sum(max(g-h, 0) for g in gaps))
        check(sum(counts) == 15*h)
        if h in (1, 6, 12, 18, 40):
            check(counts.count(0) == {1:195, 6:120, 12:48, 18:24, 40:0}[h])
        if 13 <= h <= 17:
            for a, f in ((8, twin), (6, sophie)):
                observed = Counter(sum(f(x+j) for j in range(h)) for x in range(210))
                two = 3*(h-6)+a*(h-12)
                check(observed == {0:210-15*h+two, 1:15*h-2*two, 2:two})
    return sorted(gaps)


def squares():
    """Test (11), (12) and the variance cancellation in (13a) on divisor cubes."""
    primes4 = (2, 3, 5, 7)
    masks = tuple(product((0, 1), repeat=4))
    jumps = [F(1, 3), F(1, 2), F(3, 4), F(1)]
    checked = 0
    for menu in product((1,), (1, 2), (1, 2, 3, 4), (1, 2, 3, 4)):
        p = [F(a, b) for a, b in zip(menu, primes4)]
        V = prod(1-a for a in p)
        mass = {x:prod(a if b else 1-a for a,b in zip(p,x)) for x in masks}
        def mean(h):
            return sum(mass[x]*h[x] for x in masks)
        for t in (F(1), F(3, 2), F(2), F(3)):
            h = {x:max(0,t-sum(a*b for a,b in zip(jumps,x))) for x in masks}
            W = {}
            for x in masks:
                local = [-1 if b else a/(1-a) for a,b in zip(p,x)]
                W[x] = sum(h[y]*prod(a for a,b in zip(local,y) if b) for y in masks)
            W2 = {x:W[x]**2 for x in masks}
            Wplus = W[(0,)*4]
            check(V*Wplus == mean(h))
            check(V*mean(W2) == mean({x:h[x]**2 for x in masks}))
            loss = mean({x:(1-sum(x))*W2[x] for x in masks})
            check(loss <= V*Wplus**2)
            correction = F(0)
            for i, a in enumerate(p):
                def diff(x):
                    cut = x[:i] + (0,) + x[i+1:]
                    hit = x[:i] + (1,) + x[i+1:]
                    return h[cut]-h[hit]
                B = {x:diff(x) for x in masks}
                B2 = mean({x:B[x]**2 for x in masks})
                check(V*mean({x:x[i]*W2[x] for x in masks}) == a*(1-a)*B2)
                check(B2-mean(B)**2 <= jumps[i]**2/4)
                correction += a*(1-a)*(B2-mean(B)**2)
            check(V*loss >= mean(h)**2-correction)
            if menu == (1,2,2,2) and t == 2:
                check((Wplus,mean(W2),loss/Wplus**2) ==
                      (F(199,15),F(87,5),F(156265,2217656)))
            checked += 1
    check(1-F(2,8)/(F(10,3)-2)**2 == F(55,64))
    # Rational margins for the weights in (76a) at t=4/5 and delta=3/8.
    check(F(11,4)**5 < F(64,5)**2 and (2*F(4,5)+1)*F(3,8) < 1)
    return checked


def pairs():
    """Group prime pairs by sum. Compare with the determinant and product formulas."""
    ps = primes(2000)
    core = edge = 0
    for i, q in enumerate(ps):
        for r in ps[i:]:
            if q+r > 2000:
                break
            if (q+r) % 2:
                continue
            if q > 1+isqrt(q+r-1):
                core += 1
            else:
                edge += 1
    check((core+edge,core) == (26551,23942))
    total = F(0)
    for b in range(2,1001):
        z = isqrt(2*b-1)+1
        total += (b-z)*prod(1-F(len({b%q,-b%q}),q) for q in primes(z))
    check(round(100*total) == 2156046)
    for z in range(2,12):
        qs = primes(z)
        P = prod(qs)
        densities = [prod(1-F(len({b%q,-b%q}),q) for q in qs) for b in range(P)]
        check(sum(densities)/P == 2*prod(1-F(1,q) for q in qs)**2)
        check(sum(a*a for a in densities)/P ==
              prod(1-F(min(q-1,2),q) for q in qs)**2 *
              prod(1+(F(q-1,q-2)**2-1)/q for q in qs if q>2))
    check(F(3,8)**2/(F(7,24)/2)==F(27,28))
    hist = Counter(sum(gcd(n+i,2310)==1 for i in range(1,6))
                   for n in range(2310) if gcd(n*(n+6),2310)==1)
    check(hist == {0:142,1:128})
    check([k for k in range(1,5) if all(prime(73+2310*k+i)==(i in (0,6))
                                         for i in range(7))]==[1])
    return core+edge


def lower_at_43():
    """Count all assignments certified by pruned prefixes, with root multiplicities."""
    qs = primes(43)
    P = prod(qs)
    sites = range(1,87)
    def remaining(x):
        return [j for j in sites if all((x+j)%q for q in qs)]
    check(not remaining(5646521354328799))
    check(remaining(1114142713427317**2)==[54,58])
    check(len(remaining(43**2))==12)
    masks = [Counter(sum(1<<(j-1) for j in sites if (x*x+j)%q==0)
                     for x in range(q)) for q in qs]
    sizes = Counter()
    def descend(i, left):
        sizes[i]+=1
        bound = sum(max(bin(left & option).count('1') for option in row) for row in masks[i:])
        if bin(left).count('1')-bound >= 2:
            return prod(qs[i:])
        check(i < len(qs))
        return sum(multiplicity*descend(i+1,left & ~cover)
                   for cover,multiplicity in masks[i].items())
    check(descend(0,(1<<86)-1)==P==13082761331670030)
    check([sizes[i] for i in range(10)]==[1,2,4,12,36,66,70,9,10,0])
    return P


def polynomials():
    check([q for q in primes(20) if any((n*n+1)%q==0 for n in range(q))]==[2,5,13,17])
    hist = Counter(sum(gcd(n*n+1,2210)==1 for n in range(u,u+10)) for u in range(2210))
    check(hist=={0:4,1:246,2:1176,3:784})
    check([n for n in range(10,20) if prime(2*n**3+3)]==[10,13,17,19])
    check([sum(prime(n*n+1) for n in range(h,2*h)) for h in (10,20,40,80,160,320)]
          ==[3,4,5,13,22,28])
    for m in range(1,14):
        P = prod(primes(m))
        raw = [sum(gcd(n+j,P)==1 for j in range(1,2*m+1)) for n in range(P)]
        roots = [raw[n*n%P] for n in range(P)]
        check(sum(roots)==sum(prod(sum((x*x+j)%q != 0 for x in range(q))
                                  for q in primes(m)) for j in range(1,2*m+1)))
        if m==7:
            check(Counter(raw)=={2:36,3:104,4:62,5:8})
            check(Counter(roots)=={2:62,3:80,4:52,5:16})
    return sum(hist.values())


if __name__ == '__main__':
    print("Gaps",scans())
    print("Sieve squares",squares())
    print("Goldbach partitions",pairs())
    print("Root addresses certified at 43",lower_at_43())
    print("Quadratic phases at 20",polynomials())
