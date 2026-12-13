"""Part E of Chapter 17. Integer checks of mirror choice and optimal arcs."""
from math import gcd
from random import Random


def require(b):
    if not b:
        raise ArithmeticError("mirror discrepancy")


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def reduce_hist(a, q):
    return [sum(a[x::q]) for x in range(q)]


def score(a, b, q):
    """Unnormalized sum frequencies, centred and scaled by total pair mass."""
    x = reduce_hist(a, q)
    y = reduce_hist(b, q)
    return [q * sum(v * y[(c-r) % q] for r, v in enumerate(x))
            - sum(a) * sum(b) for c in range(q)]


def exact_powers(pairs, n):
    # Sum of primitive d-th roots at t, obtained by removing proper divisors.
    roots, values = {}, {}
    for d in divisors(n):
        roots[d] = [(d if t % d == 0 else 0)
                    - sum(r[t] for e, r in roots.items() if d % e == 0)
                    for t in range(n)]
        values[d] = sum(x*y*roots[d][(j-k) % n]
                        for j, x in enumerate(pairs) for k, y in enumerate(pairs))
        require(values[d] >= 0)
    return values


def law_checks():
    gen = Random(1705)
    splits = examples = 0
    for n in range(1, 25):
        ds = divisors(n)
        for it in range(24):
            a = [gen.randrange(5) for _ in range(n)]
            b = [gen.randrange(5) for _ in range(n)]
            a[0] += 1
            b[n-1] += 1
            if it < 2:
                a = [1] + [0]*(n-1)
            if it == 0:
                b = a
            if it == 3:
                b = [1]*n
            m, l = sum(a), sum(b)
            pairs = [0]*n
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    pairs[(i+j) % n] += x*y
            wt = {q: gen.randrange(4) for q in ds}
            tab = {q: score(a, b, q) for q in ds}
            for q in ds:
                aa, bb = reduce_hist(a, q), reduce_hist(b, q)
                require(sum(tab[q]) == 0)
                c1 = q*sum(x*x for x in aa) - m*m
                c2 = q*sum(y*y for y in bb) - l*l
                for c, value in enumerate(tab[q]):
                    c3 = q*sum((x + bb[(c-i) % q])**2 for i, x in enumerate(aa)) - (m+l)**2
                    require(c3 == c1+c2+2*value)
                for d in divisors(q)[:-1]:
                    for i, base in enumerate(tab[d]):
                        z = [v-base for v in tab[q][i::d]]
                        r = q//d
                        require(sum(z) == 0)
                        require(sum(x*x for x in z) <= r*(r-1)*min(z)**2)
                        splits += 1
            scores = [sum(w*tab[q][c % q] for q, w in wt.items()) for c in range(n)]
            for d in ds:
                for i in range(d):
                    require(sum(scores[i::d]) == (n//d) * sum(
                        wt[q]*tab[gcd(d,q)][i % gcd(d,q)] for q in ds))
            energies = exact_powers(pairs, n)
            sq = sum(x*x for x in scores)
            require(sq == n*sum(energies[d]*sum(w for q,w in wt.items()
                                if q % d == 0)**2 for d in ds[1:]))
            require(sq <= -n*min(scores)*max(scores))
            examples += 1
    return examples, splits


def arcs():
    runs = 0
    for q in range(1, 19):
        for l in range(1, 2*q+1):
            for m in range(1, 2*q+1):
                n = l+m
                j, k, r = l % q, m % q, n % q
                for t in range(q):
                    v = [0]*q
                    for i in range(l):
                        v[i % q] += 1
                    for i in range(m):
                        v[(t+i) % q] += 1
                    h = len(set(range(j)) & {(t+i) % q for i in range(k)})
                    require(h == min(max(j-t,0), k) + min(j,max(t+k-q,0)))
                    z = h-max(0,j+k-q)
                    require((z == 0) == (min(j,k) == 0 or min(j,q-k) <= t <= max(j,q-k)))
                    require(q*sum(x*x for x in v)-n*n == r*(q-r)+2*q*z)
                    require(sum(max(q*x-n,0) for x in v) == r*(q-r)+min(j+k,2*q-j-k)*z)
                    runs += 1
    return runs


def examples():
    a = [1,0,0,0,1,3]
    tab = {q: score(a,a,q) for q in [2,3,6]}
    rows = [tuple(tab[q][i % q] for q in tab) for i in range(6)]
    require(rows == [(1,-4,-19),(-1,8,-25),(1,-4,-19),(-1,-4,11),(1,8,41),(-1,-4,11)])
    require(all(max(row)>0 for row in rows))
    require(sum(sum(row)**2 for row in rows) == 6*644)
    require(min(map(sum,rows)) == -22)
    allowed = []
    for t in range(30):
        vals = list(range(7)) + list(range(t,t+11))
        hist = [[sum(x % q == i for x in vals) for i in range(q)] for q in divisors(30)]
        if all(max(v)-min(v)<=1 for v in hist):
            allowed.append(t)
    require(allowed == [7,19])


if __name__ == '__main__':
    laws, branches = law_checks()
    tests = arcs()
    examples()
    print(f'PASS CH17 mirror | {laws} law pairs, {branches} refinements, {tests} rail positions')
