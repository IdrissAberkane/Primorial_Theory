"""Finite integer checks for CH09.THM025–026. All ticks are zero-based."""
from collections import Counter
from itertools import product
from math import comb

counts = Counter()


def check(ok):
    if not ok:
        raise ArithmeticError("CH09 mirror lap check failed")


def order(x):
    check(x != 0)
    n = 0
    while x % 3 == 0:
        n += 1
        x //= 3
    return n


def wait(x, t, modulus):
    """V^t x modulo modulus, retaining the trit used by division."""
    check(t >= 0)
    return ((3*x + 1)*pow(4, t, 3*modulus) % (3*modulus) - 1)//3


def walk(word, waits, modulus):
    """Independent step-by-step legality check. Last wait follows the last X."""
    check(len(waits) == len(word)+1)
    x = 1
    modulus *= 3**len(word)
    for letter, t in zip(word, waits):
        x = wait(x, t, modulus)
        a = {"A": 2, "C": 4}[letter]
        check(a*x % 3 == 1)
        modulus //= 3
        x = (a*x-1)//3 % modulus
    return wait(x, waits[-1], modulus)


def clock(q):
    tick = {}
    x = 1
    for i in range(1, q+1):
        x = (4*x+1) % (3*q)
        check(order(x+1) == order(2*i+1) and order(x-1) == order(i))
        tick[x % q] = i % q
    check(len(tick) == q and tick[1] == 0 and tick[q-1] == q//2)
    counts["positive parent positions"] += q
    return tick


def lap(q, i, p, j, r):
    """Check both joins and return lengths and costs, without expanding q ticks."""
    a = (r-p) % q
    b = q-a
    check(0 < a < q and (p+a) % q == r and (r+b) % q == p)
    costs = (i+a-1, j+b-1)
    check(i > 0 and j > 0 and max(costs) <= q)
    return a, b, *costs


def marked(k, q, word, waits, depth, coeffs, U, scale, divisor):
    """Evaluate the polynomial and compare with the actual word one trit deeper."""
    precision = 3**(max(depth,k)+1)
    b = walk(word, waits[:-1]+(0,), precision)
    s = waits[-1]
    y = wait(b, s, precision)
    check(order(y+1) == depth)
    modulus = precision*scale
    rhs = sum(a*pow(U, e, modulus) for e, a in coeffs.items())
    check((scale*(y+1)-divisor*rhs) % modulus == 0)
    check(wait(1, (3**depth-1)//2, 3**depth) == 3**depth-1)
    return b % q, sum(waits[:-1]), s


def splice(q, tick, t, p, n, data):
    b, i, s = data
    R = (q-n)//2
    check(s < R and i+s <= R+1 and (tick[b]+s) % q == q//2)
    lengths = lap(q, t, p, i, tick[b])
    check(lengths[:2] == (R-s, q-R+s))
    return lengths


def poles(k, q, tick):
    h = q//2
    fixed = lap(q, 3, tick[113 % q], 1, tick[3 % q])
    if k <= 2:
        check(fixed[:2] == (1, q-1) and max(fixed[2:]) == max(3, q-1))
    else:
        check(fixed[0] % 9 == 1 and max(fixed[2:]) < q)
    counts["fixed pairs"] += 1
    if k < 3:
        return

    u = q//9
    U = pow(4, u, 3**(2*k))
    check(order(U-1) == k-1 and order(U*U+2*U+3) == 1)
    # (U−1)^2 (U^2+2U+3) = U^4 − 4U + 3.
    square = marked(k, q, "A", (3*u-2, u+1), 2*k-3,
                    {4: 1, 1: -4, 0: 3}, U, 9, 2)
    check(sum(square[1:]) == 4*u-1 and 3**(2*k-3) == q*q//27)
    counts["square hits"] += 1
    if k >= 5:
        u = q//81
        U = -pow(2, u, 3**(3*k))
        check(order(U-1) == k-3)
        coeffs = {80: 4, 62: -16, 29: 48, 8: -9, 6: -108, 0: 81}
        terms = [sum(a*comb(e, d) for e, a in coeffs.items()) for d in range(5)]
        check(terms == [0, 0, 0, -103752, -1461402])
        check((order(terms[3]), order(terms[4])) == (2, 5))
        waits = (9*u-2, (33*u-1)//2, (21*u+3)//2, u-2, 3*u+1)
        cube = marked(k, q, "AACA", waits, 3*k-12, coeffs, U, 243, 2)
        check(cube[1:] == (37*u-3, 3*u+1))
        counts["cube hits"] += 1
        if k == 6:
            check((tick[113], tick[cube[0]]) == (514, 336))
            check(lap(q, 3, tick[113], cube[1], tick[cube[0]]) == (551, 178, 553, 507))
            counts["cube splices"] += 1

    for j in range((k+2)//2, k):
        n = 3**(j-1)
        t = (3*n-3)//2
        precision = 3**(2*j)
        z = walk("C", (t, 0), precision)
        y = walk("A", (t+1, 0), precision)
        check(y == (2*z+1) % precision)
        W = pow(2, n, 9*precision)
        check(order(W+1) == j)
        for diff, factor in ((z-wait(1, (n-1)//2, precision), W-2),
                             (y-wait(-1, n, precision), 2*W-1)):
            check((9*diff-2*(W+1)**2*factor) % (9*precision) == 0)
            check(order(diff) == 2*j-1)
        p, r = tick[z % q], tick[y % q]
        check((p, r) == ((n-1)//2, h+n))
        a, b, left, right = lap(q, t, p, t+1, r)
        check((a,b) == ((q+n)//2, (q-n)//2))
        check((left,right) == ((q+4*n-5)//2, (q+2*n-3)//2))
        check(max(left,right) == left and (p+b) % q == h and b < a)
        check(0 <= h+1-n < b and (r+h+1-n) % q == 0)
        if j == k-1:
            check((a,b) == (5*q//9,4*q//9))
        if k == 3:
            check((p,r,a,b,left,right) == (1,16,15,12,17,15))
        counts["adjacent pairs"] += 1
        sq = splice(q, tick, t, p, n, square)
        counts["square splices"] += 1
        if k == 5 and n == 9:
            check((a,b,left,*sq[:2]) == (126,117,137,89,154))
        if k >= 7 and n == q//81:
            splice(q, tick, t, p, n, cube)
            counts["cube splices"] += 1


def mirror(word):
    return word.translate(str.maketrans("AC","CA"))


def starts(m, q, tick, limit):
    """Collect all genuine m-letter births by iterating the parent modulo 3^m q."""
    rows = {"".join(w): [] for w in product("AC", repeat=m)}
    M = 3**m
    x = 1
    for s in range(1, limit+1):
        x = (4*x+1) % (M*q)
        z, word = x, ""
        for _ in range(m):
            if z % 3 == 0:
                break
            letter = "C" if z % 3 == 1 else "A"
            word += letter
            z = ((4 if letter == "C" else 2)*z-1)//3
        else:
            rows[word].append((s, tick[z % q]))
    return rows


def examples(q, tick):
    if q == 27:
        rows = starts(2, q, tick, q)
        check(rows["AA"] == [(4,15),(13,19),(22,11)])
        check(rows["CC"] == [(9,13),(18,14),(27,21)])
        for (i,p), (j,r) in product(rows["CC"], rows["AA"]):
            d = (r-p) % q
            check(d > 0 and max(i+d-1, j+q-d-1) > q)
            counts["excluded CC and AA pairs"] += 1
    if q == 729:
        rows = starts(2, q, tick, 309)
        check((70,722) in rows["AC"] and (66,1) in rows["CA"] and (309,541) in rows["CA"])
        check(lap(q, 70, 722, 309, 541) == (548,181,617,489))


def steering(k, m, q, tick):
    M, H = 3**m, q//(3*3**m)
    edge = k == 2*m+1
    limit = q//3 if edge else q//9
    rows = starts(m, q, tick, limit+q//3)
    N, shift = limit//M, q//(3*M)
    check(N % M == 0)
    for v, ray in rows.items():
        w = mirror(v)
        sign = (-1)**v.count("A")
        D = []
        used = set()
        for a in range(N):
            s, r = ray[a]
            i, p = rows[w][a]
            s1, r1 = ray[a+shift]
            check(s == ray[0][0]+M*a and i == rows[w][0][0]+M*a)
            check(max(s,i) <= limit and s1 == s+q//3)
            slope, rem = divmod((r1-r) % q, H)
            check(rem == 0 and (slope-sign) % 3 == 0)
            D.append(slope)
            counts["daughter displacements"] += 1
            if edge:
                i, p = rows[w][0]  # At the boundary, retain the first w origin.
                if abs(slope-2*M) >= M-1-a:
                    continue
            elif not 5*M <= 3*slope <= 7*M:
                continue
            d = (r-p) % q
            if not max(1,s-1) <= d <= q+1-i:
                s, r = s1, r1
                counts["shifted laps"] += 1
            lap(q, i, p, s, r)
            # Distinct occurrences have distinct selected daughter rays.
            check((edge or i not in used) and s not in used)
            used.update((i,s))
            counts["edge laps" if edge else "selected laps"] += 1
        check(set(D[:M]) == set(range(sign % 3, 3*M, 3)))
        check(D[M:] == D[:-M])  # Every sliding window of M entries is a permutation.
        counts["complete packets"] += N//M
        if edge:
            check(len(used) >= 2)
            counts["edge words"] += 1
        else:
            expected = q//81 if m == 1 else 2*q//(81*M)
            check(len(used) == 2*expected)
            counts["ordered mirror pairs"] += 1


def main():
    for r, u, e in product((0,1), (1,4,7), (-1,1)):
        check(any((r+u*l-3*e*l*l) % 9 > abs(e+3*l) for l in (-2,-1,1)))
        counts["nine-residue tests"] += 1
    for k in range(1, 12):
        q = 3**k
        tick = clock(q)
        poles(k, q, tick)
        examples(q, tick)
        for m in range(1, (k-1)//2+1):
            if k >= 2*m+2 or (k == 2*m+1 and m >= 2):
                steering(k, m, q, tick)
    print("CH09 mirror laps, 1 <= k <= 11")
    for item in sorted(counts):
        print(f"{item}: {counts[item]}")


if __name__ == "__main__":
    main()
