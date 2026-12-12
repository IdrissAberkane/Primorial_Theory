"""CH06. Exact tests of simultaneous ACV shifts and terminal Haar packets.

All arithmetic uses integers. For s=9/8 a ratio of two Hurwitz weights lies
between adjacent multiples of 2^-60 obtained by three integer square roots.
No finite test serves as a proof of an asymptotic assertion.
"""

from collections import Counter
from itertools import product
from math import comb, isqrt

COUNTS = Counter()
S = 2**60


def check(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


def vertical(x, t):
    check(t >= 0)
    return (((3*x+1) << (2*t))-1)//3


def launch(x, b):
    y, r = divmod(b*x-1, 3)
    check(r == 0 and y > 0 and y % 2 == 1, x, b)
    return y


def wait(x, b):
    # Direct search, with the modular prediction checked separately.
    t = next(j for j in range(3) if (b*vertical(x, j)-1) % 3 == 0)
    check(t == (b-x) % 3)
    return t


def evaluate(x, word, times, T):
    prev = 0
    for b, t in zip(word, times, strict=True):
        x = launch(vertical(x, t-prev), b)
        prev = t
    return vertical(x, T-prev)


def v3(n):
    check(n != 0)
    k = 0
    while n % 3 == 0:
        k += 1
        n //= 3
    return k


def scaled_weight(z, h):
    a = S**8*z**9
    b = h**9
    l = isqrt(isqrt(isqrt(a//b)))
    check(l**8*b <= a < (l+1)**8*b)
    return l, l + int(l**8*b != a)


def check_laplace(ys, padded):
    """Enclose the normalized ternary coefficient for physical weights."""
    zs = [3*y+1 for y in ys]
    z = min(zs)
    lo, hi = [0]*3, [0]*3
    for y, h in zip(ys, zs, strict=True):
        l, u = scaled_weight(z, h)
        lo[y % 3] += l
        hi[y % 3] += u
    # |a+b*xi+c*xi^2|^2 = a^2+b^2+c^2-ab-bc-ca.
    num = sum(v*v for v in hi) - sum(lo[j]*lo[j-1] for j in range(3))
    den = sum(lo)**2
    # Compare eighth powers to remove the 9/8 exponent exactly.
    check((num*len(ys)**2)**4*(2*z)**9 <= den**4*(z+max(zs))**9)
    if padded:
        # Lower bound by comparison with the unweighted product in the
        # Laplace integral. Reverse every rounding direction for this side.
        lower = sum(v*v for v in lo) - sum(hi[j]*hi[j-1] for j in range(3))
        rhs = 8*z - 9*(max(zs)-z)
        check(rhs > 0 and lower*(8*z*len(ys))**2 >= (rhs*sum(hi))**2)
    COUNTS['physical_padded_cubes' if padded else 'physical_binary_cubes'] += 1


def binary(x, d, m, padded=False):
    # Earlier seats reserve one gap for every selected displacement.
    shifts = [0]*(d-m) + [3**j for j in range(m, 0, -1)]
    T = 2*d + sum(shifts)
    check(2*(T-2*d) == 3**(m+1)-3)
    received, columns = set(), Counter()
    for word in product((2, 4), repeat=d):
        u, t, times = x, 0, []
        for b, p in zip(word, shifts, strict=True):
            s = wait(u, b)
            times.append(t+s)
            tail = p + (2-s if padded else 0)
            u = vertical(launch(vertical(u, s), b), tail)
            t += s+tail
        check(t <= T)
        base = vertical(u, T-t)
        B, corrections, jumps = 1, 0, []
        for i in reversed(range(d)):
            B *= word[i]
            p, v = shifts[i], T-times[i]
            corrections += 3**i*B*4**v
            if p:
                jump, rem = divmod(B*(4**v-4**(v-p)), 3**(d-i+1))
                check(rem == 0 and jump > 0 and jump % 3 == B % 3 != 0)
                jumps.append(jump)
        jumps.reverse()
        check(B == 2**(d+word.count(4)))
        check(3**d*(3*base+1) == B*4**T*(3*x+1)-corrections)
        ys = []
        for mask in product((0, 1), repeat=m):
            seats = [a+r*p for a, r, p in zip(times, (0,)*(d-m)+mask, shifts, strict=True)]
            y = evaluate(x, word, seats, T)
            dy = sum(r*z for r, z in zip(mask, jumps, strict=True))
            check(y == base+dy and y not in received)
            check(5**d*y >= 3**d*4**T*x)
            ys.append(y)
            received.add(y)
            columns[word.count(4)] += 1
        hist = Counter(y % 3 for y in ys)
        check(sum(hist[j]*(hist[j]-hist[(j+1) % 3]) for j in range(3)) == 1)
        if padded:
            check(t == T)
            # If log R <= E, then 1-1/R <= E, an integer comparison here.
            zmax, zmin = 3*max(ys)+1, 3*min(ys)+1
            check(43*x*48**(d-m)*(zmax-zmin) <= 16*5**(d-m)*zmax)
        if d <= 5 and m <= 3:
            check_laplace(ys, padded)
        COUNTS['padded_cubes' if padded else 'binary_cubes'] += 1
    check(len(received) == 2**(d+m))
    check(all(columns[c] == 2**m*comb(d, c) for c in range(d+1)))
    COUNTS['padded_vertices' if padded else 'binary_vertices'] += len(received)


def orientation(family):
    """Enclose the signed physical orientation on every decision face.

    Use a common ternary terminal index across all words or sum over
    the entire terminal packet. Slots before the last are padded.
    """
    base = 3*min(ys[0] for ys in family.values())+1
    d = len(next(iter(family)))
    q = len(next(iter(family.values())))
    rounded = {}
    for word, ys in family.items():
        rounded[word] = [scaled_weight(base, 3*y+1) for y in ys]
    # r=(2^(9/8)-1)/(2^(9/8)+1). Enclose 2^(9/8) before mapping.
    r = isqrt(isqrt(isqrt(2**9 * S**8)))
    check(r**8 <= 2**9 * S**8 < (r+1)**8)
    for j in range(q+1):
        parts = {}
        for word, weights in rounded.items():
            lo, hi = weights[j] if j < q else (
                sum(l for l, _ in weights), sum(h for _, h in weights))
            parts[word] = (lo, hi, 0, 0) if word.count(2) % 2 == 0 else (0, 0, lo, hi)
        # 0 denotes an unconstrained decision, 2 and 4 fix A and C.
        for i in range(d):
            for word in list(parts):
                if word[i] != 2:
                    continue
                other = word[:i]+(4,)+word[i+1:]
                combined = word[:i]+(0,)+word[i+1:]
                parts[combined] = tuple(a+b for a, b in zip(parts[word], parts[other]))
        check(len(parts) == 3**d)
        for word, (pl, ph, nl, nh) in parts.items():
            f = word.count(0)
            if (word.count(2)+f) % 2:
                pl, ph, nl, nh = nl, nh, pl, ph
            check(pl > nh)
            # Absolute bias lies between (83/138)r^f and (340/253)r^f.
            check(138*(pl-nh)*(r+1+S)**f >= 83*(ph+nh)*(r+1-S)**f)
            check(253*(ph-nl)*(r+S)**f <= 340*(pl+nl)*(r-S)**f)
            COUNTS['orientation_faces'] += 1


def terminal(x, d, k):
    q = 3**k
    e = 3*(q-1)
    T = 2*d+e
    family = {}
    received, columns = set(), Counter()
    for word in product((2, 4), repeat=d):
        # The first d-1 ordinary Pascal blocks use two V letters apiece.
        u, times = x, []
        for i, b in enumerate(word[:-1]):
            s = wait(u, b)
            times.append(2*i+s)
            u = vertical(launch(vertical(u, s), b), 2-s)
            check(3**(i+1)*(29*u-1) >= 32**(i+1)*(29*x-1))
        b = word[-1]
        s = wait(u, b)
        ys = []
        for j in range(q):
            t = 2*(d-1)+s+3*j
            y = evaluate(x, word, times+[t], T)
            check(y not in received)
            received.add(y)
            columns[word.count(4), y % q] += 1
            check(5**d*y >= 48**d*4**e*x)
            check(3**d*29*y >= 4**e*32**d*(29*x-1))
            for i, z in enumerate(ys):
                check(v3(y-z) == v3(j-i))
                COUNTS['terminal_pairs'] += 1
            ys.append(y)
        check(sorted(y % q for y in ys) == list(range(q)))
        zmin, zmax = 3*ys[0]+1, 3*ys[-1]+1
        check(3*(zmax-zmin) == b*4**(2-s)*(4**e-1))
        check(9*x*48**d*(zmax-zmin) <= 64*5**d*zmin)
        check(9*(29*x-1)*32**d*(zmax-zmin) <= 64*29*3**d*zmin)
        if d >= 2 and k >= 1:
            check(40*9*(zmax-zmin) < 8*zmin)
            COUNTS['threshold_packets'] += 1
        family[word] = ys
        COUNTS['terminal_packets'] += 1
    if k <= 2:
        orientation(family)
    check(len(received) == 2**d*q)
    check(all(columns[c, r] == comb(d, c) for c in range(d+1) for r in range(q)))
    COUNTS['terminal_vertices'] += len(received)


def exceptions():
    # The two signed moves from (0,11) are individually possible. Their
    # simultaneous result (9,8) violates chronological order.
    pair = (2, 2)
    ys = [evaluate(5, pair, seats, 11) for seats in [(0, 11), (9, 11), (0, 8)]]
    check(len(set(ys)) == 3 and 9 > 8)
    # A shift by 9 at the final A is legal but has no effect mod 3.
    a, b = [evaluate(5, (2,), [t], 9) for t in (0, 9)]
    check(a != b and v3(b-a) == 1)
    check(vertical(1, 1) == 5)
    print('EXACT | signed moves', ys, 'nonprimitive switch', a, b)


if __name__ == '__main__':
    exceptions()
    for root in (5, 7, 9):
        for depth in range(1, 7):
            for m in range(depth+1):
                binary(root, depth, m)
                binary(root, depth, m, padded=True)
            for k in range(5):
                terminal(root, depth, k)
    print('PASS | exact Chapter 6 exchange and terminal tests', dict(COUNTS))
