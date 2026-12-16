"""Chapter 23 J–K, finite checks of the reviewed entropy and conditioning formulas."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, exp, fsum, isclose, isqrt, log, log2


def check_equal(x, y):
    assert isclose(x, y, abs_tol=2e-11, rel_tol=2e-11), (x, y)


def entropy(counts):
    total = sum(counts)
    return -fsum((v/total)*log2(v/total) for v in counts if v)


def adaptive():
    # Compute the optimum by enumerating each branch's raw residue histogram.
    for p in (3, 5, 13, 31, 53):
        primes = [q for q in range(2, p+1) if all(q % j for j in range(2, isqrt(q)+1))]
        L = p*p-p
        def loss(n, q):
            m, j = divmod(n, q)
            return ((q-j)*m*log(m*q/n) + j*(m+1)*log((m+1)*q/n))/n
        best = fixed = 0
        for q in primes:
            groups = defaultdict(list)
            for n in range(p+1, p*p+1):
                groups[n % q].append(n)
            others = [r for r in primes if r != q]
            empirical = fsum(max(
                fsum(c/L*log(c*q*r/L) for c in Counter(n % r for n in rows).values())
                for r in others) for rows in groups.values())
            v, j = divmod(L, q)
            formula = loss(L, q) + fsum(
                n*count/L*max(loss(n, r) for r in others)
                for n, count in ((v, q-j), (v+1, j)))
            check_equal(empirical, formula)
            best = max(best, formula)
            fixed = max(fixed, max(loss(L, q*r) for r in others))
        assert best + 2e-11 >= fixed
        if p == 53:
            assert round(best, 5) == .05959 and round(fixed, 5) == .05957


def anonymous():
    # Rows may have endpoint biases. Compare order-by-order and count-only prices.
    for rates in ([0, 1], [.5], [0, .2, .2, .6, 1], [.125, .5, .875]):
        for k in range(1, 10):
            a = (k-1)*sum((2*p-1)**2 for p in rates)/len(rates)
            u = a/(2*(1+a))
            m = sum(comb(k,j)*exp(u*(2*j-k)**2/k) for j in range(k+1))/2**k
            counts = Counter()
            visible = tilted = 0.
            for word in product((0,1), repeat=k):
                j = sum(word)
                prob = sum(p**j*(1-p)**(k-j) for p in rates)/len(rates)
                counts[j] += prob
                if prob:
                    visible += prob*log(prob*2**k)
                    tilted += prob*log(prob*2**k*m/exp(u*(2*j-k)**2/k))
            by_count = fsum(v*log(v*2**k/comb(k,j)) for j,v in counts.items() if v)
            check_equal(visible, by_count)
            latent = sum(k*(1-entropy([p,1-p]))*log(2) for p in rates)/len(rates)
            assert -2e-11 <= latent-visible <= log(k+1)+2e-11
            gap = visible-(a-log(1+a))/2-tilted
            assert -2e-11 <= gap <= a*a/(4*k)+2e-11


def public():
    primes = (3,5,7,11,13)
    def bit(n,q):
        return int(2*(n % q) < q)
    for start in range(-9, 4):
        rows = list(range(start, start+19))
        weights = [(n % 5)-2 for n in rows]
        lhs = sum(sum(w*(2*bit(n,q)-1-Fraction(1,q))
                      for n,w in zip(rows,weights))**2 for q in primes)
        assert lhs <= 4*(len(rows)+max(primes)**2)*sum(w*w for w in weights)

    rows = list(range(1, 157))
    k, L = len(primes), len(rows)
    words = [tuple(bit(n,q) for q in primes) for n in rows]
    tiles = [(n-1)*7//L for n in rows]
    def deficit(indices):
        return k-entropy(list(Counter(words[i] for i in indices).values()))
    def conditional(indices):
        parts = defaultdict(list)
        for i in indices:
            parts[tiles[i]].append(i)
        return sum(len(ix)*deficit(ix) for ix in parts.values())/len(indices)
    mean = conditional(range(L))
    score = Fraction()
    for j in range(k):
        classes = defaultdict(list)
        for tile, word in zip(tiles, words):
            classes[tile,word[:j]].append(2*word[j]-1)
        score += sum(Fraction(sum(v)**2,L*len(v)) for v in classes.values())
    assert score/(2*log(2)) <= mean <= score
    for intervals in ([(0, 100)], [(2, 60), (64, 154)], [(0, 4), (7, 91), (111, 121)]):
        idx = [i for start,end in intervals for i in range(start,end)]
        upper = (L*mean+2*len(intervals)*k*((L+6)//7))/len(idx)
        assert deficit(idx) <= conditional(idx)+2e-11 <= upper+4e-11

    leaves = defaultdict(Counter)
    for word in words:
        seq = [2,0,1] if word[2] else [2,4]
        history = tuple(word[i] for i in seq)
        remainder = tuple(v for i,v in enumerate(word) if i not in seq)
        leaves[history][remainder] += 1
    total = 0
    for history, tails in leaves.items():
        prob = sum(tails.values())/L
        total += prob*(log2(prob)+len(history))
        total += prob*(k-len(history)-entropy(list(tails.values())))
    check_equal(total, deficit(range(L)))
    for r in (1.01, 1.5, 2, 3, 6):
        actual = sum(c for c in Counter(words).values() if c >= r*L/(2**k))/L
        assert actual*(log(r)-1+1/r) <= log(2)*total+2e-11


if __name__ == "__main__":
    adaptive()
    anonymous()
    public()
    print("Chapter 23 J–K: finite adaptive losses, count tilt, weighted histories, scores, tile unions, stopped gains and fibre tails passed.")
