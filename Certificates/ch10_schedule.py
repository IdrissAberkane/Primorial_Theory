"""Integer product checks of CRT entropy schedules and exact pooled laws."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def require(condition):
    if not condition:
        raise ArithmeticError('Entropy schedule check failed')


def interval_score(q, L):
    # Exp(L times the KL deficit), for the projection retaining volume q.
    k, r = divmod(L, q)
    return F(q**L * (k+1)**((k+1)*r) * k**(k*(q-r)), L**L)


def audit(scores, n, d):
    full = (1 << n) - 1
    require(all(v == 1 for m, v in enumerate(scores) if m.bit_count() <= d))
    pairs = 0
    for i, a in enumerate(scores):
        for j in range(i):
            require(a*scores[j] <= scores[i & j]*scores[i | j])
            pairs += 1
    for k in range(n+1):
        block = prod(v for i, v in enumerate(scores) if i.bit_count() == k)
        require(block**(n-d) <= scores[full]**(max(0, k-d)*comb(n, k)))
    return pairs, n+1


def orders():
    scores = [interval_score(q, 10) for q in (30, 15, 10, 5)]
    require(scores == [3**10, F(3, 2)**10, 1, 1])
    stages = []
    for q in (1, 2, 3, 6):
        row = [sum((x + j*(30//q)) % 30 < 10 for j in range(q)) for x in range(30)]
        support = sum(v > 0 for v in row)
        require(sum(row) == 10*q and len(set(row)-{0}) == 1)
        stages.append(support)
    require(stages == [10, 20, 30, 30])
    return stages


Q = (2, 3, 5, 7)
P = prod(Q)
S = list(product(*map(range, Q)))


def intervals():
    pairs = layers = 0
    for n in (2, 3, 4):
        moduli = [prod(q for i, q in enumerate(Q[:n]) if (1 << i) & m)
                  for m in range(1 << n)]
        for L in range(1, prod(Q[:n])+1):
            a, b = audit([interval_score(q, L) for q in moduli], n, 0)
            pairs += a
            layers += b
    return pairs, layers


def axis(row, i):
    sums = {}
    for pt, v in zip(S, row):
        j = pt[:i]+pt[i+1:]
        sums[j] = sums.get(j, 0) + v
    return [sums[pt[:i]+pt[i+1:]] / Q[i] for pt in S]


def modes(steps=12):
    checks = pairs = layers = 0
    for s in (1, 2, 3):
        mode = [prod((-1)**x if x < q-q%2 else 0
                     for x, q in zip(pt[:s], Q[:s])) for pt in S]
        size = prod(q-q%2 for q in Q[:s]) * prod(Q[s:])
        require(mode.count(1) == mode.count(-1) == size//2)
        require(mode.count(0) == P-size)
        initial = [F(1+h) for h in mode]
        scores = []
        for mask in range(16):
            row = initial
            for i in range(4):
                if not mask & (1 << i):
                    row = axis(row, i)
            require(sum(row) == P)
            require(all(v in (0, 1, 2) for v in row))
            scores.append(2**(2*row.count(2)))
        a, b = audit(scores, 4, s-1)
        pairs += a
        layers += b
        require(scores[15] == 2**size)
        row = initial
        runs = {0: 1}
        for t in range(1, steps+1):
            # First pool the four possible averages of the previous row.
            row = [sum(column)/4 for column in zip(*(axis(row, i) for i in range(4)))]
            decay = F(4-s, 4)**t
            require(row == [1+decay*h for h in mode])
            checks += P
            # Independently count the recorded sequences by their touched axes.
            next_runs = {}
            for mask, w in runs.items():
                for j in range(4):
                    m = mask | (1 << j)
                    next_runs[m] = next_runs.get(m, 0)+w
            runs = next_runs
            require(sum(runs.values()) == 4**t)
            require(sum(v for m, v in runs.items() if not m & ((1 << s)-1)) == (4-s)**t)
    return checks, pairs, layers


def vertical():
    # The row score is exp(row total * deficit), so all comparisons use integers.
    def score(row):
        n = sum(row)
        return F(len(row)**n * prod(k**k for k in row), n**n)
    count = 0
    for m in (3, 9):
        if m == 3:
            rows = list(product(range(4), repeat=m))[1:]
            waits = rows + [(16, 4, 1)]  # s=1 on the ternary wheel.
        else:
            rows = [(1, 0, 0)*3, (1,)*9, tuple(range(9))]
            waits = [(1, 0, 0)*3, (0, 1, 0)*3, (1,)*9, tuple(range(9))]
        for x in rows:
            for w in waits:
                support = [i for i in range(m) if w[i]]
                out = [sum(w[j]*x[(i-j) % m] for j in support) for i in range(m)]
                invariant = all(x[(i-j) % m] == x[(i-support[0]) % m]
                                for j in support for i in range(m))
                require(score(out) <= score(x)**(sum(w)-m*min(w)))
                require((score(out) == score(x)**sum(w)) == invariant)
                count += 1
    return count


if __name__ == '__main__':
    print("PASS | CRT supports across the two orders", *orders())
    print("PASS | 246 intervals, deficit inequalities for subset pairs and layers", *intervals())
    print("PASS | 36 recorded schedules by length and mode, pooled cells, subset pairs and layers", *modes())
    print("PASS | vertical contraction and zero-gain tests", vertical())
