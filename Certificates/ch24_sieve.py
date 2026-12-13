"""Finite tests for (17)–(24) from periodic lists and interval mixtures."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def maxima(row):
    P = len(row)
    prefix = [0]
    for v in row+row:
        prefix.append(prefix[-1]+v)
    return [max(prefix[i+j]-prefix[i] for i in range(P)) for j in range(P)]


def chords(A, x):
    # Maximize on all probability pairs of mean at most x.
    result = F(max(A[:x+1]))
    for i in range(min(x, len(A))):
        for j in range(x+1, len(A)):
            result = max(result, F((j-x)*A[i]+(x-i)*A[j], j-i))
    return result


def exact_pairs(row, x):
    # Forbid slack and use actual sums including one or more complete turns.
    P = len(row)
    sums = [0]*P
    vals = [0]
    for n in range(x+P):
        sums = [v+row[(j+n) % P] for j, v in enumerate(sums)]
        vals.append(max(sums))
    return max([F(vals[x])]+[F((j-x)*vals[i]+(x-i)*vals[j], j-i)
                             for i in range(x) for j in range(x+1, len(vals))])


def periodic():
    total = 0
    for P in range(2, 7):
        for mask in product([0, 1], repeat=P):
            row = tuple(P*v-sum(mask) for v in mask)
            A = maxima(row)
            assert max(A) == max(maxima(tuple(-v for v in row)))
            for x in range(1, 2*P+3):
                actual = exact_pairs(row, x)
                assert actual == chords(A, x)
                if x >= P-1:
                    assert actual == max(A)
                total += 1
    return total


def sieve_row(P):
    return [int(gcd(i, P) == 1) for i in range(P)]


def weighted(p, w):
    return [sum(c*p[(a+i) % len(p)] for i, c in enumerate(w)) for a in range(len(p))]


def layers():
    total = 0
    for P in [6, 30]:
        row = sieve_row(P)
        phi = sum(row)
        f = tuple(P*j-phi for j in row)
        A = [maxima(f), maxima(tuple(-v for v in f))]
        bounds = [None]
        for x in range(1, 8):
            bounds.append([chords(v, x)/(phi*x) for v in A])
        for w in product(range(3), repeat=7):
            W = sum(w)
            if not W:
                continue
            b = w[0]+sum(max(0, v-u) for u, v in zip(w, w[1:]))
            x = W//b
            d = [P*k-phi*W for k in weighted(row, w)]
            assert F(max(d), W*phi) <= bounds[x][0]
            assert F(-min(d), W*phi) <= bounds[x][1]
            assert x*sum(j*j for j in d) <= W*W*phi*P*P
            total += 1
    return total


def flat_envelopes():
    n = 0
    for P in (2, 6, 30, 210):
        row = sieve_row(P)
        phi = sum(row)
        f = tuple(P*v-phi for v in row)
        A, B = maxima(f), maxima(tuple(-v for v in f))
        W = [max(r, s) for r, s in zip(A, B)]
        for x in ([1, 2, 9, 63, 135, 205, 209, 210, 840] if P > 30 else range(1, 2*P+1)):
            X = min(x, P-1)
            value = max(chords(A, x), chords(B, x))/x
            lower = F(W[X], x)
            upper = F(max(W[:X+1]), x)+max([F(W[i], i) for i in range(X+1, P)]+[0])
            assert lower <= value <= upper
            n += 1
        if P == 30:
            assert chords(A, 6)/(6*phi) == F(7, 8)
            assert chords(B, 6)/(6*phi) == F(27, 32)
            assert max(A) == max(B) == 48 and F(max(A), 30*phi) == F(1, 5)
            assert sum(row[11:20]) == 4 and sum(row[11:14]) == 2
    return n


def variance(row, w):
    mean = F(sum(row), len(row))
    values = weighted(row, w)
    return sum((F(v, sum(w))-mean)**2 for v in values)/len(values)


def clipping():
    rows = 0
    for M in range(2, 21):
        for t in range(M+1):
            for d in range(M):
                rates = [F(t-r, M-d) for r in range(d+1)
                         if r <= t and d-r <= M-t]
                assert min(rates) == max(0, F(t-d, M-d))
                assert max(rates) == min(1, F(t, M-d))
                for rho in [F(1, 2), F(4, 15)]:
                    a = max(0, (rho*M-d)/(M-d))
                    b = min(1, rho*M/(M-d))
                    C = max(1-a/rho, b/rho-1)
                    assert max(abs(v/rho-1) for v in rates) <= C+abs(t/rho-M)/(M-d)
                rows += 1
    assert F(1)-F(5, 27)/F(4, 15) == F(11, 36)
    return rows


if __name__ == '__main__':
    p = sieve_row(30)
    assert variance(p, [2]*3+[1]*6) == F(17, 1800)
    assert variance(p, [1]*6) == F(1, 150)
    print(f'PASS CH24 C | {periodic()} periodic optima, {layers()} weighted profiles, '
          f'{flat_envelopes()} flat comparisons, {clipping()} deletion ranges')
