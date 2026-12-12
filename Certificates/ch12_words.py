"""Chapter 12, (17)–(24). Exact pressure tests and independent arithmetic samples."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def require(ok, label='arithmetic path check'):
    if not ok:
        raise ArithmeticError(label)


def V(u):
    return 4*u-1


def launch(u, letter):
    """Least wait and output, A=0 and C=1."""
    w = 0
    while u % 3 != letter:
        u = V(u)
        w += 1
    return w, (4*u-1)//3 if letter else 2*u//3


def advance(f, a, b=25):
    """Multiply by 2 b² and apply the one-step tilted kernel with z=a/b."""
    m = len(f)
    t = []
    for j in range(m):
        A = 2*j % m
        C = (4*j+1) % m
        B = (16*j+9) % m
        t.extend((b*b*f[A] + a*a*f[(32*A-7) % m],
                  b*b*f[C] + a*b*f[2*C % m],
                  a*b*f[B] + a*a*f[2*B % m]))
    return t


def check_pressure():
    for a, bound, d in ((24, 9615, 19), (26, 10416, 21)):
        f = [1]
        for _ in range(11):
            f = advance(f, a)
        require(0 < 10*max(f) < 11*min(f))
        m = 3**11
        require(m == len(f))
        gap = None
        for u in range(3*m):
            # Directly apply the chronological clock, independent of advance().
            row = 0
            for letter in (0, 1):
                w, y = launch(u, letter)
                row += a**w * 25**(2-w) * f[y % m]
            diff = (2*25**2)*bound*f[u % m] - 10000*row
            gap = diff if gap is None else min(gap, diff)
        require(gap > 0, 'nonpositive row slack')
        require(F(bound, 10000)**20 < F(2499, 2500)**20 * F(a, 25)**d)
        print('PASS | ACV price numerator, rows, minimum integer slack', a, 3*m, gap)
    require(F(11, 10)*F(2499, 2500)**300 < F(12499, 12500)**300)


def comps(k, v):
    if k == 1:
        yield (v,)
        return
    for j in range(v+1):
        for rest in comps(k-1, v-j):
            yield (j,)+rest


def run(u, pattern, waits):
    for letter, w in zip(pattern, waits):
        for _ in range(w):
            u = V(u)
        if u % 3 != letter:
            return None
        u = (4*u-1)//3 if letter else 2*u//3
    return u


def phase_table(k, v, c, q):
    totals, counts = Counter(), Counter()
    for pat in product((0, 1), repeat=k):
        if sum(pat) != c:
            continue
        for gaps in comps(k, v):
            typ = tuple(sum(w % 3 == d for w in gaps) for d in range(3))
            base = next(u for u in range(1, 3**k+1) if run(u, pat, gaps) is not None)
            residues = [run(base+j*3**k, pat, gaps) % q for j in range(q)]
            require(sorted(residues) == list(range(q)))
            totals[typ] += 1
            counts[base % 3**k] += 1
    return totals, counts


def check_phases():
    samples = words = 0
    for k in range(1, 5):
        for v in range(6):
            for c in range(k+1):
                totals, counts = phase_table(k, v, c, 9)
                expected = Counter()
                for n0, n1, n2 in comps(3, k):
                    rest = v-n1-2*n2
                    if rest < 0 or rest % 3:
                        continue
                    m = rest//3
                    expected[n0, n1, n2] = (comb(k, c)*comb(k+m-1, m)*factorial(k)
                                             //factorial(n0)//factorial(n1)//factorial(n2))
                require(expected == totals)
                require(sum(counts.values()) == comb(k, c)*comb(k+v-1, v))
                samples += 1
                words += sum(totals.values())
    print('PASS | refined type tables, formal words, phase outputs', samples, words, 9*words)


def balance():
    # A, C, V output strips on the binary axis. Split A once more by its parent.
    leaves = Counter()
    for y in range(8):
        if y % 2:
            leaves['C' if y % 4 == 1 else 'V'] += 1
        else:
            p = 3*y//2
            leaves[('A' if p % 2 == 0 else 'C' if p % 4 == 1 else 'V')+'A'] += 1
    for w, count in leaves.items():
        d = 3**(len(w)-w.count('V'))
        e = 2*len(w)-w.count('A')
        require(F(1, d)*F(d, 2**e) == F(count, 8))
    require(sum(leaves.values()) == 8 and len(leaves) == 5)
    return leaves


def tail(u, a, b, q, budget):
    """All exchanges at a fixed budget ending with the prescribed pair."""
    w, _ = launch(u, a)
    out = {}
    for j in range(3*q):
        gaps = (w+3*j, budget-w-3*j)
        require(gaps[1] >= 0)
        end = run(u, (a, b), gaps)
        if end is not None:
            require(end % q not in out)
            out[end % q] = (gaps, end)
    require(set(out) == set(range(q)))
    return out


def check_tail():
    n = 0
    for q in (1, 3, 9, 27):
        for u in range(2, 2+9*q):
            for a, b in product((0, 1), repeat=2):
                for v in range(9*q-1, 9*q+2):
                    n += len(tail(u, a, b, q, v))
    print('PASS | compensated binary leaves and final-phase births', len(balance()), n)


if __name__ == '__main__':
    check_pressure()
    check_phases()
    check_tail()
