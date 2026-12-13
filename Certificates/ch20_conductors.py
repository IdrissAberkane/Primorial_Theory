"""Integer support energies and independent character counts in the Legendre window."""
from fractions import Fraction as F
from math import gcd, isqrt, prod


def require(test):
    if not test:
        raise ArithmeticError('conductor check failed')


def primes(n):
    return [q for q in range(2,n+1) if all(q%r for r in range(2,isqrt(q)+1))]


def law(p):
    qs=primes(p)
    P=prod(qs)
    L=p*(p-1)
    phi={1:1}
    for q in qs:
        phi.update({q*d:(q-1)*v for d,v in list(phi.items())})
    # a[d] is L^2 times the energy of the exact conductor d.
    a={d:L*L+L%d*(d-L%d) for d in phi}
    for q in qs:
        for d in phi:
            if d%q==0:
                a[d]-=a[d//q]
    return qs,P,L,phi,a


def distance(num,den,phi,P):
    return F(sum(abs(P*v-den*phi[d]) for d,v in num.items()),2*P*den)


def direct(d,L,qs):
    # The Ramanujan sum at difference h factors over the prime coordinates.
    factors=[q for q in qs if d%q==0]
    def c(h):
        return prod(q-1 if h%q==0 else -1 for q in factors)
    mag=L*c(0)+2*sum((L-h)*c(h) for h in range(1,L))
    return mag


def run():
    totals=direct_tests=boxes=absolute_pairs=0
    for p in range(2,44):
        qs,P,L,phi,a=law(p)
        n=len(qs)
        require(len(a)==2**n and sum(phi.values())==P)
        require(a[1]==L**2)
        for d,v in a.items():
            totals+=1
            require(v>=0)
            if d>1:
                require(v<=d*L)
                require((v==0)==(L%d==0))
            if p<=19:
                direct_tests+=1
                require(v==direct(d,L,qs))
            factors=[q for q in qs if d%q==0]
            require(abs(v-L*phi[d])<=L*(L-1)*2**len(factors))
            if d>30*L:
                g=gcd(30,d)
                require(v*prod(q for q in [2,3,5] if g%q==0)
                        <=L*d*prod(q-1 for q in [2,3,5] if g%q==0))
            if p<=16:
                # Match the exact scaled coefficient law of a random character.
                require(phi[d]==sum(P//gcd(P,j)==d for j in range(P)))
        if P<=L:
            continue
        require(sum(a.values())==L*P)
        err=distance(a,L*P,phi,P)
        exc={**a,1:0}
        other=distance(exc,L*(P-L),phi,P)
        require(abs(other-err)<=F(L,P))
        require(err<=F(2**n*L*L,2*P))
        for q in qs:
            for r in qs:
                d=q*r
                if q>=r or not L<2*d<2*L:
                    continue
                absolute_pairs+=1
                require(err>=F(2**n*d*(L-d),4*L*P))
                # Independent of the states of the other prime axes.
                if p<=31:
                    for m in phi:
                        if gcd(d,m)!=1:
                            continue
                        def excess(k):
                            return (-1)**sum(k%t==0 for t in qs)*(a[k]-L*phi[k])
                        require(excess(m*d)-excess(m*r)-excess(m*q)+excess(m)==2*d*(L-d))
                        boxes+=1
        if p==13:
            require((P,L,a[143],a[390],a[P])==(30030,156,1672,28660,944498))
            require(max((F(v,L*phi[d]),d) for d,v in a.items() if d>1)==(F(7165,3744),390))
            require(err==F(89717,1171170))
            require(F(sum(v for d,v in exc.items() if P//d<=p),L*(P-L))==F(416906,582543))
            require(F(exc[P],L*(P-L))==F(472249,2330172))
            require(F(sum(phi[d] for d in phi if P//d<=p),P)==F(48,65))
    # Verify the local Euler factors used for the product threshold.
    N=2048
    u=[F(1) for _ in range(N+1)]
    h=u.copy()
    for q in primes(N):
        for m in range(q,N+1,q):
            u[m]*=F(1,q-1) if m%(q*q) else 0
            h[m]*=(F(1,q*(q-1)) if m%(q*q) else
                   -F(1,q*(q-1)) if m%(q**3) else 0)
    conv=[F(0)]*(N+1)
    for d in range(1,N+1):
        for i in range(1,1+N//d):
            conv[d*i]+=h[d]/i
    require(conv[1:]==u[1:])
    print(f'PASS CH20 conductors | {totals} exact sectors, {direct_tests} difference sums, '
          f'{boxes} mixed boxes, {absolute_pairs} lower bounds, {N} Euler coefficients')


if __name__=='__main__':
    run()
