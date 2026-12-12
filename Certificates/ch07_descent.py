"""CH07. Verify the parent test, component partition and simultaneous phase witnesses.
Integer arithmetic only. Lists of branch labels here are chronological.
"""
from collections import Counter
from math import gcd


def require(ok):
    if not ok:
        raise ArithmeticError('failed CH07 descent check')


def test_criteria():
    total = Counter()
    for B in range(2, 45):
        for D in range(1, B):
            if gcd(B, D) != 1:
                continue
            for j in range(B):
                d = -D*j % B
                first = j if j >= 2 else j+B
                good = (B-D)*first >= B
                require(good == (D <= B-(first+B-1)//first))
                require(good == (j <= 1 or (B-D)*j >= B))
                require(good or 2*D > B)
                total['residue tests'] += 1
                total['fixed above one'] += int(not good)
                for k in range(8):
                    y = first+k*B
                    x, remainder = divmod(D*y+d, B)
                    require(remainder == 0 and x == (D*y+B-1)//B)
                    require(1 <= x <= y and (x < y) == (good or k > 0))
                    require(B*x-d == D*y)
                    total['inversions'] += 1
    print('PASS | exact parent criteria', dict(total))


B = 16


def table(k):
    return tuple(9 if j == k else 3 if j < 8 else 5 if j < 15 else 1
                 for j in range(B))


def decode(D, y):
    j = y % B
    return (D[j]*y+B-1)//B, j


def step(D, j, x):
    y, r = divmod(B*x-(-D[j]*j % B), D[j])
    require(r == 0 and y > 0 and y % B == j and decode(D, y) == (x,j))
    return y


def components(D, roots, limit):
    """Compare upward enumeration with independent downward classification."""
    d = [-D[j]*j % B for j in range(B)]
    require(d[-1] == D[-1] == 1)
    seen = [0]*(limit+1)
    populations = Counter()
    for x in range(1, limit+1):
        p, j = decode(D, x)
        require(1 <= p <= x and (p == x) == (x in roots))
        if p == x:
            require(seen[x] == 0)
            seen[x] = x
        require(seen[x] == seen[p] and seen[x] in roots)
        populations[seen[x]] += 1
        for j in range(B):
            y, r = divmod(B*x-d[j], D[j])
            if r:
                continue
            require(y >= x and y % B == j)
            if x < y <= limit:
                require(seen[y] == 0)
                seen[y] = seen[x]
    require(set(populations) == set(roots))
    print('PASS | direct forward counts and parent partition through', limit,
          'special labels', [j for j in range(B) if D[j] == 9], dict(populations))


def examples():
    good, trap = table(3), table(2)
    require(sorted(good) == sorted(trap))
    require(decode(trap,2) == (2,2))
    for D,word,path in [(good,[2,3],[1,2,3]),
                        (trap,[5,14,11,9,2],[1,5,14,43,137,242])]:
        for j,x,y in zip(word,path,path[1:]):
            require(step(D,j,x) == y)
    require(242 % (B*3*5) == 2)
    print('EXACT | 1, 5, 14, 43, 137, 242 and 242 = 2 mod 240')


def inverse_clock(root, modulus):
    u = root % modulus
    t = {}
    for i in range(modulus):
        require(u not in t)
        t[u] = i
        u = (B*u-1) % modulus
    require(len(t) == modulus and t[u] == 0)
    return t


def steering():
    """Enumerate all cells, construct actual positive representatives, replay words."""
    stats = Counter()
    trap = table(2)
    for m in (1, 2):
        M = B**m
        for Q in (1, 3, 5, 15, 45):
            clocks = {}
            for beta in range(M):
                y = beta or M
                back = []
                for _ in range(m):
                    y, j = decode(trap, y)
                    back.append(j)
                word = back[::-1]
                denominator, offset = 1, 0
                for j in word:
                    offset = B*offset + denominator*(-trap[j]*j % B)
                    denominator *= trap[j]
                modulus = Q*denominator
                inverse = pow(M, -1, modulus)
                for root in (1, 2):
                    if (root,modulus) not in clocks:
                        clocks[root,modulus] = inverse_clock(root, modulus)
                    for a in range(Q):
                        phase = (denominator*a+offset)*inverse % modulus
                        t = clocks[root,modulus][phase]
                        x = ((15*root-1)*B**t+1)//15
                        require(x % modulus == phase)
                        for j in word:
                            nxt = step(trap,j,x)
                            require(nxt > x or x == nxt == root)
                            x = nxt
                        require(x % M == beta and x % Q == a)
                        require(root == 2 or x != 2)
                        stats['cell witnesses'] += 1
                        stats['largest wait'] = max(stats['largest wait'],t)
            stats['clock cycles'] += len(clocks)
    print('PASS | phase steering in both components', dict(stats))


if __name__ == '__main__':
    test_criteria()
    for k in (16,3,2):
        components(table(k), (1,2) if k == 2 else (1,), 100000)
    examples()
    steering()
