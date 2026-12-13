"""Midpoint overlaps, direct Walsh counts and conductor resolution in Chapter 20."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod


def require(test):
    if not test:
        raise ArithmeticError('Legendre mirror comparison failed')


def divisors(p):
    primes = [q for q in range(3, p+1, 2)
              if all(q % h for h in range(2, isqrt(q)+1))]
    ds = [1]
    for q in primes:
        ds += [q*d for d in ds]
    return primes, ds


def overlap(p, N, d):
    visits = Counter(y % N for y in range(p+1, p*p+1))
    R = N//d
    e = R*pow(R, -1, d)
    c = p*p+p+1
    return sum(a*visits[(x+(c-2*x)*e) % N] for x, a in visits.items())


def rounded(L, d):
    return 2*((L+d)//(2*d))


def fwht(v):
    """The unnormalized Walsh transform."""
    out = list(v)
    i = 1
    while i < len(out):
        for j in range(0, len(out), 2*i):
            for h in range(j, j+i):
                a, b = out[h], out[h+i]
                out[h], out[h+i] = a+b, a-b
        i *= 2
    return out


def parity(p):
    primes, ds = divisors(p)
    L = p*(p-1)
    K = [rounded(L, d) for d in ds]
    real = [F(a, L*len(ds)) for a in fwht(K)]
    model = [prod(F(q+1 if d % q else q-1, 2*q) for q in primes) for d in ds]
    return ds, K, real, model


def tv(a, b):
    return sum(abs(x-y) for x, y in zip(a, b))/2


def joint(p):
    primes, ds = divisors(p)
    P = 2*ds[-1]
    L = p*(p-1)
    require(P >= L*L)
    _, K, real, model = parity(p)
    even = len(ds)
    moments = {}
    terms = {}
    budget = F(0)
    for i, b in enumerate(ds):
        N = P//b
        hit_by_mask = {j: overlap(p,N,ds[j]) for j in range(even) if not j & i}
        hits = [hit_by_mask[j & ~i] for j in range(even)]
        if N >= L*L:
            require(hits == [K[j & ~i] for j in range(even)])
            budget += F(2**i.bit_count(), b*isqrt(2*L))
        else:
            budget += 2**i.bit_count()*(F(1,b)+F(L,2*P))
        moments[i] = [F(x, even*b*L) for x in fwht(hits)]
        require(all(x >= 0 for x in moments[i]))
        require(sum(moments[i]) == F(sum(x*x for x in Counter(y % N for y in range(p+1,p*p+1)).values()), b*L))
        if N >= L:
            require(sum(moments[i]) == F(1,b))
    require(moments[0] == real)
    terms = {i:list(row) for i,row in moments.items()}
    for bit in (1 << z for z in range(len(primes))):
        for i in range(even):
            if not i & bit:
                terms[i] = [x-y for x,y in zip(terms[i], terms[i | bit])]
    total = F(0)
    for i, b in enumerate(ds):
        for j in range(even):
            mass = terms[i][j]
            require(mass >= 0 and not (i & j and mass))
            if i & j:
                model_mass = F(0)
            else:
                model_mass = prod(F(1,q) if b % q == 0 else F(q-1,2*q) for q in primes)
            total += abs(mass-model_mass)
    require([sum(row[j] for row in terms.values()) for j in range(even)] == real)
    require(tv(real,model) <= total/2 <= budget)
    require(terms[even-1][0] == F(L, P))  # constant character
    require(sum(v for row in terms.values() for j,v in enumerate(row) if j.bit_count()%2) == F(1,2))
    if p == 13:
        require(sum(x for j,x in enumerate(moments[1]) if j & 2) == F(31,234))
    return total/2, even**2


def main():
    pairs = trials = laws = joint_terms = 0
    for p in (13, 17, 18, 19, 21, 22, 23, 24, 29, 31):
        ds, K, r, s = parity(p)
        L = p*(p-1)
        P = 2*ds[-1]
        require(P >= L**2 and sum(r) == sum(s) == 1)
        require(all(x >= 0 for x in r))
        for d, k in zip(ds, K):
            require(k == overlap(p,P,d) == overlap(p,P,P//d))
            require(k == sum((2*y-p*p-p-1) % d == 0 for y in range(p+1,p*p+1)))
            require((k == 0) == (L <= d))
            require(abs(k*d-L) <= d)
            pairs += 1
        for j in range(1,L//2+2):
            require(sum(k >= 2*j for k in K) == sum((2*j-1)*d < L for d in ds))
            trials += 1
        sq = sum((F(k,L)-F(1,d))**2 for d,k in zip(ds,K))
        require(sq == len(ds)*sum((a-b)**2 for a,b in zip(r,s)))
        require(4*tv(r,s)**2 <= sq <= F(2,L))
        laws += 1
        if p == 13:
            require(sum(K) == 330 and sum(k>0 for k in K) == 17)
            require(sum(k>=4 for k in K) == 11)
            require((r[0],s[0],tv(r,s)) == (F(55,832),F(48,715),F(7003,960960)))
        if p in (13,17,19):
            gap, size = joint(p)
            print('p',p,'joint TV',gap)
            joint_terms += size
    print('PASS |', pairs, 'complementary mirror pairs,', trials, 'tails,',
          laws, 'Walsh laws,', joint_terms, 'joint cells')


if __name__ == '__main__':
    main()
