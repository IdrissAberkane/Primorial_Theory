"""Exact cell and reconstruction certificates for the Fano plane.
The signed combinations are checked directly. No LP solver is needed.
"""
from itertools import permutations
from math import comb

POINTS = [1 << i for i in range(7)]
LINES = [7, 25, 97, 42, 82, 76, 52]  # 123 145 167 246 257 347 356
GROUND = POINTS + LINES + [127]


def tests(t):
    # A cell containing address zero can be complemented for a zero-total table.
    readings = set()
    for axes in range(128):
        if axes.bit_count() > t:
            continue
        for site in GROUND + [0]:
            r = site & axes
            mask = sum(1 << j for j, u in enumerate(GROUND)
                       if ((u & axes) == r) != (r == 0))
            if mask:
                readings.add(mask)
    return readings


def examples():
    # Compute every cell, including the empty answers and the two signs.
    for a, p, h, z, mass, claimed in [
        (8, -2, 1, -1, 15, [0, 0, 0, 1, 3, 4, 6, 8]),
        (21, -7, 5, -7, 56, [0, 1, 4, 7, 7, 7, 14, 21]),
        (-35, 14, -12, 21, 119, [0, 1, 11, 21, 21, 21, 21, 35]),
        (-2, 1, -1, 2, 9, [0, 0, 1, 2, 2, 2, 2, 2])
    ]:
        signed = dict(zip([0]+GROUND, [a]+[p]*7+[h]*7+[z]))
        assert sum(signed.values()) == 0
        assert sum(abs(x) for x in signed.values()) == 2*mass
        peaks = [0]*8
        cells = 0
        for axes in range(128):
            k = axes.bit_count()
            row = {t: 0 for t in range(128) if t & axes == t}
            for site, b in signed.items():
                row[site & axes] += b
            cells += len(row)
            peaks[k] = max(peaks[k], max(map(abs, row.values())))
            if mass == 15 and axes in (7, 11):
                assert set(row.values()) == ({0} if axes == 7 else {-1, 1})
            if mass == 56 and axes == 120:
                assert row[0] == 5 and row[8] == -7
                assert sum(map(abs, row.values())) == 70
        assert peaks == claimed and cells == 3**7
        print("PLANE", mass, peaks, cells)


def symmetries():
    out = set()
    for a, b, c in permutations(range(1, 8), 3):
        if a ^ b == c:
            continue
        images = [a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c]
        perm = tuple(GROUND.index(sum(1 << (images[j]-1) for j in range(7)
                                     if u >> j & 1)) for u in GROUND)
        assert sorted(perm) == list(range(15))
        out.add(perm)
    assert len(out) == 168
    return out


def prove(t, exceptions, num, den, steps, count):
    obs = tests(t)
    assert len(obs) == (190 if t == 6 else 191)
    covered = frontier = {0}
    assert steps*den <= num
    for _ in range(steps):
        new = {m ^ c for m in frontier for c in obs if m & c in (0, m, c)}
        frontier = new - covered
        covered = covered | frontier
    assert len(covered) == count
    group = symmetries()
    for m, d, terms in exceptions:
        assert d > 0 and m not in covered and all(c in obs for c, _ in terms)
        assert den*sum(abs(a) for _, a in terms) <= num*d
        for j in range(15):
            assert d*((m >> j) & 1) == sum(a*((c >> j) & 1) for c, a in terms)
        for perm in group:
            covered.add(sum(1 << v for j, v in enumerate(perm) if m >> j & 1))
    assert covered == set(range(1 << 15))
    print("PLANE", t, len(obs), count, len(exceptions), len(covered))


def dimensions():
    # Check the two rank sums, theta relation and all slacks of the model.
    for q in (2, 3, 5, 11, 101):
        row = [1]
        for m in range(1, 16):
            row = [1]+[row[i]+q**(m-i)*row[i-1] for i in range(1, m)]+[1]
            assert sum(a*(-1)**i*q**comb(i, 2) for i, a in enumerate(row)) == 0
            for j in range(m):
                for r in range(j+1):
                    assert (j*(m-j)+r*(j-r)+comb(j-r, 2)
                            == comb(m, 2)-comb(m-j, 2)-comb(r, 2))
            if m < 3:
                continue
            t = max(2*m-1, sum(row).bit_length()-1)
            B = comb(t-1, m-1)
            d = B + (m % 2 == 0)
            f = d - 2*(m % 2 == 0)
            assert -f + 2*B == d and abs(f + 2*(-1)**m) <= d
            assert all(2*comb(t-r-1, m-r-1) <= d for r in range(1, m))
    for t in range(5, 401):
        q = 16*t**6
        B = comb(t-1, 2)
        assert 4*t**3 >= 6*B and 4*t**3*(t-1) >= 12*B**2
        assert 16*t+2 <= 21*(t-1) and q >= 22*B
        assert q**3 > (2*(q**2+q+1)+1)*B
    print("PLANE inversion and finite parameter checks passed")


