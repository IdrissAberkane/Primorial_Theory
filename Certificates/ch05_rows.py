"""Finite exact tests of CH05. Integer CDF traces use both sides of each jump.
The bound under test in each row is its actual discrepancy, never an assumed
asymptotic constant. Every phase has a rational representation.
"""
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from itertools import accumulate, groupby
from math import isqrt, lcm


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def primes_through(limit):
    marked = bytearray(limit + 1)
    for p in range(2, isqrt(limit)+1):
        if not marked[p]:
            for k in range(p*p, limit+1, p):
                marked[k] = 1
    ps = [q for q in range(2, limit+1) if not marked[q]]
    require(ps == [q for q in range(2, limit+1)
                   if all(q % d for d in range(2, isqrt(q)+1))], 'sieve')
    return ps


def common_grid(n, qs):
    Q = lcm(*qs)
    xs = [(n % q)*(Q//q) for q in qs]
    require(all(x*q == (n % q)*Q and 0 <= x < Q for x, q in zip(xs, qs)),
            'grid', n, qs)
    return Q, xs


def trace_bounds(Q, xs):
    """Minimum left and maximum right trace, scaled by the grid size."""
    ys = sorted(xs)
    K = len(ys)
    low = high = 0
    for i, x in enumerate(ys):
        low = min(low, Q*i - K*x)
        high = max(high, Q*(i+1) - K*x)
    return low, high


def sum_traces(Q, xs):
    """Sum over all Q cuts. Each gap contributes an arithmetic progression."""
    K = len(xs)
    value = count = t = 0
    for x, group in groupby(sorted(xs)):
        r = sum(1 for _ in group)
        value += (x-t)*(2*Q*count-K*(t+x-1))
        value += Q*(2*count+r)-2*K*x
        count += r
        t = x+1
    return value + (Q-t)*(2*Q*count-K*(t+Q-1))


def spin(n, q):
    r = n % q
    require(2*r != q, 'half turn on an odd axis', n, q)
    return 0 if not r else (1 if 2*r < q else -1)


def check_spectrum(n, qs, counts):
    if not qs:
        counts['empty'] += 1
        return 0, Fraction(0)
    counts['spectra'] += 1
    Q, xs = common_grid(n, qs)
    K = len(xs)
    low, high = trace_bounds(Q, xs)
    width = high-low
    # Ground truth for the mean is an independent sum of rational phases.
    S = sum((Fraction(n, q)-n//q for q in qs), start=Fraction(0))
    require(S*Q == sum(xs), 'sum', n, qs)
    require(sum_traces(Q, xs) == Q*(Q*K-2*sum(xs)), 'traces', n, qs)
    require(abs(2*sum(xs)-Q*K) <= 2*max(high, -low) <= 2*width,
            'mean', n, qs)
    if Q <= 512:
        ys = sorted(xs)
        vals = [Q*j - K*t for t in range(Q)
                for j in (bisect_left(ys, t), bisect_right(ys, t))]
        require((min(vals), max(vals), sum(vals)) == (low, high, sum_traces(Q, xs)),
                'all grid cuts', n, qs)
        counts['all cuts'] += Q
    if all(q % 2 for q in qs):
        s = sum(spin(n, q) for q in qs)
        A = sum(2*x < Q for x in xs)
        B = sum(0 < 2*x < Q for x in xs)
        require(s == A+B-K and abs(s)*Q <= 2*width, 'spin', n, qs)
        counts['odd'] += 1
    return S, Fraction(width, Q)  # Total angular error in count units.


def check_bands(n, odd, counts):
    """At each prefix compare direct counts against differences of two prefixes.
    Check four sectors, including 0 and 1/2 boundaries. Errors are in count units.
    """
    Q, xs = common_grid(n, odd)
    K = len(xs)
    steps = [spin(n, q) for q in odd]
    partial = list(accumulate(steps, initial=0))
    full = []
    for j in range(K+1):
        low, high = trace_bounds(Q, xs[:j])
        require(abs(partial[j])*Q <= 2*(high-low), 'prefix', n, j)
        full.append(high-low)
    bound = max(full)
    counts['prefixes'] += K+1
    for i in range(K):
        for j in range(i+1, K+1):
            spins = sum(steps[i:j])
            require(spins == partial[j]-partial[i] and abs(spins)*Q <= 4*bound,
                    'band spins', n, i, j)
            counts['bands'] += 1
    for a, b, d in ((0, 1, 2), (1, 2, 2), (1, 3, 5), (1, 5, 6)):
        hits = [a*q <= d*(n % q) < b*q for q in odd]
        pref = [d*s-(b-a)*j for j, s in enumerate(accumulate(hits, initial=0))]
        for i in range(K):
            N = 0
            for j in range(i+1, K+1):
                N += (a*Q <= d*xs[j-1] < b*Q)
                err = d*N-(b-a)*(j-i)
                require(err == pref[j]-pref[i] and abs(err)*Q <= d*(full[j]+full[i]),
                        'sector subtraction', n, i, j, a, b, d)
                counts['band sectors'] += 1


def check_row(n, ps, counts):
    root = isqrt(n)
    inclusive = ps[:bisect_right(ps, root)]
    strict = [q for q in inclusive if q*q < n]
    extra = inclusive[len(strict):]
    require(extra == ([root] if root*root == n and root in ps else []),
            'cutoff', n)
    counts['integers'] += 1
    S, E = check_spectrum(n, inclusive, counts)
    S0, E0 = check_spectrum(n, strict, counts)
    require(S == S0 and abs(E-E0) <= len(extra), 'zero correction', n)
    if extra:
        counts['prime squares'] += 1
        require(n % extra[0] == 0, 'prime square', n)
    odd = [q for q in inclusive if q != 2]
    check_spectrum(n, odd, counts)
    check_bands(n, odd, counts)
    # First the powers below a common modulus cutoff, then the distinct
    # problem of fixed depth on the entire original list of prime bases.
    powers = []
    for q in inclusive:
        u = q*q
        while u <= root:
            powers.append(u)
            u *= q
    S1, E1 = check_spectrum(n, powers, counts)
    S2, E2 = check_spectrum(n, inclusive+sorted(powers), counts)
    require(S2 == S + S1 and E2 <= E + E1 and E2 <= E + len(powers),
            'additional prime powers', n)
    for a in (2, 3):
        check_spectrum(n, [q**a for q in inclusive], counts)
        for q in inclusive:
            z = Fraction(n % (q**a), q**a)
            for b in range(1, a):
                require((q**(a-b)*z) % 1 == Fraction(n % (q**b), q**b),
                        'power pullback', n, q, b, a)
                counts['pullbacks'] += 1
    if n in (49, 209, 1000, 1009**2):
        K = len(inclusive)
        walk = list(accumulate([spin(n, q) for q in odd], initial=0))
        print(f'n={n} K={K} strict K={len(strict)} '
              f'odd spin={walk[-1]} range=[{min(walk)},{max(walk)}]')
        if n <= 1000:
            print(f'  mean={S/K} strict mean={S0/len(strict)} discrepancy={E/K}')
    if n == 49:
        require(S/K == Fraction(49,120) and S0/len(strict) == Fraction(49,90),
                '49')
    if n == 209:
        require(S/K == Fraction(7919,16380) and walk == [0,-1,-2,-3,-3,-2]
                and S1 == Fraction(43,72), '209')
    if n == 1000:
        require(S/K == Fraction(114256029820,220616539143) and walk[-1] == -1,
                '1000')


def main():
    ps = primes_through(1009)
    counts = Counter()
    for n in range(1, 4097):
        check_row(n, ps, counts)
    for r in (97, 101, 1009):
        for n in (r*r-1, r*r, r*r+1):
            check_row(n, ps, counts)
    print('PASS | exact CCT rows', dict(counts))


if __name__ == '__main__':
    main()
