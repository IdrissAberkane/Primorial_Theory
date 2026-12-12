"""Rigorous log enclosures for Chapter 10, (7)–(12), using integers only."""
from fractions import Fraction as F
from functools import lru_cache

scale = 2**88


def require(ok):
    if not ok:
        raise ArithmeticError('Entropy bound failed')


@lru_cache(None)
def log_small(x):
    # log(x) = 2 atanh(z), 1 <= x <= 2. Bound all omitted terms geometrically.
    z = (x-1)/(x+1)
    require(0 <= z <= F(1,3))
    n = 30
    lo = 2*sum(z**(2*i+1)/(2*i+1) for i in range(n))
    hi = lo + 2*z**(2*n+1)/((2*n+1)*(1-z*z))
    return (int(lo*scale), int(hi*scale)+1)


@lru_cache(None)
def log_bound(k):
    require(k >= 1)
    a = k.bit_length()-1
    return tuple(a*b+c for b,c in zip(log_small(F(2)),log_small(F(k,2**a))))


def weighted(n,i):
    return n*log_bound(n)[i] if n else 0


def entropy(q,L):
    b,w = divmod(L,q)
    z = q-w
    require(z*b+w*(b+1)==L)
    # Bounds for L times the entropy
    return tuple(weighted(L,i)-z*weighted(b,1-i)-w*weighted(b+1,1-i)
                 for i in range(2))


def run():
    steps = equal = bounds = 0
    for Q in range(2,25):
        for d in range(2,13):
            D = Q*d
            for L in range(1,3*D+1):
                a,b = entropy(Q,L)
                u,v = entropy(D,L)
                if L == 1 or L % D == 0:
                    equal += 1
                    if L == 1:
                        require(a<=0<=b and u<=0<=v)
                    else:
                        require(Q*(L//Q)==D*(L//D)==L)
                else:
                    require(a*log_bound(D)[0] > v*log_bound(Q)[1])
                if L > Q:
                    require(u > b)
                else:
                    require((a,b)==(u,v))
                steps += 1
                m,r = divmod(L,D)
                if m and r:
                    # L*N_D = D*J(L/D), bounded by (11).
                    require((L*log_bound(D)[0]-v)*2*(3*m*D+D+r) >= 3*r*(D-r)*scale)
                    require((L*log_bound(D)[1]-u)*2*m*D <= r*(D-r)*scale)
                    bounds += 1
    print('PASS | refinement pairs, exact ties and interpolation tests', steps,equal,bounds)


if __name__ == '__main__':
    run()
