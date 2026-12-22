"""Exact finite checks for PhysicalAudit.md. No assertion about limiting errors."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))


def exponents():
    b0 = F(15, 64)
    d = b0 + F(3, 2**22)
    for s, amount, reserve in ((d, F(590625,33597423616), F(4,10**7)),
                                (d+F(1,2**26), F(9646875,537558777856), F(5,10**8))):
        assert F(427,100)*F(179,1000) < 1-s
        assert F(336,100)*b0*(s-b0)/F(179,1000)**2 == amount
        assert amount + reserve < F(18,10**6)
    for z, j, k in zip((43,250,1000,5000,8192,10000,30000,100000,131040),
                       (5,13,25,54,68,74,125,219,249),(5,13,25,54,68,74,125,220,250)):
        assert j**427 <= z**200 < (j+1)**427
        assert k**32 <= z**15 < (k+1)**32
        assert z**15 * 2**672 < ((k+1)*(2**21-36))**32
        assert not any(prime(q) for q in range(j+1,k+1))


def stopped():
    # Physical history through 43. The paired and individual sieves differ.
    z = 43
    sites = set(range(48, z*z, 6))
    H = len(sites)
    live = {v+t for v in sites for t in (-1,1)}
    rows = []
    order = []
    # Two allowed directions. P(v)=(v^2−1)((v−59)^2−1) has a root at centre 60.
    options = (0,59)
    for q in filter(prime,range(5,z+1)):
        lost = {v for v in sites if (v*v-1)%q == 0}
        if q>7:
            R = len(sites)
            assert 10*(R-len(lost))*q >= 7*H*q.bit_length()
            choices = []
            for t in options:
                B = {v for v in sites if ((v-t)**2-1)%q == 0}
                paired = F(len(B),R)
                debit = F(2*sum((v-t)%q == 0 for v in live),len(live))
                f = paired-debit
                assert f <= max(f,0) <= paired and -f <= debit
                choices.append((B,f))
            rows.append((q,R,choices))
            order.extend(sorted(lost))
        sites -= lost
        live = {a for a in live if a%q}
    U = len(sites)
    rank = dict.fromkeys(sites,U)
    rank.update((v,j) for j,v in enumerate(reversed(order),U+1))
    assert 60 in sites and len(rows)==10
    assert sum(F(1,j*j) for j in rank.values()) <= F(2,U)
    seen = set()
    for bits in product(range(2),repeat=len(rows)):
        cost = signed = clipped = F(0)
        degrees = Counter()
        divisors = Counter()
        for bit,(q,R,choices) in zip(bits,rows):
            B,f = choices[bit]
            cost += F(len(B),R)
            signed += f
            clipped += max(f,0)
            for v in B:
                assert rank[v] <= R
                divisors[v] = (divisors[v] or 1)*q
            degrees.update(B)
        for v,r in divisors.items():
            value = prod((v-t)**2-1 for t in options)
            assert value%r == 0 and (value == 0) == (v==60)
        cap = sum(F(m,rank[v]) for v,m in degrees.items())
        assert signed <= clipped <= cost <= cap
        assert cap**2 * U <= 2*sum(m*m for m in degrees.values())
        seen.add((signed < clipped,60 in degrees))
    assert seen == {(True,False),(True,True)}
    return 2**len(rows)


def support():
    # Exact upper bound for the kernel after using two weights.
    for c in product(range(3),repeat=6):
        w = sum(F(a*b,(1+i+j)**2) for i,a in enumerate(c) for j,b in enumerate(c))
        assert w <= sum(a*a*(F(1,i+1)+F(1,(i+1)**2)) for i,a in enumerate(c))
    return 3**6


def balanced(n):
    return (n//3)*((n+1)//3)*((n+2)//3)


def triples():
    p = 97
    X = p*p
    assert prime(p)
    ps = [q for q in range(2,p+1) if prime(q) and q**25 > X**6]
    actual = [(a,b,c) for a,b,c in combinations(ps,3)
              if b**25 > X**7 and 4*X <= 5*a*b*c <= 5*X
              and 4*b > 5*a and 4*c > 5*b and prime(a*b*c-2)]
    assert actual == [(11,17,43),(11,23,31),(13,17,41),(13,19,37),(13,23,29)]
    for n in range(3,101):
        assert balanced(n) == max(a*b*(n-a-b) for a in range(n+1) for b in range(n-a+1))
        assert n*n//4 == max(a*(n-a) for a in range(n+1))
        if n>=7:
            assert F(3*n*n,49) < F((n-1)**2,9) <= balanced(n)-balanced(n-1)
    assert F(balanced(4),comb(4,3)) == F(1,2)
    # Exhaust cancellative triple systems on six labelled vertices.
    edges = [sum(1<<i for i in triple) for triple in combinations(range(6),3)]
    counts = Counter()

    def extend(start,family,blocked):
        counts[len(family)] += 1
        for j in range(start,len(edges)):
            edge = edges[j]
            if any(edge & b == b for b in blocked):
                continue
            new = {edge^e for e in family if (edge^e).bit_count()==2}
            if not any(e & b == b for e in family for b in new):
                extend(j+1,family+[edge],blocked|new)
    extend(0,[],set())
    assert max(counts) == balanced(6) and sum(counts.values()) == 4738
    return sum(counts.values())


if __name__ == '__main__':
    exponents()
    print("PASS | 9 entry splits, 2 replacement bands,", stopped(), "direction lists,",
          support(), "kernel vectors, 5 factor triples,", triples(), "cancellative families.")
