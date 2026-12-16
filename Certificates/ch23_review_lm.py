"""Finite integer and rational checks for Chapter 23 L–M. No asymptotic tests."""
from fractions import Fraction
from itertools import product
from math import isqrt, prod


def factors(n, distinct):
    k, q = 0, 2
    while n > 1:
        if n % q == 0:
            k += 1
            n //= q
            if distinct:
                while n % q == 0:
                    n //= q
        else:
            q += 1
    return k


def energies(m, ds, selected):
    """Variances and exact conductor energies multiplied by m squared."""
    size = len(selected)
    e = {}
    for d in ds:
        k = [sum(x % d == i for x in selected) for i in range(d)]
        variance = d * sum(t*t for t in k) - size**2
        e[d] = variance - sum(v for c, v in e.items() if d % c == 0)
        assert e[d] >= 0
    return e


def wheel_tests():
    masks = bounds = cuts = 0
    for m in range(2, 11):
        ds = [d for d in range(1, m+1) if m % d == 0]
        orders = [{d for d in ds if factors(m//d, dist) >= ell}
                  for dist, ell in product([True, False], [1, 2])]
        interval_e = [energies(m, ds, range(h)) for h in range(m+1)]
        for bits in product([0, 1], repeat=m):
            size = sum(bits)
            if not size:
                continue
            masks += 1
            selected = {i for i, b in enumerate(bits) if b}
            e = energies(m, ds, selected)
            for d in ds:
                t = m // d
                k = [sum(bits[i::d]) for i in range(d)]
                escape = sum(not bits[(x+j*d) % m] for x in selected for j in range(t))
                variation = sum(abs(t*bits[i] - k[i % d]) for i in range(m))
                assert 2*escape == variation                       # (112a)
                ss = sum(v*v for v in k)
                q, r = divmod(size, d)
                assert d*ss - size**2 - r*(d-r) == d*sum(
                    (v-q)*(v-q-1) for v in k)                     # (114a)
                am, gm = ss**size, size**size * prod(v**v for v in k if v)
                assert am >= gm and (am == gm) == (len(set(k)-{0}) == 1)  # (118a)
            for h, w in enumerate(interval_e):
                largest = max(abs(m*sum((bits+bits)[i:i+h]) - size*h) for i in range(m))
                for part in orders:
                    f = sum(e[c] for c in part)
                    g = sum(w[c] for c in part)
                    x, y = f*g, (size*(m-size)-f)*(h*(m-h)-g)
                    assert max(0, largest**2-x-y)**2 <= 4*x*y     # (116a)
                    bounds += 1
            prefix = [m*sum(bits[:i])-size*i for i in range(m+1)]
            maximum = max(prefix)-min(prefix)
            for h in range(1, m+1):
                tile_tv = sum(max(0, prefix[min(i+h, m)]-prefix[i])
                              for i in range(0, m, h))
                assert maximum <= min(size*(m-size), tile_tv+2*(m-size)*h)  # (120a)
                cuts += 1
    return masks, bounds, cuts


def phase_tests():
    tests = 0
    for r in range(4):
        q = 3**r
        for start in range(3*q):
            a, c, u = [], [], start
            for _ in range(3*q):
                if u % 3 == 0:
                    a.append(2*u//3 % q)
                if u % 3 == 1:
                    c.append((4*u-1)//3 % q)
                u = (4*u-1) % (3*q)
            assert sorted(a) == sorted(c) == list(range(q))       # (121)
        for j in range(r+1):
            d = 3**j
            for h in range(1, q+1):
                for i in range(d):
                    hits = [sum((start+x) % d == i for x in range(h))
                            for start in range(q)]
                    assert hits[i] == max(hits) == (h+d-1)//d      # (122a)
                    tests += 1
    return tests


def read(w, u):
    for letter in w:
        u = 4*u-1
        if letter == 'C':
            if u % 3:
                return None
            u //= 3
    return u


def decode(m, u):
    letters = []
    for _ in range(m):
        if u % 4 == 1:
            letters.append('C')
            u = (3*u+1)//4
        elif u % 4 == 3:
            letters.append('V')
            u = (u+1)//4
        else:
            return None
    return ''.join(reversed(letters))


def code_tests():
    assert decode(2, 19) == 'CV' and read('CV', 19) == 99
    assert decode(2, 25) == 'VC' and read('VC', 25) is None       # (126a)
    tests = 0
    for m in range(1, 5):
        codes = {}
        for u in range(4**m, 2*4**m):
            w = decode(m, u)
            if w is None:
                continue
            assert w not in codes
            codes[w] = u
            for a in range(m+1):
                assert ((u-1) % 4**a == 0) == w.endswith('C'*a)  # (123)
        assert len(codes) == 2**m
        for r in (1, 2):
            b = 3**r
            hits = {w: sum(read(w*r, u + 4**m*j) is not None
                           for j in range(b**m)) for w, u in codes.items()}
            assert all(v == b**w.count('V') for w, v in hits.items())
            for num, den in [(1, 3), (1, 2), (2, 3)]:
                weights = {w: num**w.count('V') * (den-num)**w.count('C') for w in hits}
                success = sum(weights[w]*hits[w] for w in hits)
                for h in range(m+1):
                    inside = [w for w in hits if 'V' not in w[h:]]
                    parked = sum(weights[w] for w in inside)
                    both = sum(weights[w]*hits[w] for w in inside)
                    assert Fraction(both*den**m, success*parked) == (
                        Fraction(den, den+(b-1)*num)**(m-h))       # (128a)
                    tests += 1
    for a in range(1, 12):
        for n in range(1, 40):
            v = n % a
            errors = [abs(a*sum(i % a == c for i in range(n))-n) for c in range(a)]
            assert max(errors) == (max(v, a-v) if v else 0)        # (130a)
    return tests


def diagonal_tests():
    # The two sector counts are fixed inputs from the independent large sieve run.
    sizes = [((i+1)*73218622+29)//30 - (i*73218622+29)//30 for i in (1, 28)]
    assert sizes == [2440621, 2440621] and 487220-488970 == -1750
    tests = 0
    for m in (3, 4, 5, 6):
        for u in range(4**m, 2*4**m):
            word = decode(m, u)
            if not word or len(set(word)) == 1:
                continue
            primes = [p for p in range(2, isqrt(u)+1)
                      if all(p % q for q in range(2, isqrt(p)+1))]
            k = len(primes)
            if k < 2*m:
                continue
            angles = [[] for _ in word]
            for j, p in enumerate(primes):
                angles[m*j//k].append(word[m*(u % p)//p] == 'V')
            rows = [Fraction(sum(row), len(row)) for row in angles]
            lo = min(x for x, letter in zip(rows, word) if letter == 'V')
            hi = max(x for x, letter in zip(rows, word) if letter == 'C')
            threshold = (lo+hi)/2
            assert min(x-threshold if letter == 'V' else threshold-x
                       for x, letter in zip(rows, word)) == (lo-hi)/2  # (132a)
            tests += 1
    grid = [Fraction(i, 3) for i in range(4)]
    for p, q, x, y in product(grid, repeat=4):
        bound = abs(x-y)
        for a, b in [(p, q), (q, p), (p, p)]:
            fx, fy = (1-x)*a+x*b, (1-y)*a+y*b
            x, y = fx/2, (fy+1)/2
            bound = bound*abs(a-b)+abs(fx-x)+abs(fy-y)
            assert abs(x-y) <= bound                              # (134a)
    return tests


def reversible_parking():
    """Check (124a) as a reversible code, for each input at several sizes."""
    from itertools import combinations
    from math import comb
    total=0
    for M in range(1,11):
        for m in range(1,M+1):
            inputs=list(combinations(range(M),m))
            for H in range(m,M+1):
                outputs=[a for a in inputs if any(all((j-i)%M<H for j in a) for i in a)]
                count=len(outputs)
                bits=((len(inputs)-1)//count).bit_length()
                assert count*(1<<bits)>=len(inputs)
                assert bits==0 or count*(1<<(bits-1))<len(inputs)
                for rank,mask in enumerate(inputs):
                    record,visible=divmod(rank,count)
                    assert record<1<<bits
                    observed=outputs[visible]
                    assert inputs[record*count+outputs.index(observed)]==mask
                    total+=1
    runs=sorted(tuple(sorted((start+j)%30 for j in range(6))) for start in range(30))
    assert len(set(runs))==30
    indices={run:j for j,run in enumerate(runs)}
    assert comb(30,6)==593775 and 30*2**14<593775<=30*2**15 and 2**19<593775<=2**20
    # Every six-subset once in lexicographic order, including all wraparound arcs.
    seen=0
    for i,mask in enumerate(combinations(range(30),6)):
        q,r=divmod(i,30)
        assert q<2**15 and q*30+indices[runs[r]]==i
        seen+=mask in indices
    assert seen==30 and i+1==593775
    return total,i+1


if __name__ == '__main__':
    print("Nonempty masks, conductor splits, tile tests", *wheel_tests())
    print("Revealed ternary histories and targets", phase_tests())
    print("Weighted parking and execution tests", code_tests())
    print("Nonconstant marked tables with enough primes", diagonal_tests())
    print("Reversible parking, small inputs and six on thirty", *reversible_parking())
