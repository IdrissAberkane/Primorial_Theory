"""Physical n-bit bands, reduced root 1, exactly k individual X letters.

Weights are enclosed by integer eighth roots. For k=1,2 each endpoint is
also enumerated directly. A second count propagates the final V tails by
two bits at a time with an exact one-step colour rotation.
"""
from math import isqrt


def require(test):
    if not test:
        raise ArithmeticError("CH08 physical band identity failed")


BITS = 96
UNIT = 1 << BITS


def mass(x, n):
    """Floor of UNIT times (2^n / (3x+1))^(9/8)."""
    t = (1 << (9*n + 8*BITS)) // ((3*x + 1)**9)
    a = isqrt(isqrt(isqrt(t)))
    require(a**8 <= t < (a+1)**8)
    return a


def blanks(N):
    return [[0, 0, 0] for _ in range(N+1)]


def bands(k, N):
    """Record births only, followed by exact propagation of their V tails."""
    counts, weights = blanks(N), blanks(N)
    stats = [0, 0]

    def visit(x, i, v, c, num, den, extra):
        # The next X can shrink x by at most a factor two in this tree.
        # The ceiling applies to final endpoints, even after re-entry.
        while x.bit_length() <= N+k-i:
            h = (0, 4, 2)[x % 3]
            if h:
                z = 3*x+1
                y = (h*x-1)//3
                if i+1 == k and y.bit_length() > N:
                    break
                require(2*y >= x and 3*(3*y+1) == h*(z-1))
                require(4**(v+1) <= 2**i*z)
                stats[1] += 1
                a, b = num*z, den*(z-1)
                r = extra*(z-1)+num
                require(a == b+r)
                d = c+(h == 4)
                if i+1 < k:
                    visit(y, i+1, v, d, a, b, r)
                else:
                    require((3*y+1)*3**k*a == (4 << (2*v+k+d))*b)
                    n = y.bit_length()
                    counts[n][y % 3] += 1
                    weights[n][y % 3] += mass(y, n)
                    stats[0] += 1
            v += 1
            x = 4*x+1

    # V(1)=5 is compulsory for every nonempty reduced address.
    visit(5, 0, 1, 0, 1, 1, 0)
    for n in range(3, N+1):
        for i in range(3):
            counts[n][i] += counts[n-2][(i-1) % 3]
            weights[n][i] += weights[n-2][(i-1) % 3]
    return counts, weights, stats


def endpoints(k, N):
    """Independent enumeration in u with explicit terminal V moves."""
    counts, weights = blanks(N), blanks(N)
    seen = set()
    stack = [(3, 0)]
    while stack:
        u, i = stack.pop()
        x = 2*u-1
        n = x.bit_length()
        if n > N+k-i:
            continue
        stack.append((4*u-1, i))
        if i == k:
            require(x not in seen)
            seen.add(x)
            counts[n][x % 3] += 1
            weights[n][x % 3] += mass(x, n)
        elif u % 3 == 0:
            stack.append((2*u//3, i+1))
        elif u % 3 == 1:
            stack.append(((4*u-1)//3, i+1))
    return counts, weights


def span(row):
    return max(row)-min(row)


def errors(C, W, P, start):
    """Absolute upper bound in units 1/UNIT on every pairwise difference change."""
    values = []
    for n in range(start, len(C)-P):
        a, b = n, n+P
        d = span([s-t for s, t in zip(W[b], W[a])])
        # Each rounded-down term contributes an error smaller than one unit.
        values.append(d + sum(C[b])+sum(C[a]))
    return max(values)


def verify(k, N, starts):
    C, W, stats = bands(k, N)
    cutoff = N if k <= 2 else 60
    require((C[:cutoff+1], W[:cutoff+1]) == endpoints(k, cutoff))
    P = 2 * 3**(k+1)
    good = [p for p in range(1, P+1)
            if all(span([b-a for a, b in zip(C[n], C[n+p])]) == 0
                   for n in range(1, N-p+1))]
    require(good == [P])
    print("PASS | band k, N, births, prefix products, endpoints, tested period",
          k, N, *stats, sum(map(sum, C)), P)
    for n, digits, bound in starts:
        upper = errors(C, W, P, n)
        require(upper * 10**digits < UNIT * bound)
        print(f"EXACT | scaled pairwise change at {n}..{N-P} below {bound}e-{digits}")
    if k == 2:
        require(C[24] == [6, 5, 5] and C[78] == [57, 56, 56])
        require(C[41] == [16, 14, 17] and C[95] == [84, 82, 85])
        for n in (24, 41, 78, 95):
            delta = W[n][2] - W[n][1]
            lower, upper = delta-C[n][1], delta+C[n][2]
            print("ENCLOSED | n, BCA counts, scaled A minus C times 2^96",
                  n, C[n], lower, upper)


if __name__ == '__main__':
    verify(1, 120, [(24, 11, 140), (48, 18, 83)])
    verify(2, 216, [(24, 11, 412), (48, 18, 400), (64, 23, 703)])
    verify(3, 376, [(24, 11, 322), (48, 18, 378)])
