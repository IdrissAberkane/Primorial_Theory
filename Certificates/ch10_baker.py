"""Exact finite checks for Chapter 10. Normalized Jacobian transport.

All arithmetic uses integers, rational numbers or formal coefficients of log primes.
Enumerate legal paths on positive odd integers x=2u−1 without pruning, including C(1).
The two adjacent differences in each last-trit triple form a basis.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache


def check(ok):
    if not ok:
        raise ArithmeticError('Baker entropy certificate failed')


def packet(u, m, q):
    """Return one row in units 1/2^(m+1). The final move is decoded first."""
    stack = [(2*u-1, '', 0, 0)]
    while stack:
        x, w, e, k = stack.pop()
        if e >= m and e - (1 if w[0] == 'A' else 2) < m:
            v = (x+1)//2
            yield w, (v % 2**m, v % q), 3**k * 2**(m+1-e)
        if e > m or (e == m and w[0] == 'A'):
            continue
        stack.append((4*x+1, w+'V', e+2, k))
        if x % 3 == 2:
            stack.append(((2*x-1)//3, w+'A', e+1, k+1))
        if x % 3 == 1:
            stack.append(((4*x-1)//3, w+'C', e+2, k+1))


def grid(m,r):
    n, q = 3**m, 3**r
    N, B = n*q, 2**m*q
    # A full set of positive representatives, indexed by least residue.
    rows = [list(packet(u or N,m,q)) for u in range(N)]
    weights = [sum(j for w,y,j in row) for row in rows]
    check(sum(weights) == N * 2**(m+1))
    cells, labelled = Counter(), Counter()
    cols = []
    for row in rows:
        vec = Counter()
        for w,y,j in row:
            cells[y] += j
            labelled[w,y] += j
            vec[y] += j
        cols.append(vec)
    check(len(cells)==B and set(cells.values())=={2*n})
    for (w,y),j in labelled.items():
        check(j==2**(m+1-len(w)*2+w.count('A')) * n)
    checks = 0
    special = pow(4,-1,n)
    for i in range(N//3):
        triple = [i+j*(N//3) for j in range(3)]
        check(len({weights[u] for u in triple})==1)
        for u,v in zip(triple,triple[1:]):
            actual = cols[u].copy()
            actual.subtract(cols[v])
            exp = Counter()
            for a,s in ((u,1),(v,-1)):
                if a % n == 0:
                    y = 2**m * (a//n)
                    exp[0,y%q] += s*2*n
                if a % n == special:
                    y = 2**(m-1) * ((4*a-1)//n)
                    exp[2**(m-1),y%q] += s*n
            check(actual==exp)
            checks += 1
    return rows, checks


@lru_cache(maxsize=None)
def factors(n):
    p, ret = 2, []
    while p*p <= n:
        while n % p == 0:
            ret.append(p)
            n //= p
        p += 1
    return ret + ([n] if n>1 else [])


def log_term(out, mass, a, b):
    """Add mass log(a/b) as a rational combination of prime logarithms."""
    if not mass:
        return
    check(a>0 and b>0)
    for p in factors(a):
        out[p] += mass
    for p in factors(b):
        out[p] -= mass


def entropy_identity(rows, c):
    # Both mass tables are in the same integer units.
    base = Counter()
    tilted = Counter()
    col0, col = Counter(), Counter()
    for u,row in enumerate(rows):
        for w,y,j in row:
            base[u] += j
            tilted[u] += c[u]*j
            col0[y] += j
            col[y] += c[u]*j
    total, ref = sum(tilted.values()),sum(base.values())
    check(total>0 and all(col0[y]>0 for y in col))
    out = Counter()
    for u,a in tilted.items():
        log_term(out,F(a,total),a*ref,base[u]*total)
    for y,a in col.items():
        log_term(out,-F(a,total),a*ref,col0[y]*total)
    for u,row in enumerate(rows):
        for w,y,j in row:
            log_term(out,-F(j*c[u],total),c[u]*col0[y],col[y])
    check(not any(out.values()))
    return total!=sum(c)*(ref//len(c))


def example():
    row,_ = grid(1,2)
    vals = [2]*27
    vals[0],vals[3] = 3,1
    total = Counter()
    for i,v in enumerate(vals):
        for w,y,j in row[i]:
            total[y] += v*j
    check(sum(total.values())==216)
    check({k:v-12 for k,v in total.items() if v!=12} ==
          {(0,0):6,(0,2):-6,(1,8):1,(1,2):-1})


def main():
    pairs = starts = events = tests = tilted = 0
    for m in range(1,7):
        for r in range(1,4):
            rows, n = grid(m,r)
            pairs += 1
            starts += len(rows)
            events += sum(map(len,rows))
            tests += n
            if m<=3:
                for seed in range(1,6):
                    weights=[(i*i+seed*i+seed)%7 for i in range(len(rows))]
                    tilted += entropy_identity(rows,weights)
    example()
    print('PASS | Baker entropy, grids, inputs, legal pairs and basis vectors',
          pairs,starts,events,tests)
    print('PASS | 45 exact KL decompositions, nonunit normalizations',tilted)


if __name__ == '__main__':
    main()
