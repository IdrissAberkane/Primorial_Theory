"""CH14.004. Exact cyclic enumeration and direct translation checks.
Only integer counts and rational moments enter the assertions.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod


def spin(n, q):
    return int(0 < n % q <= q//2) - int(n % q > q//2)


def corr(q, h):
    return F(q - 1 if h%q == 0 else q - 4*min(h%q, (-h)%q), q)


def rolls(q, length):
    window = sum(spin(n, q) for n in range(length))
    for t in range(q):
        yield window
        window += spin(t+length, q)-spin(t, q)


def convolve(a, b):
    out = Counter()
    for x, u in a.items():
        for y, v in b.items():
            out[x+y] += u*v
    return out


def moment(hist, k):
    return F(sum(n * x**k for x, n in hist.items()), sum(hist.values()))


def check():
    lags = windows = 0
    for q in range(3, 104, 2):  # local formulas even hold for odd composites
        for h in range(-q, q+1):
            assert q*corr(q,h) == sum(spin(t,q)*spin(t+h,q) for t in range(q))
            lags += 1
        for length in range(2*q+1):
            d = min(length%q, -length%q)
            counts = Counter(rolls(q, length))
            expect = Counter(range(1-d,d))
            if d:
                expect[-d] = expect[d] = q//2-d+1
            else:
                expect[0] = q
            assert counts == expect and moment(counts,1) == 0
            v = d*d-F(4*d**3-d,3*q)
            w = d**4-F(24*d**5-10*d**3+d,15*q)
            assert v == moment(counts,2) and w == moment(counts,4)
            assert not d or (d*d < 3*v <= 3*d*d and 5*w < 9*v*v)
            for k in range(2,7):
                assert moment(counts,2*k) <= (2*k-1)*v*moment(counts,2*k-2)
            windows += 1
    a = Counter(rolls(13, 4))
    assert (moment(a,2), moment(a,4)) == (F(124,13), F(1732,13))
    assert [corr(13,h) for h in (0,1,6)] == [F(k,13) for k in (12,9,-11)]
    # General real-weight result tested on signed rational coefficients.
    weights = {3: {-1: F(-2,3), 2: F(1,2)}, 5:{0:-1,1:2}, 7:{-2:1,2:3}}
    p = prod(weights)
    def single(t, q):
        return sum(a*spin(t+n,q) for n,a in weights[q].items())
    sample = [sum(single(t,q) for q in weights) for t in range(p)]
    assert sum(sample) == 0
    for op in (min,max):
        assert op(sample) == sum(op(single(t,q) for t in range(q)) for q in weights)
    for h in range(p):
        pred = sum(a*b*corr(q,h+m-n) for q, row in weights.items()
                   for n,a in row.items() for m,b in row.items())
        assert sum(x*sample[(t+h)%p] for t,x in enumerate(sample)) == p*pred
    # Compare phase product to one true common translation and its partial sums.
    primes = 5,7,11,13
    period = prod(primes)
    hist = Counter({0:1})
    deficit = 0
    for q in primes:
        col = Counter(rolls(q,6))
        deficit += 3*moment(col,2)**2 - moment(col,4)
        hist = convolve(hist, col)
    path_end, path_max = Counter(), Counter()
    for t in range(period):
        x = high = 0
        for q in primes:
            x += sum(spin(t+n,q) for n in range(6))
            high = max(high, abs(x))
        path_end[x] += 1
        path_max[high] += 1
    assert path_end == hist and sum(hist.values()) == 5005
    assert hist[-13] == hist[13] == 6 and max(path_max) == 13
    v = moment(hist,2)
    assert v == F(898,35) and 3*v*v - moment(hist,4) == deficit
    # The Taylor polynomial through degree ten bounds exp(y) below. An upper bound
    # uses a geometric series from degree eleven onward for 0 <= y < 11.
    for x in range(1,14):
        y = F(x*x,2*v)
        term = upper = 1
        for j in range(1,11):
            term *= y/j
            upper += term
        upper += term*y/(11-y)
        assert upper*sum(c for n,c in path_max.items() if n>=x) <= 2*period
    for D in [5,7,11,13,35,55,65,77,91,143,5005]:
        for H in [1,37,202,5005,5100]:
            assert gcd(17,D) == 1
            cell = Counter((19+17*i)%D for i in range(H))
            tv = F(sum(abs(D*cell[x]-H) for x in range(D)), 2*D*H)
            assert tv == F(H%D*(D-H%D),H*D)
    hist = Counter({0:1})
    variance = 0
    odd = [q for q in range(3,314,2) if all(q%p for p in range(2,isqrt(q)+1))]
    assert len(odd) == 64
    for k,q in enumerate(odd,1):
        hist = convolve(hist, Counter(rolls(q,1)))
        variance += F(q-1,q)
        assert moment(hist,2) == variance
        assert F(6,5*k) <= 3-moment(hist,4)/variance**2
    print(f'CH14 tide · {lags} lags, {windows} windows, {p} weighted covariances, '
          f'{period} ordered paths, 55 progressions, 64 convolution laws')


def thresholds():
    """Symmetric laws with an atom. Test the jump price in (32a) at every break."""
    tests = 0
    for q in range(3,34,2):
        for d in range(1,q//2+1):
            law = Counter(rolls(q,d))
            sq = sum(x*x*v for x,v in law.items())
            assert d*d*q <= 3*sq
            for t in (0,1,2,3,4):
                # Multiply both shifts by four to use t/4 as interpolation parameter.
                a = Counter({4*x:v for x,v in law.items()})
                b = Counter()
                for x,v in law.items():
                    b[t*x] += x*x*v
                    assert sum(count*abs(4*z-t*x) for z,count in law.items()) <= 4*q*d
                for cut in sorted(set(a)|set(b)|{-4*d-1,4*d+1}):
                    delta = sq*sum(v for x,v in a.items() if x<=cut) - q*sum(v for x,v in b.items() if x<=cut)
                    assert 2*abs(delta) <= q*sq
                    if abs(cut)>4*d:
                        assert delta==0
                    tests += 1
    print('CH14 tide ·',tests,'threshold comparisons under square weighting')


if __name__ == '__main__':
    check()
    thresholds()
