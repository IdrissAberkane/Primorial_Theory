"""Independent exact common-direction checks. Python 3.10+, no input files."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

SCALE = 10**14


def primes(z):
    return [p for p in range(5, z+1)
            if all(p % i for i in range(2, isqrt(p)+1))]


def history(z):
    """Stop-free test cases only. Compare log(q) with 0.7 bit_length(q)."""
    centers = [6*k for k in range((z+1)//6+1, (z*z-1)//6+1)]
    singles = [v+a for v in centers for a in (-1, 1)]
    H, period = len(centers), 1
    out = []
    for q in primes(z):
        period *= q
        if period > z:
            r, n = len(centers), len(singles)
            f = Counter((v+a) % q for v in centers for a in (-1, 1))
            e = Counter(y % q for y in singles)
            scores = [F(n*f[a]-2*r*e[a], r*n) for a in range(q)]
            assert sum(scores) == 0
            out.append((q, scores))
        centers = [v for v in centers if (v*v-1) % q]
        singles = [y for y in singles if y % q]
        if period > z:
            assert len(centers) == r-f[0] and len(singles) == n-e[0]
            assert 10*len(centers)*q >= 7*H*q.bit_length()
    return out


def crt_height(rows, step):
    residues, period = [0], step
    for p, scores in rows:
        top = max(scores)
        tied = [a for a, v in enumerate(scores) if v == top]
        inv = pow(period, -1, p)
        residues = [r + period*((a-r)*inv % p) for r in residues for a in tied]
        period *= p
    return len(residues), min(min(r, period-r) for r in residues)


def pack(m, prices):
    """Verify all interval constraints against dual increments."""
    v = [0]
    for b in range(1, m+1):
        v.append(max([v[-1]] + [v[i]+p for (i, j), p in prices.items() if j == b]))
    assert all(v[b]-v[a] >= p for (a, b), p in prices.items())
    # Independent optimum, starting at the left endpoint.
    w = [0]*(m+1)
    for a in reversed(range(m)):
        w[a] = max([w[a+1]] + [w[j]+p for (i, j), p in prices.items() if i == a])
    assert w[0] == v[-1]
    return v[-1]


def direct(rows, Y, step, clip=True):
    """Compare exact and floored block charges over the same direction range."""
    m = len(rows)
    columns = []
    for q, scores in rows:
        top = max(scores)
        columns.append([top-(max(v, 0) if clip else v) for v in scores])
    best, exact, packet, cells = None, {}, {}, {}
    for t in range(-(Y//step)*step, Y+1, step):
        r = t % rows[0][0]
        cell = cells.setdefault(r, {})
        loss = [u[t % len(u)] for u in columns]
        candidate = (sum(loss), t)
        best = candidate if best is None else min(candidate, best)
        floored = [int(x*SCALE) for x in loss]
        for j in range(3, m+1):
            for i in (j-3, j-4):
                if i < 0:
                    continue
                key = i, j
                a, b = sum(loss[i:j]), sum(floored[i:j])
                exact[key] = min(exact.get(key, a), a)
                packet[key] = min(packet.get(key, b), b)
                cell[key] = min(cell.get(key, a), a)
    value = pack(m, exact)
    rounded = pack(m, packet)
    conditioned = min(pack(m, p) for p in cells.values())
    assert 0 <= SCALE*value-rounded < m
    assert value <= conditioned <= best[0]
    return best, value, rounded, conditioned


def main():
    rows = history(43)
    xi = sum(max(col) for _, col in rows)
    assert len(rows) == 10
    assert crt_height(rows, 1) == (2, 4701791651710)
    assert crt_height(rows, 6) == (2, 110130637547952)
    assert int(xi*10**12) == 334471718448
    print("Xi", float(xi))
    for step in (1, 6):
        for clip in (True, False):
            (loss, t), dual, rounded, conditioned = direct(rows, 43**2, step, clip)
            if step == 1 and clip:
                assert t == 1451 and int((xi-loss)*10**12) == 215304372722
                assert rounded == 5489914816788
            if step == 6 and clip:
                assert t == -474 and int((xi-loss)*10**12) == 182429589127
            print("step, clip, argmax, exact best, bound, conditioned bound",
                  step, clip, t, float(xi-loss), float(xi-dual), float(xi-conditioned))
    for z, count, bits in [(250, 2, 316), (1000, 4, 1364)]:
        row = history(z)
        choices, height = crt_height(row, 1)
        assert choices == count and height.bit_length() == bits
        print("peak heights", z, choices, bits)


if __name__ == "__main__":
    main()
