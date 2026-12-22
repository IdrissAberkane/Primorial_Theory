"""Exchange of two reports from one board, MF.EX004 through MF.THM020,
MF.THM021 and MF.COR009. All counts use integers or exact rationals.

An internal report comes from the same short digit for both tests.
An external word reuses the same pass assignment for every mask.
Finite checks make no claim of an asymptotic law or an odd solution.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


def prime(n):
    return n == 2 or (n > 2 and n % 2 and all(n % d for d in range(3, isqrt(n)+1, 2)))


def rep(x, m):
    return m if x == 1 else (x**m - 1)//(x - 1)


def column(q, b, e):
    """Enumerate the two-prime test at q^b with other exponent e, k=2."""
    short, full = q**(b+1), q**(2*b)
    reports, lifts = {}, []
    for x in range(1, short):
        if x % q == 0:
            continue
        r = rep(x, e+1)
        valuation = r % q**b == 0 and r % short != 0
        matches = [z for z in range(x, full, short)
                   if (rep(q, b+1)*rep(z, e+1) - 2*q**b*z**e) % full == 0]
        assert not matches or valuation
        reports[x] = int(valuation) + bool(matches)
        lifts.extend(matches)
    assert len(reports) == short - short//q
    return reports, sorted(lifts)


def counts(report):
    tally = Counter(report.values())
    return tuple(tally[i] for i in range(3))


def variation(a, b):
    """Inputs have the same normalizing denominator."""
    assert sum(a.values()) == sum(b.values())
    return F(sum(abs(a[k]-b[k]) for k in a.keys() | b.keys()), 2*sum(a.values()))


def dets(p, q):
    return [p[i]*q[j]-p[j]*q[i] for i, j in combinations(range(len(p)), 2)]


def internal():
    a, la = column(3, 2, 1)
    b, lb = column(5, 1, 2)
    c, lc = column(13, 1, 2)
    assert (la, lb, lc) == ([35], [], [35, 107])
    assert [x for x in a if a[x]] == [8, 17] and a[8] == 2
    assert {x % 13 for x in c if c[x]} == {3, 9}
    for y in (3, 9):
        assert sum(c[x] > 0 for x in c if x % 13 == y) == 12
    assert (counts(a), counts(b), counts(c)) == ((16, 1, 1), (20, 0, 0), (132, 22, 2))
    assert (a[5], b[3], a[13], c[3]) == (0, 0, 0, 1)
    assert rep(3, 3)*rep(5, 2) == 78 and rep(3, 3)*rep(13, 2) == 182
    board = Counter(product(a.values(), c.values()))
    assert [[board[i, j] for j in range(3)] for i in range(3)] == [
        [2112, 352, 32], [132, 22, 2], [132, 22, 2]]
    assert sum(board.values()) == 2808
    for level, passing, gap in ((1, 48, -120), (2, 2, 120)):
        assert sum(n for (i, j), n in board.items() if min(i, j) >= level) == passing
        assert sum(n*((i >= level)-(j >= level)) for (i, j), n in board.items()) == gap
    assert dets(counts(a), counts(c)) == [220, -100, -20]
    assert variation(board, Counter({(j, i): n for (i, j), n in board.items()})) == F(85, 702)
    return counts(a), counts(b), counts(c)


def report_law(alpha, beta):
    assert 0 <= beta <= alpha <= 1
    return 1-alpha, alpha-beta, beta


def roots(p, b, q):
    """Certify the lifted representatives without iterating huge residue rings."""
    # The length-two donor gives one linear congruence at p.
    P, C = p**b, rep(p, b+1)
    z = -C*pow(C-2*P, -1, P*P) % (P*P)
    assert (C*(1+z)-2*P*z) % (P*P) == 0
    assert (1+z) % P == 0 and (1+z) % (p*P) != 0
    # At q, find both nonidentity roots. Compute the slope by finite
    # differences and check both distinct lifts of each first digit.
    assert gcd(b+1, q-1) == 3 and (b+1) % q
    a = next(y for u in range(2, q) if (y := pow(u, (q-1)//3, q)) != 1)
    assert pow(a, 3, q) == 1 and a != a*a % q

    def residual(x):
        return (q+1)*rep(x, b+1)-2*q*x**b

    for x in (a, a*a % q):
        r = rep(x, b+1)
        assert r % q == residual(x) % q == 0
        slope = (rep(x+q, b+1)-r)//q % q
        assert slope == (residual(x+q)-residual(x))//q % q != 0
        valuation_lift = x+q*((-r//q)*pow(slope, -1, q) % q)
        unit_lift = x+q*((-residual(x)//q)*pow(slope, -1, q) % q)
        assert unit_lift != valuation_lift
        assert rep(valuation_lift, b+1) % (q*q) == residual(unit_lift) % (q*q) == 0
        assert rep(unit_lift, b+1) % (q*q) != 0


def arithmetic():
    # Trial division through the square root, including the large printed pair.
    pairs = ((3, 13), (13, 313), (31, 1861), (103, 21013), (1033, 2132113),
             (10111, 204444421), (100003, 20001000013), (1000723, 2002891044013))
    for p, q in pairs:
        assert prime(p) and prime(q) and p % 2 and q % 3 == q % 4 == 1
        assert q == 2*p*(p-1)+1 and (q+1) % p != 0
        roots(p, 2, q)
        left = report_law(F(1, p*p), F(1, p*p*(p-1)))
        right = report_law(F(2, q), F(2, q*(q-1)))
        if p <= 13:
            for (r, b, e), rates in (((p, 2, 1), left), ((q, 1, 2), right)):
                data, _ = column(r, b, e)
                assert tuple(F(n, len(data)) for n in counts(data)) == rates
        d = F(2*p-1, p*p*q)
        assert left[0]-right[0] == left[2]-right[2] == d
        ratio = sum(map(abs, dets(left, right)))/d
        assert ratio == 3-F(1, p*(p-1))
        if p == 3:
            assert ratio == F(17, 6)
    assert ratio > 3-F(1, 10**12)

    # Check the first three lengths of the fixed progression construction.
    examples = []
    for j in (1, 2, 3):
        b = 3**j - 1
        P = 3**b
        target = 4*P//3
        q = target + (13-target) % 36
        while not prime(q):
            q += 36
        assert P <= q <= 2*P and q % 36 == 13 and gcd(b+1, q-1) == 3
        assert (q+1) % 3 and rep(3, b+1)*(q+1) != 2*P*q
        roots(3, b, q)
        left = report_law(F(1, P), F(1, 2*P))
        right = report_law(F(2, q), F(2, q*(q-1)))
        a, t = left[0]-right[0], left[2]-right[2]
        assert a == F(2, q)-F(1, P) and t == F(1, 2*P)-F(2, q*(q-1))
        assert sum(map(abs, dets(left, right))) == F((2*P-1)*(q-3), P*q*(q-1))
        examples.append((b, q))
    return len(pairs), examples


def compositions(n, r):
    # r cut points with repetitions encode r+1 nonnegative counts.
    if r == 0:
        yield (n,)
    else:
        for i in range(n+1):
            for rest in compositions(n-i, r-1):
                yield (i, *rest)


def nested():
    checked = sharp = 0
    n = 6
    for r in range(1, 5):
        laws = list(compositions(n, r))
        for p, q in product(laws, repeat=2):
            signed = dets(p, q)
            D = sum(map(abs, signed))
            gaps = [abs(sum(p[:i])-sum(q[:i])) for i in range(1, r+1)]
            delta = max(gaps)
            upper = sum((2*n-q[i]-q[i+1])*g for i, g in enumerate(gaps))
            assert n*delta <= D <= upper <= n*(2*r-1)*delta
            assert D <= n*n - max(0, n-r*delta)*max(0, n-(r-1)*delta)
            if r == 2:
                f, v, u = q
                a, b = p[0]-f, p[2]-u
                s, t = a+b, a-b
                assert [2*z for z in signed] == [
                    (n+f-u)*s+v*t, (u-f)*s+(n-v)*t, (-n+f-u)*s+v*t]
                bound = (2*n+abs(f-u))*abs(s)+(n+v)*abs(t)
                assert 2*D <= bound
                if a in (b, -b):
                    assert 2*D == bound
            checked += 1
    for r in range(1, 13):
        for delta in range(9):
            n = r*8
            cum = [0]+[(-1)**i * delta for i in range(r)]+[0]
            diffs = [b-a for a, b in zip(cum, cum[1:])]
            p = [n-(r-1)*delta]+[max(0, z) for z in diffs[1:]]
            q = [n-r*delta]+[max(0, -z) for z in diffs[1:]]
            assert min(p+q) >= 0 and sum(p) == sum(q) == n
            assert all(p[i]-q[i] == diffs[i] for i in range(r+1))
            assert sum(map(abs, dets(p, q))) == n*n-p[0]*q[0]
            sharp += 1
    return checked, sharp


def word_law(p, q, first, second, h):
    """Integer masses from all ordered question choices on one sampled pair."""
    result = Counter()
    for i, j in product(range(len(p)), repeat=2):
        for choices in product((0, 1), repeat=h):
            word = tuple((i, j)[z] for z in choices)
            result[word] += p[i]*q[j]*prod((first, second)[z] for z in choices)
    assert sum(result.values()) == sum(p)*sum(q)*(first+second)**h
    return result


def words(a, b, c):
    experiments = checked = 0
    for p, q in ((a, b), (a, c), ((2, 1, 0), (0, 1, 2)), ((2, 4, 3), (2, 4, 3))):
        n = sum(p)*sum(q)
        d = F(sum(abs(x*sum(q)-y*sum(p)) for x, y in zip(p, q)), 2*n)
        D = F(sum(map(abs, dets(p, q))), n)
        for w in (F(0), F(1, 4), F(1, 2), F(2, 3), F(3, 4), F(1)):
            x, y = w.numerator, w.denominator-w.numerator
            for h in range(1, 8):
                law, rev = word_law(p, q, x, y, h), word_law(q, p, x, y, h)
                for word in product(range(len(p)), repeat=h):
                    letters = sorted(set(word))
                    assert law[word] == law[tuple(sorted(word))]
                    if len(letters) == 1:
                        i = letters[0]
                        gap = (x**h-y**h)*(p[i]*sum(q)-q[i]*sum(p))
                    elif len(letters) == 2:
                        i, j = letters
                        t = word.count(i)
                        gap = (p[i]*q[j]-p[j]*q[i])*(x**t*y**(h-t)-x**(h-t)*y**t)
                    else:
                        assert law[word] == rev[word] == 0
                        gap = 0
                    assert law[word]-rev[word] == gap
                    checked += 1
                B = F(sum(comb(h, i)*abs(x**i*y**(h-i)-y**i*x**(h-i))
                          for i in range(h+1)), 2*(x+y)**h)
                C = F(abs(x**h-y**h), (x+y)**h)
                assert variation(law, rev) == C*d + (B-C)*D
                if h <= 2:
                    assert B == C
                if q == c and w == F(3, 4) and h == 3:
                    assert (C, B-C, d) == (F(13, 32), F(9, 32), F(240, 2808))
                experiments += 1
    return experiments, checked


def fresh(primes):
    # Recount the actual external columns at the exponents 1,2.
    for r in primes:
        assert prime(r) and gcd(90, r) == 1
        passed = sum(((1+x)*(1+y+y*y)-2*x*y*y) % r == 0
                     for x in range(1, r) for y in range(1, r))
        yield F(passed, (r-1)**2)


def assignment(bits, rates):
    return prod(p.numerator if z else p.denominator-p.numerator for p, z in zip(rates, bits))


def exchange(bits, i, j):
    out = list(bits)
    out[i], out[j] = out[j], out[i]
    return tuple(out)


def translate(law, color, modulus):
    # color is a unit. Multiplication by it is a permutation.
    return Counter({z*color % modulus: mass for z, mass in law.items()})


def mask_counts(primes, rates, i, j, modulus, core):
    """Enumerate every fixed pass assignment and independent divisor mask."""
    masks = list(product((0, 1), repeat=len(primes)))
    n = len(masks)
    colors = [r % modulus for r in primes]
    assert gcd(45*prod(primes), modulus) == 1 and 45 % core == 0
    signatures, by_bits = {}, {}
    observations = []
    for mask in masks:
        divisor = core*prod(r for r, m in zip(primes, mask) if m)
        observations.append((mask, divisor, divisor % modulus))
    law, rev, full, full_rev = Counter(), Counter(), Counter(), Counter()
    for bits in masks:
        good = 45*prod(r for r, b in zip(primes, bits) if b)
        mass = assignment(bits, rates)
        reversed_mass = assignment(exchange(bits, i, j), rates)
        distribution = Counter()
        for mask, divisor, z in observations:
            yes = good % divisor == 0
            assert yes == all(m <= b for m, b in zip(mask, bits))
            law[z, yes] += mass
            rev[z, yes] += reversed_mass
            full[mask, yes] += mass
            full_rev[mask, yes] += reversed_mass
            distribution[sum(mask), z, yes] += 1
        tally = Counter(c for c, success in zip(colors, bits) if success)
        for c in set(colors):
            assert distribution[1, core*c % modulus, True] == tally[c]
        assert sum(v for (_, _, yes), v in distribution.items() if yes) == 2**sum(bits)
        key = tuple(sorted(tally.items()))
        signature = tuple(sorted(distribution.items()))
        assert signatures.setdefault(key, signature) == signature
        by_bits[bits] = distribution
    assert len(set(signatures.values())) == len(signatures)

    # Build the independent multiplicative convolution in (24a).
    nu = Counter({1: 1})
    m, lower = F(1), F(1)
    for k, (color, beta) in enumerate(zip(colors, rates)):
        if k in (i, j):
            continue
        moved = translate(nu, color, modulus)
        new = Counter()
        for z, count in nu.items():
            new[z] += beta.denominator*count
        for z, count in moved.items():
            new[z] += beta.numerator*count
        nu = new
        m *= (1+beta)/2
        lower *= (1-beta)/(1+beta)
    visible = variation(translate(nu, colors[i], modulus), translate(nu, colors[j], modulus))
    expected = abs(rates[i]-rates[j])*m/2
    assert variation(law, rev) == visible*expected
    assert variation(full, full_rev) == expected
    if colors[i] == colors[j]:
        assert visible == 0
    else:
        assert lower <= visible <= 1
    # Verify both signs residue by residue, including multiplication by d.
    p = translate(nu, core*colors[i], modulus)
    q = translate(nu, core*colors[j], modulus)
    volume = sum(law.values())
    for z in range(modulus):
        gap = (rates[i]-rates[j])*m*F(p[z]-q[z], 4*sum(nu.values()))
        assert F(law[z, True]-rev[z, True], volume) == gap
        assert F(law[z, False]-rev[z, False], volume) == -gap

    # Compare words of reports including size. The hidden assignment is held fixed.
    normalizer = prod(p.denominator for p in rates)
    assert sum(law.values()) == n*normalizer
    for h in (1, 2, 3, 4, 8, 24):
        all_yes = sum(assignment(bits, rates) * 2**(sum(bits)*h) for bits in masks)
        assert F(all_yes, n**h*normalizer) == prod(p+(1-p)*F(1, 2**h) for p in rates)
    repeated = 0
    if len(primes) <= 3 and core == 3 and modulus in (8, 11, 16, 29):
        gap = abs(rates[i]-rates[j])
        for h in (1, 2, 3, 4):
            left, right = Counter(), Counter()
            for bits, dist in by_bits.items():
                a = assignment(bits, rates)
                b = assignment(exchange(bits, i, j), rates)
                for word in product(dist, repeat=h):
                    weight = prod(dist[z] for z in word)
                    left[word] += a*weight
                    right[word] += b*weight
            assert sum(left.values()) == n**h * normalizer
            observed = variation(left, right)
            assert observed <= gap
            if colors[i] == colors[j]:
                assert observed == 0
            if len(set(colors)) == len(colors):
                either = 1-F(n-2, n)**h
                assert observed >= gap*either
                if len(primes) == 2:
                    assert observed == gap*(1-F(1, 2**h))
            repeated += 1
    return visible, repeated


def residues():
    primes = (7, 31, 127, 89)
    rates = tuple(fresh(primes))
    assert rates[:3] == (F(1, 9), F(13, 450), F(31, 3969))
    cases = repeated = 0
    for length in (2, 3, 4):
        for i, j in combinations(range(length), 2):
            for modulus in (2, 4, 8, 11, 13, 16, 17, 19, 23, 29, 32, 37, 41, 43):
                for core in (3, 45):
                    visible, words = mask_counts(primes[:length], rates[:length], i, j,
                                                 modulus, core)
                    if (i, j) == (0, 1):
                        if length == 2 and modulus == 11:
                            assert visible == 1
                        if length == 3 and modulus in (8, 11, 16):
                            target = {8: 0, 11: 1/(1+rates[2]), 16: 1}
                            assert visible == target[modulus]
                    cases += 1
                    repeated += words
    return cases, repeated


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    samples = internal()
    print('PASS projected counts at 3,5,13', samples)
    print('PASS prime pairs and progression examples', *arithmetic())
    print('PASS nested law pairs and extremal constructions', *nested())
    print('PASS anonymous experiments and ordered words', *words(*samples))
    print('PASS residue reports and repeated mask laws', *residues())
