"""Independent finite tests for (66a), (124a), (138a), (190a)."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, lcm, prod


def mixtures():
    for n in range(1, 13):
        # Even and odd Pascal weights on the rational interpolation grid.
        rows = [[(F(i,n), F(comb(n,i), 2**(n-1))) for i in range(k,n+1,2)] for k in (0,1)]
        for k in range(n+1):
            d = [sum(w*t**k for t,w in m) for m in rows]
            assert (d[0]==d[1]) == (k<n)
    laws = [[F(i,4) for i in m] for m in [(4,1,1),(0,3,3)]]
    for k in (1,2,3):
        mass = [[sum(prod(t if b else 1-t for b in z) for t in m)/3
                 for z in product((0,1), repeat=k)] for m in laws]
        assert all(sum(x)==1 for x in mass)
        assert sum(abs(a-b) for a,b in zip(*mass))/2 == (F(1,4) if k==3 else 0)
    assert [x[-1]/F(3,8) for x in mass] == [F(11,12),F(3,4)]


def gaps():
    def count(M,m,H):
        terms = sum((-1)**(j+1)*comb(m,j)*comb(M-1-j*(M-H),m-1)
                    for j in range(1,m+1) if M-j*(M-H)>=m)
        assert M*terms%m == 0
        return M*terms//m
    for M in range(1,12):
        for m in range(1,M+1):
            for H in range(m,M+1):
                windows = [{(a+j)%M for j in range(H)} for a in range(M)]
                assert count(M,m,H)==sum(any(w.issuperset(c) for w in windows)
                                         for c in combinations(range(M),m))
    masks=[sum(1<<((a+j)%30) for j in range(10)) for a in range(30)]
    total=sum(any((row & h)==0 for h in masks)
              for row in (sum(1<<i for i in c) for c in combinations(range(30),6)))
    assert total==count(30,6,20)==339390


def lifts():
    for size in (1,2,3):
        for indices in combinations(range(2,10),size):
            L=lcm(*indices)
            for levels in product(range(3),repeat=size):
                mod=[(2**i-1)**(j+1) for i,j in zip(indices,levels)]
                U=lcm(*(2**i-1 for i in indices))
                R=lcm(*mod)
                B=R//gcd(R,2**L-1)
                assert R%U==0 and (R//U)%B==0
                assert B*L==lcm(*(i*(2**i-1)**j for i,j in zip(indices,levels)))
                if B<=4000:
                    for a in (0,1,L-1):
                        def read(t):
                            return tuple((pow(2,a+t*L,m)-1)%m for m in mod)
                        assert len({read(t) for t in range(B)})==B
                        assert read(B)==read(0)


def harmonics():
    # Floating-point diagnostic of the local Bessel inequality and the real-part bound.
    for q in (3,5,7,11,13,17,19):
        M=2**q-1
        chars=[exp(2j*pi*i/q) for i in range(q)]
        for k in range(min(150,M)):
            v=[exp(2j*pi*((k<<j)%M)/M) for j in range(q)]
            for a in range(1,q):
                z=[v[j]*chars[(a*j)%q] for j in range(q)]
                t=abs(sum(z)/q)**2
                c=abs(sum(u*u for u in z)/q)
                d=abs(sum(v)/q)
                assert t+c*c+d*d <= 1+1e-12
                assert c+1e-12 >= 2*t-1+(c-d)**2
                assert t < 11/15
    assert F(7,15)+F(11,45)**2 > F(13,25) and F(13,25)**2 > F(4,15)


if __name__=='__main__':
    mixtures()
    gaps()
    lifts()
    harmonics()
    print('CH23. Agreed moments, cyclic window counts, simultaneous lifts and local Fourier checks passed.')
