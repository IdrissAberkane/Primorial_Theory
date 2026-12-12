"""CH09.LEM002, THM002, COR001. Integer checks of the common-period recurrence."""
from itertools import product
from math import gcd, lcm


def require(ok):
    if not ok:
        raise ArithmeticError('Waiting cost certificate mismatch')


def inventory(families, last):
    """Compare direct first-block decomposition with the cleared recurrence."""
    L = lcm(*(step for _, step in families))
    g = gcd(*(item for pair in families for item in pair))
    lags = [L] + [cost + j*step for cost, step in families for j in range(L//step)]
    require(gcd(*lags) == g)
    direct, shortened = [], []
    for n in range(last + 1):
        direct.append(1 + sum(direct[n-t] for cost, step in families
                              for t in range(cost, n+1, step)))
        shortened.append(int(n < L) + sum(shortened[n-t] for t in lags if t <= n))
        require(direct[n] == shortened[n] == direct[n-n%g])
    return lags, direct


def mixed_prefixes(root, limit):
    """Enumerate all charged prefixes. Return the actual number of vertical steps."""
    stack = [(root, 0, 0)]
    while stack:
        u, actual, charged = stack.pop()
        require(actual <= charged <= limit)
        yield u, actual
        for d in (3, 5):
            launch = u
            for wait in range(limit-charged+1):
                child, residue = divmod(16*launch-1, d)
                cost = d-1 + (wait//d)*d
                if residue == 0 and charged+cost <= limit:
                    require(child > launch and child % 16 == 15//d)
                    stack.append((child, actual+wait, charged+cost))
                launch = 16*launch-1


def terminal_check(root, q, budget, table):
    """Use a separate terminal reserve for each last letter. Check actual integers."""
    seen, counts = set(), [0]*q
    expected = 0
    for d in (3, 5):
        reserve = d*q-1
        limit = budget-reserve
        if limit < 0:
            continue
        expected += table[limit]
        prefixes = 0
        for u, actual in mixed_prefixes(root, limit):
            prefixes += 1
            phases = set()
            for wait in range(reserve+1):
                u = 16*u-1
                y, rem = divmod(u, d)
                if rem == 0:
                    require(actual+wait <= budget and y not in seen and y % 16 == 15//d)
                    seen.add(y)
                    phases.add(y % q)
                    counts[y % q] += 1
            require(len(phases) == q)
        require(prefixes == table[limit])
    require(counts == [expected]*q)
    return len(seen)


def main():
    types = list(product(range(1, 6), range(1, 6)))
    families = [(k,) for k in types] + list(product(types, repeat=2))
    families.extend([((1, 2), (3, 3), (4, 5)), ((2, 4), (6, 8), (2, 2))])
    for tokens in families:
        inventory(tokens, 80)
    print('PASS | packet inventories, cumulative coefficients and gcd cells',
          len(families), 81*len(families))
    lags, a = inventory(((2, 3), (4, 5)), 256)
    require(a[:15] == [1, 1, 2, 2, 4, 5, 8, 10, 16, 22, 33, 46, 67, 96, 140])
    require(lags == [15, 2, 5, 8, 11, 14, 4, 9, 14])
    low, high, q = 1440899, 1440900, 10**6
    def poly(t):
        return t**15-sum(t**(15-h)*q**h for h in lags)
    require(poly(low) < 0 < poly(high))
    # Bound a[n] between lambda^n/2 and lambda^n for the entire bracket.
    for n in range(15):
        require(high**n <= 2*a[n]*q**n and a[n]*q**n <= low**n)
    for n, value in enumerate(a):
        require(low**n <= 2*value*q**n and value*q**n <= high**n)
    require(a[30] == 48010)
    print('PASS | degree 15 polynomial bracket, 15 initial inequalities, indices 0 to 256')
    cells = [(1, 15, 74), (2, 15, 64), (5, 9, 44), (25, 5, 27),
             (8, 3, 26), (3, 1, 21), (11, 3, 7), (15, 15, 44)]
    sizes = [terminal_check(u, modulus, v, a) for u, modulus, v in cells]
    require(sizes[0] == 15*48011 and sizes[-2:] == [0, 15])
    print('PASS | mixed terminal cells, distinct endpoints per case and total',
          len(cells), sizes, sum(sizes))


if __name__ == '__main__':
    main()
