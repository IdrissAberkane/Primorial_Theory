"""Finite exact checks for Chapter 23 I. No asymptotic or analytic certification."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def mixture(rows, k):
    """Count distribution from equipriced rows of given yes prices."""
    return [comb(k, j)*sum(t**j*(1-t)**(k-j) for t in rows)/len(rows)
            for j in range(k+1)]


def distance(p, q):
    return sum(abs(a-b) for a, b in zip(p, q))/2


def check_addresses():
    """CH23.LEM009. Separate common relabelling and independent relabellings."""
    independent = list(product((0, 1), repeat=2))
    common = [(x, x) for x in (0, 1)]
    def agreement(pairs):
        return F(sum(a == b for a, b in pairs), len(pairs))
    check(agreement(independent) == F(1, 2) and agreement(common) == 1, 'agreement')
    cases = 0
    for n in range(1, 10):
        # Alternating measures on rational sites. Add the extrema at n = 3.
        sites = [tuple(F(i, n) for i in range(n+1))]
        if n == 3:
            sites.append((F(0), F(1, 4), F(3, 4), F(1)))
        for x in sites:
            weights = [1/prod(a-b for b in x if b != a) for a in x]
            scale = sum(max(w, 0) for w in weights)
            signed = [w/scale for w in weights]
            for k in range(n):
                check(sum(w*t**k for w, t in zip(signed, x)) == 0, 'lower moment')
            gaps = [sum(w*t**j*(1-t)**(n-j) for w, t in zip(signed, x))
                    for j in range(n+1)]
            d = sum(comb(n, j)*abs(g) for j, g in enumerate(gaps))/2
            check(0 < d == 2**(n-1)*abs(gaps[-1]) <= F(1, 2**(n-1)), 'moment gap')
            if n <= 2 or x == sites[-1] and len(sites) > 1:
                check(d == F(1, 2**(n-1)), 'rational extremum')
            cases += 1
    return cases


def check_majorities():
    """CH23.THM009 and CH23.COR010. Count laws and likelihood intervals."""
    cases = 0
    for root in range(2, 5):
        k = root**2
        fair = mixture((F(1, 2),), k)
        m = (k//2-1)//2*2+1
        for rows in combinations_with_replacement([F(i, 6) for i in range(7)], 3):
            law = mixture(rows, k)
            d = distance(law, fair)
            clipped = [max(F(-1), min(F(1), root*(p-F(1, 2)))) for p in rows]
            a, v = abs(sum(clipped))/3, sum(z*z for z in clipped)/3
            check((a+v)/604 <= d <= a+11*v, 'clipped price')
            means = [2*sum(mixture((p,), m)[m//2+1:])-1 for p in rows]
            check(v/100 <= sum(g*g for g in means)/3 <= 2*d, 'majority product')
            ratio = [p/q for p, q in zip(law, fair)]
            check(all(u+w >= 2*v for u, v, w in zip(ratio, ratio[1:], ratio[2:])),
                  'convex count likelihood')
            running = best = F(0)
            for a, b in zip(fair, law):
                running = max(F(0), running+a-b)
                best = max(best, running)
            check(best == d, 'interval deficit')
            cases += 1
    return cases


def check_arcs():
    """CH23.THM010. Shrinking arcs on an equally spaced row."""
    cases = 0
    for size in range(1, 12):
        for k in range(1, 7):
            bound = 1-(1-F(1, size))**k
            row = mixture((F(1, size),), k)
            for scale in (2, 8, 64):
                haar = mixture((F(1, scale*size),), k)
                check(bound-k*F(1, scale*size) <= distance(row, haar) <= bound, 'arc')
                cases += 1
    return cases


def gains(spins):
    """At most b blocks, independently by enumeration and by final side."""
    sides = (-1, 1)
    n = len(spins)
    best = [0]*(n+1)
    for calls in product(sides, repeat=n):
        runs = 1+sum(a != b for a, b in zip(calls, calls[1:]))
        best[runs] = max(best[runs], sum(a*b for a, b in zip(spins, calls)))
    previous = {s: [-(n+1)]+[s*spins[0]]*n for s in sides}
    for x in spins[1:]:
        previous = {s: [-(n+1)]+[s*x+max(previous[s][j], previous[-s][j-1])
                                  for j in range(1, n+1)] for s in sides}
    for b in range(1, n+1):
        best[b] = max(best[b], best[b-1])
        check(max(previous[s][b] for s in sides) == best[b], 'block recurrence')
    return best[1:]


def check_switches():
    """CH23.PROP009, CH23.COR009. Zeros, short first and last runs."""
    cases = 0
    for n in range(1, 7):
        for spins in product((-1, 0, 1), repeat=n):
            active = [x for x in spins if x]
            runs = int(bool(active))+sum(a != b for a, b in zip(active, active[1:]))
            for b, gain in enumerate(gains(spins), 1):
                check((gain == len(active)) == (b >= runs), 'run threshold')
                cases += 1
    for q in (3, 5, 7):
        h = q//2
        ticks = [0]+[1]*h+[-1]*h
        for start in range(q):
            for n in range(1, 10):
                spins = [ticks[(start+i) % q] for i in range(n)]
                for b, gain in enumerate(gains(spins), 1):
                    cap = min(sum(map(abs, spins)), b*h)
                    check(cap-2*h <= gain <= cap, 'end losses')
                    cases += 1
    for i in range(1, 13):
        t = F(i, 12)
        c = 2*(1-t*t)/t
        for moving in (False, True):
            cut = t if moving else F(1) if c <= 2 else 2/c
            def f(x):
                return min(1-x*x if moving else 1, c*x/2)
            integral = sum((b-a)*(f(a)+4*f((a+b)/2)+f(b))/6
                           for a, b in ((F(0), cut), (cut, F(1))))
            if moving:
                check(3*integral/2 == 1-(3*t+t**3)/4, 'moving integral')
            else:
                check(integral == (c/4 if c <= 2 else 1-1/c), 'fixed integral')
            cases += 1
    return cases


def check_depletion():
    """CH23.PROP010. All sample sizes through full depletion."""
    cases = 0
    for size in range(2, 19):
        for a in range(1, size):
            theta = F(a, size)
            for k in range(1, size+1):
                p = [F(comb(a,j)*comb(size-a,k-j), comb(size,k)) for j in range(k+1)]
                q = mixture((theta,), k)
                d = distance(p, q)
                for j in range(k):
                    if p[j] and p[j+1]:
                        ratio = p[j+1]*q[j]/(p[j]*q[j+1])
                        check(ratio == F((a-j)*(size-a), (size-a-k+j+1)*a), 'ratio')
                        check((ratio >= 1) == (j <= (k-1)*theta), 'location')
                winners = [j for j in range(k+1) if p[j] > q[j]]
                check(not winners or winners == list(range(min(winners), max(winners)+1)),
                      'central interval')
                if 2*k <= size:
                    check(d*d <= F(k*(k-1), 4*(size-1)*(size-k+1)), 'depletion bound')
                    if 2*a == size and k % 2 == 0:
                        check(d >= F(k, 56*size), 'balanced lower bound')
                if k == size:
                    check(d == 1-q[a], 'complete depletion')
                cases += 1
    return cases


def check_clocks():
    """CH23.LEM010 and CH23.THM011. Weighted labels and signed overlap."""
    primes = (3, 5, 7, 11, 13)
    cases = 0
    for p in primes:
        labels = [q for q in primes if q <= p]
        size = len(labels)
        rows = [tuple(1 if 2*(n % q) < q else -1 for q in labels)
                for n in range(p+1, p*p+1)]
        length = len(rows)
        sums = [sum(col) for col in zip(*rows)]
        overlaps = [sum(a*b for a,b in zip(x,y)) for x in rows for y in rows]
        check(sum(overlaps) == sum(x*x for x in sums), 'signed overlap')
        check(4*sum(r*r for r in overlaps) <= 49*size*length**2, 'overlap energy')
        for weights in product((-2, -1, 0, 1, 2), repeat=size):
            if not any(weights):
                continue
            squares = sum(w*w for w in weights)
            energy = sum(sum(a*w for a,w in zip(x, weights))**2 for x in rows)
            check(4*energy <= 49*length*squares, 'weighted energy')
            cases += 1
    return cases


def check_remainder():
    """CH23.COR011. Finite posteriors and exact beta moments for square depths."""
    cases = 0
    for root in range(1, 5):
        k = root**2
        for rows in combinations_with_replacement([F(i, 5) for i in range(6)], 3):
            m = sum(rows)/3
            v = sum((x-m)**2 for x in rows)/3
            b = m*(1-m)-v
            cost = F(0)
            for j in range(k+1):
                weights = [x**j*(1-x)**(k-j) for x in rows]
                if not sum(weights):
                    continue
                mean = sum(x*w for x,w in zip(rows, weights))/sum(weights)
                cost += comb(k,j)*sum(w*(x-mean)**2 for x,w in zip(rows,weights))/3
            check(cost <= (v*b/(k*v+b) if k*v+b else 0) <= F(1, 4*(1+root)**2),
                  'posterior remainder')
            cases += 1
        a = F(root, 2)
        def rising(x, n):
            return prod((x+j for j in range(n)), start=F(1))
        cost = F(0)
        for j in range(k+1):
            mass = comb(k,j)*rising(a,j)*rising(a,k-j)/rising(2*a,k)
            cost += mass*(a+j)*(a+k-j)/((2*a+k)**2*(2*a+k+1))
        check(cost == F(1, 4*(1+root)**2), 'beta equality')
        cases += 1
    return cases


def main():
    suites = (('65, 66a', check_addresses, 'signed moment pairs'),
              ('68a, 82', check_majorities, 'mixture histories'),
              ('70a', check_arcs, 'short arcs'),
              ('72a, 74a', check_switches, 'block budgets and integrals'),
              ('76a', check_depletion, 'depleted samples'),
              ('78a, 80', check_clocks, 'weighted prime lists'),
              ('83a', check_remainder, 'posterior comparisons'))
    for tag, test, scope in suites:
        print(f'({tag}) {test()} {scope}')


if __name__ == '__main__':
    main()
