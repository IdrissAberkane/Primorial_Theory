"""Chapter 7. Run python3 -B Certificates/book3_baker.py.

Finite checks from integer trajectories. No affine word table, transition
matrix or ambient occupation hypothesis is supplied to the decoder.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm


def walk(x, word, positive=False):
    if positive and x < 1:
        return None
    for m, d, offset in word:
        x, r = divmod(m*x-offset, d)
        if r or (positive and x < 1):
            return None
    return x


def boundaries():
    """Unreduced steps, distinct intermediate minima, raw output requests."""
    steps = ((4, 6), (6, 4), (6, 9), (3, 12), (12, 3), (10, 6), (2, 2))
    count = hidden = clipped = 0
    for pairs in product(steps, repeat=3):
        slopes = [Fraction(1)]
        for m, d in pairs:
            slopes.append(slopes[-1]*m/d)
        P = lcm(*(s.denominator for s in slopes))
        heights = [int(P*s) for s in slopes]
        H = heights[-1]
        assert Fraction(P, H) == 1/slopes[-1]
        assert P == slopes[-1].denominator*gcd(P, H)
        for seed in ((0, 0, 0, 0), (1, -3, 2, 1), (-2, 4, -5, 3)):
            a, z = seed[0], seed[-1]
            word = [(m, d, m*x-d*y) for (m, d), x, y in zip(pairs, seed, seed[1:])]
            # First allowed index from all four positivity constraints.
            cut = max((h-x)//h for h, x in zip(heights, seed))
            clipped += cut > max((P-a)//P, (H-z)//H)
            for x in range(a-2*P, a+(cut+2)*P):
                t, r = divmod(x-a, P)
                expected = None if r else z+H*t
                assert walk(x, word) == expected
                assert walk(x, word, True) == (expected if t >= cut else None)
            hidden += gcd(P, H) > 1
            for R in (1, 4, 6, 9, 15):
                outputs = [walk(a+P*t, word) for t in range(R)]
                assert len({y % (H*R) for y in outputs}) == R
                g = gcd(H, R)
                assert Counter(y % R for y in outputs) == {
                    b: g for b in range(R) if (b-z) % g == 0}
                count += 1
    assert clipped and hidden
    print('PASS | raw output tests', count, 'hidden indices', hidden,
          'cuts forced by an interior step', clipped)


def joins():
    """Graphs with common outer factors. Test the actual intermediate lifts."""
    accepted = rejected = 0
    for D, M, E, N in product((2, 3, 4, 6, 9), repeat=4):
        g = gcd(M, E)
        for gap in (-3, -1, 0, 2, 5):
            # (1+Dt, Mt) joined to (gap+Es, -1+Ns)
            triples = [(1+D*t, M*t, -1+N*((M*t-gap)//E))
                       for t in range(-E, E) if (M*t-gap) % E == 0]
            if gap % g:
                assert not triples
                rejected += 1
                continue
            assert len(triples) == 2*g
            jump = (D*(E//g), lcm(M, E), N*(M//g))
            for v, w in zip(triples, triples[1:]):
                assert tuple(b-a for a, b in zip(v, w)) == jump
            accepted += 1
    print('PASS | graph joins', accepted, 'incompatible', rejected)


ACV = {'A': (2, 3, 0), 'C': (4, 3, 1), 'V': (4, 1, 1)}


def parent(y):
    if y % 2 == 0:
        return 3*y//2, 'A'
    if y % 4 == 1:
        return (3*y+1)//4, 'C'
    return (y+1)//4, 'V'


def addresses():
    """Read binary choices at actual forks after pruning C(1)."""
    frontier = {1: ''}
    seen = {1}
    for _ in range(11):
        children = {}
        for x, address in frontier.items():
            if x == 1 or x % 3 == 2:
                x, address = 4*x-1, address+'V'
                assert x not in seen
                seen.add(x)
            assert x > 1 and x % 3 != 2
            for label in ('V', 'AC'[x % 3]):
                y = walk(x, (ACV[label],), True)
                assert y not in seen and parent(y) == (x, label)
                seen.add(y)
                children[y] = address+label
        assert len(children) == 2*len(frontier)
        frontier = children
    for y, address in frontier.items():
        for letter in reversed(address):
            assert y > 1
            y, label = parent(y)
            assert label == letter
        assert y == 1
    print('PASS | reduced decision prefixes', len(frontier), 'vertices', len(seen))


def adjoint():
    """(21) for all pairs of indicator cells modulo R, retaining leaf names."""
    cells = 0
    for m in range(6):
        R = 60  # observes carrier, denominator and an independent prime
        B = 2**(m+1)
        inverse, forward = Counter(), Counter()
        for y in range(1, R*B+1):
            x, word, bits = y, '', 0
            while bits < m:
                x, label = parent(x)
                word = label+word
                bits += 1 if label == 'A' else 2
            inverse[word, x % R, y % R] += 1
        # Generate the chronological stopping words independently. Removing
        # the first letter must take the cost strictly below m.
        for size in range(m+1):
            for labels in product('ACV', repeat=size):
                word = ''.join(labels)
                cost = 2*size-word.count('A')
                if cost < m or (word and cost-(1 if word[0] == 'A' else 2) >= m):
                    continue
                M, D = 2**cost, 3**(size-word.count('V'))
                actions = [ACV[label] for label in word]
                for x in range(1, D*R+1):
                    y = walk(x, actions, True)
                    if y is not None:
                        # The common unit is 1/(BR). Each incidence on the
                        # right has weight (D/M)/(DR) in the integral.
                        forward[word, x % R, y % R] += B//M
        assert forward == inverse
        cells += len(inverse)
    print('PASS | nonempty labelled joint cells of (21)', cells)


def stationary():
    """Check the deterministic inverse on CRT representatives, including its
    remaining carrier digits. Aggregate by the initial and final cylinders.
    """
    mu3 = (11, 8, 2)
    mu9 = (23285, 9632, 4316, 5240, 6392, 2408, 17246, 17264, 1598)
    assert tuple(sum(mu9[j::3])*21 for j in range(3)) == tuple(a*87381 for a in mu3)
    # Derive the three balance equations from integer parents, with the
    # residue labels permuted to the source's A, B, C order.
    by_colour = dict(zip('ACB', mu3))
    assert tuple(by_colour[k] for k in 'ABC') == (11, 2, 8)
    incoming = Counter()
    for y in range(12):
        x, _ = parent(y)
        incoming['ACB'[x % 3]] += by_colour['ACB'[y % 3]]
    assert incoming == {c: 4*w for c, w in by_colour.items()}
    tests = 0
    for weights, last in ((mu3, 5), (mu9, 3)):
        Q, S = len(weights), sum(weights)
        for n in range(1, last+1):
            # Two observed final bits after at most 2n consumed bits.
            B = 4**(n+1)
            joint, final = Counter(), Counter()
            for y in range(Q*B):
                x = y
                for _ in range(n):
                    x = parent(x)[0]
                j = x % (4*Q)
                final[j] += weights[y % Q]
                joint[y % (2*Q), j] += weights[y % Q]
            assert final == {j: weights[j % Q]*(B//4) for j in range(4*Q)}
            # TV of each conditional law bounds every final event. Here
            # the initial event sees one bit (m=1) and a residue modulo Q.
            for i in range(2*Q):
                row = sum(joint[i, j] for j in range(4*Q))
                assert row == weights[i % Q]*(B//2)
                diff = sum(abs(4*S*joint[i, j]-row*weights[j % Q])
                           for j in range(4*Q))
                assert diff * 4**(Q*((n-1)//Q)) <= 8*S*row
                tests += 1
    print('PASS | stationary ABC weights (11,2,8)/21, conditional laws', tests)


def periods():
    """ISO.U02. Certify the order by all maximal proper divisors. Test
    the slice period after k charged steps on successive powers of 109.
    """
    for h in range(1, 6):
        modulus = 109**h
        order = 18*109**(h-1)
        for k in range(4):
            tick = pow(4, 3**k, modulus)
            period = order//gcd(order, 3**k)
            assert pow(tick, period, modulus) == 1
            for p in (2, 3, 109):
                if period % p == 0:
                    assert pow(tick, period//p, modulus) != 1
            assert (period % 3 != 0) == (k >= 2)
    print('PASS | order at 109 is 18, first free depth 2 through 109^5')


if __name__ == '__main__':
    boundaries()
    joins()
    addresses()
    adjoint()
    stationary()
    periods()
