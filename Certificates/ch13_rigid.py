"""Finite certificates for (57)–(64). Arithmetic is integral throughout."""
from collections import Counter, deque
from fractions import Fraction


def require(ok):
    if not ok:
        raise ArithmeticError("residue certificate")


def paths(t):
    x = 4+9*t
    c = lambda u: (4*u-1)//3
    a = lambda u: 2*u//3
    v = lambda u: 4*u-1
    w = x, c(x), v(c(x)), c(v(c(x)))
    z = x, v(x), a(v(x)), v(a(v(x))), a(v(a(v(x))))
    require(w[0] % 3 == w[2] % 3 == 1 and z[1] % 3 == z[3] % 3 == 0)
    require((w[-1], z[-1]) == (25+64*t, 26+64*t))
    return w, z


def edges(m):
    return [[(a % m, b % m) for a, b in ((3*t, 2*t), (3*t+1, 4*t+1), (t, 4*t-1))]
            for t in range(m)]


def graph(m):
    g = [Counter() for _ in range(m)]
    for row in edges(m):
        for a, b in row:
            g[a][b] += 1
            g[b][a] += 1
    return g


def vertical(x, b, m):
    for _ in range(b):
        x = (4*x-1) % m
    return x


def lift(m):
    r, a = m, 0
    while r % 2 == 0:
        r //= 2
        a += 1
    ell = 0
    while 4**ell < r:
        ell += 1
    return r, a, (a+1)//2, ell


def diameter(g):
    dist = 0
    for start in range(len(g)):
        d = {start: 0}
        q = deque([start])
        while q:
            x = q.popleft()
            for y in g[x]:
                if y not in d:
                    q.append(y)
                    d[y] = d[x]+1
        require(len(d) == len(g))
        dist = max(dist, max(d.values()))
    return dist


def route(m, x, y):
    r, _, b, ell = lift(m)
    t = vertical(y, b, m)
    u = vertical(x, b, m)
    h = ((t-vertical(u, ell, m))*pow(4**b, -1, r)) % r
    if 2*h > r:
        h -= r
    ds = []
    for _ in range(ell):
        k = (h+(1 if h >= 0 else 2))//4
        ds.append(h-4*k)
        h = k
    require(h == 0)
    seq, cost = [x, u], 2*b
    for d in reversed(ds):
        require(-2 <= d <= 2)
        u = (4*u-1) % m
        seq.append(u)
        u = (u+d*4**b) % m
        seq.append(u)
        cost += 1+abs(d)*(7+2*b)
    require(u == t and cost <= 2*b+(15+4*b)*ell)
    return seq+[y], cost


def census():
    pairs = offsets = samples = 0
    for M in list(range(1, 150))+[192, 225, 243, 256, 270, 288, 315, 432]:
        m, a, b, ell = lift(M)
        g = graph(M)
        require(diameter(g) <= 2*b+(15+4*b)*ell)
        starts = set()
        for t in range(m):
            w, z = paths(t)
            p, q = vertical(w[-1], b, M), vertical(z[-1], b, M)
            starts.add(p)
            require((3*p-1) % (2**a) == 0 and (q-p-4**b) % M == 0)
            offsets += 1
        require(len(starts) == m)
        for x in range(M):
            for y in range(M) if M <= 72 else [0, x, M-1, (113*x+9) % M]:
                route(M, x, y)
                pairs += 1
        if M != m:
            continue
        masks = [Counter() for _ in range(7)]
        for t in range(m):
            w, z = paths(t)
            ts = [(w[0]-1)//3, w[1], (w[2]-1)//3, z[0], z[1]//3, z[2], z[3]//3]
            for a0, t0 in zip(masks, ts):
                a0[t0 % m] += 1
        require(all(max(c.values()) <= bound for c, bound in zip(masks, [3,3,1,9,3,3,1])))
        for u, row in enumerate(g):
            require(sum(row.values()) == (6 if m%3 else (4 if u%3 == 2 else 7)))
        for f in [[int(x == i) for x in range(m)] for i in [0, 1, 2]] + [
                [(x*x+j*x+3) % 17 for x in range(m)] for j in range(5)]:
            E = [sum((f[p]-f[q])**2 for p, q in es) for es in zip(*edges(m))]
            require(sum(E) == sum(f[x]*(f[x]-f[y])*n for x in range(m) for y,n in g[x].items()))
            v = m*sum(x*x for x in f)-sum(f)**2
            d1 = sum((f[x]-f[x-1])**2 for x in range(m))
            require(d1 <= 144*max(E) and 2*v <= m*(26*ell)**2*max(E))
            if m == 9 and f == [1]+[0]*8:
                require(E == [2,1,2] and Fraction(m*sum(E),7*v) == Fraction(45,56))
            samples += 1
    require(paths(0) == ((4,5,19,25), (4,15,10,39,26)))
    require(route(72, 5, 24) == ([5,3,11,27,35,19,24],28))
    return pairs, offsets, samples


def packet(r):
    w = {i:min(i,2*r-i) for i in range(1,2*r)}
    c = {(i,j):x*y for i,x in w.items() for j,y in w.items()}
    norm = (2*r**3+r)//3
    require(sum(c.values()) == r**4 and sum(v**2 for v in c.values()) == norm**2)
    require(sum((w.get(i,0)-w.get(i-1,0))**2 for i in range(1,2*r+1)) == 2*r)
    def shift(x,y):
        return {(i+x,j+y):v for (i,j),v in c.items()}
    ds = []
    for p,q in [(shift(0,1),shift(1,0)),(shift(0,1),shift(2,0)),(c,shift(2,0))]:
        zs = p.keys() | q.keys()
        freq = {2**i*3**j for i,j in zs}
        require(len(zs) == len(freq) and max(freq) <= 4*6**(2*r-1))
        d = {z:p.get(z,0)-q.get(z,0) for z in zs}
        require(sum(abs(v) for v in d.values()) <= 6*r**3)
        require(sum(v*v for v in d.values())*r**2 <= 27*norm**2)
        ds.append(d)
    return c, ds, norm


def frequencies():
    n = 0
    for r in range(1, 41):
        c, ds, w = packet(r)
        n += len(c)
        require(16*r*6**(2*r-1) <= 6**(4*r))
        if r == 8:
            energies = [sum(v*v for v in d.values()) for d in ds]
            require(energies == [10880,24992,19952] and w == 344)
            # pi < 4 bounds two chord errors by 16*6^15/M in relative norm.
            err = Fraction(16*6**15*w,6**32+1)
            require(2*200*err + err**2 < 1)
            require(Fraction(sum(energies)+2,6*w*w) < Fraction(8,100))
    return n


if __name__ == '__main__':
    print("PASS | signed routes, lifted pairs, Dirichlet tests", *census())
    print("PASS | forty Fourier packets and frequencies", frequencies())
