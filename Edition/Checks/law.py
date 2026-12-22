"""Finite tests of the sampling-law bounds. Run with Python 3, standard library only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, isclose, log, prod, sqrt, exp


def coords(axes):
    return product(*(range(p) for p in axes))


def phi(u):
    return sum(float(x)*log(x) for x in (1+u, 1-u) if x)/2


def stats(d):
    """d contains density relative to counting probability on its keys."""
    n = len(d)
    assert sum(d.values()) == n and min(d.values()) >= 0
    return (sum(abs(v-1) for v in d.values())*Q(1,2*n),
            sum((v-1)**2 for v in d.values())*Q(1,n),
            sum(float(v)*log(v) for v in d.values() if v)/n)


def projected(d, axis, p):
    out = Counter()
    for x, v in d.items():
        out[x[:axis]+x[axis+1:]] += v*Q(1,p)
    return dict(out)


def tables(m,n):
    """Enumerate integral tables with row totals n and column totals m."""
    def rows(cap, todo):
        if todo == 1:
            yield cap
            return
        for row in product(*(range(x+1) for x in cap)):
            if sum(row) == n:
                rest = tuple(a-b for a,b in zip(cap,row))
                for tail in rows(rest,todo-1):
                    yield row + tail
    return rows((m,)*n,m)


def test_tables():
    count = 0
    for m,n in [(2,3),(2,4),(3,3),(3,5),(4,4)]:
        least = m*n
        biggest = 0
        for d in tables(m,n):
            count += 1
            least = min(least,sum(x > 0 for x in d))
            biggest = max(biggest,sum(abs(x-1) for x in d))
        assert least == m+n-gcd(m,n)
        assert biggest == 2*(m*n-least)
    return count


def density(axes,v):
    q = axes[1]
    d = {}
    for x in coords(axes):
        parity, j = x[:2]
        for k in x[2:]:
            if k < q:
                j = (j+k) % q
            else:
                parity += (k-q) % 2
        d[x] = 1+(-1)**parity*v[j]
    return d


def test_arrays():
    count = 0
    for axes in [(2,3),(2,3,5),(2,3,5,7),(2,5,7,11),(2,7,11)]:
        q = axes[1]
        l = (q-1)//2
        for j in range(11):
            a = Q(j,10)
            t = Q(q-1,q)*a
            low = [a]*l + [-a*Q(l,l+1)]*(l+1)
            high = [a]*l+[-a]*l+[Q(0)]
            for v, energy, info in [
                    (low,t*t*Q(q*q,q*q-1), (l*phi(a)+(l+1)*phi(a*Q(l,l+1)))/q),
                    (high,a*t, (q-1)*phi(a)/q)]:
                d = density(axes,v)
                for k,p in enumerate(axes):
                    assert set(projected(d,k,p).values()) == {1}
                tv,e,xi = stats(d)
                assert tv*2 == t and e == energy and isclose(xi,info,abs_tol=1e-12)
                mirror = sum(abs(v-d[(1-x[0],)+x[1:]]) for x,v in d.items())
                assert mirror == 2*prod(axes)*t
                count += 1
    for j in range(13):
        u = Q(j,12)
        d = density((2,3,5),[1,-(1-u)/2,-(1+u)/2])
        assert stats(d)[:2] == (Q(1,3),Q(1,2)+u*u/6)
    return count


def test_hidden():
    count = 0
    for b in range(1,10):
        for k in range(1,b+1):
            bound = min(1,Q(b-k,k))
            outcomes = []
            for row in product(range(b+1),repeat=3):
                other = tuple(2*k-x for x in row)
                if sum(row) != 3*k or not all(0<=x<=b for x in other):
                    continue
                d = dict(zip(coords((2,3)),(Q(x,k) for x in row+other)))
                outcomes.append(stats(d))
                count += 1
            tv,e,xi = map(max,zip(*outcomes))
            assert tv == bound*Q(1,3) and e == bound**2*Q(2,3)
            assert isclose(xi,2*phi(bound)/3,abs_tol=1e-14)
            assert (tv,e,xi) in outcomes or any((a,c)==(tv,e) and isclose(x,xi) for a,c,x in outcomes)
        for j in range(21):
            eps = Q(j,60)
            assert max([0]+[k for k in range(1,b+1) if min(1,Q(b-k,k)) >= 3*eps]) == b//(1+3*eps)
    axes = (2,3,5)
    d = density(axes,[Q(2,5),0,Q(-2,5)])
    addr = lambda r: tuple(r%p for p in axes)
    selected = [r for r in range(210) if r%7 < 5*d[addr(r)]]
    assert len(selected)==150
    counts = Counter(addr(r) for r in selected)
    assert Counter(counts.values())=={3:10,5:10,7:10}
    for div in [1,2,3,5,6,10,15]:
        assert set(Counter(r%div for r in selected).values())=={150//div}
    tv,e,xi = stats({k:Q(x,5) for k,x in counts.items()})
    assert tv==Q(2,15) and e==Q(8,75) and isclose(xi,2*phi(.4)/3)
    return count


def test_perturbations():
    count = 0
    for q in (3,5,7,11):
        for i in range(11):
            for j in range(11-i):
                a,b = Q(i,10), Q(j,10)
                d = density((2,q),[1,-1]*((q-1)//2)+[0])
                d[0,q-1] -= a+b
                d[0,0] += a
                d[1,q-1] += b
                assert stats(projected(d,0,2))[0]==a/(2*q)
                assert stats(projected(d,1,q))[0]==b/(2*q)
                assert stats(d)[0]==(q-1+a+b)/(2*q)
                count += 1
    return count


def test_selector():
    for mask in range(1,64):
        pairs = [(i//3,i%3) for i in range(6) if (mask>>i)&1]
        A,B = (Counter(c) for c in zip(*pairs))
        rank_one = all(len(pairs)*int((a,b) in pairs)==A[a]*B[b] for a,b in coords((2,3)))
        assert rank_one == (len(A)*len(B)==len(pairs))
    return 63


def test_selection_cost():
    count = 0

    def term(a,b):
        return a*log(a/b) if a else 0

    for w in ((1,1,1,1), (2,1,3,2), (14,1,1,0)):
        q = tuple(Q(x,sum(w)) for x in w if x)
        # Test all nonempty subsets, and every admissible law on a 12-count grid.
        n = len(q)
        for mask in range(1,1<<n):
            A = [i for i in range(n) if (mask>>i)&1]
            alpha = sum(q[i] for i in A)
            subsets = [sum(x*bit for x,bit in zip((q[i] for i in A),bits))
                       for bits in product(range(2),repeat=len(A))]
            for head in product(range(13),repeat=len(A)-1):
                if sum(head)>12:
                    continue
                p = [Q(0)]*n
                for i,x in zip(A,head+(12-sum(head),)):
                    p[i] = Q(x,12)
                d = sum(abs(a-b) for a,b in zip(p,q))/2
                kl = sum(term(a,b) for a,b in zip(p,q))
                if d > 1-alpha:
                    vals = [term(b+d,b)+term(1-b-d,alpha-b) for b in subsets if 0<b<=1-d]
                    assert vals and kl>=min(vals)-1e-12
                else:
                    assert d == 1-alpha and kl>=-log(alpha)-1e-12
                count += 1
    assert (Q(31,32)-Q(1,16))==Q(29,32)
    assert 8**8*2 < 2**8*7**7
    return count


def test_long_boxes():
    """Axis comparisons and direct Cartesian products including repeated visits."""
    checks = 0
    for D in range(1, 41):
        for L in range(1, 8*D+1):
            values = Counter(i % D for i in range(L))
            f = {i: Q(D*values[i], L) for i in range(D)}
            rho = sum(map(sqrt, f.values()))/D
            tv, e, xi = stats(f)
            s = L % D
            assert e == Q(s*(D-s), L**2)
            assert xi <= log(1+e)+1e-12
            assert 1-rho <= tv+1e-12 and -2*log(rho) <= xi+1e-12
            if L < D:
                assert isclose(rho**2, L/D)
            else:
                assert e <= 2*(1+sqrt(2))**2*(1-rho)+1e-12
            checks += 1
    for lengths in product(range(1, 10),repeat=3):
        ds = (2,3,5)
        laws = [Counter(i % d for i in range(k)) for d,k in zip(ds,lengths)]
        cells = Counter(tuple(i % d for i,d in zip(x,ds)) for x in coords(lengths))
        f = {x: Q(cells[x]*prod(ds),prod(lengths)) for x in coords(ds)}
        tv,e,xi = stats(f)
        terms = [Q((k % d)*(d-k % d), k*k) for d,k in zip(ds,lengths)]
        assert e+1 == prod(1+v for v in terms)
        rho = prod(sum(sqrt(Q(law[i],k*d)) for i in range(d))
                   for law,d,k in zip(laws,ds,lengths))
        assert isclose(sum(map(sqrt,f.values()))/prod(ds),rho)
        assert tv+1e-12 >= 1-rho and -2*log(rho) <= xi+1e-12
        checks += 1
    primes = [i for i in range(3, 50000, 2)
              if all(i % d for d in range(3, int(sqrt(i))+1, 2))]
    for h in (2, 4, 8, 16, 32):
        axes = [p for p in primes if p > h][:4*h*h]
        assert len(axes) == 4*h*h
        energy = divergence = 0.
        affinity = 1.
        for p in axes:
            s = (p-1)//2
            L = h*p+s
            high,low = (h+1)*p/L, h*p/L
            energy += s*(p-s)/(L*L)
            divergence += (s*high*log(high)+(p-s)*low*log(low))/p
            affinity *= (s*sqrt(high)+(p-s)*sqrt(low))/p
        assert abs(energy-1) < 1/h
        assert abs(divergence-0.5) < 1/h
        assert abs(affinity-exp(-1/8)) < 1/h
        checks += 1
    return checks


if __name__ == '__main__':
    for test in (test_selector,test_tables,test_arrays,test_hidden,test_perturbations,test_selection_cost,test_long_boxes):
        print(test.__name__,test())
