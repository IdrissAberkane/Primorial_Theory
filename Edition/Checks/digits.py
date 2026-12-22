"""Independent finite tests for the Euclidian division chapter."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd, lcm, prod
from pathlib import Path
from xml.etree import ElementTree


def prefixes():
    count = 0
    for menu in combinations_with_replacement(range(1, 8), 3):
        M = lcm(*menu)
        turn = {tuple(n % b for b in menu): n for n in range(M)}
        assert len(turn) == M
        for word in product(*(range(b) for b in menu)):
            ok = all((word[i]-word[j]) % gcd(menu[i], menu[j]) == 0
                     for i, j in combinations(range(len(menu)), 2))
            assert (word in turn) == ok
        for a in range(-4, 5):
            for L in {1, M, M+1, 3*M+2, max(1, M-1)}:
                seen = Counter(tuple(n % b for b in menu) for n in range(a, a+L))
                h, s = divmod(L, M)
                assert len(seen) == min(M, L)
                assert all(seen[w] == h + ((n-a) % M < s) for w, n in turn.items())
                count += 1
    # A nonuniform tree, testing 2 then either 4 or 3.
    stamp = lambda n: (n % 2, n % (4 if n % 2 else 3))
    leaves = {stamp(n): (n, 4 if n % 2 else 6) for n in reversed(range(12))}
    assert sum(Fraction(1, m) for _, m in leaves.values()) == 1
    for L in range(1, 45):
        separates = True
        for a in range(-4, 8):
            obs = Counter(map(stamp, range(a, a+L)))
            separates &= len(obs) == L
            err = sum(abs(Fraction(obs[w], L) - Fraction(1, m))
                      for w, (_, m) in leaves.items())
            exact = sum(abs(int((r-a) % m < L % m) - Fraction(L % m, m))
                        for r, m in leaves.values()) / L
            assert err == exact and (err == 0) == (L % 12 == 0)
        assert separates == (L <= 4)
    print(count, 'prefix windows and 528 windows on an adaptive tree.')


def plans():
    """Compare the state reduction with recursion on the actual live sets.
    Store total cost across the population, so all arithmetic is integral.
    """
    @lru_cache(None)
    def state(M, m):
        if m <= 1:
            return 0
        costs = []
        for b, c in menu:
            t = b // gcd(b, M)
            if t > 1:
                h, s = divmod(m, t)
                extra = s * state(M*t, h+1) if s else 0
                costs.append(c*m + extra + (t-s)*state(M*t, h))
        return min(costs, default=float('inf'))

    @lru_cache(None)
    def sites(live):
        if len(live) <= 1:
            return 0
        costs = []
        for b, c in menu:
            parts = defaultdict(list)
            for x in live:
                parts[x % b].append(x)
            if len(parts) > 1:
                costs.append(c*len(live) + sum(sites(tuple(a)) for a in parts.values()))
        return min(costs, default=float('inf'))

    total = 0
    for mods in [(2, 3), (2, 4, 6), (3, 4, 5), (4, 6, 8)]:
        for prices in product((0, 1, 3), repeat=len(mods)):
            menu = tuple(zip(mods, prices))
            state.cache_clear()
            sites.cache_clear()
            for L in range(1, min(32, lcm(*mods)+3)):
                answer = state(1, L)
                for a in (-9, 0, 1, 18):
                    assert sites(tuple(range(a, a+L))) == answer
                    total += 1
                if menu == ((2, 1), (3, 1)) and L == 5:
                    assert answer == 9
    print(total, 'optimal mean costs, including impossible menus and zero prices.')


def turns(readings):
    """Count all-zero answers at every offset, so labels need no separate loop.
    For each n enumerate exactly the offsets putting it in the zero blocks.
    """
    periods = tuple(a*d for a, d in readings)
    H = lcm(*periods)
    hits = Counter()
    for n in range(H):
        hits.update(product(*[[(h-n) % t for h in range(a)]
                              for (a, _), t in zip(readings, periods)]))
    return H, periods, hits


def pairs():
    n = 0
    options = [(a, d) for d in range(2, 8) for a in range(1, 7) if a*d <= 14]
    for first, second in combinations_with_replacement(options, 2):
        H, (t, u), hits = turns((first, second))
        g = gcd(t, u)
        A, D = first
        B, E = second
        a, b = A % g, B % g
        for x, y in product(range(t), range(u)):
            left = {(z-x) % g for z in range(a)}
            right = {(z-y) % g for z in range(b)}
            assert g*hits[x, y] == A*B + g*len(left & right) - a*b
            assert (hits[x, y] == 0) == (A < g and B < g and not left & right)
            n += 1
        counts = [hits[-i*A % t, -j*B % u] for i, j in product(range(D), range(E))]
        assert sum(counts) == H
        assert (min(counts) == max(counts)) == (a*b == 0)
        assert g*max(counts) == A*B + g*min(a, b) - a*b
        assert g*min(counts) == A*B + g*max(0, a+b-g) - a*b
    print(n, 'two-reading offset counts, unshifted extrema and empty pairs.')


def graph():
    cases = phases = 0
    choices = [(a, d) for d in range(2, 7) for a in range(1, 6) if a*d <= 10]
    for length in (2, 3, 4):
        for readings in combinations_with_replacement(choices, length):
            H, periods, hits = turns(readings)
            F = prod(d for _, d in readings)
            # Look for a cyclic order on any subset, independently of sink removal.
            cyclic = any(all(readings[i][0] % gcd(periods[i], periods[j])
                             for i, j in zip(p, p[1:]+p[:1]))
                         for k in range(2, length+1)
                         for p in permutations(range(length), k) if p[0] == min(p))
            hi = max(hits.values())
            lo = 0 if len(hits) < prod(periods) else min(hits.values())
            assert (lo == hi) != cyclic
            if cyclic:
                assert lo*F < H < hi*F
            if all(gcd(u[0], v[0]) == 1 for u, v in combinations(readings, 2)):
                counts = Counter(tuple(n//a % d for a, d in readings) for n in range(H))
                assert max(counts.values()) == hi
                assert (min(counts.values()) if len(counts) == F else 0) == lo
            cases += 1
            phases += prod(periods)
    print(cases, 'graphs,', phases, 'joint offsets, including repeated and composite outputs.')

def differences(ps):
    total = 0
    for start in range(1, ps[0]):
        ways = {start: ps[0]-start}
        for p in ps[1:]:
            step = Counter()
            for d, w in ways.items():
                h = d % p
                if h:
                    step[h] += w*(p-h)
                    step[h-p] += w*h
            ways = step
            if ps[0] == 2:
                assert sum((-1 if d % 2 else 1)*abs(d)*w for d, w in ways.items()) == 0
        total += sum(w for d, w in ways.items() if (d-start) % ps[0] == 0)
    return 2*total


def cycles():
    cases = 0
    for pp in ((2, 3, 5), (3, 5, 7), (2, 3, 5, 7), (2, 5, 7, 11),
               (3, 5, 7, 11), (2, 3, 5, 7, 11), (2, 3, 5, 7, 11, 13)):
        N = prod(pp)
        for tail in permutations(pp[1:]):
            ps = (pp[0],) + tail
            table = Counter(tuple(n//ps[i-1] % p for i, p in enumerate(ps))
                            for n in range(N))
            V = N - len(table)
            Q = sum(c*(c-1) for c in table.values())
            assert Q == differences(ps)
            assert max(table.values()) == ps[0] == table[(0,)*len(ps)]
            assert prod(p-1 for p in ps) <= V <= N-N//ps[0]
            assert 2*V <= Q <= ps[0]*V
            for i, p in enumerate(ps):
                marginal = Counter()
                for y, c in table.items():
                    marginal[y[:i]+y[i+1:]] += c
                assert len(marginal) == N//p and set(marginal.values()) == {p}
            if ps[0] == 2:
                assert V <= N//2-N//(2*pp[1])
                if ps == pp:
                    assert V == N//2-N//(2*pp[1])
            if ps == (2, 3, 5):
                assert table[0, 0, 1] == 0
                assert Counter(table.values()) == {1: 10, 2: 10}
            if ps == (2, 3, 7, 5):
                assert V == 66
            cases += 1
    # Propagate integer weights on much larger wheels without listing the columns.
    more = [p for p in range(3, 500, 2) if all(p % i for i in range(2, p))]
    for j in range(9):
        pp = (2, *more[j:])
        assert differences(pp) == prod(pp)*(pp[1]-1)//pp[1]
    print(cases, 'full digit cycles, every one-axis deletion and nine large recurrences.')


def windows():
    """Compare direct sliding counts with both the spacing and deficit identities."""
    checks = spacings = 0
    drawing = ElementTree.parse(Path(__file__).parents[1]/'Figures'/'digits.svg')
    assert len(drawing.findall('.//*[@data-cycle]')) == 2
    for ps in ((2, 3, 5), (2, 5, 3), (2, 3, 5, 7), (2, 3, 7, 5), (3, 5, 7)):
        N = prod(ps)
        words = [tuple(n//ps[i-1] % p for i, p in enumerate(ps)) for n in range(N)]
        R = [sum(words[n] == words[(n+j) % N] for n in range(N)) for j in range(N)]
        for j, r in enumerate(R):
            sizes = []
            for i, p in enumerate(ps):
                m = p*ps[(i+1) % len(ps)]
                sizes.append(max(0, p-min(j % m, -j % m)))
            assert prod(sizes) == r
            if j and r:
                assert gcd(j, N) == 1
            spacings += 1
        if ps[0] != 2:
            continue
        if list(ps) == sorted(ps):
            assert sum(r > 0 for r in R[1:]) == 2**(len(ps)-1)
        if N == 30:
            group = drawing.find('.//*[@data-cycle="' + ''.join(map(str, ps)) + '"]')
            drawn = sorted(tuple(map(int, path.get('data-pair').split(',')))
                           for path in group.findall('./*[@data-pair]'))
            assert drawn == [(i,j) for i,j in combinations(range(N),2) if words[i]==words[j]]
        if ps == (2, 5, 3):
            assert {j: r for j, r in enumerate(R) if r} == {0:30, 1:8, 11:2, 19:2, 29:8}
        if ps == (2, 3, 5):
            assert {j: r for j, r in enumerate(R) if r} == {0:30, 1:8, 13:2, 17:2, 29:8}
        v = N-len(set(words))
        cap = N//2-N//(2*min(ps[1:]))
        totals = [0]*(3*N+1)
        holes = [0]*(N+1)
        for start in range(N):
            # Histogram of multiplicities. Keeping a count for zero ensures
            # that unseen words contribute to the deficit independently.
            visits = Counter()
            levels = Counter({0: N})
            holes[0] += N
            for L in range(1, 3*N+1):
                y = words[(start+L-1) % N]
                levels[visits[y]] -= 1
                visits[y] += 1
                levels[visits[y]] += 1
                h, s = divmod(L, N)
                loss = sum(m*max(0,L-N*i) for i,m in levels.items())
                totals[L] += loss
                if L <= N:
                    holes[L] += levels[0]
                    assert levels[0]*L == loss
                bound = (L*cap + s*min(N-2*cap, N-s) if h else
                         s*(N-s+min(cap,s//2)))
                assert s*(N-s) <= loss <= bound
                checks += 1
        for s in range(N+1):
            assert holes[s] == N*(N-s) + sum((s-j)*R[j] for j in range(1,s))
            if 0 < s < N:
                assert holes[s+1]-2*holes[s]+holes[s-1] == R[s]
        for L in range(N, 3*N+1):
            s = L % N
            assert totals[L] == N*L*v + s*(N-s)*(N-2*v)
        if v == cap:
            visits = Counter(words)
            paired = sorted(words, key=lambda x: (-visits[x],x))
            seen = Counter()
            for L, word in enumerate(paired*3, 1):
                seen[word] += 1
                cost = sum(max(0,L-N*seen[w]) for w in visits) + L*v
                h,s = divmod(L,N)
                assert cost == (L*v + s*min(N-2*v,N-s) if h else
                                s*(N-s+min(v,s//2)))
    print(spacings, 'repeat spacings and', checks, 'count deficits, inverse and extrema.')


if __name__ == '__main__':
    prefixes()
    plans()
    pairs()
    graph()
    windows()
    cycles()
