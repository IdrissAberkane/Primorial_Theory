"""Exact collision counts, projection mixtures, divisor energies and the census at 13."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd, isqrt, prod


def check(ok):
    if not ok:
        raise ValueError('CH22.C exact identity failed')


def primes(p):
    return [q for q in range(2, p+1) if all(q % k for k in range(2, isqrt(q)+1))]


def divisors(p):
    # For D | P, the second weight is phi(P) times the probability of D.
    out = [(1,1,1)]
    for q in primes(p):
        out = [(D*k,w*j,f*g) for D,w,f in out for k,j,g in ((1,q-2,1),(q,1,q-1))]
    P, _, U = out[-1]
    check(sum(w for _,w,_ in out) == U)
    check(sum(w*(P//D) for D,w,_ in out) == U*U)
    check(sum(w*D for D,w,_ in out) == U*(1 << len(primes(p))))
    return P, U, sorted(out)


def projection_sum(L, P, U, ds):
    return F(sum(w*(L%D)*(D-L%D)*(P//D) for D,w,_ in ds), L*P*U)


def placements():
    count = 0
    for p,rmax in ((3,8),(5,3)):
        P,U,ds = divisors(p)
        good = [int(gcd(a,P)==1) for a in range(P)]
        for L in range(1,rmax+1):
            target = projection_sum(L,P,U,ds)
            for A in combinations_with_replacement(range(P),L):
                direct = [sum(good[(a+x)%P] for x in A) for a in range(P)]
                v = F(sum(x*x for x in direct),L*U) - F(L*U,P)
                excess,balanced = 0,True
                for D,w,_ in ds:
                    if not w:
                        continue
                    counts = [0]*D
                    for a in A:
                        counts[a%D] += 1
                    m = L//D
                    excess += w*sum((x-m)*(x-m-1) for x in counts)
                    balanced &= max(counts)-min(counts)<=1
                check(v == target+F(excess,L*U) and (v==target)==balanced)
                count += 1
    return count


def spectrum():
    cases = periods = 0
    for p in (2,3,5,7,11,13,17,19):
        P,U,ds = divisors(p)
        lowers = {D:[e for e,w,f in ds if e<D and D%e==0] for D,w,f in ds}
        for L in sorted({*range(1,111), p*p-p,P-1,P,2*P-1,2*P+3,P//2}):
            energies = {}
            total = F()
            for D,w,f in ds:
                a = L%D
                # Recover the exact conductor sums by downward subtraction.
                energies[D] = a*(D-a) - sum(energies[e] for e in lowers[D])
                check(energies[D]>=0)
                total += F(energies[D],f*f)
            v = projection_sum(L,P,U,ds)
            check(v == total*F(U,L*P) and 0<=v<=1)
            r = min(L%P,P-L%P)
            check(v*L == (r*projection_sum(r,P,U,ds) if r else 0))
            if p==5 and L==4:
                check(v == F(37,120))
            if p==13 and L==156:
                check(v == F(21145,432432))
                check(F(sum(w for D,w,_ in ds if D>L),U)==F(187,2880))
            cases += 1
    for p in primes(47):
        P,U,ds = divisors(p)
        check(projection_sum(P//2,P,U,ds)==F(len(ds)//2,P))
        periods += 1
    return cases,periods


def convolution(N):
    ps = primes(N)
    h = [F() for _ in range(N+1)]
    f = [F() for _ in range(N+1)]
    h[1]=f[1]=F(1)
    for q in ps:
        for i in range(N//q,0,-1):
            if q==2:
                h[q*i] = -h[i]/2
            else:
                h[q*i] = 2*h[i]/(q*(q-2))
                if q*q*i<=N:
                    h[q*q*i] = -h[i]/(q*(q-2))
                f[q*i] = f[i]/(q-2)
    result = [F() for _ in range(N+1)]
    for d in range(1,N+1):
        for r in range(1,N//d+1):
            result[d*r] += h[d]/r
    check(result==f)
    return N


def census():
    P,U,ds = divisors(13)
    L = 156
    good = [int(gcd(a,P)==1) for a in range(P)]
    c = sum(good[:L])
    counts = Counter()
    for a in range(P):
        counts[c] += 1
        if a==14:
            check(c==33)
        c += good[(a+L)%P]-good[a]
    mean = F(sum(x*n for x,n in counts.items()),P)
    var = F(sum(x*x*n for x,n in counts.items()),P)-mean**2
    check(counts == dict(zip(range(26,34),(28,420,3032,7744,9208,6704,2546,348))))
    check(mean==F(2304,77) and var==F(338320,231231))
    check(var==mean*projection_sum(L,P,U,ds))
    return P


if __name__ == '__main__':
    A=placements()
    B,C=spectrum()
    D=convolution(1024)
    E=census()
    print(f'CH22.C: {A} multisets, {B} spectral comparisons, {C} half periods, '
          f'{D} convolution coefficients, {E} translated counts')
