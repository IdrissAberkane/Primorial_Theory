"""CH07. Exact first waits for a V prefix followed by a stopping suffix.
The coordinate is u=(x+1)/2. Words execute left to right. The radius
counts initial V steps only, including zero and allowing the root C loop
before deletion. No bound on shortest unrestricted words is tested.
"""
from collections import Counter, defaultdict
from functools import lru_cache


def require(test, *detail):
    if not test:
        raise ArithmeticError(detail)


def orbit(u, t):
    return ((3 * u - 1) * 4**t + 1) // 3


def walk(u, word):
    for letter in word:
        if letter == 'A':
            if u % 3:
                return None
            u = 2*u // 3
        elif letter == 'C':
            if u % 3 != 1:
                return None
            u = (4*u - 1) // 3
        else:
            require(letter == 'V')
            u = 4*u - 1
    return u


def affine(word):
    M, d, D = 1, 0, 1
    for letter in word:
        b, c, r = {'A': (2, 0, 3), 'C': (4, 1, 3), 'V': (4, 1, 1)}[letter]
        M, d, D = b*M, b*d + c*D, r*D
    return M, d, D


@lru_cache(None)
def leaves(m):
    if m <= 0:
        return ('',)
    return tuple(w + a for a, e in zip('ACV', (1, 2, 2)) for w in leaves(m-e))


def decode(m, y):
    """Independently read a parent from an integer extension of a cell."""
    word = ''
    while m > 0:
        if not y % 2:
            y, m, word = 3*y//2, m-1, 'A'+word
        elif y % 4 == 1:
            y, m, word = (3*y+1)//4, m-2, 'C'+word
        else:
            y, m, word = (y+1)//4, m-2, 'V'+word
    return word


@lru_cache(None)
def clock(period):
    times = {}
    u = 0
    for t in range(period):
        require(u not in times, period, t)
        times[u] = t
        u = (4*u-1) % period
    require(u == 0 and len(times) == period)
    return times


def offsets(m):
    H = 3**(m-1)
    times = clock(H)
    return sorted({0} | {times[(3**i * pow(2, -i-2, H)) % H] for i in range(m-1)})


def law(m, r, t, S):
    if r or m < 2:
        return t + 3**m * (3**r - 1)
    H = 3**(m-1)
    return max(t, max((t+s) % H for s in S))


def gap_histogram(m, S):
    """Differences of the cyclic-gap cumulative counts for r=0."""
    h = 3**(m-1)
    gaps = [b-a for a, b in zip(S, S[1:] + [h])]
    require(sum(gaps) == h and len(gaps) == m)
    return Counter({z: sum(g >= h-z for g in gaps) if z < h else 1
                    for z in range(3*h)})


def model(m, r, stats):
    """All stopping leaves, direct prefix checks on every launch residue."""
    Q = 3**r
    lookup = defaultdict(list)
    for word in leaves(m):
        M, d, D = affine(word)
        period = D*Q
        require(M in (2**m, 2**(m+1)) and len(word) <= m and D <= 3**m)
        beta = (-d * pow(D, -1, M)) % M
        phases = []
        for a in range(Q):
            target = ((d + D*a) * pow(M, -1, period)) % period
            phases.append(clock(period)[target])
        # Every launch is tested with actual, positive representatives.
        for u in range(1, period+1):
            y = walk(u, word)
            require((y is not None) == ((M*u-d) % D == 0), u, word)
            if y is not None:
                require(y > 0 and y % M == beta and D*y == M*u-d)
                require(phases[y % Q] == clock(period)[u % period])
        lookup[beta % (2**m)].append((word, period, tuple(phases)))
        stats['leaf checks'] += 1
        stats['direct launches'] += period
    require(len(lookup) == 2**m)
    for beta, options in lookup.items():
        labels = {w for w, _, _ in options}
        require(labels == {decode(m, beta + j*2**m) for j in (1, 2)})
        require(len(options) == len(labels))
        if beta == 0:
            require(labels == {'A'*m})
        else:
            require(min(period for _, period, _ in options) <= Q*3**(m-1))
        if len(options) == 2:
            require(len({w[1:] for w in labels}) == 1)
            require({w[0] for w in labels} == {'C', 'V'})
            stats['ambiguous cells'] += 1
        stats['binary cells'] += 1
    return lookup


def first_times(m, r, u, options, stats):
    Q = 3**r
    first = {}
    for beta, leaves_beta in options.items():
        for word, period, phases in leaves_beta:
            zero = clock(period)[u % period]
            for a, phase in enumerate(phases):
                t = (phase-zero) % period
                key = (beta, a)
                if key not in first or t < first[key]:
                    first[key] = t
                if u <= 3:
                    y = walk(orbit(u, t), word)
                    require(y is not None and y % Q == a and y % 2**m == beta)
                    if u == 1 and t == 0 and word.startswith('C'):
                        require(y == walk(1, word.lstrip('C')))
                        stats['deleted loop tests'] += 1
                    stats['positive endpoints'] += 1
    require(len(first) == Q*2**m)
    stats['joint cells'] += len(first)
    return first


def test(m, r, stats):
    options = model(m, r, stats)
    P = 3**m
    Q = 3**r
    S = offsets(m) if m >= 2 else []
    histogram = Counter()
    examples = []
    for u in range(1, max(P*Q, 3)+1):
        first = first_times(m, r, u, options, stats)
        t = (-clock(P)[u % P]) % P
        if u == 1:
            require(t == (P-1)//2)
        require(sorted(first[0, a] for a in range(Q)) == [t+j*P for j in range(Q)])
        radius = max(first.values())
        require(radius == law(m, r, t, S), m, r, u, radius, t)
        if r and m:
            require(all(v < radius for (beta, _), v in first.items() if beta))
        if not r and m >= 2:
            require(first[2**(m-1), 0] == (t-1) % (P//3))
        if u <= P:
            histogram[radius] += 1
        if u <= 3:
            examples.append(radius)
        stats['root checks'] += 1
    if r or m < 2:
        require(histogram == Counter(range(P*(Q-1), P*Q)))
    else:
        require(histogram == gap_histogram(m, S))
        stats['gap laws'] += 1
    stats['histograms'] += 1
    return examples


def run():
    stats = Counter()
    for m in range(7):
        for r in range(3 if m < 6 else 2):
            examples = test(m, r, stats)
            if m == 3:
                require(examples == [[13, 5, 12], [67, 56, 66], [229, 218, 228]][r])
                print('EXACT | m=3, r=', r, 'radii at u=1,2,3', examples)
    require(offsets(3) == [0, 3, 8])
    require(walk(orbit(2, 5), 'AC') == 1517)
    print('PASS | exact steering', dict(stats))


if __name__ == '__main__':
    run()
