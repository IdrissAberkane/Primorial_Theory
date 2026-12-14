"""Finite checks for the Mersenne transform, quotient faces and Chinese overshoot."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


def mersenne(n):
    return (1 << n) - 1


def primes(p):
    return [q for q in range(2, p+1)
            if all(q % j for j in range(2, isqrt(q)+1))]


def master(p):
    return prod(mersenne(q) for q in primes(p-1))


def cofactor(p, a):
    """Least representatives modulo W and L, then the product index modulo L."""
    n, w, d = mersenne(p), master(p), 2*p
    L = lcm(w, d)
    if gcd(a, L) != 1:
        return None
    b = (n*pow(a, -1, w)) % w
    c = (n*pow(a, -1, L)) % L
    assert (a*c-n) % L == 0 and c % w == b
    return b, c, (a*c-n)//L


def crt(moduli, residues):
    m = prod(moduli)
    return sum(x*(m//q)*pow(m//q, -1, q)
               for q, x in zip(moduli, residues)) % m


def orbit(p, a):
    """Distinct partial cofactor swaps on the master wheel, before the AP lift."""
    axes = [mersenne(q) for q in primes(p-1)]
    n = mersenne(p)
    pairs = [{a % m, n*pow(a, -1, m) % m} for m in axes]
    return sorted(crt(axes, row) for row in product(*pairs))


def exponent_orbit(p, x):
    """Mersenne images of all independent exponent sign changes."""
    axes = primes(p-1)
    w = master(p)
    return sorted({(pow(2, crt(axes, row), w)-1) % w
                   for row in product(*[{x % q, -x % q} for q in axes])})


def short_face(p, k, face=21):
    """Least cofactor index >= k on the specified face, and the product ceiling."""
    d = 2*p
    T = (mersenne(p)-1)//d
    a = 1+d*k
    if gcd(a, face) > 1:
        return None
    u = face//gcd(face, d)
    low = k+((T-k)*pow(a, -1, u)-k) % u
    return low, (T-k)//a


def phi(n):
    result, q = n, 2
    while q*q <= n:
        if n % q == 0:
            result -= result//q
            while n % q == 0:
                n //= q
        q += 1
    return result if n == 1 else result-result//n


def examples():
    assert master(11) == 82677 and master(13) == 169239819
    assert [short_face(11, k) for k in (1, 2)] == [(4, 4), None]
    assert [short_face(13, k) for k in (1, 2, 3)] == [None, (17, 5), (9, 3)]
    assert cofactor(11, 23) == (89, 89, 0)
    assert cofactor(11, 45) is None and cofactor(13, 27) is None
    assert cofactor(13, 53) == (35125400, 2573722685, 31)
    assert cofactor(13, 79) == (59983837, 4121739493, 74)
    for p, residues, size, small, big, hits, den in (
        (11, [1,3,1,15], 45360, [23], [67,89], [(23,89)], 22680),
        (13, [1,1,7,63,3], 87816960, [53,79], [131,157,209,235], [], 10977120)
    ):
        n, w, d = mersenne(p), master(p), 2*p
        L = lcm(w, d)
        assert [n % mersenne(q) for q in primes(p-1)] == residues
        assert phi(L)//phi(d) == size and L**2 > n**3
        ok = [a for a in range(1+d, n//(1+d)+1, d) if gcd(a, w) == 1]
        assert [a for a in ok if a*a <= n] == small
        assert [a for a in ok if a*a >= n] == big
        assert Fraction(len(small)*len(big), size) == Fraction(1, den)
        assert [(a,b) for a in small for b in big if (a*b-n) % L == 0] == hits
        assert [(a,n//a) for a in range(2,isqrt(n)+1) if n % a == 0] == hits
        print("Mersenne | p, W, L, admissible classes, pairs, null denominator",
              p, w, L, size, hits, den)


def faces():
    count = swaps = signs = 0
    for p in (5,7,11,13,17,19,23,29,31):
        n, w, d = mersenne(p), master(p), 2*p
        L = lcm(d, w)
        axes = [mersenne(q) for q in primes(p-1)]
        for k in range(1, (isqrt(n)-1)//d+1):
            a = 1+d*k
            triple = cofactor(p,a)
            if triple:
                b,c,j = triple
                assert c % d == 1 and 0 <= j < a
                assert j == (-n*pow(L,-1,a)) % a
                assert (j == 0) == (n % a == 0)
                assert cofactor(p,c)[1] == a
                if k <= 6:
                    sub = orbit(p,a)
                    assert len(sub) == 2**sum((a*a-n) % m != 0 for m in axes)
                    for x in sub:
                        y = n*pow(x,-1,w) % w
                        assert y in sub
                        assert all(x % m in (a % m,b % m) for m in axes)
                        assert (x-1) % gcd(w,d) == 0
                        swaps += 1
            if k <= 20 or n % a == 0:
                for r in range(len(axes)+1):
                    for subset in combinations(axes,r):
                        face = prod(subset)
                        test = short_face(p,k,face)
                        feasible = test is not None and test[0] <= test[1]
                        if feasible:
                            assert (a*(1+d*test[0])-n) % face == 0
                        assert feasible or n % a != 0
                        if lcm(face,d) > n-a*a:
                            assert feasible == (n % a == 0)
                        count += 1
        for x in (0,1,2,p,p+1):
            sub = exponent_orbit(p,x)
            assert len(sub) == 2**sum(2*x % q != 0 for q in primes(p-1))
            for z in sub:
                for m in axes:
                    y = pow(2,x,m)
                    assert (z+1) % m in (y,pow(y,-1,m))
                signs += 1
    return count,swaps,signs


def valuation(x, q):
    assert x
    v = 0
    while x % q == 0:
        x //= q
        v += 1
    return v


def compatibility():
    count = 0
    for m,n in product(range(2,11),repeat=2):
        a,b = mersenne(m),mersenne(n)
        image = {(mersenne(t) % a,mersenne(t) % b) for t in range(lcm(m,n))}
        assert len(image) == lcm(m,n)
        for i,j in product(range(m),range(n)):
            x,y = mersenne(i),mersenne(j)
            assert ((x-y) % gcd(a,b) == 0) == ((i-j) % gcd(m,n) == 0)
            assert ((x,y) in image) == ((i-j) % gcd(m,n) == 0)
            count += 1
    # Fresh first lifts of a horizontal exponent lose exactly the common factors.
    for p in (5,7,11,13):
        h,w = prod(primes(p-1)),master(p)
        if p in (11,13):
            assert gcd(h,w) == 21
        if p in (5,7):
            values = {(pow(2,p+h*j,w*w)-1) % (w*w) for j in range(w)}
            assert len(values) == w//gcd(w,h)
            assert {v % w for v in values} == {mersenne(p) % w}
    return count


def lifts():
    periods = ranks = waves = 0
    for p in (3,5,7,11,13,17,19):
        axes = primes(p-1)
        w, h = master(p), prod(axes)
        for j in range(4):
            t = lcm(*(q*mersenne(q)**j for q in axes))
            assert t == (h*w**j//gcd(h,w) if j else h)
            assert pow(2,t,w**(j+1)) == 1
            factors = set(axes)
            if j:
                for q in axes:
                    factors.update(r for r in primes(mersenne(q)) if mersenne(q) % r == 0)
            assert all(pow(2,t//r,w**(j+1)) != 1 for r in factors)
            periods += 1
    for x,y in product(range(1,31),repeat=2):
        a,b = mersenne(x),mersenne(y)
        assert gcd(a,b) == mersenne(gcd(x,y))
        assert mersenne(x) % b == mersenne(x % y)
    fib = [0,1]
    for _ in range(2600):
        fib.append(fib[-1]+fib[-2])
    assert fib[6] % fib[5] == 3 != fib[1]
    assert [next(n for n in range(1,100) if fib[n] % m == 0)
            for m in (2,4,8,16)] == [3,6,6,12]
    for m in range(3,24):
        for x in range(120):
            h,r = divmod(x,m)
            u = pow(fib[m+1],h,fib[m])
            assert gcd(fib[m],fib[x]) == fib[gcd(m,x)]
            assert all((fib[x+i]-u*fib[r+i]) % fib[m] == 0 for i in (0,1))
            assert (fib[m+1]**2-(-1)**m) % fib[m] == 0
    for q in primes(43)[1:]:
        z = next(j for j in range(1,200) if fib[j] % q == 0)
        t = next(j for j in range(1,q) if mersenne(j) % q == 0)
        for j in range(1,51):
            assert valuation(fib[z*j],q) == valuation(fib[z],q)+valuation(j,q)
            assert valuation(mersenne(t*j),q) == valuation(mersenne(t),q)+valuation(j,q)
            ranks += 1
    for b,q,c in ((4,3,1),(16,3,1),(16,5,1),(36,5,1),(36,7,2)):
        for start in range(5):
            u = [start]
            for _ in range(80):
                u.append(b*u[-1]-c)
            for i,j in combinations(range(len(u)),2):
                assert valuation(u[j]-u[i],q) == valuation(j-i,q)
                waves += 1
    return periods,ranks,waves


def variation():
    count = 0
    for p in primes(73)[1:]:
        d = 2*p
        K = (isqrt(mersenne(p))-1)//d
        if not K:
            continue
        wheel = master(p)
        span = wheel//gcd(d,wheel)
        assert K < span
        assert Fraction((K % span)*(span-K % span),K*span) == 1-Fraction(K,span)
        for q in primes(p-1):
            m = mersenne(q)
            U = m//gcd(m,d)
            r = K % U
            tv = Fraction(r*(U-r), K*U)
            assert 0 <= tv <= 1
            if K <= 1500:
                hits = Counter((1+d*j) % m for j in range(1,K+1))
                assert sum((max(Fraction(c,K)-Fraction(1,U),0) for c in hits.values()),Fraction(0)) == tv
            count += 1
    return count


def joint_ticks():
    # Test every ordered pair of nonzero image ticks, without assuming
    # either tick is that of an integer factor.
    cases = products = 0
    for q in primes(251):
        m = mersenne(q)
        ticks = {mersenne(i) for i in range(1,q)}
        for x,y in product(ticks,repeat=2):
            z = (x*y) % m
            assert (z in ticks) == (x == 1 or y == 1)
            cases += 1
    for p in (11,13,17,19,23,29,31,37,41):
        n = mersenne(p)
        w = master(p)
        h = 2*p
        axes = primes(p-1)
        for a in range(1+h,isqrt(n)+1,h):
            if n % a:
                continue
            b = n//a
            shared = []
            for q in axes:
                m = mersenne(q)
                x,y = a%m,b%m
                both = all(t and (t+1) & t == 0 for t in (x,y))
                assert both == (sorted((x,y)) == [1, n%m])
                if both:
                    shared.append(q)
            if p==29 and a==2089:
                assert b==256999 and shared==[2,3]
            d = prod(mersenne(q) for q in shared)
            k,l = (a-1)//h,(b-1)//h
            assert k*l % (d//gcd(d,h)) == 0
            assert d*4*p < n and (1 << sum(shared))*2*p < 1<<p
            assert w>d
            products += 1
    return cases,products


def target_bins():
    """Exact deciles on all primes below p and on the CCT cutoff."""
    p = 100000007
    assert all(p % j for j in range(2, isqrt(p)+1))
    # Bit j represents the odd integer 2j+1. The endpoint p is excluded.
    n = p//2
    sieve = bytearray([1])*n
    sieve[0] = 0
    for q in range(3, isqrt(p)+1, 2):
        if sieve[q//2]:
            start = q*q//2
            sieve[start::q] = bytes(1+(n-1-start)//q)
    ordinary, log_all, log_small = [0]*10, [0]*10, [0]*10

    def count(q):
        r = p % q
        gap = q-r
        # The angle is strictly less than 2^(-gap). For q > 12
        # and gap <= 3 the correction is below 1/4095, so it only
        # affects the exact bin boundary at 1/2.
        if gap >= 4:
            bin_id = 0
        elif q > 12:
            bin_id = 9//(1 << gap)
        else:
            bin_id = 10*mersenne(r)//mersenne(q)
        ordinary[bin_id] += 1
        log_all[10*r//q] += 1
        if q*q <= p:
            log_small[10*r//q] += 1

    count(2)
    index = sieve.find(1)
    while index != -1:
        count(2*index+1)
        index = sieve.find(1, index+1)
    assert ordinary == [5761448, 2, 2, 1, 2, 0, 0, 0, 0, 0]
    assert log_all == [865510, 764623, 685044, 619654, 565335,
                       520492, 481176, 448035, 418443, 393143]
    assert log_small == [123, 102, 122, 124, 115, 146, 110, 142, 122, 123]
    return ordinary, log_all, log_small


if __name__ == "__main__":
    examples()
    print("Mersenne | projected candidate tests, partial swaps and transformed signs",faces())
    print("Mersenne | overlap and image comparisons",compatibility())
    print("Mersenne | joint lift periods, rank pairs and V differences",lifts())
    print("Mersenne | progression TV faces",variation())
    print("Mersenne | ordered tick pairs and exact products",joint_ticks())
    print("Mersenne | three exact decile counts",target_bins())
