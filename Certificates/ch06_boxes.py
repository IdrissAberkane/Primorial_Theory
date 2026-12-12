"""CH06. Exact cyclotomic checks of independent axes and an actual rooted packet.

Only integers are used. A polynomial at a primitive Q-th root is represented
by its remainder modulo Phi_Q. Exponential weights b^(-H) are multiplied by
one common denominator b^max(H). The addresses keep their multiplicities.
"""
from functools import lru_cache
from itertools import product
from math import gcd, prod


def require(test, *args):
    if not test:
        raise ArithmeticError(args)


def trim(cs):
    while cs and cs[-1] == 0:
        cs.pop()
    return tuple(cs)


def divide(a, b):
    """Quotient and remainder by a monic polynomial, coefficient of 1 first."""
    require(b[-1] == 1)
    r = list(a)
    out = [0] * (len(a) - len(b) + 1)
    for k in reversed(range(len(out))):
        c = r[k + len(b) - 1]
        if c:
            out[k] = c
            for j, v in enumerate(b):
                r[k + j] -= c * v
    return trim(out), trim(r)


@lru_cache(None)
def phi(q):
    f = (-1,) + (0,) * (q - 1) + (1,)
    for d in range(1, q):
        if q % d == 0:
            f, r = divide(f, phi(d))
            require(not r)
    require(f[-1] == 1 and len(f) == 1 + sum(gcd(i, q) == 1 for i in range(q)))
    return f


def mul(q, a, b):
    if not a or not b:
        return ()
    f = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                f[i + j] += x * y
    return divide(f, phi(q))[1]


def wave(q, h, terms):
    """Each term is an integer displacement and an integer weight."""
    f = [0] * q
    for x, w in terms:
        f[h * x % q] += w
    return divide(f, phi(q))[1]


def direct(axes, base, start=0):
    """Enumerate all tuples first, then evaluate the additive height."""
    cap = sum((length - 1) * cost for length, step, cost in axes)
    ans = []
    for digits in product(*(range(a[0]) for a in axes)):
        x = start + sum(d * a[1] for d, a in zip(digits, axes))
        height = sum(d * a[2] for d, a in zip(digits, axes))
        ans.append((x, base ** (cap - height)))
    return ans


def boxes():
    # A tuple (L,d,c) supplies positions j*d and heights j*c for 0 <= j < L.
    families = [
        (),
        ((2, 1, 1), (2, 2, 1)),
        ((2, 1, 0), (3, 2, 3)),
        ((2, 15, 0), (3, 10, 0), (5, 6, 0)),
        ((3, 1, 2), (2, 2, 1), (2, -3, 4)),
        ((3, -2, 1), (3, 0, 0), (5, 3, 0)),
        ((2, 0, 2), (3, 1, 3), (2, 4, 0), (2, 9, 1)),
    ]
    blocks = zeros = damped = count = 0
    for axes in families:
        for base in (1, 2, 3):
            start = -7
            terms = direct(axes, base, start)
            require(len(terms) == prod(a[0] for a in axes))
            cut = len(axes) // 2
            left = direct(axes[:cut], base, start)
            right = direct(axes[cut:], base)
            for q in (*range(1, 31), 35, 42, 45, 60, 90):
                for h in range(q):
                    value = wave(q, h, terms)
                    factored = wave(q, h, [(start, 1)])
                    vanishes = False
                    for length, step, cost in axes:
                        local = wave(q, h, [(i * step, base ** (cost * (length - 1 - i)))
                                           for i in range(length)])
                        order = q // gcd(h * step, q)
                        killed = ((base == 1 or cost == 0) and order > 1 and length % order == 0)
                        require((not local) == killed, q, h, length, step, cost)
                        vanishes |= killed
                        factored = mul(q, factored, local)
                    require(value == factored and (not value) == vanishes, axes, q, h, base)
                    require(value == mul(q, wave(q, h, left), wave(q, h, right)))
                    zeros += not value
                    damped += (base > 1 and any(c for _, _, c in axes))
                    blocks += len(axes)
                    count += 1
    crt = [15 * i + 10 * j + 6 * k for i, j, k in product(range(2), range(3), range(5))]
    require(sorted(x % 30 for x in crt) == list(range(30)))
    require(all((15 * (r % 2) + 10 * (r % 3) + 6 * (r % 5)) % 30 == r for r in range(30)))
    print(f'PASS | {count} box and split products, {blocks} local factors, '
          f'{zeros} exact zeros, {damped} with nonconstant exponential weights')


def ladders():
    count = lists = 0
    for depth in range(4):
        for rs in product((1, 2, 3, 5), repeat=depth):
            axes = []
            n = 1
            for r in rs:
                axes.append((r, n, 0))
                n *= r
            line = [(x, 1) for x in range(n)]
            require(sorted(direct(axes, 1)) == line)
            lists += 1
            for q in (2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 30, 45):
                for h in range(q):
                    v = (1,)
                    for length, step, _ in axes:
                        factor = wave(q, h, [(step * i, 1) for i in range(length)])
                        v = mul(q, v, factor)
                    require(v == wave(q, h, line), rs, q, h)
                    count += 1
    print(f'PASS | {lists} mixed-radix lists and {count} exact telescoping evaluations')


def ternary():
    count = 0
    for n in range(8):
        for ds in product((-1, 0, 1), repeat=n):
            full = [sum(a * b for a, b in zip(ds, bits))
                    for bits in product(range(2), repeat=n)]
            for start in range(3):
                freq = [0] * 3
                for s in full:
                    freq[(s + start) % 3] += 1
                a, b, c = freq
                power = a*a + b*b + c*c - a*b - b*c - c*a
                require(power == 4**ds.count(0), ds, freq)
                count += 1
    require(wave(3, 1, [(x, 1) for x in (0, 1, 2, 3)]) == (1,))
    require(wave(3, 1, [(x, 1) for x in (0, 1 + 2)]) == (2,))
    print(f'PASS | {count} ternary energies and the shared-bit counterexample')


def run(x, word):
    for letter in word:
        if letter == 'V':
            x = 4*x + 1
        else:
            require(letter in ('A', 'C'))
            x, remainder = divmod((2 if letter == 'A' else 4) * x - 1, 3)
            require(remainder == 0 and x > 0 and x % 2 == 1)
    return x


def rooted():
    """Compute each launch both by vertical iteration and a lifted power.

    Two exact divisions by 3 lower the tracked modulus by a factor of 9.
    Thus reducing the launch first preserves both output residues.
    """
    pairs = 0
    for r in range(9):
        n = 3**r
        output = 4*n
        modulus = 9*output
        x = run(1, 'V'*6) % modulus
        indices, points = [], []
        for j in range(n):
            t = 6 + 9*j
            require(x == (pow(4, t + 1, 3*modulus) - 1) // 3)
            s, rem = divmod(x - 7, 18)
            require(rem == 0 and s >= 0)
            indices.append(s % n)
            for i, word in enumerate(('CVC', 'VAVA')):
                y = run(x, word)
                require(y == 49 + 128*s + 2*i)
                points.append(y % output)
            x = run(x, 'V'*9) % modulus
            pairs += 1
        require(sorted(indices) == list(range(n)))
        require(sorted(points) == list(range(1, output, 2)))
        if r == 1:
            require(points == [1, 3, 5, 7, 9, 11])
    print(f'PASS | {pairs} aligned root-1 pairs at r=0..8, covering all odd output residues')


if __name__ == '__main__':
    boxes()
    ladders()
    ternary()
    rooted()
