"""Reproduce the synchronized arithmetic packet constructions (41)–(48)."""
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError('packet certificate failed')


def rail(x, k):
    return ((3*x + 1) * (1 << (2*k)) - 1) // 3


def walk(x, word):
    for letter in word:
        if letter == 'V':
            x = 4*x+1
        elif letter == 'C':
            if x % 3 != 1:
                return None
            x = (4*x-1)//3
        elif letter == 'A':
            if x % 3 != 2:
                return None
            x = (2*x-1)//3
        else:
            raise ValueError(letter)
    return x


def path_to(x):
    letters = []
    for _ in range(500):
        if x == 1:
            return ''.join(reversed(letters))
        if x % 4 == 3:
            x, a = (3*x+1)//2, 'A'
        elif x % 8 == 1:
            x, a = (3*x+1)//4, 'C'
        else:
            x, a = (x-1)//4, 'V'
        letters.append(a)
    raise ArithmeticError('target not verified')


def remainder_words(x, e, k):
    if e == 0 and k == 0:
        yield x, ''
    if e <= 0 or k < 0 or e < k:
        return
    for a in 'ACV':
        val = walk(x, a)
        if val is not None:
            for y, tail in remainder_words(val, e-(1 if a == 'A' else 2), k-(a != 'V')):
                yield y, a + tail


def gap_test(m):
    # Sort 2^{frac(j lambda)} at a common dyadic scale and check every gap.
    D = 2*m*3**m + 1
    vals = [3**j for j in range(1, D+1)]
    bits = vals[-1].bit_length()
    vals = sorted(x << (bits-x.bit_length()) for x in vals)
    for a, b in zip(vals, vals[1:]+[2*vals[0]]):
        check(a < b and b**m < 2*a**m)
    return D


def packet(x, q, j, c, v, nine=False):
    a, e, Q, L, b = (2563, 19, 2187, 9, 614403) if nine else (25, 10, 27, 3, 945)
    T = 3*Q*q-1
    z = x
    for _ in range(j-1):
        p = next(i for i in range(3) if rail(z, i) % 3 == 2)
        z = walk(rail(z, p), 'A')
        v -= p
    check(v >= T)
    z = rail(z, v-T)
    letter = 'C' if c else 'A'
    p = next(i for i in range(3) if walk(rail(z, i), letter) is not None)

    def lift(i, reduced=False):
        w = p + 3*i
        check(w <= T)
        if reduced:
            # Reduce before division by three in the chosen X step.
            def r(y, l, modulus):
                return (((3*y+1) * pow(4, l, 3*modulus)-1) % (3*modulus))//3
            return r(walk(r(z, w, 3*Q), letter), T-w, Q)
        return rail(walk(rail(z, w), letter), T-w)

    z0 = next(i for i in range(Q) if lift(i, True) == a % Q)
    slots = [z0 + h*Q*L for h in range(q//L)]
    out = []
    for slot in slots:
        u = lift(slot)
        check(u >= a and (u-a) % (2*Q) == 0)
        t = (u-a)//(2*Q)
        ys = [b+2*i+2**(e+1)*t for i in range(L)]
        if not nine:
            check(ys == [walk(u, w) for w in ('CVCVC', 'CVVAVA', 'VACAVV')])
        out.extend(ys)
    check(sorted(y % q for y in out) == list(range(q)) and sorted(out) == out)
    for i, y in enumerate(out):
        for l in range(i):
            z = i-l
            k = 1
            while z % 3 == 0:
                z //= 3
                k *= 3
            check((y-out[l]) % k == 0 and (y-out[l]) % (3*k) != 0)
    check(3*Q*(3*(out[-1]-out[0])-6*(L-1)) < (1 << (e+2+2*T)))
    return slots, out


def main():
    for t in range(50):
        check(walk(7+18*t, 'CVC') == 49+128*t)
        check(walk(7+18*t, 'VAVA') == 51+128*t)
    for a in (7,61,115,25,79,133,2563):
        check(walk(1, path_to(a)) == a)
    template = dict(remainder_words(2563, 19, 7))
    for i in range(11):
        y = 614403+2*i
        for t in range(6):
            check(walk(2563+2*2187*t, template[y]) == y+2**20*t)
    gaps = sum(gap_test(m) for m in range(2, 6))
    packets = suffixes = 0
    for x, q, j, c in product((5,7,17,25,31,37), (3,9,27,81), range(1,5), (0,1)):
        slots, out = packet(x, q, j, c, 2*j+81*q)
        packets += 1
        for d in range(1,5):
            if 3**d > q:
                continue
            for pattern in product('AC', repeat=d):
                word = 'V'.join(pattern)+'VV'
                ys = [y for y in (walk(r, word) for r in out) if y is not None]
                q1 = q//(3**d)
                check(sorted(y % q1 for y in ys) == list(range(q1)))
                check((3*ys[-1]+1)*(3*out[0]+1-2**d)
                      <= (3*ys[0]+1)*(3*out[-1]+1-2**d))
                suffixes += 1
    packet(5, 9, 1, 0, 2+3*2187*9, True)
    slots, out = packet(rail(1,21), 9, 1, 1, 807)
    check(slots == [26,107,188] and [y%9 for y in out] == [1,3,5,4,6,8,7,0,2])
    H = 1 << 1663
    check(all(H < 3*y+1 < 2*H for y in out))
    check(3*(out[-1]-out[0]) < 2**1462)
    ys = [y for y in (walk(r, 'A') for r in out) if y is not None]
    check([y%3 for y in ys] == [0,2,1])
    check((3*ys[-1]+1)*2**200 < (3*ys[0]+1)*(1+2**200))
    print('CH15 packets OK |', gaps, 'rotation gaps,', packets,
          'triple packets,', suffixes, 'suffixes, 11 template outputs and thin-band example')


if __name__ == '__main__':
    main()
