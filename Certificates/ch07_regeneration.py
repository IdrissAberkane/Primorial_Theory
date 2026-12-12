"""Finite hereditary regeneration. All comparisons use integers or fractions.

Carrier Haar is resolved either by the stopping leaf or by the requested
low digits. Incidences carry Jacobian weights, including on root loops.
"""
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd, lcm

ACV = (("A", 2, 0, 3, "0"), ("C", 4, 1, 3, "10"), ("V", 4, 1, 1, "11"))
# Expansive examples on the two coprime input clocks 3 and 5, and
# on the input clock 2 with a ternary carrier.
MIX = tuple((format(j, 'x'), 16, -d*j % 16, d, "") for j in range(16)
            for d in [3 if j < 8 else 5 if j < 15 else 1])
TERNARY = (("X", 3, 0, 2, ""), ("Y", 3, 1, 2, ""), ("Z", 3, 1, 1, ""))


def family(letters, target):
    """Read the actual inverse branches until the carrier target divides M."""
    def decode(M, d, D, code, word):
        if M >= target:
            beta = (-d * pow(D, -1, M)) % M
            alpha = (d * pow(M, -1, D)) % D
            yield M, d, D, alpha, beta, code, word
        else:
            for tag, b, delta, denom, digits in letters:
                yield from decode(M*b, M*delta+denom*d, D*denom, code+digits, tag+word)
    return list(decode(1, 0, 1, "", ""))


