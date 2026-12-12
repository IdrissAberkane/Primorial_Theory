"""CH06. Exact signed divisibility, ordered survivors, suffix cubes and prepared rows."""
from collections import Counter
from itertools import combinations, product
from math import gcd


# (B,D,c) means x ↦ (B*x-c)/D in chronological order.
# For A,C,V use positive odd coordinates. M adds a second input prime.
STEPS = {"A": (2, 3, 1), "C": (4, 3, 1), "V": (4, 1, -1), "M": (4, 5, 1)}


def require(test, *msg):
    if not test:
        raise ArithmeticError(msg)


def apply(word, x):
    for letter in word:
        b, d, c = STEPS[letter]
        x, r = divmod(b*x-c, d)
        if r:
            return None
    return x


def compose(word):
    B, D, c = 1, 1, 0
    for letter in word:
        v, d, u = STEPS[letter]
        B, D, c = v*B, d*D, v*c+D*u
    return B, D, c


def valuation(n, p):
    require(n != 0)
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def ordered_rows():
    counts = Counter()
    for length in range(4):
        for letters in product(STEPS, repeat=length):
            word = "".join(letters)
            B, D, c = compose(word)
            require(gcd(B, 15*D) == 1)
            counts["words"] += 1
            for quadratic in (0, 30):
                # y_i-y_j=(i-j)(2+quadratic*(i+j)), a unit factor at 3 and 5.
                n = D*50
                row = []
                for i in range(n):
                    x = 5+2*i+quadratic*i*i
                    y = apply(word, x)
                    goal, rem = divmod(B*x-c, D)
                    require(y == (None if rem else goal), word, i)
                    counts["prefix tests"] += 1
                    if y is not None:
                        require(y > 0 and y % 2, word, y)
                        row.append((i, x, y))
                require(len(row) == 50)
                require(row[0][0] < D)
                for j, (ip, _, y) in enumerate(row):
                    require(ip == row[0][0]+j*D)
                    if j:
                        require(y > row[j-1][2])
                counts["survivors"] += len(row)
                for (i, x, y), (j, z, t) in combinations(row, 2):
                    for p in (3, 5):
                        require(valuation(z-x, p) == valuation(j-i, p))
                        require(valuation(t-y, p) == valuation((j-i)//D, p))
                        counts["valuation comparisons"] += 2
                for Q in (3, 5, 9, 15, 25, 45):
                    for start in range(len(row)-Q+1):
                        require(len({t % Q for _, _, t in row[start:start+Q]}) == Q)
                        counts["cycles"] += 1
                    for a, b in ((0, 1), (2, 7), (0, 49), (7, 42), (10, 37)):
                        lo, hi = row[a][2], row[b][2]
                        hist = Counter(t % Q for _, _, t in row if lo < t <= hi)
                        require(sum(hist.values()) == b-a)
                        require(all(abs(Q*hist[r]-(b-a)) < Q for r in range(Q)))
                        counts["clipped intervals"] += 1
                counts["rows"] += 1
    print("PASS | mixed ordered rows", dict(counts))


def switched_rows():
    counts = Counter()
    for word in ("A", "M", "AC", "AM", "MA", "VMAC", "MAVM"):
        B, D, c = compose(word)
        x = c*pow(B, -1, D) % D+100*D
        y = apply(word, x)
        require(y is not None)
        # Include negative increments and repeated choices. Here addresses carry multiplicity.
        for ds in product((-3*D, -D, D, 2*D, 5*D, D-1, D+1), repeat=3):
            legal = True
            for chosen in product((0, 1), repeat=len(ds)):
                delta = sum(a*b for a, b in zip(ds, chosen))
                z = apply(word, x+delta)
                require((z is not None) == (delta % D == 0))
                counts["vertices"] += 1
                if z is None:
                    legal = False
                    continue
                require(z-y == B*(delta//D))
                if all(d % D == 0 for d in ds):
                    require(z == y+sum(pick*B*(inc//D) for inc, pick in zip(ds, chosen)))
                for Q in (3, 5, 9, 15, 25, 45):
                    require(((z-y) % Q == 0) == (delta % (D*Q) == 0))
                    counts["lift tests"] += 1
            require(legal == all(d % D == 0 for d in ds))
            counts["permitted cubes" if legal else "rejected cubes"] += 1
    print("PASS | signed switches", dict(counts))


def contrast():
    """Positive input mass on every class. Distinct suffix labels are counted separately."""
    counts = Counter()
    for K, Q in product((15, 45, 75), (3, 5, 9, 15, 25)):
        mass = [1+(x*x+7*x+1) % 11 for x in range(K*Q)]
        lo, hi = min(mass), max(mass)
        total, tilted = [0]*Q, [0]*Q
        scale = 0
        for weight, word in enumerate(("V", "AV", "VM", "AM", "MA", "VACM", "AMVM"), 1):
            _, D, _ = compose(word)
            if K % D:
                continue
            hits = [0]*Q
            for x, amount in enumerate(mass):
                y = apply(word, x)
                if y is not None:
                    hits[y % Q] += 1
                    total[y % Q] += weight*amount
                    tilted[y % Q] += weight*amount*(1+x % 3)
            require(hits == [K//D]*Q)
            scale += weight*(K//D)
            counts["suffix fibres"] += Q
        require(lo*scale <= min(total) <= max(total) <= hi*scale)
        require(lo*scale <= min(tilted) <= max(tilted) <= 3*hi*scale)
        counts["ordinary and tilted rows"] += 2
    print("PASS | inherited contrast", dict(counts))


def wait(x, t):
    return ((3*x+1)*4**t-1)//3


def exchange(x, letter, T, t):
    require(0 <= t <= T)
    y = apply(letter, wait(x, t))
    require(y is not None)
    return wait(y, T-t)


def amplification():
    counts = Counter()
    for r, h, letter in product(range(1, 4), range(3), ("A", "C")):
        q = 3**r
        J = 3**(h+1)
        T = 2+(J-1)*q
        hist = Counter()
        for x in range(5, 5+2*q, 2):
            t = next(i for i in range(3) if apply(letter, wait(x, i)) is not None)
            block = [exchange(x, letter, T, t+j*q) for j in range(J)]
            require(len({y % (q//3) for y in block}) == 1)
            require(len({y % (q*3**h) for y in block}) == J)
            hist.update(y % (q*3**h) for y in block)
            counts["parent blocks"] += 1
            counts["arrangements"] += J
        require(len(hist) == 3**(r+h) and set(hist.values()) == {3})
        counts["height columns"] += 1
    print("PASS | compensated precision growth", dict(counts))


def examples():
    row = [(x, apply("AM", x)) for x in range(1, 226) if apply("AM", x) is not None]
    require(row == [(14+15*j, 7+8*j) for j in range(15)])
    require(len({y % 15 for _, y in row}) == 15)
    for T, starts, ends in ((4, (853, 909), (1137, None)),
                            (10, (3495253, 3728269), (4660337, 4971025))):
        pair = tuple(apply("V"*t+"A"+"V"*(T-t), 5) for t in (0, T-1))
        require(starts == pair)
        require(ends == tuple(apply("C", x) for x in pair))
    require((4971025-4660337) % 3 == 2)
    # A nonunit can cancel a failed early division. A terminal integer then proves too little.
    # First x ↦ x/3, then z ↦ 3z. The collapsed map sends all integers to integers.
    for x in range(-10, 11):
        terminal, remainder = divmod(3*x, 3)
        require(terminal == x and remainder == 0)
        if x % 3:
            require(3*(x//3) != terminal)
    # A complete output cycle can fail for a nonunit multiplier at residual precision.
    require([3*j % 3 for j in range(3)] == [0, 0, 0])
    print("PASS | mixed 3 and 5, blocked ternary switch, pre-lifted ternary switch")


if __name__ == "__main__":
    examples()
    ordered_rows()
    switched_rows()
    contrast()
    amplification()
