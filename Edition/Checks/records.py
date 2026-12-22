"""Finite checks for the record scale, rounding laws, series and band scores.

No files or external data. The limiting statements use the written proofs.
"""
from fractions import Fraction as F
from math import fsum, isqrt, log, log1p, prod, sqrt


def primes(n):
    flags = bytearray(b'\x01')*(n+1)
    for k in range(2, isqrt(n)+1):
        if flags[k]:
            flags[k*k::k] = b'\x00'*((n-k*k)//k+1)
    return [k for k in range(2, n+1) if flags[k]]


def factor(n):
    out = {}
    q = 2
    while n > 1:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
        q += 1
    return out


def records(stop):
    # Enumerate complementary divisors, with each square root counted once.
    sums = [0]*(stop+1)
    for d in range(1, isqrt(stop)+1):
        sums[d*d] += d
        for n in range(d*d+d, stop+1, d):
            sums[n] += d+n//d
    out = []
    for n in range(1, stop+1):
        if not out or sums[n]*out[-1] > sums[out[-1]]*n:
            out.append(n)
    assert out[:10] == [1,2,4,6,12,24,36,48,60,120]
    assert out[18:21] == [5040,10080,15120]
    assert F(sums[7560],7560) == F(80,21)
    assert all(21*sums[n] <= 80*n for n in range(5041,10080))
    assert 720720 in out
    for n in out[1:]:
        a = factor(n)
        assert list(a) == primes(max(a))
        assert list(a.values()) == sorted(a.values(), reverse=True)
        assert prod((q**(j+1)-1)//(q-1) for q,j in a.items()) == sums[n]
    print('Complementary-divisor sieve:', len(out), 'records through', stop)
    return out,sums


def columns(out):
    def edges(a):
        return max(q**j for q,j in a.items()),min(q**(j+2) for q,j in a.items())
    assert 2**48 < 13**13 and 7 < 2**3
    assert edges(factor(10080)) == (32,81)
    assert edges(factor(720720)) == (16,64)
    assert 16 < 13*log(13) < 64 and 7*log(7) < 32
    checked = 0
    for n in out[1:]:
        a = factor(n)
        lo,hi = edges(a)
        for y in {lo-1,lo,lo+1,hi-1,hi,hi+1}:
            fits = True
            for q in a:
                w,j = y,0
                while w >= q:
                    w //= q
                    j += 1
                fits &= j-a[q] in (0,1)
            assert fits == (lo <= y < hi)
            checked += 1
    print('Two-choice floor tests:',checked)


def prices(out,sums):
    def gain(q,j):
        return log1p((q-1)/(q**(j+1)-q))
    table = primes(100000)
    for j in range(2,20):
        d = log(2)/gain(2,j)
        i = next(i for i,q in enumerate(table) if log(q)/gain(q,1) > d)
        p = table[i-1]
        assert p*log(p) < d < 2**(j+1)*log(2)
    pairs = 0
    for p in (5,7,11,13):
        price = gain(p,1)/log(p)
        m = 1
        for q in primes(p-1):
            j = 1
            while gain(q,j) > price*log(q):
                m *= q
                j += 1
        if p == 5:
            assert (m,m*p) == (12,60)
        if m*p > out[-1]:
            break
        assert m in out and m*p in out
        inside = [u for u in out if m < u < m*p]
        assert inside
        for v in (m,m*p):
            for w in inside:
                assert log(sums[w]/w)-log(sums[v]/v) <= price*log(w/v)+1e-13
        pairs += 1
    print('Price comparisons:',pairs,'intervals and 18 binary boundaries')


def taylor(out):
    tested = 0
    for n in out[1:]:
        powers = [F(1,q**(j+1)) for q,j in factor(n).items()]
        terms = [sum(u**h for u in powers)/h for h in range(1,41)]
        upper = sum(u**41/(41*(1-u)) for u in powers)
        # Exact rational bounds enclosing each infinite positive remainder.
        for k in range(1,13):
            lo = sum(terms[k-1:])
            assert terms[k-1] <= lo < lo+upper <= terms[k-1]/(1-max(powers))
            tested += 1
        if n == 10080:
            assert powers == [F(1,j) for j in (64,27,25,49)]
            for value,nearest in [(sum(terms),11492997),(terms[0],11307020),
                                  (sum(terms[1:]),185977),(terms[1],181619)]:
                assert 2*abs(value*10**8-nearest)+2*upper*10**8 < 1
    print('Rational Taylor enclosures:',tested)


def laws():
    def arc(q,left,h):
        right = left+h
        a = q**(-left)-q**(-min(right,1))
        if right > 1:
            a += 1-q**(1-right)
        return a/(1-1/q)
    checks = 0
    for q in (2,3,5,7,13,101):
        for i in range(1,20):
            h = i/20
            low,high = (q**h-1)/(q-1),q*(1-q**(-h))/(q-1)
            assert abs(arc(q,0,h)-high) < 3e-15
            assert abs(arc(q,1-h,h)-low) < 3e-15
            for j in range(100):
                left = j/100
                x = arc(q,left,h)
                assert low-3e-15 <= x <= high+3e-15
                assert abs(x+arc(q,(left+h)%1,1-h)-1) < 6e-15
                checks += 1
    assert abs(arc(2,0,.5)-(2-sqrt(2))) < 1e-15
    print('Arc checks:',checks)


def bands():
    stop = 220
    counts = [0]*(4*stop)
    for q in primes((4*stop)**2):
        counts[isqrt(q)] += 1
    def w(t):
        return 1/(t*log(t))
    def band(m):
        a,b,c = (w((k*m)**2) for k in (1,2,4))
        errors = []
        for j in range(m,4*m):
            z = (j+.5)**2
            weight = (b-c)*(a-w(z))/(a-b) if j < 2*m else w(z)-c
            assert weight > 0
            errors.append(weight*(2*j+1-counts[j]*log(z)))
        return 2*m*log(4*m*m)*fsum(errors)
    vals = {m:band(m) for m in range(2,stop+1)}
    assert sum(counts[7:14]) == 29 and sum(counts[14:28]) == 93
    assert abs(vals[7]-.746736) < 1e-6
    checks = 0
    for r in (1,2,5,11,30):
        for m in range(2+r,stop-r+1):
            xs = [vals[i] for i in range(m-r,m+r+1)]
            err = r*max(abs(a-b) for a,b in zip(xs,xs[1:]))
            assert max(abs(x-vals[m]) for x in xs) <= err+1e-13
            assert abs(fsum(xs)/len(xs)-vals[m]) <= err+1e-13
            checks += 1
    print('Local bounds on actual band scores:',checks)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    winners,sigma = records(720720)
    columns(winners)
    prices(winners,sigma)
    taylor(winners)
    laws()
    bands()
