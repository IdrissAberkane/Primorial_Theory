#!/usr/bin/env python3
"""CH04. Run python3 -B Certificates/ch04_slices.py.

Formal ACV words in the odd coordinate, including the legal C loop at 1.
For every tested clock, sample actual modular executions, group them by
observed residue, and compare with the order and ternary cylinder formulas.
TV and energy identities are checked after clearing denominators.
"""
from collections import Counter
from functools import lru_cache
from math import gcd, lcm

ROOTS = (1, 3, 5, 9, 31, 145)
WORDS = ('', 'A', 'AA', 'C', 'V', 'AC', 'CA', 'AVC', 'VCA', 'CVAV', 'AAC')
MODULI = (1, 5, 7, 13, 19, 25, 35, 49, 109, 545)
POWERS = (1, 3, 9, 27, 81)
EXAMPLES = {
    # k: (launch, Y_0, period, first conditional cycle modulo 27)
    0: (0, 1, 18, (1, 19, 10)),
    1: (1, 3, 6, (3, 24, 18, 12, 6, 0, 21, 15, 9)),
    2: (4, 151, 2, (16, 3, 17, 4, 18, 5, 19, 6, 20, 7, 21, 8, 22,
                    9, 23, 10, 24, 11, 25, 12, 26, 13, 0, 14, 1, 15, 2)),
}


def require(ok, *case):
    if not ok:
        raise ArithmeticError(case)


@lru_cache(None)
def order(m):
    require(gcd(m, 6) == 1, m)
    x = 1 % m
    for t in range(1, m+1):
        x = 4*x % m
        if x == 1 % m:
            return t
    raise ArithmeticError(m)


def replay(x, word):
    for letter in word:
        if letter == 'V':
            x = 4*x+1
        else:
            x, rem = divmod((2 if letter == 'A' else 4)*x-1, 3)
            if rem:
                return None
    return x


def affine(word):
    # w(x) = (a*x + b)/D
    a, b, D = 1, 0, 1
    for letter in word:
        m, delta, d = {'A': (2, -1, 3), 'C': (4, -1, 3), 'V': (4, 1, 1)}[letter]
        a, b, D = m*a, m*b+delta*D, d*D
    return a, b, D


def launch(x, word, D):
    hits = []
    for t in range(2*D):
        if replay(x, word) is not None:
            hits.append(t)
        x = 4*x+1
    require(len(hits) == 2 and hits[1]-hits[0] == D, word, hits)
    return hits[0]


def orbit(x, word, t0, D, length):
    """Keep all output residues by retaining D times the desired precision.

    The extra factor 2 preserves oddness. Every exact division by 3
    consumes at most one factor of 3 in the input precision.
    """
    precision = 2*lcm(*MODULI, *POWERS)
    modulus = D*precision
    start = replay(x, 'V'*t0)
    state = start % modulus
    out = []
    for j in range(length):
        y = replay(state, word)
        require(y is not None and y > 0 and y % 2, x, word, j)
        if j < 3:
            exact = replay(replay(start, 'V'*(D*j)), word)
            require(y % precision == exact % precision, x, word, j, 'lift')
        out.append(y % precision)
        state = (4**D * state + (4**D-1)//3) % modulus
    return out


def windows(cycle, Q, c, counts):
    K = Q//c
    # The observed list contains three complete periods in index order.
    base = cycle[0] % c
    require(sorted(cycle[:K]) == list(range(base, Q, c)), Q, c, 'cylinder')
    require(cycle == cycle[:K]*3, Q, c, 'conditional period')
    for start, N in ((0, K), (1, 1), (2, max(K-1, 1)), (0, K+1), (K-1, 2*K+1)):
        hist = [0]*Q
        for y in cycle[start:start+N]:
            hist[y] += 1
        require(sum(hist) == N, Q, c, start, N)
        j = N % K
        boundary = j*(K-j)
        tv_num = N*(Q-min(N, K)) if c > 1 else boundary
        require(sum(abs(Q*w-N) for w in hist) == 2*tv_num, Q, c, N, 'TV')
        require(Q*sum(w*w for w in hist)-N*N == (c-1)*N*N+c*boundary,
                Q, c, N, 'energy')
        counts['windows'] += 1
        counts['incomplete'] += int(j != 0)


def test(x, word, counts):
    a, b, D = affine(word)
    k = word.count('A') + word.count('C')
    require(D == 3**k, D, word)
    t0 = launch(x, word, D)
    periods = {}
    for M in MODULI:
        m = M//gcd(M, 3*x+1)
        tau = order(m)
        periods[M] = tau//gcd(tau, D)
    R = max(POWERS)
    span = 3*max(lcm(T, R) for T in periods.values())
    ys = orbit(x, word, t0, D, span)
    counts['clocks'] += 1
    sign = (-1)**word.count('A')
    for j in range(R):
        for step in (1, 3, 9, 27):
            require((ys[j+step]-ys[j]-sign*step) % (3*step) == 0,
                    x, word, j, step, 'odd-coordinate slope')
            counts['slopes'] += 1
    for M, T in periods.items():
        inverse = pow(3*D, -1, M)
        offset = (3*b-a)*inverse % M
        u = a*pow(4, t0, M)*inverse % M
        require(gcd(u, M) == 1, M, u)
        observed = [y % M for y in ys[:3*lcm(T, R)]]
        for j, value in enumerate(observed):
            require(value == (offset + u*(3*x+1)*pow(4, D*j, M)) % M,
                    x, word, M, j, 'affine orbit')
        require(len(set(observed[:T])) == T and observed == observed[:T]*(len(observed)//T),
                x, word, M, T, 'minimal period')
        counts['periods'] += 1
        counts['shortened'] += int(T < order(M)//gcd(order(M), D))
        for Q in POWERS:
            c, joint = gcd(Q, T), lcm(Q, T)
            groups = {}
            for j in range(3*joint):
                groups.setdefault(observed[j], []).append(ys[j] % Q)
            require(len(groups) == T, M, T)
            for j0, residue in enumerate(observed[:T]):
                cycle = groups[residue]
                require(cycle == [y % Q for y in ys[j0:3*joint:T]], M, Q, j0)
                windows(cycle, Q, c, counts)
                counts['slices'] += 1
                counts['proper'] += int(c > 1)
                if c < Q:
                    require((cycle[1]-cycle[0]-sign*T) % (3*c) == 0,
                            x, word, M, Q, 'conditional slope')
                if x == 1 and word == 'A'*k and M == 109 and Q == 27 and j0 == 0:
                    require(t0 == (3**k-1)//2, k, t0)
                    require((t0, ys[0], T, tuple(cycle[:Q//c])) == EXAMPLES[k], k)
                    print(f'109 | k={k} t0={t0} Y0={ys[0]} slice={residue} T={T} c={c} K={Q//c}')
        if x == 145 and M == 109:
            require(T == 1, 'root cancellation', word)


if __name__ == '__main__':
    counts = Counter()
    for x in ROOTS:
        for word in WORDS:
            test(x, word, counts)
    print('PASS | exact ACV numerical slices', dict(counts))
