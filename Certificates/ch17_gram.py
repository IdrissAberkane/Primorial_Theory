"""Part C. Independent finite counts versus compressed rail calculations."""
from math import gcd
from random import Random
from itertools import combinations
from collections import Counter


def check(ok):
    if not ok:
        raise ArithmeticError('rail comparison failed')


def floors(n, m, a, b):
    value, sign = 0, 1
    while n:
        x, a = divmod(a, m)
        y, b = divmod(b, m)
        value += sign*(x*n*(n-1)//2+y*n)
        if not a:
            break
        k = (a*(n-1)+b)//m
        value += sign*n*k
        sign = -sign
        n, m, a, b = k, a, m, m+a-1-b
    return value


def intersection(q, r, s):
    if q == 1:
        return 0
    a, h, j = r
    b, g, k = s
    inv = pow(g, -1, q)
    u, v = h*inv % q, (a-b)*inv % q
    return j+floors(j, q, u, v)-floors(j, q, u, v+q-k)


def arc(q, r):
    a, h, n = r
    return {(a+t*h) % q for t in range(n)}


def run():
    rng = Random(1703)
    nf = ng = nj = nw = nu = 0
    for m in range(1, 21):
        for a in range(2*m):
            for b in range(2*m):
                for n in (0, 1, m-1, m+1, 3*m+2):
                    check(floors(n, m, a, b) == sum((a*i+b)//m for i in range(n)))
                    nf += 1
    for q in range(1, 45):
        steps = [x for x in range(-q, q+1) if gcd(q, x) == 1 and x]
        for _ in range(80):
            rows = [(rng.randrange(-q, q), rng.choice(steps), rng.randrange(1, 2*q+1))
                    for _ in range(4)]
            arcs = [(a, h, n % q) for a, h, n in rows]
            pooled = [0]*q
            for a, h, n in rows:
                for i in range(n):
                    pooled[(a+h*i) % q] += 1
            g = 0
            for r in arcs:
                for s in arcs:
                    v = intersection(q, r, s)
                    check(v == len(arc(q, r) & arc(q, s)))
                    ng += 1
                    g += q*v-r[2]*s[2]
            check(g == q*sum(z*z for z in pooled)-sum(pooled)**2)
            # All starts, common direction after relabelling.
            jumps, actual = Counter(), Counter()
            for a, h, n in rows:
                jumps[a % q] += 1
                jumps[(a+n) % q] -= 1
                actual.update((a+t) % q for t in range(n))
            points = sorted(set(jumps) | {0, q})
            current = 0
            runs = []
            for x, y in zip(points, points[1:]):
                current += jumps[x]
                runs.append((current, y-x))
            base = sum(z*m for z, m in runs)
            energy = q*sum(z*z for z in actual.values())-sum(actual.values())**2
            check(energy == q*sum(z*z*m for z, m in runs)-base**2)
            check(sum(abs(q*z-base)*m for z, m in runs) ==
                  sum(abs(q*actual[x]-sum(actual.values())) for x in range(q)))
            check(2*energy == -sum(a*b*((x-y) % q)*(q-(x-y) % q)
                                   for x, a in jumps.items() for y, b in jumps.items()))
            nj += 1
            # Weighted prefixes including nonmonotone weights.
            a, h, n = rows[0]
            w = [rng.randrange(10) for i in range(n)] + [0]
            extra = Counter()
            for t in range(n):
                for i in range(t+1):
                    extra[(a+h*i) % q] += w[t]-w[t+1]
            direct = Counter()
            for t in range(n):
                direct[(a+h*t) % q] += w[t]
            check(all(extra[i] == direct[i] for i in range(q)))
            nw += 1
            # Project intersections of actual integers, retaining all signed terms.
            family = [set(a+h*t for t in range(n)) for a, h, n in rows]
            mass = set.union(*family)
            net = Counter(z % q for z in mass)
            p, m = Counter(), Counter()
            for k in range(1, len(family)+1):
                for tup in combinations(family, k):
                    common = set.intersection(*tup)
                    v = Counter(z % q for z in common)
                    for x in range(q):
                        t = (-1)**(k-1)*(q*v[x]-len(common))
                        p[x] += max(t, 0)
                        m[x] += max(-t, 0)
            check(all(q*net[x]-len(mass) == p[x]-m[x] for x in range(q)))
            check(sum(abs(q*net[x]-len(mass)) for x in range(q)) ==
                  sum(p[x]+m[x]-2*min(p[x], m[x]) for x in range(q)))
            nu += 1
    check(intersection(7, (0, 2, 3), (1, 3, 4)) == 2)
    check(intersection(7, (0, 2, 3), (3, 3, 4)) == 1)
    print(f'PASS CH17 C | {nf} floor sums, {ng} pair costs, {nj} endpoint sweeps, '
          f'{nw} weighted prefixes and {nu} unions.')


if __name__ == '__main__':
    run()
