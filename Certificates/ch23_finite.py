"""Exact finite tests of CH23.PROP010 and Figure 23.20."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, isqrt


def row(n):
    return [int(2*(n % q) < q) for q in range(3, isqrt(n)+1, 2)
            if all(q % j for j in range(2, isqrt(q)+1))]


def example():
    ys = row(529)
    assert ys == [1, 0, 0, 1, 0, 1, 0, 1]
    prices = {}
    words = Counter()
    for seq in permutations(ys):
        words[seq[:4]] += 1
        for j, bit in enumerate(seq):
            prices.setdefault(seq[:j], Counter())[bit] += 1
    for w, counts in prices.items():
        assert F(counts[1], sum(counts.values())) == F(4-sum(w), 8-len(w))
    assert len({words[w] for w in words if sum(w) == 2}) == 1
    assert sum(F(words[w], sum(words.values())) for w in words if w[:2] == (1,1)) - F(1,4) == -F(1,28)
    replacement = Counter(product(ys, repeat=4))
    P = {w:F(x,sum(words.values())) for w,x in words.items()}
    Q = {w:F(x,sum(replacement.values())) for w,x in replacement.items()}
    assert set(P) == set(Q)
    assert sum(abs(P[w]-Q[w]) for w in P)/2 == F(39,280)
    return len(prices)


def compare(K,A,k):
    p, q = comb(K,k), K**k
    x = [comb(A,j)*comb(K-A,k-j) for j in range(k+1)]
    y = [comb(k,j)*A**j*(K-A)**(k-j) for j in range(k+1)]
    assert sum(x) == p and sum(y) == q
    assert sum(j*v for j,v in enumerate(x))*K == k*A*p
    assert sum((j*K-k*A)**2*v for j,v in enumerate(x))*(K-1) == k*(K-k)*A*(K-A)*p
    tv = F(sum(abs(u*q-v*p) for u,v in zip(x,y)), 2*p*q)
    assert tv**2 <= F(k*(k-1), 4*(K-1)*(K-k+1)) <= F(k,K)**2
    fair = F(sum(abs(v*2**k-comb(k,j)*q) for j,v in enumerate(y)), 2*q*2**k)
    assert fair**2 <= 2*k*(F(A,K)-F(1,2))**2
    if 2*A == K and k % 2 == 0:
        m = k//2
        band = range(m-isqrt(m)//4,m+isqrt(m)//4+1)
        assert 14*sum(y[j] for j in band) >= q
        assert all(2*K*x[j]*q >= (2*K+m)*y[j]*p for j in band)
        assert tv >= F(k,56*K)
        return 1
    return 0


if __name__ == '__main__':
    histories = example()
    cases = balanced = 0
    for K in range(2, 37):
        for k in range(1, K//2+1):
            for A in range(K+1):
                balanced += compare(K,A,k)
                cases += 1
    extra = 0
    for K in range(38,257,2):
        for k in range(2,K//2+1,2):
            extra += compare(K,K//2,k)
    print(f'529 gives {histories} feasible histories. {cases} triples through K=36. '
          f'{balanced+extra} balanced even cases through K=256.')
