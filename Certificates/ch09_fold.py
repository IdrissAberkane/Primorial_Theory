"""CH09.THM016, THM017, COR006. Odd coordinates. Only integer operations."""
from collections import Counter
from math import isqrt


def check(condition):
    if not condition:
        raise ArithmeticError("CH09 phase fold")


def hor(x):
    if x % 3 == 0:
        return None
    return ((4 if x % 3 == 1 else 2)*x - 1)//3


def clock(q):
    tick = {}
    x = 1
    for j in range(q):
        tick[x] = j
        x = (4*x+1) % q
    check(x == 1 and len(tick) == q)
    return tick


def arc(p, length, q):
    return {(p+j) % q for j in range(length)}


def first_step(N, m, a):
    """Least integer at least sqrt(N) in class a mod m."""
    n = 1 + isqrt(N-1)
    return n + (a-n) % m


def pairs(q, tick):
    # The formal root pair at j=0 enters the permutation check only.
    w, C, A, d = [], [], [], []
    x = 1
    for j in range(q):
        w.append(x)
        y, z = hor(x), hor(4*x+1)
        check(z == 2*y+1)
        C.append(tick[y % q])
        A.append(tick[z % q])
        d.append((A[-1]-C[-1]) % q)
        check((pow(4, d[-1], 3*q)*(3*y+1) - (3*z+1)) % (3*q) == 0)
        check((d[-1] == (q+1)//2) == ((8*x+1) % (3*q) == 0))
        x = (64*x+21) % (3*q)
    check(x == 1 and len(set(w)) == q)
    check(all(len(set(row)) == q for row in (C, A, d)))
    check(all((a+b) % q == 0 for a,b in zip(d, reversed(d))))
    check(d[q//2] == 0)
    if q <= 729:
        for j,gap in enumerate(d):
            T = max(gap-1, q-gap) if gap else q-1
            for t in (T-1,T):
                check((len(arc(C[j],t+1,q) | arc(A[j],t,q)) == q) == (t == T))
    if q in (9,27,81):
        check((C[3],A[3],d[3]) == {9:(3,8,5),27:(12,26,14),81:(39,80,41)}[q])
        if q == 9:
            check(C[4] == A[4] == 4)
        # Reconstruct the full disjoint pair above the actual root at 9 and 10 Vs.
        y = hor((4**10-1)//3)
        z = hor((4**11-1)//3)
        check((y,z) == (466033,932067))
        row = []
        for v, value in ((9,y),(10,z)):
            while v <= 9+q//2:
                row.append(value)
                value, v = 4*value+1, v+1
        check(len(row) == len({u % q for u in row}) == q)
        if q == 81:
            births = [hor(u) for u in row if u % 3]
            check(len(set(births)) == 54)
            check(Counter((a+1)//2 % 27 for a in births) == Counter({j:2 for j in range(27)}))
    return w,C,A,d


def slopes(q, K, w, C, d):
    Q = q//K
    Dc = [(3*x+1)*pow(x,-1,Q) % Q for x in w]
    Dd = [-(3*x+1)*pow(x*(4*x+1),-1,Q) % Q for x in w]
    check(set(Dc) == set(range(1,Q,3)))
    if Q >= 27:
        check({Dd[i] for i,x in enumerate(w) if x % 9 == 1} == set(range(10,Q,27)))
    # Unit strides from every base imply all strides. Also evaluate longer ones.
    for j in range(q):
        for s in (1, 2, Q//2, Q-1):
            t = (j+K*s) % q
            check((C[t]-C[j]-K*s*Dc[j]) % q == 0)
            check((d[t]-d[j]-K*s*Dd[j]) % q == 0)
    return Dc


def steer(q, K, w, C, A, Dc):
    Q = q//K
    S = first_step(3*Q,3,1)
    D = first_step(Q,9,1)
    L = (4**(3*K)-1)//(9*K)
    # Every C start through q=243, then representative shifted starts.
    offsets = range(q) if q <= 243 else (0,1,2,q//2,q-1)
    tests = 0
    for offset in offsets:
        def pos(i):
            return (offset+i) % q
        # The first K parents run through all C classes mod 3K.
        table = {w[pos(i)] % (3*K):i for i in range(K)}
        check(len(table) == K)
        i0 = next(i for i in range(K) if Dc[pos(i)] == S % Q)
        # Aim at every output tick, then take the residual forward steps.
        for target in range(q):
            n,tail = divmod((target-C[pos(i0)]) % q, K*S)
            i = i0+K*n
            check((C[pos(i)]+tail) % q == target)
            check(3*i+tail <= 3*(K-1)+3*K*(Q//S)+K*S-1)
            tests += 1
        # Match C_i and A_j across different pairs. Solve modulo 3K first.
        for i in range(K):
            x = w[pos(i)]
            j = table[(-pow(4,-1,3*K)-x) % (3*K)]
            y = w[pos(j)]
            if (3*x+1-D*(3*y+1)) % Q == 0:
                break
        else:
            raise ArithmeticError("Missing slope ratio")
        h,rem = divmod(4*(x+y)+1,3*K)
        check(rem == 0)
        R = -h*pow(4*L*(3*y+1),-1,Q) % Q
        a,b = divmod(R,D)
        I,J = i+K*a,j+K*b
        check(max(I,J) < K*D)
        check((4*(w[pos(I)]+w[pos(J)])+1) % (3*q) == 0)
        c,z = C[pos(I)], A[pos(J)]
        check((z-c) % q == (q+1)//2)
        left,right = arc(c,(q+1)//2,q),arc(z,q//2,q)
        check(len(left | right) == q and not left & right)
    return tests,len(offsets)


def thresholds(q,tick):
    """Minimum ceilings for all phases, then for a C half chained to an A half."""
    full = (1 << q)-1
    h = q//2
    costs = []
    def back(mask,d):
        return (mask >> d) | ((mask << (q-d)) & full)
    def runs(mask,length):
        # Intersection of length consecutive backward translates by doubling.
        valid, offset, step = full, 0, 1
        while length:
            if length % 2:
                valid &= back(mask,offset)
                offset += step
            length //= 2
            if length:
                mask &= back(mask,step)
                step *= 2
        return valid
    for start in range(3*q):
        c = a = 0
        first = None
        x = start
        for v in range(q+3):
            c |= back(c,q-1)
            a |= back(a,q-1)
            y = hor(x)
            if x % 3 == 1:
                c |= 1 << tick[y % q]
            if x % 3 == 2:
                a |= 1 << tick[y % q]
            if c | a == full:
                if first is None:
                    first = v
                if runs(c,h+1) & back(runs(a,h),h+1):
                    costs.append((first,v))
                    break
            x = (4*x+1) % (3*q)
    check(len(costs) == 3*q)
    plain,split = zip(*costs)
    return (min(plain),max(plain)),max(split),tuple(i+1 for i in costs[5])


def from_one():
    q = 27
    tick = clock(q)
    x = 1
    launches = {}
    for i in range(1,23):
        x = 4*x+1
        if x % 3:
            launches[i] = (x%3,tick[hor(x)%q])
    def reach(v):
        return set().union(*(arc(t,v-i+1,q) for i,(_,t) in launches.items() if i<=v))
    check(set(range(q))-reach(12) == {25} and len(reach(13)) == q)
    chain = []
    for i,letter,j,k in [(3,1,1,10),(9,1,0,3),(4,2,0,9),(10,2,0,2)]:
        check(launches[i][0]==letter and i+k<=13)
        chain.extend((launches[i][1]+b)%q for b in range(j,k+1))
    check(chain == [(2+t)%q for t in range(q)])
    # Test every pair, with the C or A piece longer, and with arbitrary lengths.
    results = []
    for m,(c,tc) in launches.items():
        for n,(a,ta) in launches.items():
            d = (ta-tc)%q
            if c == 1 and a == 2 and d:
                results.append((max(m+d-1,n+q-d-1),d))
    check(min(t for t,d in results if d in (13,14))==22)
    check(min(t for t,d in results)==17)


def run():
    from_one()
    budgets,split,root = [],[],[]
    total = targets = pairs_checked = 0
    for r in range(1,11):
        q, K = 3**r, 3**(r//2)
        tick = clock(q)
        w,C,A,d = pairs(q,tick)
        dc = slopes(q,K,w,C,d)
        nt,np = steer(q,K,w,C,A,dc)
        total += q
        targets += nt
        pairs_checked += np
        if r <= 6:
            ordinary,two,one = thresholds(q,tick)
            budgets.append(ordinary)
            split.append(two)
            root.append(one)
    check(split == [3,8,19,39,81,154])
    check(root == [(3,4),(6,7),(13,13),(21,30),(52,52),(99,110)])
    check(budgets == [(1,3),(4,8),(9,19),(16,39),(37,73),(72,154)])
    print("PASS | CH09 folds |", total, "adjacent pairs |", targets, "steered ticks |",
          pairs_checked, "exact chains | cumulative min/max", budgets, "halves",split,"root",root)


if __name__ == "__main__":
    run()
