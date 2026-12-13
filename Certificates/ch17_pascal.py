"""Finite integer and modular checks of Chapter 17 G. No sampling."""
from collections import Counter
from itertools import product
from math import comb


def require(ok):
    if not ok:
        raise ArithmeticError('ACV boundary identity failed')


def schedules(root, w, q, stop, backwards=False):
    """Compute each gap by advancing a sum of past launches one tick."""
    Q = q*3**len(w)
    start = [0]*Q
    start[root%Q] = 1
    rows = [start]+[[0]*Q]*stop
    for m in (*w, None):
        step = [(4*i+1)%Q for i in range(Q)]
        previous = [(i-1)*pow(4,-1,Q)%Q for i in range(Q)]
        parents = [(3*i+1)*pow(m,-1,Q)%Q for i in range(Q//3)] if m else []
        row = [0]*Q
        out = []
        for t, add in enumerate(rows):
            if backwards:
                row = [row[i]+rows[t-1][i] for i in step] if t else [0]*Q
            else:
                row = [row[j]+add[i] for i,j in enumerate(previous)]
            if m:
                out.append([row[i] for i in parents])
            else:
                out.append(row)
        rows = out
        Q //= 3
    return rows


def enumerate_odds(root, w, v):
    if not w:
        yield (4**v*(3*root+1)-1)//3
        return
    for cost in range(v+1):
        if (w[0]*root-1)%3 == 0:
            yield from enumerate_odds((w[0]*root-1)//3, w[1:], v-cost)
        root = 4*root+1


def center(row):
    return [len(row)*x-sum(row) for x in row]


def trit(row):
    u = len(row)//3
    return [3*x-sum(row[i%u::u]) for i,x in enumerate(row)]


def check_layer(root, w, q, v, row):
    N, k = sum(row), len(w)
    if v>=2*k:
        require(N >= comb((v-2*k)//3+k,k))
    B = q**(k-1)*3**((k-1)*(k-2)//2)
    if k>=2:
        R = 3**(k-2)*q
        t = ((w[0]-root)%3)  # m is its own inverse mod 3
        u = ((v+3-t)//3)%(3*R)
        B = B//R*min(R,u,3*R-u)
    for i in range(q//3):
        triple = row[i::q//3]
        require(max(triple)-min(triple) <= B)
    require(q*sum(x*x for x in trit(row)) <= 2*q*q*B*B)
    require(3*sum(abs(x) for x in trit(row)) <= 4*q*B)


def tests():
    nlayer = nflip = nwalk = ntrip = 0
    for q,k in ((3,1),(3,2),(3,3),(3,4),(9,1),(9,2),(9,3),(27,1),(27,2)):
        P = q*3**k
        for root in (1,5,9):
            for w in product((2,4),repeat=k):
                rows = schedules(root,w,q,2*P-1)
                reverse = schedules(root,w,q,P,True)
                for v, row in enumerate(rows):
                    check_layer(root,w,q,v,row)
                    nlayer += 1
                    if v<P:
                        require(center(row) == center(rows[v+P]))
                        require(center(row) == [(-1)**k*x for x in center(reverse[P-v])])
                        nflip += 1
                    if root==5 and k>=2 and v%P in {(-j)%P for j in range(k+2)}:
                        require(len(set(row)) == 1)
                    if v<=18:
                        ys = list(enumerate_odds(root,w,v))
                        if root==5:
                            require(len(set(ys))==len(ys))
                        actual = Counter(x%q for x in ys)
                        require([actual[i] for i in range(q)]==row)
                        nwalk += 1
                if k<2 or P>90:
                    continue
                R = P//9
                a = (w[0]-root)%3
                delta = (q//3)*(-1)**w.count(2)
                for h in range(R):
                    rotated = []
                    for j in range(3):
                        t = a+3*(h+j*R)
                        pre = (4**t*(3*root+1)-1)//3
                        after = (w[0]*pre-1)//3
                        suffix = schedules(after,w[1:],q,3*R-1)
                        for v, row in enumerate(suffix):
                            z = trit(row)
                            if j==0:
                                rotated.append(z)
                            else:
                                require(z==[rotated[v][(i-j*delta)%q] for i in range(q)])
                                ntrip += 1
    return nlayer,nflip,nwalk,ntrip


def sample():
    layers = [schedules(5,w,9,82) for w in product((2,4),repeat=2)]
    pooled = [list(map(sum,zip(*entry))) for entry in zip(*layers)]
    for v in range(78,82):
        require(pooled[v]==[156+4*(v-78)]*9)
    require(pooled[77]==[152+(i==3) for i in range(9)])
    require(pooled[82]==[172+(i==8) for i in range(9)])
    require(schedules(5,(2,4),3,20)[20]==[10,9,9])


if __name__ == '__main__':
    sample()
    print('CH17 G | %d layer bounds, %d reciprocal budgets, %d integer lists, %d trit rotations.' % tests())
