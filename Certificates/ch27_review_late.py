"""Independent finite checks for Chapter 27 VIII–XIII, using only integers and rational numbers."""
from fractions import Fraction as Q
from itertools import accumulate, combinations, product
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


primes = [n for n in range(3, 900) if prime(n)]
M = list(accumulate(primes, lambda x, y: x*y, initial=1))


def unequal():
    """Compare counting wins with random choice among the tied maxima."""
    count = 0
    for m in range(4, 10):
        for i, j, k in combinations(range(1, m), 3):
            cuts = [0, i, j, k, m]
            for a, b in product(range(1, 9), repeat=2):
                counts = [(x**a, y**a, y**b-x**b)
                          for x, y in zip(cuts, cuts[1:])]
                win = sum(x*p for x, y, p in counts)
                tie = sum((y-x)*p for x, y, p in counts)
                n = a+b
                assert 0 <= b*m**n-n*win <= n*tie
                # Splitting at j. In (123c) this uses the D thresholds as a last step.
                cross = j**a*(m**b-j**b)
                assert 0 <= win-cross <= i**a*m**b + (m**b-k**b)*m**a
                if a == b:
                    assert 2*win+tie == m**n
                count += 1
    print('PASS competing lists and splits', count)


S = 10**55


def power_interval(m, r):
    """Enclose S*(1-1/m)^r. Sum alternating binomial terms, bounding each rounding error."""
    assert 180 < r <= 7*m
    # Terms decrease once the index reaches seven. Stop on odd and even indices.
    a = b = total_lo = total_hi = S
    for k in range(1, 181):
        a = a*(r-k+1)//(k*m)
        b = -(-b*(r-k+1)//(k*m))
        if k % 2:
            total_lo -= b
            total_hi -= a
        else:
            total_lo += a
            total_hi += b
        if k == 179:
            lower = total_lo
    return lower, total_hi


def huge_ties():
    assert primes[127] == 727
    for r, digits in [(693147*M[128]//10**6, 2504716994), (7*M[128], 103165146)]:
        # H_127^r <= e^(-r/M_127) < 2^(-500). The omitted left and right
        # collision sums cost at most the squares of their respective masses.
        assert r >= M[127]*500 and S < 2**500
        lo, hi = 0, 1
        lower = 0
        upper = 1
        for j in range(128, 135):
            new_lo, new_hi = power_interval(M[j], r)
            assert hi <= new_lo <= new_hi <= S
            lower += (new_lo-hi)**2
            upper += (new_hi-lo)**2
            lo, hi = new_lo, new_hi
        upper += (S-lo)**2
        assert digits * (2*S*S) < (S*S-upper)*10**10
        assert (S*S-lower)*10**10 < (digits+1)*(2*S*S)
    print('PASS two large collision bounds by alternating sums')


def names():
    z = []
    tail = Q(1)
    for q in primes[:128]:
        z.append(tail/q)
        tail -= z[-1]
    count = 0
    for i, j in combinations(range(128), 2):
        a, b = primes[i], primes[j]
        assert Q(b, a) <= z[i]/z[j] <= Q(b*(b-1), a*(a-1))
        count += 1
    for k, lo, hi in [(5, Q(58,1001), Q(67,1155)),
                      (11, Q(214986419526,3710369067405), Q(214986419527,3710369067405))]:
        good = sum((M[k]//M[j])*(primes[j-1]-1) for j in range(2, k+1)
                   if prime(j) and prime(j+2))
        assert lo == Q(good, M[k]) and hi == Q(good+1, M[k])
    print('PASS prime ratios', count, 'and both twin enclosures')


def scores():
    """Compute conditional disagreement by counting ordered pairs inside actual residue cells."""
    masks = {d: [sum(1 << x for x in range(i, 15, d)) for i in range(d)]
             for d in (1, 3, 5, 15)}
    div = sum(1 << x for x in range(15) if x % 3 == 0 or x % 5 == 0)
    for t in range(1 << 15):
        loss = {}
        for d in masks:
            size = 15//d
            acc = [(c & t).bit_count() for c in masks[d]]
            assert sum(acc) == t.bit_count()
            n = sum(0 < x < size for x in acc)
            loss[d] = sum(2*x*(size-x) for x in acc)
            gap = sum((2*x-size)**2 for x in acc if 0 < x < size)
            assert size**2*n - 2*loss[d] == gap
            if t == div and d == 3:
                assert acc == [5, 1, 1]
        assert loss[1] >= 3*loss[3] >= 15*loss[15] == 0
        assert loss[1] >= 5*loss[5] >= 15*loss[15] == 0
        if t == div:
            assert (loss[1], 3*loss[3], 5*loss[5]) == (112, 48, 80)
    print('PASS residue predicates modulo 15', 1 << 15)


def budgets():
    """Minimize over affordable prime subsets. Count the two miss events from gcd and residues."""
    for cap in range(1, 181):
        choices = [1]
        for q in primes:
            if q > cap:
                break
            choices += [q*m for m in choices if q*m <= cap]
        d = max(x for x in range(1, cap+1, 2)
                if all(x % (i*i) for i in range(2, isqrt(x)+1)))
        k = max(i for i, m in enumerate(M) if m <= cap)
        zero = min(Q(sum(gcd(j,m) == 1 for j in range(m)), m) for m in choices)
        nonzero = min(Q(1,m) for m in choices)
        assert zero == Q(prod(q-1 for q in primes[:k]), M[k])
        assert nonzero == Q(1,d)
        if cap == 30:
            assert (zero, nonzero) == (Q(8,15), Q(1,29))
    two = list(combinations(primes[:3],2))
    assert min(Q((p-1)*(q-1),p*q) for p,q in two) == Q(8,15)
    assert min(Q(1,p*q) for p,q in two) == Q(1,35)
    print('PASS fixed menu and integer bit-budget products', 180)


def thresholds():
    for alpha in range(1, 11):
        d = alpha
        numerators = [-(-M[k]*d**alpha//(k+d)**alpha) for k in range(129)]
        assert numerators[0] == 1
        for i in range(1, 129):
            assert numerators[i-1] <= numerators[i] <= primes[i-1]*numerators[i-1]
        if alpha == 1:
            assert numerators[:4] == [1,2,5,27]
    print('PASS moment threshold transitions', 1280)


def bridge():
    """Check all rational factors of the Robin comparison by direct divisor and unit counts."""
    for n in [5040,8192,10080,30030,720720,1441440]:
        divisors = {x for i in range(1, isqrt(n)+1) if n%i == 0 for x in (i, n//i)}
        required = max(x for x in divisors if prime(x))
        assert required <= 13
        for p in [5,7,11,13]:
            factors = [q for q in [2]+primes if q <= p]
            if p < required:
                continue
            num = Q(1)
            for q in factors:
                power = q
                while n % power == 0:
                    power *= q
                num *= Q(power-1,power)
            mod = prod(factors)//2
            unit = Q(sum(gcd(x,mod)==1 for x in range(mod)),mod)
            assert Q(sum(divisors),n) == 2*num/unit
            if n == 10080 and p == 7:
                assert (num, unit) == (Q(156,175), Q(16,35))
    print('PASS six divisor profiles using all eligible endpoints through 13')


if __name__ == '__main__':
    unequal()
    huge_ties()
    names()
    scores()
    budgets()
    thresholds()
    bridge()
