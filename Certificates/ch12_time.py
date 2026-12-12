"""One fixed input, all odd primes through its square root. Integer tests only."""
from collections import Counter
from math import comb, isqrt

T = 10**11
X = 18*T + 7

def check(ok, *info):
    if not ok:
        raise ArithmeticError(info)

def primes(qmax):
    p = bytearray([1])*(qmax+1)
    for i in range(2, isqrt(qmax)+1):
        if p[i]:
            p[i*i::i] = bytes((qmax-i*i)//i+1)
    return [q for q in range(3, qmax+1, 2) if p[q]]

def run(x, word):
    xs = [x]
    for letter in word:
        if letter == 'V':
            x = 4*x+1
        else:
            check(letter in 'AC')
            x, r = divmod((2 if letter == 'A' else 4)*x-1, 3)
            check(r == 0)
        xs.append(x)
    return xs

def spin(y, q):
    r = y % q
    return 0 if r == 0 else 1 if 2*r < q else -1

def symbol(y, q, d):
    return -1 if y % q == 0 else d*(y % q)//q

def temporal(qs):
    xs = run(X, 'VAVA')
    check(xs == [X, 72*T+29, 48*T+19, 192*T+77, 128*T+51])
    law = Counter(tuple(spin(y, q) for y in xs) for q in qs)
    words = [law[tuple(1 if i>>(4-j)&1 else -1 for j in range(5))]
             for i in range(32)]
    plus = [sum(f for w,f in law.items() if 0 not in w and w.count(1)==i)
            for i in range(6)]
    check(plus == [3248, 16211, 32002, 32086, 16122, 3293])
    check(len(qs) == 102972 and len(qs)-sum(words) == 10)
    check(sum(max(0,len(qs)-32*y) for y in words)==22204)
    check(min(words)==3077 and max(words)==3378)
    return words, plus

def power_cells():
    # The denominator of the midpoint mesh is twice the common refinement.
    # Multiplication by a common factor just repeats that mesh.
    cases = 0
    for b in range(1, 12):
        for c in range(1, 12):
            for r in (1, 2, 3):
                for s in (1, 2, 3):
                    from math import lcm
                    n = lcm((1 << r)*b, (1 << s)*c)
                    freq = Counter(((b*i % (2*n))*(1<<r)//(2*n),
                                    (c*i % (2*n))*(1<<s)//(2*n))
                                   for i in range(1, 2*n, 2))
                    ib, ic = b & -b, c & -c
                    # Distinct odd multipliers do not encode literal shared bits.
                    disjoint = ib*(1<<r)<=ic or ic*(1<<s)<=ib
                    check((len(freq)==1<<(r+s) and len(set(freq.values()))==1)
                          == disjoint, b,c,r,s)
                    cases += 1
    return cases

def boundaries():
    hits = total = 0
    for q in primes(113):
        for z in range(1, 112):
            for a in range(1, 17):
                for d in (2,4,8):
                    total += 1
                    if symbol(z+a,q,d) != symbol(z,q,d):
                        check(any((d*z+h)%q == 0 for h in range(d*a+1)))
                        hits += 1
    return total, hits

if __name__ == '__main__':
    check(11*7 < 82 and 9*7+2*7 < 82)
    qs = primes(isqrt(X))
    check(isqrt(X) == 1341640)
    print('PASS | dyadic grids, shift tests and possible crossings',power_cells(),*boundaries())
    print('PASS | temporal Pascal row, 102972 odd primes', temporal(qs)[1])
