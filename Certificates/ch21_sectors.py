"""Finite sector extrema from visit vectors and direct enumeration of progressions."""
from collections import Counter
from itertools import product
from math import gcd, prod


def require(test):
    if not test:
        raise ArithmeticError('sector identity failed')


def subsets(n):
    for bits in range(1 << n):
        yield tuple(i for i in range(n) if (bits >> i) & 1)


def ticks(Q, q):
    return range(0, Q, Q//q)


def profiles(Q, J, steps):
    """Direct count suprema, in units of 1/Q. The prefix after a tick is its right limit."""
    grid = Counter()
    W = sum(map(len, J.values()))
    for q, indices in J.items():
        for r in ticks(Q, q):
            grid[r] += len(indices) * (Q//q)
    keys = sorted(grid)
    for d in steps:
        D, B = 0, 0
        for a in range(Q):
            obs = Counter(((a+d*i) % q)*(Q//q)
                          for q, ind in J.items() for i in ind)
            hits = drift = bottom = top = lo = hi = 0
            for r in keys:
                bottom = min(bottom, hits - W*r)
                hits += Q*obs[r]
                top = max(top, hits - W*r)
                drift += Q*obs[r]-grid[r]
                lo, hi = min(lo, drift), max(hi, drift)
            require(hits == Q*W and drift == 0)
            D, B = max(D, top-bottom), max(B, hi-lo)
        yield d, D, B


def folded(q, ind, d):
    count = Counter(i % q for i in ind)
    inv = pow(d, -1, q)
    return [max(sum(count[(u+inv*h) % q] for h in range(k))
                for u in range(q)) for k in range(q+1)]


def ceiling(x, q):
    return -((-x)//q)


def affine_test():
    require(max(folded(7, (0, 1, 3), d)[3] for d in range(1, 7)) == 2)
    S = (3, 5)
    Q = prod(S)
    steps = [d for d in range(Q) if gcd(d, Q) == 1]
    cases = 0
    for A, B in product(subsets(3), subsets(5)):
        J = {3:A, 5:B}
        W = len(A)+len(B)
        for d, D, _ in profiles(Q, J, steps):
            C = {q:folded(q, ind, d) for q, ind in J.items()}
            require(D == max(sum(Q*C[q][r*q//Q+1] for q in S)-W*r
                             for r in range(Q)))
            cases += 1
    return cases


def rectangle():
    S = (5, 7)
    Q = prod(S)
    T = 2*Q
    steps = [d for d in range(Q) if gcd(d, Q) == 1]
    positions = sorted({r for q in S for r in ticks(Q,q)})
    cases = interpolations = 0
    for L in range(1,Q+1):
        J = {q:range(L) for q in S}
        j = {q:L % q for q in S}
        def hits(q,k):
            return L//q*k + min(j[q],k)
        def tent(q,k):
            return Q*min(j[q], k)-Q//q*j[q]*k
        D = max(sum(Q*hits(q, t*q//Q+1)-L*t for q in S) for t in positions)
        B = max(sum(tent(q, (x+t)*q//Q+1-ceiling(x*q,Q)) for q in S)
                for x in positions for t in range(Q))
        observed = list(profiles(Q, J, steps))
        require(max(z[1] for z in observed)==D and max(z[2] for z in observed)==B)
        require(observed[0] == (1,D,B))
        cases += Q*len(steps)
        HH = []
        quantiles = []
        for m in range(T+1):
            H = sum(min(T*j[q], m*q)-m*j[q] for q in S)
            HH.append(H)
            quantiles.append(sum(q for q in S if T*j[q]<m*q)
                            <= sum(S)-sum(j.values())
                            <= sum(q for q in S if T*j[q]<=m*q))
            raw = sum(tent(q, ceiling((x+m)*q,T)-ceiling(x*q,T))
                      for x in range(T) for q in S)
            require(raw == Q*H)
            interpolations += 1
        require(quantiles == [h==max(HH) for h in HH])
        require(0 <= 2*B-max(HH) <= sum(T//q*max(j[q],q-j[q]) for q in S if j[q]))
        if L == 9:
            require((D,B,max(HH))==(154,64,120))
    return cases, interpolations


def mixed():
    S = (3,5,7)
    Q = prod(S)
    angles = [(49 % q)*(Q//q) for q in S]
    strip = [(n%7)*(Q//7) for n in range(49,56)]
    E = angles[:2]+strip
    widths = {0} | {(a-b) % Q for a in E for b in E}
    def limit(t, values):
        return max(sum(Q*((r-x) % Q <= t)-t for r in values) for x in E)
    A = max(limit(t,angles[i:j]) for i in range(3) for j in range(i+1,4)
            for t in widths)
    require(5*A == 8*Q)
    require(sum(10*(10*((r-26) % Q) < Q)-1 for r in E) == 11)
    cases = 0
    for t in widths:
        target = limit(t,E)
        for V in subsets(7):
            col = Q*folded(7,V,1)[t*7//Q+1] - t*len(V)
            for U in subsets(3):
                bands = sum(i-1 not in U for i in U)
                row = min((Q-t)*len(U), bands*A)
                twice = int(2 in U and 0 in V)
                missed = len(E)-len(U)-len(V)+twice
                require(target <= row+col+(Q-t)*missed+t*twice)
                cases += 1
    return cases


if __name__ == '__main__':
    affine = affine_test()
    rect, inter = rectangle()
    print(f'Window sectors: {affine} mask/step pairs, {rect} progressions, '
          f'{inter} interpolations, {mixed()} mixed bounds.')
