"""Directed integer certificates for the cap-k early sieve.
No numerical quadrature on floating-point data is used.
"""
from fractions import Fraction as F
from math import comb, factorial


def ceildiv(n, d):
    return -(-n // d)


def constant():
    n = 512
    log2lo = sum(F(2, j * 3**j) for j in range(1, 16, 2))
    gamhi = sum(F(1, j) for j in range(1, n+1)) - 9*log2lo - F(1, 2*(n+1))
    assert 0 < gamhi < F(57722, 100000)
    assert sum((-F(57722, 100000))**j / factorial(j)
               for j in range(10)) > F(56145, 100000)
    return F(56145, 100000)


# The integer stored for a real number x bounds S*x in the indicated direction.
S = 10**32


def lower_cdf(k, N):
    # t=(m+x)/2, 0 <= x <= 1. Directed differential residual for a
    # polynomial approximation to a lower multiple of the distribution.
    c = constant()**k / (factorial(k)*2**k)
    scale = 10**60 * c.denominator
    d = 110
    pol, err, lo = [], [], []
    for m in range(2*(k+3)):
        if m < 2:
            a = [c.numerator*10**60*comb(k,j)*m**(k-j)
                 for j in range(k+1)] + [0]*(d-k)
            er = 0
        else:
            b = pol[-2]
            a = [sum(pol[-1])]
            for j in range(d):
                a.append(((k-j)*a[j]-k*b[j])//(m*(j+1)))
            defect = sum(abs((j-k)*a[j]+k*b[j]+(m*(j+1)*a[j+1] if j<d else 0))
                         for j in range(d+1))
            er = ceildiv((m+1)**k*(m*err[-1]+k*err[-2]+defect), m**(k+1))
        assert er*10**14 < scale
        pol.append(a)
        err.append(er)
        for i in range(N):
            v = a[-1]
            for coeff in a[-2::-1]:
                v = coeff + i*v//N
            lo.append(max(lo[-1] if lo else 0, (v-er)*S//scale))
    return lo


def certificate(k, N, iterations):
    B = 16*k+14
    n = B*N
    # For s >= 5k+1 the first upper excess is <= 2^(5k+1-s).
    # At B and beyond both envelopes are bounded by that exponential.
    # Integrating from B costs at most B^k * 2^(5k+1-B), before division.
    tail = ceildiv(S * n**k, 2**(B-5*k-1))
    Fk = lower_cdf(k, N)
    U = [None]*(3*N)
    for i in range(3*N, n+1):
        p = Fk[min(i,len(Fk)-1)]
        assert 0 < p <= S
        u = ceildiv(S*S,p)-S
        if i >= (5*k+1)*N:
            u = min(u, ceildiv(S, 2**(i//N-5*k-1)))
        U.append(u)
    L = [S]*(n+1)
    powers = [i**k for i in range(n+2)]
    def update(dst, src, start):
        total = tail
        for i in range(n, start*N-1, -1):
            if i < n:
                total += (powers[i+1]-powers[i])*src[i-N]
            dst[i] = min(dst[i], ceildiv(total, powers[i]))
    for j in range(iterations):
        update(L, U, 4)
        update(U, L, 5)
    update(L, U, 4)
    return L,U

# s, lower and upper percentages in thousandths. Units of s are .01.
CASES = {
    2: (6000, 28, [(427,3,1680),(430,37,1664),(450,239,1571),(452,257,1562),
                  (486,502,1436),(500,578,1393),(600,884,1114),(611,901,1096),
                  (700,979,1021),(800,997,1003)]),
    3: (200, 40, [(665,3,1574),(696,250,1500),(740,500,1400),(900,900,1100)]),
    4: (200, 56, [(909,3,1487),(945,250,1410),(993,500,1310),(1175,900,1110)]),
    5: (200, 66, [(1155,3,1419),(1195,250,1350),(1250,500,1270),(1450,900,1100)]),
    6: (200, 80, [(1403,3,1363),(1446,250,1300),(1510,500,1230),(1730,900,1080)]),
}


# Finer cap-two rows use exact exponents s and thresholds in millionths.
# A pair is tested against the directed integer allowances before taking
# the limiting statement back to all sufficiently long intervals.
FINE = [
    (F(64,15),18,1681000),
    (F(4267,1000),411,1681000),
    (F(1707,400),1001,1681000),
    (F(1067,250),1590,1681000),
    (F(8539,2000),3356,1680000),
    (F(427,100),3944,1680000),
]


def verify():
    for k,(N,rounds,targets) in CASES.items():
        L,U=certificate(k,N,rounds)
        for s,lo,hi in targets:
            assert s*N%100==0
            j = s*N//100
            assert (S-L[j])*1000 > lo*S, (k,s,lo)
            assert (S+U[j])*1000 < hi*S, (k,s,hi)
        print("PAIR", k, len(targets), "two-sided rational enclosures")
        if k==2:
            for s,lo,hi in FINE:
                assert (s*N).denominator==1
                j=int(s*N)
                assert (S-L[j])*10**6 > lo*S and (S+U[j])*10**6 < hi*S
                print("FINE |",s,"at index",j,"strict bounds in millionths",lo,hi)
            assert F(10000,2343)>F(1067,250)


if __name__ == '__main__':
    verify()
