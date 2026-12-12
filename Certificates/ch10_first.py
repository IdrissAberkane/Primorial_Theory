"""CH10 (1)–(6). Integer products encode exp(N times a log sum)."""
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod


def require(b):
    if not b:
        raise ArithmeticError("Entropy mismatch")


def expS(xs):
    n = sum(xs)
    return Fraction(n**n, prod(x**x for x in xs if x))


def expD(xs, ys):
    n, m = sum(xs), sum(ys)
    require(n > 0 and m > 0 and len(xs) == len(ys))
    return prod(Fraction(x*m, y*n)**x for x, y in zip(xs, ys) if x)


def chains():
    histograms = comparisons = 0
    for xs in product(range(4), repeat=6):
        n = sum(xs)
        if n == 0:
            continue
        sx = expS(xs)
        rows = [sum(xs[i::2]) for i in range(2)]
        cols = [sum(xs[j::3]) for j in range(3)]
        require(sx == expS(cols)*prod(expS(xs[j::3]) for j in range(3)))
        require(sx == expS(rows)*prod(expS(xs[i::2]) for i in range(2)))
        require((sx == expS(cols)) == all(xs[j]*xs[j+3] == 0 for j in range(3)))
        k = sum(x > 0 for x in xs)
        require(sx <= k**n)
        require((sx == k**n) == (len(set(xs)-{0}) == 1))
        require(sx * expD(xs, [1]*6) == 6**n)
        independent = [rows[a % 2]*cols[a % 3] for a in range(6)]
        tc = expD(xs, independent)
        require(tc == expS(rows)*expS(cols)/sx and tc >= 1)
        require((tc == 1) == all(x*n == y for x, y in zip(xs, independent)))
        histograms += 1
        for ys in ([1]*6, [1, 2, 1, 3, 5, 1], [3, 3, 1, 1, 2, 2]):
            dc = expD(cols, [sum(ys[j::3]) for j in range(3)])
            loss = prod(expD(xs[j::3], ys[j::3]) for j in range(3) if cols[j])
            require(expD(xs, ys) == dc*loss and dc >= 1 and loss >= 1)
            require((loss == 1) == all(xs[j]*ys[j+3] == ys[j]*xs[j+3]
                                       for j in range(3)))
            comparisons += 1
    return histograms, comparisons


def blocks():
    count = 0
    for n in range(1, 31):
        for m in range(1, 31):
            if gcd(n, m) != 1:
                continue
            cells = {(i % n, i % m) for i in range(7, 7+n*m)}
            require(len(cells) == n*m)
            count += 1
    return count


def sharp_rows():
    count = hits = 0
    for r, max_mass in [(3, 16), (5, 8), (7, 4), (9, 2)]:
        for mass in range(2, max_mass+1, 2):
            half = mass//2
            n = r*mass
            maxima = 0
            for xs in product(range(mass+1), repeat=r):
                if 2*sum(xs) != n:
                    continue
                count += 1
                require(2*sum(min(x, mass-x) for x in xs) >= mass)
                table = xs + tuple(mass-x for x in xs)
                entropy = expS(table)
                require(entropy >= r**n * 2**mass)
                equality = entropy == r**n * 2**mass
                require(equality == (xs.count(half) == 1 and
                        xs.count(0) == xs.count(mass) == r//2))
                maxima += int(equality)
            require(maxima == r*comb(r-1, r//2))
            hits += maxima
    return count, hits


if __name__ == '__main__':
    require(expS([2, 1, 1, 0, 0, 0]) == 64)
    require(expS([2, 1, 0, 0, 1, 2]) == 3**6 * 2**2)
    print("PASS | entropy histograms, KL comparisons, CRT blocks", *chains(), blocks())
    print("PASS | uniform margins, extremal binary tables", *sharp_rows())
