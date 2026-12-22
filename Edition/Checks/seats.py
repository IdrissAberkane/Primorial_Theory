"""Integer checks for the mixed-radix phase schedules. No floating-point powers."""
from itertools import product, combinations
from math import comb, lcm, prod
from random import Random


def v3(x):
    assert x
    v = 0
    while x % 3 == 0:
        v += 1
        x //= 3
    return v


def blocks(n):
    B = lcm(*range(1, n))
    lists = []
    for r in reversed(range(1, n)):
        lists.append([(k, u) for k in range(r+1) for u in range(r+1)
                      if comb(r, k) >> u & 1])
    bases = [len(t) for t in lists]
    weights = [B*prod(bases[j:])//j for j in range(1, n)]
    cvec = [(b-1)*w for b, w in zip(bases, weights)]
    data = []
    last = -1
    for digits in product(*map(range, bases)):
        h = sum(w*a for w, a in zip(weights, digits))
        assert last < h
        last = h
        ks, us = zip(*(t[a] for t, a in zip(lists, digits)))
        data.append((h, sum(ks), sum(us)))
    assert last == sum(cvec) < B*len(data)
    return B, cvec, data


def moments():
    for n in range(2, 7):
        B, cv, data = blocks(n)
        if n > 4:
            continue
        c = sum(cv)
        for L in range(1, 5):
            H = 3**(L-1)
            for t in range(1, n+2):
                v = sum(min(t, j)*z for j, z in enumerate(cv, 1)) + max(0, n-t)*L
                m = 3**(v+1)
                # Sum directly over all seats, without evaluating any digit factors.
                result = sum(pow(3, B*x+a+t*(c-h), m)*pow(2, U-H*K-a, m)
                             for x, (h, K, U) in enumerate(data) for a in range(B))
                assert result % m in (3**v, 2*3**v)


class Schedule:
    def __init__(self, n, b, start, letter):
        B, cv, data = blocks(n)
        D, c = B*len(data), sum(cv)
        assert b >= max(D, 1+c+n) and start > 0 and start % 2 == 1
        self.b, self.start, self.letter = b, start, letter
        self.size = 3**b
        self.R = n*n*b
        self.d = d = 2+(n*n-1)*D
        G = 3**((n+1)*b+6*d)
        self.rules = [(0, 0, 2*3**d)]
        for g in range(1, n*n):
            i = len(self.rules)
            L, e = divmod(g*b-i-c, n)
            assert 1 <= L <= n*b
            S, H = d+L+e, 3**(L-1)
            for h, K, U in data:
                for a in range(B):
                    self.rules.append((g, 3*g*G+H*K-U+a, -2*3**(S+c-h)))
        self.last = 3*n*n*G
        self.end = self.last + {'A': 1, 'C': 2}[letter]
        self.base = [0]+[1]*(n*n-1)
        E = self.exponents(self.base)
        assert len(E) == d+1
        m = 3**(d+1)
        residue = (3*start+1-sum(3**i*pow(2, -E[i], m) for i in range(1, d+1))) % m
        w = 0
        for j in range(d):
            mm = 3**(j+2)
            w, = [v for a in range(3) if pow(4, -(v := w+a*3**j), mm) == residue % mm]
        self.w = w or 3**d
        self.rules[0] = (0, 2*self.w, 2*3**d)
        self.pattern = self.budget = None
        self.replay(self.base)

    def exponents(self, settings):
        return [v+a*settings[g] for g, v, a in self.rules] + [self.last, self.end]

    def replay(self, settings):
        E = self.exponents(settings)
        assert 0 < E[0] and E[0] % 2 == 0
        # Work forward in Z=3x+1, retaining one extra trit for each exact division.
        m = 3**(self.R+self.d+1)
        z = (3*self.start+1)*pow(2, E[0], m) % m
        cost = E[0]//2
        letters = ''
        for left, right in zip(E, E[1:]):
            gap = right-left
            assert gap >= 1 and z % 3 == 1
            x = (z-1)//3
            assert x % 3 == (2 if gap % 2 else 1)
            letters += 'A' if gap % 2 else 'C'
            cost += (gap-1)//2
            m //= 3
            z = x*pow(2, gap, m) % m
        assert letters[-1] == self.letter and z % 3 == 1 and m == 3**(self.R+1)
        assert cost*2 + self.d + letters.count('C') == self.end
        if self.pattern is None:
            self.pattern, self.budget = letters, cost
        assert (letters, cost) == (self.pattern, self.budget)
        return (z-1)//3

    def change(self, bg, g, a):
        s = list(bg)
        s[g] = a + int(g != 0)
        return self.replay(s)

    def solve(self, target):
        settings = list(self.base)
        for g in range(len(settings)):
            q = self.size**(g+1)
            chosen, = [a for a in range(self.size) if self.change(settings, g, a) % q == target % q]
            settings[g] = chosen+int(g != 0)
        assert self.replay(settings) == target
        return settings


def main():
    moments()
    rng = Random(213)
    pairs = 0
    for n, b in [(2, 4), (3, 13)]:
        costs = set()
        patterns = set()
        for start, letter in product([1, 3, 101], 'AC'):
            lab = Schedule(n, b, start, letter)
            costs.add(lab.budget)
            patterns.add(lab.pattern)
            N = lab.size
            for bg in [lab.base, [a+N-1 for a in lab.base],
                       [a+rng.randrange(N) for a in lab.base]]:
                for g in range(n*n):
                    probes = range(N) if n == 2 else [0, 1, 3, N//3, N-1]
                    outputs = {a: lab.change(bg, g, a) for a in probes}
                    if n == 2:
                        assert len({(v//N**g) % N for v in outputs.values()}) == N
                    for a, a1 in combinations(probes, 2):
                        assert v3(outputs[a]-outputs[a1]) == g*b+v3(a-a1)
                        pairs += 1
            if n == 2:
                for target in [0, 1, 3**lab.R-1, rng.randrange(3**lab.R)]:
                    lab.solve(target)
        assert len(costs) == 1 and len(patterns) == 2
    print('PASS seat moments, carries, forward replay,', pairs, 'distances and 24 inversions.')


if __name__ == '__main__':
    main()
