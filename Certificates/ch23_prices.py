"""Finite checks for the de Finetti angle. All comparisons are exact."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def middle_square():
    x = 6100
    orbit = []
    for _ in range(4):
        orbit.append(x)
        x = x*x//100 % 10000
    assert orbit == [6100, 2100, 4100, 8100] and x == orbit[0]
    bits = [int(x >= 5000) for x in orbit]
    assert bits == [1, 0, 0, 1]
    assert Counter(zip(bits, bits[1:] + bits[:1])) == Counter(product(range(2), repeat=2))
    assert all(bits[i] != bits[i-2] for i in range(4))


def posterior():
    # Weight is carried forward on the original row throughout a history.
    cases = 0
    for prior in [(1, 0, 3, 0, 1), (0, 1, 0, 1, 0), (1, 3, 1, 2, 0), (1, 0, 0, 0, 2)]:
        layer = {(): prior}
        for k in range(7):
            assert sum(map(sum, layer.values())) == sum(prior)*4**k
            next_layer = {}
            for word, w in layer.items():
                r = sum(word)
                assert list(w) == [c*a**r*(4-a)**(k-r) for a,c in enumerate(prior)]
                if not sum(w):
                    continue
                children = [[c*(a if bit else 4-a) for a,c in enumerate(w)] for bit in (0,1)]
                for bit,row in enumerate(children):
                    next_layer[word+(bit,)] = row
                pred = F(sum(children[1]), 4*sum(w))
                joint = F(sum(a*c for a,c in enumerate(children[1])), 16*sum(w))
                variance = sum(c*(F(a,4)-pred)**2 for a,c in enumerate(w))/sum(w)
                assert joint-pred**2 == variance >= 0
                assert sum(map(sum, children)) == 4*sum(w)
                cases += 1
            layer = next_layer
    return cases


def majorities():
    def sign(block):
        return 1 if sum(block) >= 2 else -1

    mixed = Counter()
    for a in (1,3):
        mass = Counter()
        for word in product((0,1), repeat=6):
            r = sum(word)
            mass[sign(word[:3]), sign(word[3:])] += a**r*(4-a)**(6-r)
        assert sum(mass.values()) == 4**6
        assert F(sum(i*c for (i,j),c in mass.items()),4**6) == (a-2)*F(11,16)
        mixed.update(mass)
    assert sum(i*c for (i,j),c in mixed.items()) == 0
    assert F(sum(i*j*c for (i,j),c in mixed.items()),2*4**6) == F(121,256)


def products():
    # Square-root weights a,b allow rational checks against a fair bit
    # after squaring the affinity. L is the density relative to fair words.
    cases = 0
    for a,b in [(0,1), (1,1), (1,2), (3,4), (7,2), (1,0)]:
        den = a*a + b*b
        bias = F(a*a-b*b,den)
        for k in range(1,11):
            affinity_num = tv_num = residual = 0
            for r in range(k+1):
                size = comb(k,r)
                root = a**r*b**(k-r)
                affinity_num += size*root
                tv_num += size*abs(2**k*root**2 - den**k)
                density = F(2**k*root**2,den**k)
                residual += size*(density-1-bias*(2*r-k))**2
            affinity_sq = F(affinity_num**2,(2*den)**k)
            assert affinity_sq == F((a+b)**2,2*den)**k
            tv = F(tv_num,2*(2*den)**k)
            assert (1-tv)**2 <= affinity_sq <= 1-tv**2
            assert residual/2**k == (1+bias**2)**k - 1 - k*bias**2
            cases += 1
    return cases


def count_tv(hist, K, k):
    # m[r]/den is the mass of one word, before binomial multiplicity.
    den = sum(hist)*K**k
    m = [sum(c*a**r*(K-a)**(k-r) for a,c in enumerate(hist)) for r in range(k+1)]
    for r in range(k-1):
        gap = m[r+2] - 2*m[r+1] + m[r]
        assert gap == sum(c*a**r*(K-a)**(k-r-2)*(K-2*a)**2 for a,c in enumerate(hist))
        assert gap >= 0
    deficit = [comb(k,r)*(den-2**k*v) for r,v in enumerate(m)]
    assert sum(deficit) == 0
    pos = [r for r,v in enumerate(deficit) if v > 0]
    assert not pos or pos == list(range(pos[0],pos[-1]+1))
    value = sum(deficit[r] for r in pos)
    assert value == max(sum(deficit[i:j]) for i in range(k+2) for j in range(i,k+2))
    if k <= 5:
        l1 = 0
        for word in product((0,1), repeat=k):
            weights = list(hist)
            for bit in word:
                weights = [c*(a if bit else K-a) for a,c in enumerate(weights)]
            assert sum(weights) == m[sum(word)]
            l1 += abs(den-2**k*sum(weights))
        assert l1 == 2*value
    return F(value,2**k*den), [F(v,den) for v in m]


def windows():
    primes = [3,5,7,11,13,17,19]
    subsets = pairs = laws = 0
    for K,p in enumerate(primes,1):
        rows = Counter(tuple(1 if 2*(n%q) < q else -1 for q in primes[:K])
                       for n in range(p+1,p*p+1))
        L = p*p-p
        assert sum(rows.values()) == L
        for eps in product((-1,0,1),repeat=K):
            J = K - eps.count(0)
            if not J:
                continue
            moment = 0
            hist = [0]*(J+1)
            for row,c in rows.items():
                dot = sum(a*b for a,b in zip(row,eps))
                moment += c*dot**2
                hist[(J+dot)//2] += c
            assert 4*moment <= 49*J*L
            subsets += 1
            if J == K:
                for k in range(1,9):
                    tv,m = count_tv(hist,K,k)
                    if p == 13 and min(eps) == 1 and k == 2:
                        assert hist == [1,13,42,53,34,13]
                        assert m == [F(v,3900) for v in (857,758,1527)]
                        assert tv == F(46,325)
                    laws += 1
        gram = [[sum(c*x[i]*x[j] for x,c in rows.items()) for j in range(K)]
                for i in range(K)]
        total = 0
        for x,c in rows.items():
            moment = 0
            for y,d in rows.items():
                distance = sum(a != b for a,b in zip(x,y))
                corr = sum(a*b for a,b in zip(x,y))
                assert corr == K-2*distance
                moment += d*corr**2
                pairs += c*d
            assert 4*moment <= 49*K*L
            total += c*moment
        assert total == sum(v*v for row in gram for v in row)
    return subsets,pairs,laws


def arbitrary_ticks():
    # Exhaust both orientations of every allowed tick set at 3, 5 and 7.
    # Compare weighted sums on shifted windows with the unweighted energy.
    moduli = (3, 5, 7)
    K, p = len(moduli), max(moduli)
    colours = [[tuple(sign if i in a else -sign for i in range(q))
                for a in combinations(range(q), (q+1)//2) for sign in (-1, 1)]
               for q in moduli]
    cases = 0
    for table in product(*colours):
        for left,H in ((7, 42), (-17, 15), (103, 113)):
            s = [sum(b[n%q] for q,b in zip(moduli,table))
                 for n in range(left+1,left+1+H)]
            energy = sum(x*x for x in s)
            if H == p*p-p:
                assert 4*energy <= 49*H*K
            assert energy <= 9*(H+p*p)*K
            w = [0 if i%4 == 0 else i%5+1 for i in range(H)]
            mixed = sum(c*x*x for c,x in zip(w,s))
            assert mixed <= max(w)*energy
            # Verify that a repeated word is priced using a common integer.
            yes = [(K+x)//2 for x in s]
            assert sum(c*(2*a-K)**2 for c,a in zip(w,yes)) == mixed
            pos = sum(c*a*(2*a-K) for c,a in zip(w,yes))
            neg = sum(c*(K-a)*(K-2*a) for c,a in zip(w,yes))
            assert pos+neg == mixed
            cases += 1
    return cases


if __name__ == '__main__':
    middle_square()
    majorities()
    subsets,pairs,laws = windows()
    print(f'PASS CH23 de Finetti | middle square, majorities, {posterior()} posteriors, '
          f'{products()} product laws, {subsets} signed subsets, {pairs} ordered row pairs, '
          f'{laws} count laws, {arbitrary_ticks()} weighted colourings')