# Each certificate uses (target mask, denominator, (observable, coefficient) pairs).
CHECKS6 = (
   (127, 6, ((32647, -5), (32665, -3), (32682, -3), (32692, -3), (32703, 8), (32735, 2), (32751, 2), (32759, 2))),
   (16447, 2, ((16384, 2), (32647, -1), (32665, -1), (32682, -1), (32692, -1), (32703, 4))),
   (16511, 3, ((16384, 3), (32647, -2), (32665, -2), (32682, -2), (32692, -1), (32703, 4), (32735, 1), (32751, 1), (32763, 1))),
   (16639, 3, ((16384, 3), (32568, -3), (32647, -3), (32665, -1), (32703, 4), (32735, 1), (32763, 1), (32765, 1))),
   (16895, 1, ((16384, 1), (32352, -1), (32647, -1), (32751, 1), (32759, 1))),
   (17407, 6, ((16384, 6), (31878, -3), (32024, -3), (32352, -3), (32722, -2), (32735, 2), (32759, 2), (32763, 2), (32766, 5))),
   (17919, 1, ((16384, 1), (31637, -1), (32352, -1), (32759, 1), (32765, 1))),
)
# 6 32696
CHECKS7 = (
   (127, 4, ((32647, -1), (32665, -1), (32682, -1), (32692, -1), (32716, -1), (32722, -1), (32737, -1), (32767, 7))),
   (16256, 4, ((16384, -4), (32647, 1), (32665, 1), (32682, 1), (32692, 1), (32716, 1), (32722, 1), (32737, 1), (32767, -3))),
   (16447, 2, ((16384, 2), (32716, -1), (32722, -1), (32737, -1), (32767, 3))),
   (16511, 4, ((16384, 4), (32647, -1), (32665, -1), (32682, -1), (32692, -1), (32716, -1), (32722, -1), (32737, -1), (32767, 7))),
   (16575, 2, ((16512, 2), (32716, -1), (32722, -1), (32737, -1), (32767, 3))),
   (16635, 2, ((16512, 2), (32647, -1), (32692, -1), (32716, -1), (32767, 3))),
   (16639, 4, ((16384, 4), (32568, -1), (32600, -1), (32616, -1), (32624, -1), (32647, -3), (32767, 7))),
   (16875, 6, ((385, 1), (16512, 2), (16640, 4), (32352, -1), (32600, -2), (32647, -3), (32665, -1), (32692, -2), (32751, 4), (32763, 4), (32767, 1))),
   (16879, 8, ((16512, 6), (16640, 2), (32352, -2), (32422, -2), (32454, -2), (32665, -5), (32692, -1), (32722, -1), (32751, 6), (32767, 7))),
   (16894, 2, ((16512, 1), (16640, 1), (32352, -1), (32647, -1), (32665, -1), (32766, 1), (32767, 2))),
   (16895, 3, ((16384, 1), (16512, 2), (32352, -1), (32422, -1), (32454, -1), (32665, -2), (32767, 5))),
   (17406, 2, ((16384, 2), (31878, -1), (32024, -1), (32352, -1), (32766, 3))),
   (17407, 2, ((3074, -1), (6208, -1), (9248, -1), (12292, -1), (32665, -1), (32767, 3))),
   (17908, 4, ((8736, -1), (10256, -1), (12292, -1), (16512, 1), (16640, 1), (17408, 1), (23104, -2), (32647, -1), (32665, -1), (32682, -1), (32757, 2), (32758, 2), (32764, 2))),
   (17909, 4, ((8736, -1), (10256, -1), (12292, -1), (16512, 1), (16640, 1), (17408, 1), (23104, -2), (32647, -1), (32665, -1), (32682, -1), (32757, 2), (32759, 2), (32765, 2))),
   (17911, 4, ((8736, -1), (10256, -1), (12292, -1), (16512, 1), (16640, 1), (17408, 1), (23104, -2), (32647, -1), (32665, -1), (32682, -1), (32759, 4), (32767, 2))),
   (17919, 4, ((8736, -1), (10256, -1), (12292, -1), (16512, 1), (16640, 1), (17408, 1), (23104, -2), (32647, -1), (32665, -1), (32682, -1), (32767, 6))),
)
# 7 32254


if __name__ == "__main__":
    examples()
    prove(6, CHECKS6, 17, 3, 5, 32696)
    prove(7, CHECKS7, 9, 2, 4, 32254)
    dimensions()
