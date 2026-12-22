"""Independent finite checks for Chapter 20. Run with Python 3 and the standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import ceil, factorial, gcd, isqrt, prod


def primes(p):
    return [q for q in range(2, p+1) if all(q % n for n in range(2, isqrt(q)+1))]


def subsets(xs):
    items = sorted(xs)
    for k in range(len(items)+1):
        for c in combinations(items, k):
            yield frozenset(c)


def votes():
    ntest = 0
    for q in range(1, 10):
        for length in range(1, 2*q+1):
            c = Counter(n % q for n in range(3, length+3))
            b, j = divmod(length, q)
            for k in range(q+1):
                observed = {sum(c[i] for i in a) for a in combinations(range(q), k)}
                assert observed == set(range(k*b+max(0, j+k-q), k*b+min(k, j)+1))
                ntest += 1
    for p in range(5, 28):
        length = p*(p-1)
        for t in combinations(primes(p), 3):
            occupied = {tuple(n % q for q in t) for n in range(p+1, p*p+1)}
            assert len(occupied) == min(prod(t), length)
            ntest += 1
    return ntest


def omission_tv():
    # Omission of every prime of S is projection to the complementary modulus.
    p, length, wheel = 13, 156, 30030
    required = frozenset((2, 3, 5, 7))
    def moment(s):
        d = wheel // prod(s)
        c = Counter(n % d for n in range(p+1, p*p+1))
        return F(d*sum(x*x for x in c.values()), wheel*length)
    errors = []
    for c in subsets(required):
        obs = sum((-1)**len(t)*moment(c | t) for t in subsets(required - c))
        ref = F(prod(q-1 for q in required-c), prod(required))
        errors.append(obs-ref)
    assert sum(errors) == 0
    assert {abs(e) for e in errors} == {F(1, 1260)}
    assert sum(map(abs, errors))/2 == F(2, 315)
    return len(errors)


def parity():
    # Invert the signed model directly on patterns. Transform it back to every sign test.
    checks = 0
    for p in (13, 17, 19, 23):
        f = frozenset(primes(p)[1:])
        sets = list(subsets(f))
        length = p*(p-1)
        mean = {d: F(sum((2*n-p*p-p-1) % prod(d) == 0
                         for n in range(p+1, p*p+1)), length) for d in sets}
        def sign(a, s):
            return (-1)**len(a & s)
        nu = {a: sum(sign(a, s)*mean[s] for s in sets)/len(sets) for a in sets}
        assert sum(nu.values()) == 1 and min(nu.values()) >= 0
        # The signed array's Walsh coefficients after Möbius inversion.
        delta = {s: sum(F((-1)**len(t), prod(t)) *
                        (mean[s-t]-F(1, prod(s-t))) for t in subsets(s))
                 for s in sets}
        projected = {}
        for omitted in sets:
            m = Counter()
            for a in sets:
                m[a-omitted] += nu[a]/prod(omitted)
            projected[omitted] = m
        square = F(0)
        tv = F(0)
        for c in sets:
            active = list(subsets(f-c))
            mass = F(prod(q-1 for q in f-c), prod(f))
            row = {a: sum((-1)**len(t)*projected[c | t][a]
                          for t in subsets(f-c)) for a in active}
            assert sum(row.values()) == mass
            for s in active[1:]:
                avg = sum(sign(a, s)*row[a] for a in active)/mass
                assert avg == delta[s]*F(prod(s), prod(q-1 for q in s))
                square += mass*avg**2
                checks += 1
            tv += sum(abs(row[a]-mass/len(active)) for a in active)/2
        expected = sum(delta[s]**2 * F(prod(s), prod(q-1 for q in s)) for s in sets)
        assert square == expected and 4*tv**2 <= square
    return checks


def cubes():
    # Convolution of equal-density intervals evaluated at the integer sections.
    def mass(d, starts, lengths, den):
        total = 0
        for subset in subsets(range(d)):
            offset = starts+sum(lengths[i] for i in subset)
            total += (-1)**len(subset) * sum(max(j*den-offset, 0)**(d-1)
                                             for j in range(-d, d+1))
        return F(total, factorial(d-1)*den**(d-1))
    count = 0
    for d, den, target in ((4, 8, F(1, 48)), (6, 4, F(1, 480))):
        assert mass(d, -d*den//4, [den//2]*d, den)-F(1, 2**d) == target
        assert mass(d, 0, [1]*d, d) == 0
        for widths in combinations_with_replacement(range(1, den+1), d):
            vol = F(prod(widths), den**d)
            for offset in range(den):
                prob = mass(d, offset, widths, den)
                assert abs(prob-vol) <= target
                assert prob > 0 or vol <= F(1, d**d)
                count += 1
    return count


def erased():
    checks = 0
    for p in range(3, 45):
        for strict in (False, True):
            ps = primes(p)
            all_lost = 0
            for n in range(p+1, p*p+1):
                fix = {q for q in ps if n % q == 0}
                moving = {q for q in fix if q*q+strict <= n}
                assert len(fix-moving) <= 1
                all_lost += len(fix-moving)
                for y in (isqrt(p), p//2, 2*p//3):
                    a, b = [sum(q > y for q in s) for s in (fix, moving)]
                    assert a-b-a*(a-1) <= int(a > 0)-int(b > 0) <= a-b
                    checks += 1
            assert all_lost == sum(q-1-p//q+strict for q in ps if q*q > p)
    return checks


def grids():
    # Errors are piecewise constant between consecutive points of the common refinement.
    count = 0
    for q, r, b in product(primes(17)[1:], primes(17)[1:], range(1, 21)):
        d = q*r//gcd(q, r)
        period = b*d//gcd(b, d)
        def counts(v):
            ticks = [j*(period//v) for j in range(v)]
            return [b*sum((t-x) % period < period//b for t in ticks)-v
                    for x in range(period)]
        value = F(sum(a*c for a, c in zip(counts(q), counts(r))),
                  period*b*b*q*r)
        assert value == F((d % b)*(b-d % b), b*b*d*d)
        count += 1
    return count


def angle_comparison(p, strict):
    # This sweep uses the actual signed integer masses on the common refinement.
    ps = primes(p)[1:]
    length = p*(p-1)
    mf = length*len(ps)
    mr = sum(p*p+1-max(p+1, q*q+strict) for q in ps)
    if not mr:
        return None
    diff = Counter()
    for q in ps:
        left = max(p+1, q*q+strict)
        for h in range(q):
            fixed = (p*p-h)//q-(p-h)//q
            moving = (p*p-h)//q-(left-1-h)//q
            diff[F(h, q)] += moving*mf-fixed*mr
    assert sum(diff.values()) == 0
    high = low = acc = 0
    for x in sorted(diff):
        acc += diff[x]
        high, low = max(acc, high), min(acc, low)
    def bins(b, offset):
        counts = Counter()
        for x, v in diff.items():
            counts[int((b*x-offset) % b)] += v
        return F(sum(abs(k) for k in counts.values()), 2*mf*mr)
    exact = F(sum(abs(k) for k in diff.values()), 2*mf*mr)
    assert bins(p*p, F(1, 3)) == exact
    if p == 13 and not strict:
        assert F(high-low, mf*mr) == F(5107, 92040)
        assert F(diff[0], mf*mr) == F(4899, 92040)
        assert [bins(b, 0) for b in (2, 16, 65, 100)] == [
            F(2819, 92040), F(3721, 23010), F(24449, 92040), F(242, 885)]
    return high-low == diff[0]


def thresholds():
    # Compare both sides of each positive tick and use integer division for the safe count.
    totals = []
    for strict in (False, True):
        for region in ('fixed', 'moving', 'wedge'):
            p = 97
            c = Counter()
            for q in primes(p)[1:]:
                for n in range(p+1, p*p+1):
                    use = n >= q*q+strict
                    if region == 'fixed' or (region == 'moving') == use:
                        c[F(n % q, q)] += 1
            m = sum(c.values())
            z = c.pop(0)
            a, b = 0, m-z
            best = F(0)
            for t in sorted(c):
                a += c[t]
                best = max(best, a/t, b/(1-t))
                b -= c[t]
            d = int(m-best)
            assert 0 <= d < z and m-d >= best > m-d-1
            if region == 'wedge':
                assert m-best == F(135, 2)+21*strict
            totals.append((region, int(strict), m, z, d))
    return totals


def main():
    for check in (votes, omission_tv, parity, cubes, erased, grids, thresholds):
        print(check.__name__, check())
    for strict in (False, True):
        flags = {p: angle_comparison(p, strict) for p in range(5, 102)}
        assert all(flags[p] for p in range(80, 102))
        print("strict", strict, "finite failures", [p for p, ok in flags.items() if not ok])
    print("PASS CH20 finite checks")


if __name__ == "__main__":
    main()
