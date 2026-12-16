"""Independent finite checks for Chapter 17. Only the cosh placement uses floats."""
from itertools import combinations, product
from math import comb, cosh, exp, gcd, log, sqrt


def require(test):
    if not test:
        raise ArithmeticError('CH17 finite comparison failed')


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def fold(h, q):
    return [sum(h[a::q]) for a in range(q)]


def energy(h, q):
    # Numerator in count units. Divide by the squared total for C_q.
    return q*sum(v*v for v in fold(h, q)) - sum(h)**2


def corners():
    # (2a), (4a). Test all divisors, all ordered triples of faces,
    # including repetitions, on five integer histograms per modulus.
    lifts = tests = 0
    for R in range(1, 25):
        ds = divisors(R)
        for k in range(5):
            h = [((k+1)*x*x+k*x+1) % (k+3) for x in range(R)]
            N = sum(h)
            C = {q: energy(h,q) for q in ds}
            D = {q: [q*y-N for y in fold(h,q)]*(R//q) for q in ds}
            for q in ds:
                a = fold(h,q)
                top = a+[0]*(R-q)
                even = a*(R//q)
                for b in (h, top, even):
                    r = sum(abs(R*v-sum(b)) for v in b)
                    cap = R*sum(b)-sum(min(R*x,sum(b)) for x in fold(b,q))
                    require(2*cap >= r >= (R//q)*sum(abs(q*x-sum(b)) for x in fold(b,q)))
                    require(energy(b,q) <= energy(b,R) <= (R//q)*q*sum(x*x for x in fold(b,q))-sum(b)**2)
                require(sum(abs(R*x-N) for x in top) == 2*(R*N-sum(min(R*x,N) for x in a)))
                require(energy(top,R) == R*sum(x*x for x in a)-N*N)
                require(energy(even,R) == energy(even,q))
                lifts += 1
            for faces in product(ds,repeat=3):
                dims = [(gcd(R,*J),(-1)**i) for i in range(4) for J in combinations(faces,i)]
                v = [sum(sign*D[q][x] for q,sign in dims) for x in range(R)]
                require(sum(x*x for x in v) == R*sum(sign*C[q] for q,sign in dims))
                tests += 1
    return lifts, tests


def mirrors():
    # (40a). Every shift of both lengths of residual arcs up to Q = 18.
    tests = 0
    for Q in range(2, 19):
        for j,k in product(range(Q),repeat=2):
            A,B = (j,k) if j+k <= Q else (Q-j,Q-k)
            zs = [sum((x-t)%Q < k for x in range(j))-max(0,j+k-Q) for t in range(Q)]
            require(sum(zs)==A*B)
            for ell in range(1, min(A,B)+2):
                predicted = A+B-2*ell+1 if ell<=min(A,B) else 0
                require(sum(z>=ell for z in zs)==predicted)
                tests += 1
    return tests


def spiral():
    # (48a). q = R = 5, T = 2, c = 0. Store 20 times the density
    # minus its uniform part as a+b*sqrt(5), since 4*cos(2*pi/5) = sqrt(5)-1.
    cos4 = [(4,0),(-1,1),(-1,-1),(-1,-1),(-1,1)]
    h = [(0,0)]*125
    for x in range(125):
        if x%5 == 1:
            h[x] = cos4[(x//5)%5]
        if x%25 == 5:
            a,b = cos4[(2*(x//25))%5]
            h[x] = 5*a,5*b

    def energies(row):
        out = []
        for Q in (5,25,125):
            a,b = (fold(v,Q) for v in zip(*row))
            unseen = set(range(Q))
            while unseen:
                x = min(unseen)
                u = v = 0
                while x in unseen:
                    unseen.remove(x)
                    u += a[x]
                    v += b[x]
                    x = 6*x%Q
                require(u==v==0)
            out.append((Q*sum(x*x+5*y*y for x,y in zip(a,b)), Q*sum(2*x*y for x,y in zip(a,b))))
        return out

    early = energies(h)
    require(early == [(0,0),(25000,0),(150000,0)])
    tests = 0
    for b in range(1,25):
        if b%5==0:
            continue
        row = [[x+y for x,y in zip(h[t],h[t*pow(6,-b,125)%125])] for t in range(125)]
        late = energies(row)
        for j in (1,2):
            # W_2(jb/5) = (3 +/- sqrt(5))/8. Row mass is doubled.
            sign = 1 if j*b%5 in (1,4) else -1
            size = early[j][0]-early[j-1][0]
            require([2*(x-y) for x,y in zip(late[j],late[j-1])] == [3*size,sign*size])
        j = next(j for j in (1,2) if j*b%5 in (1,4))
        x,y = late[j]
        # Compare (x + y*sqrt(5))/(4*early[j][0]) > 1/2 exactly.
        require(y>0 and 5*y*y>max(0,2*early[j][0]-x)**2)
        tests += 1
    return tests


def schedules(x, w, q, stop, reverse):
    # Push whole rows forward through each individual letter.
    # A reverse gap begins with one compulsory inverse V.
    Q = q*3**len(w)
    rows = [[0]*Q for _ in range(stop+1)]
    rows[0][x%Q] = 1
    for m in (*w,None):
        launch = [0]*Q
        out = []
        step = [(z-1)*pow(4,-1,Q)%Q if reverse else (4*z+1)%Q for z in range(Q)]
        for row in rows:
            if reverse:
                out.append(launch)
                launch = [a+b for a,b in zip(launch,row)]
            moved = [0]*Q
            for z,c in enumerate(launch):
                moved[step[z]] = c
            if reverse:
                launch = moved
            else:
                launch = [a+b for a,b in zip(moved,row)]
                out.append(launch)
        if m is None:
            return out
        Q //= 3
        rows = [[0]*Q for _ in out]
        for src,dst in zip(out,rows):
            for z in range(m%3,3*Q,3):
                dst[((m*z-1)//3)%Q] += src[z]


def pascal():
    # (52a), (54a), (56a). Every ordered word at each listed depth.
    lower = reverse = edges = 0
    for q,k in [(3,1),(3,2),(3,3),(3,4),(9,2),(9,3)]:
        P = q*3**k
        for x in (1,5,9):
            terms = []
            for w in product((2,4),repeat=k):
                f = schedules(x,w,q,2*P,False)
                g = schedules(x,w,q,P,True)
                for v,row in enumerate(f):
                    N = sum(row)
                    if v>=2*k:
                        require(N>=comb((v-2*k)//3+k,k))
                        lower += 1
                    s = v%P
                    a,b = sum(f[s]),sum(g[P-s])
                    delta = [q*y-N for y in row]
                    require(delta==[(-1)**k*(q*y-b) for y in g[P-s]])
                    require(sum(abs(y) for y in delta) <= 2*(q-1)*min(a,b))
                    reverse += 1
                if x==5 and k>=2:
                    p = next(v for v in range(P) if sum(f[v]))
                    d = next(v for v in range(P) if sum(g[v]))
                    terms.append((p,d,f,g))
            if not terms:
                continue
            p = min(t[0] for t in terms)
            d = min(t[1] for t in terms)
            require((p,d)=={2:(1,4),3:(1,6),4:(1,7)}[k])
            for _,_,f,g in terms:
                for v in range(P-d+1,P+p):
                    require(min(f[v])==max(f[v])>0)
                    edges += 1
            for v in (P-d,P+p):
                pooled = [sum(col) for col in zip(*(f[v] for _,_,f,g in terms))]
                require(min(pooled)<max(pooled))
                edges += 1
            if k==3:
                rev = [sum(col) for col in zip(*(g[d] for _,_,f,g in terms))]
                require(rev==[sum((a*y+b)%q==0 for a,b in [(64,25),(32,13)]) for y in range(q)])
                require(sum(sum(f[p]) for _,_,f,g in terms)==1)
                require(sum(f[p][11%q] for _,_,f,g in terms)==1)
    return lower, reverse, edges


def mixed():
    # (64a). Exhaust all translated placements up to a common shift.
    rails = [[int(x*pow(d,-1,30)%30 < n) for x in range(30)]
             for d,n in [(1,13),(7,16),(11,14),(13,17)]]
    all_cases = balanced = joint = joint6 = 0
    for s in product(range(30),repeat=3):
        row = rails[0][:]
        for v,t in zip(rails[1:],s):
            row = [a+b for a,b in zip(row,v[-t:]+v[:-t])]
        cost = energy(row,30)
        exc = sum(max(y-2,0) for y in row)
        require(cost>=600 and exc>=8)
        ok = (cost,exc)==(600,8)
        flat = energy(row,6)==0
        all_cases += 1
        balanced += flat
        joint += ok
        joint6 += ok and flat
        if s==(12,23,25):
            require(ok and flat)
    return all_cases, balanced, joint, joint6


def conditional():
    # (60a). Numerical illustration of the deterministic cosh rule alone.
    # Exact energies, floating potentials. Fixed equal and unequal packets.
    tests = layers = 0
    for P in (12,24,30,36,60):
        for A in divisors(P):
            pairs = sorted(set((gcd(q,A),q) for q in divisors(P) if A%q))
            def changes(v):
                return [energy(v,q)-energy(v,d) for d,q in pairs]
            for mode in range(2):
                packets = [[int(x==0) if mode==0 else int(x==0)+(i*x+x*x+i)%7
                            for x in range(P)] for i in range(1,9)]
                costs = [changes(v) for v in packets]
                total = list(map(sum,zip(*costs)))
                active = [j for j,z in enumerate(total) if z>0]
                n = len(active)
                if n==0:
                    continue
                rate = log(2*n)
                unused = total[:]
                row = [0]*P
                prev = n*exp(rate)
                for i,v in enumerate(packets):
                    unused = [a-b for a,b in zip(unused,costs[i])]
                    def score(trial):
                        y = changes(trial)
                        return sum(cosh(sqrt(2*rate*y[j]/total[j]))*
                                   exp(rate*unused[j]/total[j]) for j in active)
                    options = [[x+y for x,y in zip(row,v[-t:]+v[:-t])]
                               for t in range(i%A,P,A)]
                    avg = sum(map(score, options))/len(options)
                    require(avg <= prev*(1+1e-12))
                    row = min(options,key=score)
                    prev = score(row)
                    tests += 1
                for a,b in zip(changes(row),total):
                    require(a <= 2*rate*b)
                    layers += int(b>0)
    return tests,layers


if __name__ == '__main__':
    print('CH17 A | %d lifts, %d corners.' % corners())
    print('CH17 E,F | %d overlap counts, %d exact strides.' % (mirrors(),spiral()))
    print('CH17 G | %d lower bounds, %d reverse checks, %d layers and edges.' % pascal())
    print('CH17 H | %d numerical cosh steps, %d final layer comparisons.' % conditional())
    result = mixed()
    require(result == (27000,1000,2,2))
    print('CH17 H | %d placements, %d balanced mod 6, %d joint optima, %d also balanced.' % result)
