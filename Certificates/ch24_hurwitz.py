"""Outward rational calculations for (49)–(56). No numerical solver is used."""
from fractions import Fraction as F
from collections import defaultdict
from math import isqrt

B = 2**31
D = 10**26
M = 243
S = F(42530, 10**6)


# Test functions on residues 0 through 80, in thousandths.

LOW_A = [
    404, 807, 781, 334, 463, 93, 389, 679, -336,
    410, 782, 614, 361, 599, 176, 390, 608, 528,
    393, 734, 673, 326, 721, 150, 383, 652, 673,
    410, 798, 723, 375, 547, 57, 389, 680, -159,
    398, 778, 579, 372, 725, 179, 383, 634, 740,
    392, 750, 442, 344, 625, 164, 376, 620, -577,
    407, 781, 761, 302, 519, 98, 381, 690, -163,
    406, 691, 534, 378, 359, 168, 388, 630, 601,
    413, 727, 668, 336, 692, 155, 380, 650, 571,
]

HIGH_C = [
    226, -446, -165, 426, 327, 1098, 335, -286, 1859,
    263, -21, -61, 315, 346, 862, 270, -146, 304,
    261, -358, 935, 406, -122, 829, 307, -13, 613,
    266, -353, -166, 564, 143, 1011, 311, -288, 1709,
    308, -348, 89, 350, 1075, 784, 276, -157, 133,
    253, -482, 614, 376, -120, 881, 305, -128, 3012,
    228, -503, -125, 521, 328, 920, 298, -322, 1652,
    333, -142, 107, 312, 872, 855, 277, -180, 702,
    231, -363, 193, 407, 57, 874, 298, -189, 1368,
]

MASS = [
    2227, 6820, 10497, 3833, 8013, 6788, 2185, 4765, 9508,
    2657, 11007, 8720, 2635, 14461, 5482, 1835, 4593, 14924,
    1866, 5337, 21332, 2506, 9681, 4247, 1714, 6620, 24710,
    2378, 7538, 9410, 4812, 8004, 5268, 1855, 5080, 7890,
    2462, 8170, 9156, 3522, 19117, 4811, 1835, 5238, 16030,
    1915, 5132, 13938, 2502, 8761, 4532, 1894, 5051, 13650,
    1998, 5731, 13950, 3467, 8738, 5520, 1885, 4735, 8799,
    3107, 7792, 8707, 2828, 12719, 4759, 1861, 4764, 23175,
    1872, 5137, 15035, 2630, 12979, 4234, 1795, 5194, 22726,
]


def pow98(x):
    p,q = x.numerator**9,x.denominator**9
    k = isqrt(isqrt(isqrt(p*D**8//q)))
    assert k**8*q <= p*D**8 < (k+1)**8*q
    return F(k,D), F(k+1,D)


a,c,rho,f,small = [pow98(x) for x in (F(3,2),F(3,4),F(1,4),1+F(1,3*B),F(6148,6147))]
lam = 1-rho[1]
H = F(12516,10000)


def ambient():
    # Integral remainder for a step 18 series with 4096 terms.
    bounds = []
    for z in [16,10,4]:
        P = z+18*4096
        t = sum(pow98(F(1,k))[0] for k in range(z,P,18))
        bounds.append((t+F(4*P,9)*pow98(F(1,P))[0],
                       t+F(4096,D)+(1+F(4*P,9))*pow98(F(1,P))[1]))
    L = sum(lo for lo,hi in bounds)
    U = sum(hi for lo,hi in bounds)
    assert H < L < U < F(12517,10000)
    p = [(lo/U,hi/L) for lo,hi in bounds]
    assert p[0][1] < F(27211,100000) and p[2][1] < F(42337,100000)
    tl = lam-a[1]*p[0][1]-c[1]*p[2][1]
    th = 1-rho[0]-a[0]*p[0][0]-c[0]*p[2][0]
    assert F(5408,100000) < tl <= th < F(541,10000)
    eta = F(14,10**11)
    assert (1-rho[0])*(1-1/f[1]) < eta
    assert eta/(tl-eta) < F(26,10**10)
    assert 1-rho[0] < F(79,100) and lam > F(7897,10000)
    assert a[1] < F(1578,1000) and a[0] > 2*c[1] and c[0] > F(723,1000)
    assert tl-eta-F(34,1000)*a[1] > (1-rho[0])/2000
    assert f[1]**10*(F(999197,10**6)/small[0]**10+F(26,10**4)) < F(99998,10**5)


def cap():
    # Seed parity words, with odd count c and running record 2^j/3^h.
    state = {(2,2,1):1,(2,0,0):1,(3,0,0):1}
    for t in range(4,24):
        nxt = defaultdict(int)
        for (u,j,h),v in state.items():
            for e in [u,u+1]:
                pair = (t,e) if 2**t*3**h > 2**j*3**e else (j,h)
                nxt[(e,*pair)] += v
        state = nxt
    assert sum(state.values()) == 3*2**20
    b = F(0)
    for (u,j,h),v in state.items():
        T = F((B-8)*2**j,3**h)
        b += v*pow98(1/(3*T))[1]*(1+8*T/(M*2**23))
    assert b < S/M
    return len(state)


def dual(h):
    assert len(h) == 81 and max(map(abs,h)) <= 25000
    tail = rho[1]**20 * a[1] * f[1] * 25/lam
    costs = []
    for i in range(M):
        score = -F(h[i%81],1000)+tail
        if h == LOW_A:
            z,d = F(27711,100000),(2-i)%3
        if h == HIGH_C:
            z,d = F(42337+390,100000),(1-i)%3
        if h == MASS:
            score += 1
        else:
            score += z-rho[0]**d/(1+rho[1]+rho[1]**2)
        j = i
        for t in range(20):
            if j%3:
                u = int(j%3==2)
                x = ((2 if u else 4)*j-1)//3
                v = F(h[x%81],1000)
                k = int(v>=0)
                score += rho[k]**t * (a if u else c)[k] * (f[1] if k else 1) * v
            j = (4*j+1)%M
        costs.append(score)
    return costs


def proof():
    ambient()
    n = cap()
    low, high, mass = [dual(h) for h in [LOW_A,HIGH_C,MASS]]
    assert max(low) < -F(6,10000)
    def bound(values):
        return S*sum(max(0,x) for x in values)/(M*lam*H)
    assert bound(high) < F(389,100000)
    assert bound(mass) < F(347,10000)
    assert F(541,10000)*F(35,965) < F(2,1000)
    assert F(2,1000)/c[0] < F(39,10000)
    print(f'PASS CH24 G | 12288 ambient terms, {n} parity states, {3*2**20} seed records, '
          '729 dual inequalities and 2 contraction thresholds')


if __name__ == '__main__':
    proof()
