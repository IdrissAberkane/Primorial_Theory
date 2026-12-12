"""CH09.LEM001 and THM001. Exact ACV construction and independent plan counts."""

from collections import Counter
from math import comb


def require(cond):
    if not cond:
        raise ArithmeticError("Mountain certificate mismatch")


def rise(u, t):
    """Apply V^t using its closed form in the half-coordinate."""
    return ((3 * u - 1) * (4 ** t) + 1) // 3


def step(u, letter):
    require(u > 1)
    if letter == 'A':
        require(u % 3 == 0)
        return 2 * u // 3
    require(letter == 'C' and u % 3 == 1)
    return (4 * u - 1) // 3


def rows(k, m, q):
    """All depth-k choices with at most m packets, then q legal last launches."""
    def visit(i, u, used, left, code, plan):
        for a in 'AC':
            first = (u - int(a == 'C')) % 3
            if i + 1 < k:
                for j in range(left + 1):
                    t = first + 3*j
                    nxt = step(rise(u, t), a)
                    yield from visit(i+1, nxt, used+t, left-j, code+'V'*t+a,
                                     plan+((a, j),))
            else:
                launches = []
                for n in range(q):
                    t = first + 3*n
                    y = step(rise(u, t), a)
                    launches.append((y, used+t, code+'V'*t+a, t))
                yield plan, a, u, used, launches
    yield from visit(0, 3, 1, m, 'V', ())


def replay(word):
    """Independent step-by-step calculation in odd x."""
    x = 1
    for a in word:
        if a == 'V':
            x = 4*x + 1
        else:
            require(x > 1 and x % 3 == (2 if a == 'A' else 1))
            x = ((2 if a == 'A' else 4) * x - 1) // 3
    return (x + 1) // 2


def levels(B):
    return [2**(j+1) * comb(j + (B-2*j)//3, j) for j in range(B//2 + 1)]


def counts(nmax):
    """Count by the first nonterminal letter and its packet charge."""
    hist = []
    a, b = 0, 1
    for n in range(nmax+1):
        alt = 4*a + 2*(-1)**n
        direct = 2 + 2*sum(hist[n-cost] for cost in range(2,n+1,3))
        require(sum(levels(n)) == direct == alt)
        if n >= 3:
            require(direct == 2*hist[n-2] + hist[n-3])
        hist.append(direct)
        a,b = b,a+b
    return hist


def trial(r, B):
    q = 3**r
    v = 3*q + B
    endpoints = set()
    tails = set()
    classes = Counter()
    seen = 0
    for k,target in enumerate(levels(B),1):
        m = (B - 2*(k-1)) // 3
        last = 0
        for plan, a, u, paid, launches in rows(k, m, q):
            require(len(plan) == k-1 and sum(j for _,j in plan) <= m)
            require(paid <= 1 + 2*(k-1) + 3*m)
            require(sorted(y % q for y, *_ in launches) == list(range(q)))
            last += 1
            for y, used, word, t in launches:
                require(used == word.count('V') == paid+t and used <= v)
                require(len(word) == k+used and word[-1] == a and y == replay(word))
                require(y not in endpoints)
                endpoints.add(y)
                classes[y % q] += 1
                seen += 1
                if r > 0 and y % q in (0,1):
                    d = y % q
                    suffix = ('C' if d else 'A') * r
                    z = (4 if d else 2)**r * ((y-d)//q) + d
                    require(z == replay(word + suffix) and z not in tails)
                    tails.add(z)
        require(last == target)
    require(len(classes) == q and set(classes.values()) == {sum(levels(B))})
    return seen, len(tails)


def main():
    hist = counts(512)
    require((hist[0],hist[1],hist[2],hist[5],hist[10],hist[20],hist[40])
            == (2,2,6,18,222,27062,409336622))
    stats = Counter()
    for r in range(4):
        for B in range(13):
            endpoints, extensions = trial(r,B)
            stats.update(cases=1, births=endpoints, extensions=extensions,
                         permutations=hist[B])
    require(max(v for *_, row in rows(1,0,3) for y,v,_,_ in row if y%3 == 1) == 9)
    print("PASS | 513 exact capped coefficients by depth, charge, recurrence and Fibonacci")
    print("PASS | prescribed phases and pure continuations",dict(stats))


if __name__ == "__main__":
    main()
