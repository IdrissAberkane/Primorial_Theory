"""Finite checks for (49)–(56). Exact counts and rational arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm


def primes(y):
    return [q for q in range(3,y+1,2) if all(q % d for d in range(3,isqrt(q)+1,2))]


def experiment(p):
    qs = primes(p)
    rows = [n for n in range(p+1,p*p+1) if n%2 and all(n%q for q in qs)]
    assert rows == [q for q in primes(p*p) if q>p]
    return qs,rows,Counter(sum(q*q <= n for q in qs) for n in rows)


def max_law(qs,freq,k):
    total = sum(freq.values())
    return [sum(F(c,total)*F(min(j,h),h)**k for h,c in freq.items()) - F(j,len(qs))**k
            for j in range(len(qs)+1)]


def lists():
    nlists = 0
    for p in (11,12,13,16,19,23,29,31):
        qs,rows,freq = experiment(p)
        if p == 13:
            assert freq == {1:3,2:6,3:15,4:9}
        prev = 0
        for k in (1,2,3,4):
            law = Counter()
            for h,c in freq.items():
                mass = F(c,len(rows)*h**k)
                for seq in product(range(1,h+1),repeat=k):
                    law[seq] += mass
            bins = Counter()
            error = F(0)
            for seq in product(range(1,len(qs)+1),repeat=k):
                delta = law[seq] - F(1,len(qs)**k)
                bins[max(seq)] += delta
                error += abs(delta)/2
                nlists += 1
            gaps = max_law(qs,freq,k)
            assert all(d == sum(bins[i] for i in range(1,j+1)) for j,d in enumerate(gaps))
            assert error == max(gaps) and error >= prev
            if p==13 and k in (1,2):
                assert error == {1:F(73,220),2:F(2291,4400)}[k] and gaps.index(error)==3
            prev = error
    return nlists


def histogram(p,B,twist):
    qs,rows,freq = experiment(p)
    diff = Counter()
    for n in rows:
        h = sum(q*q <= n for q in qs)
        for i,q in enumerate(qs):
            d = ((F(1,h) if i<h else 0)-F(1,len(qs)))/len(rows)
            if twist:
                for a in range(1,q):
                    diff[B*((a*n)%q)//q] += d/(q-1)
            else:
                diff[B*(n%q)//q] += d
    assert sum(diff.values()) == 0
    return sum(map(abs,diff.values()))/2


def quantized():
    n = 0
    for p in [11,13,17,23]:
        qs,rows,freq = experiment(p)
        full = max(max_law(qs,freq,1))
        for twist in (False,True):
            prev = 0
            for i in range(1,12):
                d = histogram(p,2**i,twist)
                assert prev <= d <= 1
                if twist:
                    assert d <= full
                    assert d >= full-F(8*p*len(qs),2**i)
                    if 2**i >= p*p:
                        assert d == full
                if p == 13 and i == 1:
                    assert d == (F(0) if twist else F(8,495))
                if p == 13 and i==7 and twist:
                    assert d == F(73,220)
                prev = d
                n += 1
    return n


def mixed_grids():
    cases = pairs = 0
    for q,r in product(primes(17),repeat=2):
        D = lcm(q,r)
        counts = Counter((a*(D//q) - b*(D//r)) % D for a,b in product(range(q),range(r)))
        assert set(counts.values()) == {gcd(q,r)}
        for L in (1,2,3,5,7,10,12,15,19,24,29,30):
            # Overlap measured in units of 1/(31 D), including both directions around zero.
            H = D*L
            total = sum(c*(max(H-31*i,0)+max(H-31*(D-i),0)) for i,c in counts.items())
            moment = F(total*31*D,q*r*H*H)
            rem = H % 31
            assert moment-1 == F(rem*(31-rem),H*H) <= F(31,H)
            cases += 1
        if q==r:
            continue
        for B in (1,2,4,7,11,16,32,63,131,256):
            ambiguous = [(a,b) for a,b in product(range(1,q),range(1,r)) if B*a//q==B*b//r]
            det = set(a*r-b*q for a,b in ambiguous)
            assert len(det)==len(ambiguous) and all(0<abs(d)*B<q*r for d in det)
            assert len(ambiguous)*B <= 2*q*r
            pairs += 1
    return cases,pairs


if __name__ == '__main__':
    grids,pairs = mixed_grids()
    print(f'PASS CH23 G | {lists()} ordered lists, {quantized()} angular histograms, '
          f'{grids} grid overlaps, {pairs} collision bounds')
