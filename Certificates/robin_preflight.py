"""Finite design checks for Session 027. All decisions use integers or fractions."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt, prod

LIMIT, BASE, CUT = 21_621_600, 162_754, 3_000_000
PRIMES = tuple(p for p in range(2, 24) if all(p % q for q in range(2, isqrt(p)+1)))
EXPECTED = (
    1, 2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240, 360, 720, 840,
    1260, 1680, 2520, 5040, 10080, 15120, 25200, 27720, 55440, 110880,
    166320, 277200, 332640, 554400, 665280, 720720, 1441440, 2162160,
    3603600, 4324320, 7207200, 8648640, 10810800, 21621600,
)


def profiles(n=1, sigma=1, exps=(), cap=LIMIT.bit_length()):
    # An exchange of inverted prime exponents strictly improves a record.
    yield n, sigma, exps
    p = PRIMES[len(exps)]
    factor = 1
    for j in range(1, cap+1):
        n *= p
        if n > LIMIT:
            break
        factor = factor*p+1
        yield from profiles(n, sigma*factor, exps+(j,), j)


def records(pairs):
    best_n, best_s = 1, 0
    for n, s in pairs:
        if s*best_n > best_s*n:
            yield n
            best_n, best_s = n, s


def small_sieve():
    s = [0]*(BASE+1)
    for d in range(1, BASE+1):
        for m in range(d, BASE+1, d):
            s[m] += d
    assert s[5040]*105 == 403*5040 and s[10080]*10 == 39*10080
    assert max((21*s[m]-80*m, m) for m in range(5041, 10080)) == (0, 7560)
    assert sum(21*s[m] == 80*m for m in range(5041, 10080)) == 1
    assert max((Q(s[n], n), n) for n in range(1, 211)) == (Q(91, 30), 180)
    sf = (n for n in range(1, 211) if all(n%(p*p) for p in PRIMES))
    assert max((Q(s[n], n), n) for n in sf) == (Q(96, 35), 210)
    assert Q(s[120],120) == 3
    return s


def projective(n, sigma, exps):
    # A homogeneous vector is normalized by its first nonzero coordinate.
    # Choosing position j in a block of length a+1 leaves a-j free entries.
    axes = list(zip(PRIMES, exps))
    strata = {}
    for js in product(*(range(a+1) for p,a in axes)):
        d = prod(p**j for (p,a),j in zip(axes,js))
        size = prod(p**(a-j) for (p,a),j in zip(axes,js))
        assert d*size == n and d not in strata
        strata[d] = size
    assert strata[1] == n and sum(strata.values()) == sigma == sum(strata)
    # Decompose the same n into its nested primorial layers.
    layers = [prod(p for p,a in axes if a>=j) for j in range(1, max(exps,default=0)+1)]
    assert prod(layers) == n
    return len(strata)


GRID = 10**14


def series(x):
    # 1 <= x <= 2. Bound the remainder of 2 atanh(z) geometrically.
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    first = 2*sum(z**j/j for j in range(1, 35, 2))
    return first, first+2*z**35/(35*(1-z*z))


LN2 = series(Q(2))


@lru_cache(None)
def log_bounds(x):
    """Enclose natural log(x) for rational x >= 1. Round outwards."""
    x = Q(x)
    assert x >= 1
    k = (x.numerator//x.denominator).bit_length()-1
    a,b = series(x/(1 << k))
    return Q((GRID*(a+k*LN2[0]))//1, GRID), Q(-((-GRID*(b+k*LN2[1]))//1), GRID)


def greedy_210():
    # Bound every marginal gain per log-cost, then skip unaffordable digits.
    offers = []
    for p in range(2, 211):
        if any(p%d == 0 for d in range(2, isqrt(p)+1)):
            continue
        a,b = log_bounds(p)
        power = p
        while power <= 210:
            gain = Q(p*power-1, p*power-p)
            lo,hi = log_bounds(gain)
            offers.append((lo/b, hi/a, p, power, gain))
            power *= p
    offers.sort(reverse=True)
    assert all(x[0]>y[1] for x,y in zip(offers,offers[1:]))
    bought, ratio = [], Q(1)
    for _,_,p,power,gain in offers:
        if prod(bought)*p <= 210:
            assert prod(bought)%(power//p) == 0
            bought.append(p)
            ratio *= gain
    assert bought == [2,3,2,5,2] and ratio == 3


def gamma_bounds():
    # H_m - log(m+1) < gamma < H_m - log(m).
    m = 50_000
    num = sum(GRID//k for k in range(1, m+1))
    lo = Q(num, GRID)-log_bounds(m+1)[1]
    hi = Q(num+m, GRID)-log_bounds(m)[0]
    assert Q(57720,100000) < lo < hi < Q(57723,100000)
    return lo,hi


def score(n, ratio):
    # The interval for log(sigma/n) - log(log(log n)).
    lo,hi = log_bounds(n)
    for _ in range(2):
        lo,hi = log_bounds(lo)[0], log_bounds(hi)[1]
    a,b = log_bounds(ratio)
    return a-hi,b-lo


def main():
    assert prod(PRIMES) > LIMIT and prod(PRIMES[:5]) == 2310
    S = small_sieve()
    greedy_210()
    rows = sorted(profiles())
    assert len(rows)==582
    rec = tuple(records((n,s) for n,s,_ in rows))
    assert rec == EXPECTED
    assert tuple(records(enumerate(S[1:], 1))) == tuple(n for n in rec if n<=BASE)
    assert all(S[n]==s for n,s,_ in rows if n<=BASE)
    total = sum(projective(*row) for row in rows)
    print("Profiles | bound, profiles, strata, strict records",LIMIT,len(rows),total,len(rec))
    print("Direct sieve | bound, records, initial maximum at 7560",BASE,
          sum(n<=BASE for n in rec),Q(S[7560],7560))
    print("Budget 210 | squarefree 210, best 180, greedy 120",
          *(Q(S[n],n) for n in (210,180,120)))

    g_lo,g_hi = gamma_bounds()
    assert log_bounds(BASE)[1] < 12 < log_bounds(BASE+1)[0]
    assert score(5041,Q(80,21))[1] < g_lo
    assert all(score(n,Q(s,n))[1]<g_lo for n,s,_ in rows if n>=10080)
    checked = [n for n,s,e in rows if 10080<=n<CUT and len(e)<=5]
    assert len(checked)==272
    cap = prod(Q(p,p-1) for p in PRIMES[:5])
    assert cap == Q(2310,480) and score(CUT,cap)[1] < g_lo
    print("Largest prime <=11 | cap, cutoff, profiles from 10080 to cutoff excluded",
          cap,CUT,len(checked))

    # Half of log log n ends strictly inside the initial covered interval.
    count = 0
    for n,s,e in rows:
        if n>5040 and n in rec:
            p = PRIMES[len(e)-1]
            k = p//2
            assert all(n%d==0 for d in range(1,k+1))
            H = sum(Q(1,d) for d in range(1,k+1))
            assert 2*H > log_bounds(log_bounds(n)[1])[1]
            count += 1
    assert count==20
    print("Covered half-windows on records above 5040 |",count)
    assert 55440 == 2310*24 == 2310*6*2*2
    assert 10810800 == 30030*30*6*2 == 30030*360

    points = (5040,10080,15120,25200,27720,55440)
    bands = [score(n,Q(S[n],n)) for n in points]
    assert bands[0][0]>g_hi and all(hi<g_lo for lo,hi in bands[1:])
    assert bands[1][0]>bands[2][1] and bands[2][0]>bands[3][1]
    assert bands[3][1]<bands[4][0] and bands[4][1]<bands[5][0]
    assert bands[2][1]<bands[5][0]
    # Floating-point formatting below has no role in the proof checks.
    print("Gamma enclosure | 0.57720 < gamma < 0.57723")
    print("Normalized scores |",[(n,round(float(lo),9)) for n,(lo,hi) in zip(points,bands)])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    main()
