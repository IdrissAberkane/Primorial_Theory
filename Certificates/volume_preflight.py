"""Finite design checks for Session 026. This file does not register a theorem."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def primes(z):
    return [q for q in range(2, z+1) if prime(q)]


def phase_tests():
    # A single common shift. Check the mean, the conductor bound and the
    # one-sided second-moment bound by exact enumeration on small wheels.
    cases = 0
    for z in [3, 5, 7, 11]:
        Q = primes(z)
        P = prod(Q)
        for t in (lambda q: {0}, lambda q: {0, -2 % q},
                  lambda q: {0} if q == 2 else {0, -pow(2, -1, q) % q},
                  lambda q: {35 % q, -35 % q},
                  lambda q: {r for r in range(q) if (r*r+1) % q == 0}):
            menu = {q:t(q) for q in Q}
            rho = prod(F(q-len(T),q) for q,T in menu.items())
            coeff = prod(1 + F(q*len(T)**2,(q-len(T))**2)
                         for q,T in menu.items()) - 1
            full = [int(all(i%q not in T for q,T in menu.items())) for i in range(P)]
            assert sum(full) == P*rho
            prefix = [0]
            for f in full*3:
                prefix.append(prefix[-1]+f)
            for H in (1, 2, z, z*z-z, P-1, P, P+3):
                counts = [prefix[a+H]-prefix[a] for a in range(P)]
                mean = H*rho
                assert sum(counts) == mean*P
                var = F(sum(s*s for s in counts),P) - mean**2
                assert var <= mean**2*coeff/H
                assert F(counts.count(0),P) <= var/(var+mean**2)
                if all(len(T)==1 for T in menu.values()):
                    assert var <= mean
                cases += 1
    print('Common translations | exact means, variance and void bounds', cases)


def core_tests():
    # Never discard a prime simply because it equals a sieving prime.
    trials = 0
    for z in range(4,51):
        Q = primes(z)
        for h,forms in [(z*z-2,lambda x:(x,x+2)),
                        ((z*z-1)//2,lambda x:(x,2*x+1))]:
            for n in range(z+1,h+1):
                pair = forms(n)
                assert all(prime(v) for v in pair) == all(prod(pair)%q for q in Q)
                trials += 1
        for n in range(z*z+1,(z+1)**2):
            assert prime(n) == all(n%q for q in Q)
            trials += 1
    for b in range(2,401):
        z = isqrt(2*b-1)+1
        Q = primes(z)
        core = {d for d in range(b-z) if all((d-b)%q and (d+b)%q for q in Q)}
        edge = {b-q for q in Q if q<=b and prime(2*b-q)}
        truth = {d for d in range(b-1) if prime(b-d) and prime(b+d)}
        assert not core & edge and core | edge == truth
        trials += b-1
    # n^2+1 on [H,2H) lies strictly above 2H throughout.
    for H in range(3,81):
        Q = primes(2*H)
        for n in range(H,2*H):
            assert prime(n*n+1) == all((n*n+1)%q for q in Q)
            trials += 1
    print('Core and boundary | affine pairs, square gaps, Goldbach, quadratic', trials)


def lanes():
    # Gap 6, W=17#/(13*17). The interior 1,3,5 is even.
    # Choose residues so 5 divides n+2 and 7 divides n+4.
    W = prod(primes(17))//(13*17)
    assert W==2310
    c = next(i for i in range(W) if gcd(i*(i+6),W)==1
             and (i+2)%5==0 and (i+4)%7==0)
    hits = 0
    for t in range(1,101):
        n = c+W*t
        assert gcd(n*(n+6),W)==1
        assert all(gcd(n+i,W)>1 and not prime(n+i) for i in range(1,6))
        hits += int(prime(n) and prime(n+6))
    print('Polignac | gap, step, offset, trials, consecutive pairs', 6,W,c,100,hits)


def exponent_tests():
    cover = [(3,2,0),(5,4,1),(7,3,1),(13,12,11),(19,18,15),
             (37,36,27),(73,9,3)]
    period = lcm(*(m for q,m,r in cover))
    assert period==36
    for q,m,r in cover:
        assert prime(q) and pow(2,m,q)==1 and (78557*pow(2,r,q)+1)%q==0
    assert all(any(n%m==r for q,m,r in cover) for n in range(period))
    rows = 0
    for n in range(1,11):
        z = 2**n
        Q = primes(z)[1:]
        for j in range(z//2):
            N = (2*j+1)*z+1
            assert z<N<z*z and prime(N)==all(N%q for q in Q)
            rows += 1
    lattice = 0
    for j in range(2,10):
        X = 2**j
        pairs = [(a,b) for a,b in product(range(1,2*j+1),repeat=2)
                 if X<2**a*3**b<X*X]
        assert len({2**a*3**b for a,b in pairs})==len(pairs)
        Q = primes(X)
        for a,b in pairs:
            N = 2**a*3**b+1
            g = gcd(a,b)
            if g&(g-1):  # An odd divisor larger than one
                assert not prime(N)
            assert prime(N)==all(N%q for q in Q if q>3)
            lattice += 1
    print('Powers | cover period, Proth candidates, Pierpont candidates',period,rows,lattice)


def shift_tests():
    # One common additive phase across each Pierpont region, keeping 2 and 3 fixed.
    for X in (7, 11, 13, 16):
        Q = primes(X)[2:]
        P = prod(Q)
        values = [2**a*3**b+1 for a,b in product(range(1,2*X.bit_length()+1),repeat=2)
                  if X<2**a*3**b<X*X]
        counts = [sum(gcd(v+6*t,P)==1 for v in values) for t in range(P)]
        assert sum(counts) == len(values)*prod(q-1 for q in Q)
        assert sum(s*s for s in counts) == sum(
            prod(q-len({v%q,w%q}) for q in Q) for v,w in product(values,repeat=2))
    # Restricted Fibonacci trials with one prime appearing on both lists.
    f = [0,1]
    while len(f)<=43:
        f.append(sum(f[-2:]))
    indices, options = [29,43], [(59,173),(173,257)]
    P = 59*173*257
    assert all(q*q<=f[p] and prime(q) and q%(2*p) in (1,2*p-1)
               for p,T in zip(indices, options) for q in T)
    def phases(p,q):
        return set(range((-f[p]*pow(2*p,-1,q))%q,P,q))
    events = [[phases(p,q) for q in T] for p,T in zip(indices, options)]
    hits = set()
    for i,j in product(range(2),repeat=2):
        a,b = options[0][i],options[1][j]
        if a!=b:
            pair = events[0][i] & events[1][j]
            assert len(pair)*a*b==P
            hits.update(pair)
    assert F(len(hits),P) <= prod(sum(F(1,q) for q in T) for T in options)
    print('Shared phases | four Pierpont moment pairs, Fibonacci period and hits',P,len(hits))


def factor_tests():
    fib = [0,1]
    while len(fib)<=31:
        fib.append(sum(fib[-2:]))
    for family in ('Mersenne','Fibonacci'):
        comps = []
        addresses = []
        for p in primes(31):
            if p<=5:
                continue
            N = (1<<p)-1 if family=='Mersenne' else fib[p]
            assert all(gcd(N,T)==1 for T in addresses)
            addresses.append(N)
            qs = [q for q in primes(isqrt(N)) if N%q==0]
            assert bool(qs) == (not prime(N))
            assert all(q%(2*p) in ({1} if family=='Mersenne' else {1,2*p-1})
                       for q in qs)
            if qs:
                comps.append((p,qs[0]))
        assert len({q for p,q in comps})==len(comps)
        print(family,'| composite indices and first witnesses',comps)


def cubes():
    def histogram(q):
        return Counter((x**3+y**3+z**3)%q for x,y,z in product(range(q),repeat=3))
    assert set(histogram(9)) == set(range(9))-{4,5}
    # Independent exhaustive pair counts. h and -h are both retained.
    cases = 0
    for q in [5,7,11,13,17,19]:
        surfaces = [[] for _ in range(q)]
        for x,y,z in product(range(q),repeat=3):
            surfaces[(x**3+y**3+z**3)%q].append((x,y,z))
        for pts in surfaces:
            assert (len(pts)-q*q)**2 <= 64*q**3
            if q%3==2:
                assert len(pts)==q*q
            c = Counter(((x-a)%q,(y-b)%q,(z-d)%q)
                        for x,y,z in pts for a,b,d in pts)
            assert c.pop((0,0,0))==len(pts)
            assert max(c.values(),default=0)<=12*q
            cases += q**3-1
    print('Cubes | mod 9 and all translated surface intersections', cases)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use ordinary Python with assertions enabled.')
    phase_tests()
    core_tests()
    lanes()
    exponent_tests()
    factor_tests()
    shift_tests()
    cubes()
