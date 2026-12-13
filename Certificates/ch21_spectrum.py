"""Finite checks for exact supports in a translated progression, CH21 Part B."""
from fractions import Fraction as F
from math import gcd, prod
from ch20_conductors import primes


def require(test):
    if not test:
        raise ArithmeticError('short-window spectrum check failed')


def arithmetic(p):
    qs=primes(p)
    phi={1:1}
    for q in qs:
        phi.update({q*d:(q-1)*v for d,v in list(phi.items())})
    return qs, prod(qs), phi


def energy(qs,phi,L):
    # U[D] is the sum of squared UNnormalized character sums.
    u={d:L%d*(d-L%d) for d in phi}
    for q in qs:
        for d in phi:
            if d%q==0:
                u[d]-=u[d//q]
    return u


def winners(phi,u,M):
    best=F(-1)
    ds=set()
    for d,v in phi.items():
        if d==1 or M%d:
            continue
        a=F(u[d],v)
        if a>best:
            best,ds=a,{d}
        elif a==best:
            ds.add(d)
    return max(best,0), ds


def swap(qs,k):
    # Monotone path from the first k to the last k primes.
    n=len(qs)
    a=list(range(k))
    yield prod(qs[j] for j in a)
    for i in reversed(range(k)):
        for t in range(i+1,i+1+n-k):
            a[i]=t
            yield prod(qs[j] for j in a)


def check():
    lifts=tails=sixths=swaps=central=0
    for p in (2,3,5,7):
        qs,P,phi=arithmetic(p)
        for L in range(1,P+3):
            u=energy(qs,phi,L)
            require(sum(u.values())==L%P*(P-L%P))
            for M in phi:
                j=L%M
                r=min(j,M-j)
                ur=energy(qs,phi,r)
                for d in phi:
                    if M%d==0:
                        require(u[d]==ur[d])
                        tails+=1
                if L>27:
                    continue
                # For each original support D, Ramanujan sums along the
                # actual step count all lifts. The frozen characters are
                # centred by subtracting their whole coset expectations.
                step=-(P//M)
                for D in phi:
                    a=D//gcd(D,step)
                    frozen=D//a
                    if a==1:
                        require(D==frozen and D==gcd(D,step))
                        continue
                    fs=[q for q in qs if D%q==0]
                    tot=L*phi[D]+2*sum((L-h)*prod(q-1 if (step*h)%q==0 else -1
                                                  for q in fs) for h in range(1,L))
                    require(tot==u[a]*phi[frozen])
                    lifts+=1
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
        qs,P,phi=arithmetic(p)
        for L in (P//6,5*P//6):
            u=energy(qs,phi,L)
            for D in phi:
                e=gcd(6,D)
                h=D//e
                target=phi[D]*prod(q+1 for q in qs if h%q==0) if e>1 else 0
                require(u[D]==target)
                sixths+=1
            require(winners(phi,u,P)[1]=={P,P//2,P//3})
        if p<=11:
            for L in range(P//6+1,P//2+1):
                u=energy(qs,phi,L)
                require(winners(phi,u,P)[1]=={P})
                central+=1
    for p in (29,61,97,181,383,761):
        qs=[q for q in primes(p) if 8*q>p]
        gap=max(F(b,a) for a,b in zip(qs,qs[1:]))
        for k in range(1,len(qs)):
            vals=list(swap(qs,k))
            require(vals[0]==prod(qs[:k]) and vals[-1]==prod(qs[-k:]))
            for a,b in zip(vals,vals[1:]):
                require(a<b<=gap*a)
                swaps+=1
    for p,L,M,d,t,W in [(7,68,35,35,50,F(25,816)),(7,11,210,30,158,F(79,44)),
                         (13,875,30030,2310,942156,F(78513,35000)),
                         (7,35,210,210,2304,F(48,35))]:
        qs,P,phi=arithmetic(p)
        u=energy(qs,phi,L)
        b,ds=winners(phi,u,M)
        require(d in ds and u[d]==t and b/L==W)
    print(f'PASS CH21 spectrum | {lifts} Ramanujan lift sums, {tails} trimmed sectors, '
          f'{swaps} adjacent swaps, {sixths} sixth sectors, {central} central maxima')


if __name__=='__main__':
    check()
