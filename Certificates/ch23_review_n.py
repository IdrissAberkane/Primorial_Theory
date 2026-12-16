"""Independent finite checks for Chapter 23 N. All comparisons are exact."""


def check_mersenne():
    from collections import Counter
    from fractions import Fraction as F
    from itertools import combinations, product
    from math import gcd, isqrt, lcm, prod

    def check(ok, label):
        if not ok:
            raise ArithmeticError(label)

    def m(q):
        return 2**q - 1

    def primes(p):
        return [q for q in range(2, p) if all(q % r for r in range(2, isqrt(q)+1))]

    def variation(counts, size):
        total = sum(counts.values())
        return 1 - sum(min(F(c, total), F(1, size)) for c in counts.values())

    # CH23.THM024. Biased and incomplete image laws at P=6 and W=21.
    for weights in product(range(3), repeat=6):
        if not any(weights):
            continue
        mu = {m(a) % 21: c for a, c in enumerate(weights)}
        check(len(mu) == 6 and variation(mu, 21) == 1-F(6, 21)+sum(
            max(0, F(1, 21)-F(c, sum(weights))) for c in weights), '136a')

    # CH23.THM025. Multiplicative periods and the first repeated digit.
    for P, W, depth in [(2, 3, 5), (6, 21, 3), (30, 651, 1)]:
        for j in range(depth + 1):
            modulus = W**(j+1)
            target = lcm(P, W**j)
            x = 1
            for n in range(1, target + 1):
                x = (2*x) % modulus
                if x == 1:
                    break
            check(n == target and x == 1, '138')
        for a in range(min(P, 4)):
            g = gcd(P, W)
            counts = Counter((pow(2, a+P*t, W*W)-2**a)//W % W for t in range(W))
            check(counts == {i: g for i in range(0, W, g)}, 'first overlap')

    # CH23.PROP015. Find the first positive Fibonacci hit by recurrence.
    fib = [0, 1]
    for _ in range(36):
        fib.append(sum(fib[-2:]))
    for index in (3, 9, 15):
        D = fib[index]
        c = (fib[2*index] & -fib[2*index]).bit_length()-1
        for j in range(1, 8 if index == 3 else 3 if index == 9 else 2):
            modulus = D**(j+1)
            expected = index*(D//2)**j*2**(1+max(0, j+1-c))
            x, y = 0, 1
            for n in range(1, expected+1):
                x, y = y, (x+y) % modulus
                if not x:
                    break
            check(n == expected and not x, '140a')

    # CH23.THM026, CH23.COR017, CH23.THM028. Enumerate without inverses first.
    for p in (11, 13, 17, 19, 23):
        N, h = m(p), 2*p
        T, K = (N-1)//h, (isqrt(N)-1)//h
        for size in range(4):
            for face in combinations(primes(p), size):
                D = prod(map(m, face))
                R = D//gcd(D, h)
                sites = Counter((1+h*k) % D for k in range(1, K+1))
                tau = F(K, R)
                u = tau % 1
                check(variation(sites, R) == u*(1-u)/tau, '147a')
                if R != D:
                    check(variation(sites, D) == 1-F(min(K, R), D), '147 ring')
                if p > 19:
                    continue
                for k in range(1, K+1):
                    a = 1+h*k
                    B = (T-k)//a
                    possible = [j for j in range(k, B+1) if (a*(1+h*j)-N) % D == 0]
                    if gcd(a, D) > 1:
                        check(not possible, 'nonunit')
                        continue
                    first = k+((T-k)*pow(a, -1, R)-k) % R if R > 1 else k
                    check(len(possible) == max(0, 1+(B-first)//R), '141a')
                    if p == 13 and a == 53 and D in (3, 7, 21):
                        check(possible == {3: [2, 5], 7: [3], 21: []}[D], '144')
                    if lcm(D, h) > N-a*a:
                        check(bool(possible) == (N % a == 0), 'exact overshoot')

    # CH23.THM027. Whole-axis swaps give only two of four polynomial roots.
    roots = [x for x in range(2047) if (x-1)*(x-3) % 2047 == 0]
    check(roots == [1, 3, 624, 1427] and 1427 % 23 == 1 and 1427 % 89 == 3,
          'composite mirror')

    # CH23.THM029. Check the frequency bounds at both extreme frequencies.
    for p in (257, 521):
        B = (p**4-1).bit_length()
        lower = [q for q in primes(p) if B <= q and 2*q <= p-2*B]
        check(len(lower) >= 2, 'lower group')
        for q, r in combinations(lower, 2):
            for j in (1, p):
                f = 2*p*j*(F(1, m(q))-F(1, m(r)))
                check(F(p*j, m(q)) <= f <= F(1, 2), 'frequency separation')
    # A finite set of angles, with every nonempty selection of its rows.
    discrepancies = []
    for k in range(1, 10):
        row = sorted(F((1+26*k) % m(q), m(q)) for q in (2, 3, 5, 7, 11))
        hi = max(F(i+1, 5)-x for i, x in enumerate(row))
        lo = min(F(i, 5)-x for i, x in enumerate(row))
        discrepancies.append(hi-lo)
    for count in range(1, 10):
        for selected in combinations(discrepancies, count):
            check(sum(selected)**2 <= count*sum(x*x for x in discrepancies), '149a')

    # CH23.PROP016. A repeated product, then both manuscript examples.
    for A, C, order in [([1, 2], [4, 8], 23), ([23], [67, 89], 45360),
                        ([53, 79], [131, 157, 209, 235], 87816960)]:
        counts = Counter(a*b for a in A for b in C)
        rate = F(len(A)*len(C), order)
        check(variation(counts, order) == 1-F(len(counts), order), '152a variation')
        variance = (sum((x-rate)**2 for x in counts.values())
                    + (order-len(counts))*rate**2)/order
        extra = F(sum(x*(x-1) for x in counts.values()), order)
        check(variance == rate*(1-rate)+extra, '152a variance')

    # CH23.THM030. Exhaust the smaller factors on the progression through p=37.
    pairs = active = fixed = 0
    for p in primes(38)[1:]:
        N, h = m(p), 2*p
        axes = primes(p)
        for a in range(h+1, isqrt(N)+1, h):
            if N % a:
                continue
            pairs += 1
            b = N//a
            shared = [q for q in axes if all(z % m(q) in {m(i) for i in range(1, q)}
                                             for z in (a, b))]
            D = prod(map(m, shared))
            G = prod(m(q) for q in shared if (p-1) % q == 0)
            fixed += G > 1
            active += D > G
            check(all(m(q) < a and 2*q < p for q in shared), '154a cutoff')
            cost = D//gcd(D, h)*(G//gcd(G, h))
            check(((a-1)//h)*((b-1)//h) % cost == 0, '154a divisibility')
    check(active and fixed, 'shared axes')
    print('Chapter 23 N passed, including', pairs, 'genuine pairs through exponent 37.')


if __name__ == '__main__':
    check_mersenne()
