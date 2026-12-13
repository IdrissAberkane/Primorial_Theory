"""Finite tests for (41)–(48). Integer orbit counts, stride averages, nested choices."""
from fractions import Fraction as F
from math import gcd, sin, pi
from random import Random


def pooled(v, b, t):
    m = len(v)
    return [sum(v[(i-b*l) % m] for l in range(t)) for i in range(m)]


def energy(v):
    return F(len(v)*sum(x*x for x in v), sum(v)**2)-1


def tv(v):
    m, s = len(v), sum(v)
    return F(sum(abs(m*x-s) for x in v), 2*m*s)


def orbit_test(q, u, c, v):
    seen = set()
    orbits = []
    for x in range(q):
        if x in seen:
            continue
        O = []
        while x not in seen:
            seen.add(x)
            O.append(x)
            x = (c+u*(x-c)) % q
        assert x == O[0]
        orbits.append(O)
    m = max(map(len, orbits))
    assert pow(u,m,q) == 1
    weights = [sum(v[x] for x in O) for O in orbits]
    I = q*sum(F(w*w,len(O)) for w,O in zip(weights,orbits))/sum(v)**2-1
    floor = F(sum(abs(q*w-len(O)*sum(v)) for w,O in zip(weights,orbits)),2*q*sum(v))
    for t in (1, 2, 4, m, m+1):
        output = [0]*q
        for x,w in enumerate(v):
            for _ in range(t):
                output[x] += w
                x = (c+u*(x-c)) % q
        B = F(0)
        for O in orbits:
            counts = pooled([v[x] for x in O],1,t)
            assert counts == [output[x] for x in O]
            B += F(q*sum((len(O)*w-sum(counts))**2 for w in counts), (len(O)*sum(output))**2)
        assert energy(output) == B+I and tv(output) >= floor
        if t % m == 0:
            assert B == 0 and tv(output) == floor
        else:
            lam = sin(pi*(t%m)/m)/(t*sin(pi/m))
            assert float(B) <= lam**2*float(energy(v)-I)+1e-10


def moebius(n):
    z = 1
    for p in range(2,n+1):
        if n%p == 0:
            if n%(p*p) == 0:
                return 0
            n //= p
            z = -z
    return z


def multiplier(h, t):
    ds = [d for d in range(1,h+1) if h%d == 0]
    units = [b for b in range(1,h) if gcd(b,h) == 1]
    result = F(sum(moebius(h//d)*(t%d)*(d-t%d) for d in ds),len(units)*t*t)
    factors = [(sin(pi*(t*k%h)/h)/(t*sin(pi*k/h)))**2 for k in range(1,h)]
    assert abs(max(factors)-factors[0]) < 1e-10
    assert abs(sum(factors[b-1] for b in units)/len(units)-float(result)) < 1e-10
    if sum(moebius(d) == -1 for d in ds) == 1:
        assert result <= F(1,t)
    return result


def increment(v,m,q):
    # Numerator before division by the square of the common total mass.
    hist = [0]*m
    for i, w in enumerate(v):
        hist[i%m] += w
    parent = [sum(hist[i::m//q]) for i in range(m//q)]
    return m*sum(w*w for w in hist) - (m//q)*sum(w*w for w in parent)


def tower(q,J,t,v):
    # One unit orbit with a nonnegative mass on each temporal index.
    a = 1
    while q**a < t:
        a += 1
    K = F(a**a,(a-1)**(a-1))
    good = {0}
    g = F(1)
    for j in range(1,J+1):
        m = q**j
        old = increment(v,m,q)
        reduced = [sum(v[i::m]) for i in range(m)]
        now = {b: increment(pooled(reduced,b,t),m,q) for b in range(m) if b%q}
        assert min(now.values()) >= 0
        prefix_mod = q**max(0,j-a)
        prefixes = {b%prefix_mod for b in now}
        for p in prefixes:
            vals = [d for b,d in now.items() if b%prefix_mod == p]
            assert sum(vals) <= len(vals)*t*old
        good = {b for b,d in now.items() if b%(m//q) in good and d <= K*t*old}
        assert good
        ratio = F(len(good),len(now))
        assert ratio >= F(a-1,a)*g
        g = ratio


def example():
    assert energy([1]*6+[0]) == F(1,6) and tv([1]*6+[0]) == F(1,7)
    weights = [5,4,2,1,2,4]
    assert energy(weights+[3]) == F(4,21)
    assert energy(pooled(weights,1,3)+[9]) == F(16,189)
    assert multiplier(5,3) == F(1,6) and multiplier(6,2) == F(3,4)
    for q, row, goal in [(25,[F(6,5),F(14,45),F(4,45)],F(8,75)),
                         (125,[F(46,5),F(214,45),F(38,15)],F(76,125))]:
        for (t,b),expected in zip([(1,1),(3,1),(3,2)],row):
            v = [0]*q
            for i in range(25):
                v[5*i%q] += 2*t
            for r in range(1,5):
                for i in range(t):
                    for x in [r,6*r]:
                        v[x*pow(6,b*i,q)%q] += 25
            assert energy(v) == expected
            if b == 2:
                assert tv(v) == goal


rng = Random(1706)
orbits = factors = towers = 0
for q in range(2,31):
    for u in range(1,q):
        if gcd(q,u) != 1:
            continue
        for c in (0,1,q-1):
            orbit_test(q,u,c,[rng.randrange(8) for _ in range(q-1)]+[1])
            orbits += 1
for h in range(2,73):
    for t in range(1,2*h+2):
        multiplier(h,t)
        factors += 1
for q,J in [(3,4),(5,3),(7,2)]:
    for t in [2,q,q+1,q*q-1,q*q,q*q+1]:
        for mode in range(5):
            n = q**J
            v = ([1]*n if not mode else
                 [int(i<2) for i in range(n)] if mode == 1 else
                 [rng.randrange(17) for _ in range(n)])
            tower(q,J,t,v)
            towers += 1
example()
print('CH17 F PASS |',orbits,'affine actions,',factors,'stride averages,',towers,'nested tests')