def check_leaves(letters, base, m, stats):
    target = base**m
    rows = family(letters, target)
    B = max(w[0] for w in rows)
    bcover = [0]*B
    labels = {}
    H = 0
    bytag = {w[0]: w[1:4] for w in letters}
    for M, d, D, alpha, beta, code, word in rows:
        assert M % target == 0 and B % M == 0 and gcd(M, D) == 1
        H += D*(B//M)
        for k in range(beta, B, M):
            bcover[k] += 1
        for u in (alpha+D, alpha+2*D):
            y = u
            for tag in word:
                b, delta, denom = bytag[tag]
                y, r = divmod(y*b-delta, denom)
                assert not r and y >= 1
            assert D*y == M*u-d and y % M == beta
        if letters == ACV:
            prefix = code[:m]
            assert m <= len(code) <= m+1 and 2**len(code) == M
            assert labels.setdefault(beta % target, prefix) == prefix
            assert 3**code.count("0") == D
            assert 3**prefix.count("0") <= D <= 3**(1+prefix.count("0"))
    assert set(bcover) == {1}
    if letters == ACV:
        assert len(set(labels.values())) == 2**m
        assert Counter(s.count("0") for s in labels.values()) == {
            k: comb(m, k) for k in range(m+1)}
        assert 5*H*2**m == B*(6*4**m-(-1)**m)
        stats['ACV labels'] += len(labels)
    stats['stopping leaves'] += len(rows)
    return target, B, rows


def tv_numerator(actual, ideal, K, W):
    """TV in units of 1/(K W) by two independent representations."""
    err = sum(abs(K*a - W*p) for a, p in zip(actual, ideal))
    value = K*W - sum(min(K*a, W*p) for a, p in zip(actual, ideal))
    assert 2*value == err
    return value


def windows(letters, base, m, Qs, stats):
    target, B, rows = check_leaves(letters, base, m, stats)
    K0 = lcm(*(w[2] for w in rows))
    for Q in Qs:
        assert gcd(base, Q) == 1
        K = Q*B
        fine = [B//M for M, *_ in rows for _ in range(Q)]
        coarse = [B//target]*(Q*target)
        assert sum(fine) == sum(coarse) == K
        # A cell is low or high according to its m-bit auxiliary prefix.
        low = [False]*target
        prep = []
        for M, d, D, alpha, beta, code, word in rows:
            p = B//M
            k = (Q+1)//2
            peak = p*k*(D*(Q+1-k)-1)
            prep.append((M, d, D, alpha, beta % target, p, peak, code, word))
        for L in sorted({1, 2, 5, 11, 21, 32, Q*K0, max(1, Q*K0-1)}):
            # One full denominator period suffices for all branch counts h.
            # The projected histograms also depend on the residual phases.
            expected = 0
            low_err = F(0)
            high_occ = F(0)
            limit = 0
            total_j = 0
            for M, d, D, alpha, beta, p, peak, code, word in prep:
                t = L % (D*Q)
                expected += F(p*t*(D*Q-t), D)
                limit += peak
                total_j += Q*p*D
                if letters == ACV:
                    low[beta] = Q*3**code[:m].count("0") <= L
                    if low[beta]:
                        low_err += F(2*p*t*(D*Q-t), D*L*K)
                    else:
                        high_occ += F(2*Q*p, K) * F(L, Q*D)
            mass_low = F(sum(low), target)
            cumulative_u = cumulative_v = 0
            tv_total = tv_fine = overlap_factor = F(0)
            for start in range(1, K0+1):
                measured, projected = [], [0]*len(coarse)
                U = V = 0
                for M, d, D, alpha, beta, p, peak, code, word in prep:
                    first = start + (alpha-start) % D
                    N = max(0, 1+(start+L-1-first)//D)
                    y0 = (M*first-d)//D
                    n, t = divmod(L, D*Q)
                    h = N-n*Q
                    assert 0 <= h <= Q and abs(D*h-t) < D
                    ns = [n]*Q
                    for j in range(h):
                        ns[(y0+M*j) % Q] += 1
                    if L <= 11:
                        check = [0]*Q
                        for u in range(start, start+L):
                            y, r = divmod(u*M-d, D)
                            if not r:
                                check[y % Q] += 1
                        assert check == ns
                        stats['direct rows'] += 1
                    J = Q*p*D
                    u1, v1 = p*h*(D*Q-t), p*(Q-h)*t
                    assert max(u1, v1) <= peak <= Q*J
                    assert u1 == sum(max(0, J*c-p*L) for c in ns)
                    assert v1 == sum(max(0, p*L-J*c) for c in ns)
                    U += u1
                    V += v1
                    for j, c in enumerate(ns):
                        measured.append(c*J)
                        projected[beta*Q+j] += c*J
                    stats['window rows'] += 1
                W = sum(measured)
                assert W == sum(projected) == K*L+U-V and W > 0
                a = tv_numerator(measured, fine, K, W)
                b = tv_numerator(projected, coarse, K, W)
                assert b <= a and a*max(K*L, W) <= max(U,V)*K*W
                assert max(U, V) <= limit <= Q*total_j
                if Q*K0 == L:
                    assert U == V == a == b == 0 and W == K*L
                if W != L*K:
                    stats['renormalizations'] += 1
                if b < a:
                    stats['strict projections'] += 1
                cumulative_u += U
                cumulative_v += V
                tv_fine += F(a, K*W)
                tv_total += F(b, K*W)
                overlap_factor += F(K*L, max(W, K*L))
                if letters == ACV and (m, Q, L, start) == (2, 3, 5, 1):
                    print('EXACT | m=2, Q=3, start=1, L=5: W U V bound TVfine TVcoarse',
                          F(W,K), F(U,K), F(V,K), F(max(U,V),max(W,K*L)),
                          F(a,K*W), F(b,K*W))
                    print('EXACT | projected rows (units of 1/8)', [8*n//K for n in projected])
                stats['windows'] += 1
            assert cumulative_u == cumulative_v == K0*expected
            assert tv_total <= tv_fine <= F(2*K0*expected,K*L)
            if letters == ACV:
                center = K0-mass_low*overlap_factor
                assert center-K0*(low_err+high_occ) <= tv_total <= tv_fine <= center+K0*low_err
                stats['overlap averages'] += 1
            stats['start averages'] += 1


def peak_tests(stats):
    for D in range(1, 18):
        for Q in range(1, 22):
            top = 0
            for t in range(D*Q):
                for h in {t//D, (t+D-1)//D}:
                    top = max(top, h*(D*Q-t), (Q-h)*t)
                    stats['partial rows'] += 1
            assert top == (Q+1)//2*(D*(Q//2+1)-1)
            stats['sharp local peaks'] += 1


def run():
    stats = Counter()
    peak_tests(stats)
    for m in range(6):
        windows(ACV, 2, m, (1, 3, 5, 9), stats)
    for m in range(1, 4):
        windows(TERNARY, 3, m, (1, 2, 4, 5), stats)
    windows(MIX, 16, 1, (1, 3, 5, 15), stats)
    for m in range(6, 12):
        check_leaves(ACV, 2, m, stats)
    print("PASS | exact finite regeneration",dict(stats))


if __name__ == "__main__":
    run()
