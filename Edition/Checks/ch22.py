"""Independent finite checks for Chapter 22. Uses no repository data or network.

All counts, likelihood bounds and norm comparisons are rational. The last
frequency check is a floating-point diagnostic, not a proof of an asymptotic.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, exp, gcd, pi, prod, sin, sqrt

PRIMES = (2, 3, 5, 7, 11, 13)


def powerset(xs):
    for k in range(len(xs) + 1):
        yield from combinations(xs, k)


def deletion():
    units = [i for i in range(30) if gcd(i, 30) == 1]
    n = len(units)
    table = [[set() for _ in range(61)] for _ in range(n + 1)]
    for subset in powerset(units):
        marked = set(subset)
        for start in range(30):
            count = 0
            for length in range(61):
                table[n - len(marked)][length].add(count)
                count += (start + length) % 30 in marked
    for e, row in enumerate(table):
        for length, got in enumerate(row):
            a, j = divmod(length, 30)
            original = table[0][j]
            lo = a * (n - e) + max(min(original) - e, 0)
            hi = a * (n - e) + min(max(original), n - e)
            assert got == set(range(lo, hi + 1))
        if e < n:
            repeated = units + [u + 30 for u in units]
            expected = max(repeated[i + e + 1] - u - 1
                           for i, u in enumerate(units))
            assert expected == max(i for i, counts in enumerate(row) if 0 in counts)
    assert min(table[1][37]) == 7 and max(table[1][37]) == 10
    assert 0 in table[2][13] and 0 not in table[2][14]
    return (n + 1) * len(table[0])


def two_taboos():
    comparisons = 0
    for q in (7, 11, 13, 17, 19, 23):
        c, den = q*q - 6*q + 12, (q-2)**3
        columns = []
        for a in range(1, (q+1)//2):
            allowed = [x for x in range(q) if x not in (0, a)]
            hist = Counter((x+y-2*z) % q for x, y, z in product(allowed, repeat=3))
            taboo = Counter(t % q for t in (0, 0, a, a, -a, -a, 2*a, -2*a))
            assert all(hist[j] == c - taboo[j] for j in range(q))
            columns.append(tuple(Q(hist[j], den) for j in range(q)))
        m = len(columns)
        assert len(set(columns)) == m
        mean = [sum(x)/m for x in zip(*columns)]
        eta = (10-Q(36, q-1))/(den*(c-Q(6, q-1)))
        for law in columns:
            assert sum((u-v)**2/v for u, v in zip(law, mean)) == eta
            comparisons += 1
        if q == 13:
            assert eta == Q(14, 272855)
            assert (1+eta)**19116 < Q(8,3) < (1+eta)**19117
    return comparisons


def projection_mixture():
    tests = 0
    for n in range(1, 5):
        ps = PRIMES[:n]
        p = prod(ps)
        rho = Q(sum(gcd(j,p)==1 for j in range(p)), p)
        weight = {}
        for support in powerset(ps[1:]):
            d = 2 * prod(support)
            weight[d] = prod((Q(1 if q in support else q-2,q-1)
                              for q in ps[1:]), start=Q(1))
        assert sum(weight.values()) == 1
        tilted = {d:w*d/2**n for d,w in weight.items()}
        assert sum(tilted.values()) == 1
        if p == 30:
            assert list(tilted.values()) == [Q(x,32) for x in (3,9,5,15)]
        counts = [0]*p
        for L in range(1, p+1):
            for x in range(p):
                counts[x] += gcd(x+L, p)==1
            var = Q(sum(v*v for v in counts), p) - (L*rho)**2
            expect = sum(w*Q((L%d)*(d-L%d), d*d) for d,w in tilted.items())
            assert var == rho * 2**n * expect
            tests += 1
    return tests


def clipped():
    # The depth-seven lower and upper polynomials have the same supports.
    lo = hi = 0
    for subset in powerset(PRIMES):
        d = prod(subset)
        low, j = divmod(156, d)
        high = low + bool(j)
        lo += -high if len(subset)%2 else low
        hi += -low if len(subset)%2 else high
    assert (lo, hi) == (3,59)
    lower, upper, exact = [], [], Counter()
    for a in range(210):
        sites = [x for x in range(156) if gcd(a+x,210) == 1]
        n = len(sites)
        u = Counter(x%11 for x in sites)
        v = Counter(x%13 for x in sites)
        cells = Counter((x%11,x%13) for x in sites)
        i0 = min(u[i] for i in range(11))
        j0 = min(v[j] for j in range(13))
        lower.append(max(0,n-max(u.values())-max(v.values())))
        upper.append(n-max(i0,j0,i0+j0-2))
        for i,j in product(range(11), range(13)):
            value = n - u[i] - v[j] + cells[i,j]
            assert lower[-1] <= value <= upper[-1]
            exact[value] += 1
    assert (min(lower),max(upper)) == (26,35)
    assert [exact[j] for j in range(26,34)] == [28,420,3032,7744,9208,6704,2546,348]
    assert sum(exact.values()) == 30030
    return sum(exact.values())


def fixed_exponent():
    # Both endpoints lie below 1000^2. The count equals one plus the
    # number of primes in (1000,x]. The second route factors out small primes.
    cap = 808723
    prime = bytearray([1])*(cap+1)
    prime[:2] = bytes(2)
    for n in range(2, 1001):
        if prime[n] and n*n <= cap:
            prime[n*n::n] = bytes((cap-n*n)//n+1)
    ps = [q for q in range(2, 1001) if prime[q]]
    rough = bytearray([1])*(cap+1)
    for q in ps:
        rough[q::q] = bytes(cap//q)
    rho = prod(Q(q-1, q) for q in ps)
    rows = []
    for x, direction in ((220402, 1), (808723, -1)):
        hits = rough.count(1, 1, x+1)
        assert hits == 1 + prime.count(1,1001,x+1)
        assert direction*(hits-x*rho)>0
        assert direction*(hits-1-(x-1000)*rho)>0
        rows.append(hits)
    return rows


def candidate_and_gap():
    # Conditional thinning and the variance deficit, using the actual
    # candidate period at z=7 and three separately observable statistics.
    P = prod(PRIMES)
    sites = [gcd(a, P)==1 for a in range(P)]
    rho = Q(sum(sites),P)
    theta = Q(10,11)*Q(12,13)
    for n in range(1, 9):
        counts = Counter(sum(gcd(i+j,210)==1 for j in range(n)) for i in range(210))
        prob = Counter()
        for m, freq in counts.items():
            for i,j in product(range(11),range(13)):
                left = m - len({a for a in (i,j) if a < m})
                prob[left] += freq
        actual = Counter(sum(sites[(i+j)%P] for j in range(n)) for i in range(P))
        assert prob == actual
        lam = n*rho
        var = theta**2 * Q(sum(x*x*c for x,c in counts.items()),210)-lam**2
        assert var < lam*theta
        for s in (Q(1), Q(1,2), Q(1,4)):
            moment = sum((1-s*theta)**m * c for m,c in counts.items())/210
            actual_moment = sum((1-s)**m * c for m,c in actual.items())/P
            coupling = (Q(1,11**2)+Q(1,13**2))*sum(m*(m-1)*c for m,c in counts.items())/210
            assert abs(moment-actual_moment)<=coupling
        next_void = sum(not any(sites[(i+j)%P] for j in range(n+1)) for i in range(P))
        anchored = sum(sites[i] and not any(sites[(i+j)%P] for j in range(1,n+1))
                       for i in range(P))
        assert actual[0]-next_void == anchored
    return 8


def transfers():
    # Tensor divided differences at exact rational nodes for orders 1 and 2.
    nodes = {1:((Q(0),-1),(Q(1),1)), 2:((Q(0),2),(Q(1,2),-4),(Q(1),2))}
    tests = 0
    for bands in (((7,), (11,13)), ((3,5),(7,11,13)), ((2,3),(5,7),(11,13))):
        for orders in product(*(range(1,min(2,len(B))+1) for B in bands)):
            L = prod(prod(B[:k]) for B,k in zip(bands,orders))-1
            rows = Counter(tuple(sum(n%q==0 for q in B) for B in bands)
                           for n in range(1,L+1))
            masses = []
            for B,k in zip(bands,orders):
                masses.append(sum(prod(Q(1 if q in S else q-1,q) for q in B)
                                  for S in powerset(B) if len(S)>=k))
            mass = prod(masses)
            total = Q(0)
            bound = Q(0)
            for cell in product(*(nodes[k] for k in orders)):
                z,weights = zip(*cell)
                theory = prod(prod(1-(1-x)/q for q in B) for B,x in zip(bands,z))
                observed = sum(freq*prod(x**m for x,m in zip(z,row))
                               for row,freq in rows.items())/L
                total += prod(weights)*(theory-observed)
                bound = max(bound,abs(theory-observed))
            assert mass <= total <= bound*Q(4**sum(orders),2**len(orders))
            if bands[0]==(7,) and orders==(1,1):
                assert mass == Q(23,1001)
            tests += 1
    return tests


def inverse_norms():
    tests = 0
    for Q0 in (3,5,6,10,15,30):
        ps = tuple(q for q in PRIMES if Q0%q==0)
        A = prod(1+(q-1)**3 for q in ps)
        units = [x for x in range(Q0) if gcd(x,Q0)==1]
        def kernel(x):
            return prod((1+(q-1)**3 if x%q==0 else 1-(q-1)**2) for q in ps)-1
        def row(x):
            return prod(2-q for q in ps if x%q==0)
        k = [kernel(x) for x in range(Q0)]
        assert sum(k)==0 and k[0]==A-1
        candidates = [(0,x) for x in range(1,Q0)]
        if Q0%15==0:
            candidates += [(0,), (0,Q0//15,2*Q0//15)]
        for missing in candidates:
            d = sum(k[-x] for x in missing)
            h = [-Q(sum(k[j-x] for x in missing),d) for j in range(Q0)]
            assert sum(h)==0 and min(h)==-1
            assert tuple(j for j in range(Q0) if h[j]==-1)==missing
            g = [sum(h[(j+u)%Q0] for u in units)/len(units) for j in range(Q0)]
            assert sum(x*x for x in g)/Q0==Q(len(missing),d)
            assert sum(row(x)*g[x] for x in range(Q0))==-1
            tests += 1
        if Q0==30:
            assert [Q(j,A*(1+Q(j-1,13))-j) for j in range(1,4)] == [Q(1,1169),Q(1,629),Q(1,449)]
            vals = [row(i) for i in range(Q0)]
            g = [Q(0)]*Q0
            g[vals.index(3)] = -Q(1,6)
            g[vals.index(-3)] = Q(1,6)
            h = [sum(row(j-i)*g[j] for j in range(Q0)) for i in range(Q0)]
            assert h[0]==min(h)==-1 and sum(h)==0
            assert sum(map(abs,g))/Q0==Q(1,90)
            assert [sum(h[(i+u)%Q0] for u in units)/len(units) for i in range(Q0)]==g
    return tests


def saddle_diagnostic():
    # No finite sampling statement here is used for the analytic proof.
    for r in (12,20,40):
        def derivative(x):
            return r*sin(x)-x*cos(x)+x*exp(-r)
        lo,hi = pi,pi+0.4
        for _ in range(55):
            mid = (lo+hi)/2
            if derivative(mid)>0:
                lo=mid
            else:
                hi=mid
        x=(lo+hi)/2
        assert abs(derivative(x))<1e-10
        assert abs(x-pi-pi/r)<5/r**2
        def value(angle):
            n=8000
            return sum((1-exp(r*t)*cos(angle*t))/t
                       for t in ((j+0.5)/n for j in range(n)))/n
        best=value(x)
        assert best>max(value(y) for y in (0,pi,x-.01,x+.01,2*pi,3*pi))
        v = sqrt(exp(2*r)-2*exp(r)*cos(x)+1)/sqrt(r*r+x*x)
        assert abs(best/v-1-1/r-2/r**2)<25/r**3
    return 3


if __name__ == '__main__':
    for check in (deletion, two_taboos, projection_mixture, clipped, fixed_exponent,
                  candidate_and_gap, transfers, inverse_norms, saddle_diagnostic):
        print(check.__name__, check())
