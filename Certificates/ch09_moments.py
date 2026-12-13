"""CH09.THM020. Exact-cost phase packets from integer moment cancellation."""
from math import prod


def check(ok):
    if not ok:
        raise ArithmeticError("CH09.THM020 moment packet mismatch")


def val(x):
    check(x != 0)
    n = 0
    while x % 3 == 0:
        n += 1
        x //= 3
    return n


def blocks(n):
    """Return d and blocks (first slot, factors (order, span, h), active slots)."""
    check(n >= 2)
    start, rows = 1, []
    for r in range(1, n):
        factors, width = [], 0
        for j in range(1, r):
            for _ in range(r-j):
                h = width//j+1
                factors.append((j, j*h, h))
                width += j*h
        active = {start: (0, 1)}
        for _, stride, h in factors:
            right = {i+stride: (w+1, m) for i, (w, m) in active.items()}
            check(active.keys().isdisjoint(right))
            active = {i: (w, m*3**h) for i, (w, m) in active.items()}
            active.update(right)
        rows.append((start, factors, active))
        start += width+1
    return start+1, rows


def power(e, modulus):
    # 2 has period dividing 2*modulus/3 for a positive power of three.
    return pow(2, e % (2*(modulus//3)), modulus)


class Packet:
    """Odd coordinates, with final a=1 for A or 2 for C."""

    def __init__(self, n, L, a=1):
        d, rows = blocks(n)
        check(a in (1, 2) and L >= d)
        self.n, self.L, self.d, self.rows = n, L, d, rows
        self.q = 3**(n*L)
        self.M = M = 3**(d+1)*self.q
        self.S = 3**(L+d)
        self.H = H = 3**(L-1)*(1+2*3**(L+3*d+1))
        self.levels = [0]
        self.E = [H*6*d*i for i in range(d)]
        self.groups = [{0: 2*3**d}]
        for r, (base, factors, active) in enumerate(rows, 1):
            c = sum(h for _, _, h in factors)
            self.levels.append(r*L+base+c)
            self.groups.append({i: 2*self.S*m for i, (_, m) in active.items()})
            for i, (w, _) in active.items():
                self.E[i] += H*w
            # Compute the factorization independently of the direct moment.
            for j in range(1, r+2):
                direct = sum(3**(i-base)*power(-self.E[i]+self.E[base], M)*m**j
                             for i, (_, m) in active.items()) % M
                factored = prod(3**(h*j)+3**span*power(-H*(6*d*span+1), M)
                                for _, span, h in factors) % M
                check(direct == factored)
                if j == 1:
                    check(val(direct) == (r-1)*L+c)
                else:
                    check(direct % 3**(max(r-j, 0)*L+c) == 0)
        self.levels.append(n*L)
        self.E.append(self.E[-1]+a)
        self.sizes = [3**(y-x) for x, y in zip(self.levels, self.levels[1:])]
        check(all(size >= 3 for size in self.sizes) and prod(self.sizes) == self.q)
        self.letters = [1 if (y-x) % 2 else 2 for x, y in zip(self.E, self.E[1:])]
        self.cost = (self.E[-1]-sum(self.letters))//2
        self.word = ''.join('A' if x == 1 else 'C' for x in self.letters)
        self.a = a
        # Each active slot at its largest displacement stays below the next.
        for group, size in zip(self.groups, self.sizes):
            for i, scale in group.items():
                check(self.E[i]+scale*(size-1)+(2*3**d if i == 0 else 0) < self.E[i+1])

    def base(self, x):
        """Set the first wait by trit lifting, keeping the global cost fixed."""
        check(x > 0 and x % 2)
        d = self.d
        modulus = 3**(d+1)
        rhs = (3*x+1-sum(3**i*power(-self.E[i], modulus)
                         for i in range(1, d+1))) % modulus
        w = 0
        for j in range(d):
            m = 3**(j+2)
            w, = [v for v in (w, w+3**j, w+2*3**j) if power(-2*v, m) == rhs % m]
        E = self.E.copy()
        E[0] = 2*(w or 3**d)
        return E

    def endpoint(self, x, E):
        """Terminal odd residue using the unrolled affine identity."""
        residue = (3*x+1-sum(3**i*power(-E[i], self.M) for i in range(self.d))) % self.M
        Z, rem = divmod(residue*power(E[-1], self.M) % self.M, 3**self.d)
        check(rem == 0 and Z % 3 == 1)
        return (Z-1)//3

    def verify(self, x, E, target):
        """Replay the actual V waits and all X actions at decreasing precision."""
        z, M, spent = 3*x+1, self.M, 0
        for i, a in enumerate(self.letters):
            difference = E[i] if i == 0 else E[i]-E[i-1]-self.letters[i-1]
            check(difference >= 0 and difference % 2 == 0)
            spent += difference//2
            z = z*power(difference, M) % M
            check(z % 9 == (7 if a == 1 else 4))
            M //= 3
            z = (2**a*((z-1)//3)) % M
        check(E[-1]-E[-2] == self.a and spent == self.cost)
        check(z == 3*target+1)

    def solve(self, x, target):
        """Return the controls and shifted exponents in chronological order."""
        check(0 <= target < self.q)
        E, controls = self.base(x), []
        y = self.endpoint(x, E)
        for r, group in enumerate(self.groups):
            scale = 3**self.levels[r]
            s = 0
            for _ in range(self.levels[r+1]-self.levels[r]):
                choices = []
                for digit in range(3):
                    trial = E.copy()
                    for i, weight in group.items():
                        trial[i] += weight*digit*scale//(3**self.levels[r])
                    z = self.endpoint(x, trial)
                    if digit:
                        check(val(z-y) == val(scale))
                    if (z-target) % (3*scale) == 0:
                        choices.append((digit, trial, z))
                (digit, E, y), = choices
                s += digit*scale//(3**self.levels[r])
                scale *= 3
            check(0 <= s < self.sizes[r])
            controls.append(s)
        check(y == target)
        self.verify(x, E, target)
        return controls, E


def run():
    count = trits = 0
    for n, L in ((2, 3), (3, 5), (4, 13)):
        for a in (1, 2):
            p = Packet(n, L, a)
            trials = [(1, z) for z in range(p.q)] if n == 2 else []
            trials += [(x, z) for x in (1, 3, 5, 161)
                       for z in (0, 1, 27, 31, 161, p.q//2, p.q-1)]
            for x, target in trials:
                p.solve(x, target)
                count += 1
                trits += n*L
    print("PASS | CH09.THM020 |", count, "exact-cost births,", trits, "ternary lifts")


if __name__ == "__main__":
    run()
