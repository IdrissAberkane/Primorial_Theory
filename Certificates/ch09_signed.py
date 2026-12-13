"""CH09.THM019. Signed base-D steering and a direct finite optimum at five trits."""
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("CH09 signed phase control")


def vertical(x, t, m):
    """The actual V^t(x) mod m, using a factor of three before division."""
    check(t >= 0)
    return ((3*x + 1)*pow(4, t, 3*m) - 1)//3 % m


def horizontal(y, s, m):
    """s=1 requests C and s=-1 requests A. Input is known mod 3m."""
    check(y % 3 == s % 3)
    return ((3+s)*y - 1)//3 % m


def prepare(r, word, start):
    q, K, d = 3**r, 3**(r//2), len(word)
    Q = q//K
    D = 1
    while D**(d+1) < Q:
        D += 3
    x = start
    sites = []
    signs = [1]
    for i, letter in enumerate(word, start=1):
        s = 1 if letter == 'C' else -1
        check(letter in 'CA')
        # After i Xs the extra d-i trits still protect every later division.
        m = q*3**(d-i)
        target = pow(s*D - 3, -1, Q)
        y = x % Q
        for w in range(Q):
            if y == target:
                break
            y = (4*y + 1) % Q
        else:
            raise ArithmeticError("missing calibration site")
        x = horizontal(vertical(x, w, 3*m), s, m)
        sites.append((s, m, w, x))
        signs = [s*t for t in signs]+[1]
    offset = sum((D-1)*D**(d-i) for i,t in enumerate(signs) if t < 0)
    cap = d*(Q-1) + K*(D-1)*((3**(d+1)-1)//2) + K-1
    return q, K, Q, D, sites, signs, offset, cap


def steer(start, spec, delta, lift=0):
    """Move delta ticks from the calibrated output. Return every V wait."""
    q, K, Q, D, sites, signs, offset, cap = spec
    b, j = divmod(delta, K)
    n = (b+offset) % Q + lift*Q
    check(0 <= n < D**len(signs))
    digits = []
    for t in reversed(signs):
        n, a = divmod(n, D)
        digits.append(a if t > 0 else D-1-a)
    digits.reverse()
    check(n == 0)
    x, gain, waits = start, 0, []
    for (s,m,w,base), a in zip(sites, digits):
        k = m//Q
        t = w + 3*k*a
        y = vertical(x, t, 3*m)
        check((s*D - 3)*y % Q == 1)
        x = horizontal(y, s, m)
        gain = (s*D*(gain+a)) % Q
        check(x == vertical(base, k*gain, m))
        waits.append(t)
    tail = K*digits[-1]+j
    waits.append(tail)
    check(sum(waits) <= cap)
    check((gain + digits[-1]) % Q == b)
    check(vertical(x, tail, q) == vertical(sites[-1][-1], delta, q))
    return digits, waits


def least(word, bound):
    """Exhaust all V placements, with a compulsory V at 1. Target is -1 mod 243."""
    best = None

    def visit(x, i, used, waits):
        nonlocal best
        if i == len(word):
            for tail in range(bound-used+1):
                if x % 243 == 242:
                    candidate = (used+tail, waits+[tail])
                    best = candidate if best is None else min(best, candidate)
                    break
                x = 4*x+1
            return
        s = 1 if word[i] == 'C' else -1
        for w in range(bound-used+1):
            if x % 3 == s % 3:
                visit(((3+s)*x-1)//3, i+1, used+w, waits+[w+int(i==0)])
            x = 4*x+1

    visit(5, 0, 1, [])
    return best


def example():
    spec = prepare(5, 'CA', 5)
    q,K,Q,D,sites,signs,offset,cap = spec
    check((q,K,Q,D,offset,cap+1) == (243,9,27,4,60,412))
    check([s[2] for s in sites] == [26,10] and signs == [-1,-1,1])
    check(sites[-1][-1] == vertical(1,5,q) and vertical(1,121,q) == q-1)
    check(steer(5,spec,121-5) == ([2,3,2],[188,91,26]))
    check(steer(5,spec,121-5,1) == ([1,0,1],[107,10,17]))
    # Independently recompute from the root using the full integers.
    for i,j,k in ((189,91,26),(108,10,17),(9,7,8)):
        x = (4**(i+1)-1)//3
        check(x % 3 == 1)
        y = ((3*((4*x-1)//3)+1)*4**j-1)//3
        check(y % 3 == 2)
        z = ((3*((2*y-1)//3)+1)*4**k-1)//3
        check(z % q == q-1)
    check(least('CA',24) == (24,[9,7,8]))
    for d,cost,word,waits in [(1,27,'C',[21,6]),(2,21,'AC',[16,0,5]),
                              (3,9,'CAC',[3,3,2,1])]:
        hits = []
        for pattern in product('AC', repeat=d):
            hit = least(''.join(pattern),cost)
            if hit is not None:
                hits.append((hit[0],''.join(pattern),hit[1]))
        check(min(hits) == (cost,word,waits))


def run():
    example()
    families = full = trials = 0
    for r in range(1,19):
        q = 3**r
        for d in range(1,4 if r <= 7 else 7):
            for pattern in product('AC', repeat=d):
                word = ''.join(pattern)
                # All residue starts through three trits and three letters.
                starts = (range(3,3+2*q*3**d,2) if r <= 3 else (5,9,161))
                for start in starts:
                    spec = prepare(r,word,start)
                    families += 1
                    if r <= 7:
                        targets = range(q)
                        full += 1
                    else:
                        targets = (0,1,q//3,q//2,q-1,(start*41+d)%q)
                    for delta in targets:
                        steer(start,spec,delta)
                        trials += 1
    print("PASS | CH09 signed radix |",families,"calibrations |",full,
          "complete wheels |",trials,"target checks | five-trit V minima 121,27,21,9")


if __name__ == '__main__':
    run()
