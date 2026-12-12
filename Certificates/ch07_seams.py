"""CH07. Compare the exact graph of all legal prefixes with the final equation.
The test enumerates signed integer inputs over two full (unreduced) periods.
No positivity, pruning or counting of distinct words is imposed.
"""
from collections import Counter
from itertools import product
from math import gcd, lcm

def check(ok):
    if not ok:
        raise ArithmeticError('integer seam check failed')

def line(letter):
    """Branch (Mx-d)/D as a graph on one input progression."""
    M, D, d = letter
    check(gcd(D, M) == 1)
    a = (pow(M, -1, D)*d) % D
    return a, (M*a-d)//D, D, M

def attach(w, v):
    if w is None or v is None:
        return None
    a, b, D, M = w
    c, f, E, N = v
    g = gcd(M, E)
    if (c-b) % g:
        return None
    t = ((c-b)//g * pow(M//g, -1, E//g)) % (E//g)
    s = (b+M*t-c)//E
    check(b+M*t == c+E*s and M*(E//g) == E*(M//g) == lcm(M, E))
    return a+D*t, f+N*s, D*(E//g), N*(M//g)

def direct(word, x):
    for M, D, d in word:
        x, r = divmod(M*x-d, D)
        if r:
            return None
    return x

def vp(n, p):
    check(n > 0)
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k

def test(word, counts):
    counts['words'] += 1
    # Compare two associations and all rational prefix slopes.
    left = (0, 0, 1, 1)
    right = (0, 0, 1, 1)
    M = D = 1
    d = 0
    stride = 1
    for m, n, c in word:
        left = attach(left, line((m, n, c)))
        M, D, d = m*M, n*D, m*d + D*c
        stride = lcm(stride, D//gcd(M, D))
    for letter in reversed(word):
        right = attach(line(letter), right)
    check(left == right)
    if left is not None:
        a, b, H, K = left
        h = gcd(H, K)
        check(0 <= a < H and H == stride and D*K == M*H and D*b == M*a-d)
        check(H//h == D//gcd(M,D))
        counts['nonempty'] += 1
        counts['hidden'] += h > 1
        if len(word) == 2:
            check(h == gcd(word[0][1], word[1][0]))
        for p in (2,3,5,7):
            s = low = 0
            for m, n, _ in word:
                s += vp(m, p)-vp(n, p)
                low = min(low, s)
            check(vp(H,p) == -low and vp(K,p) == s-low and vp(h,p) == min(s,0)-low)
            counts['prime profiles'] += 1

    legal = final = 0
    for x in range(-D, D):
        actual = direct(word, x)
        y, r = divmod(M*x-d, D)
        final += r == 0
        legal += actual is not None
        if actual is not None:
            check(r == 0 and y == actual)
        if left is None:
            check(actual is None)
        else:
            t, u = divmod(x-a, H)
            check(actual == (None if u else b+K*t))
            if r == 0:
                j, q = divmod(x-a, H//h)
                check(q == 0 and y == b+(K//h)*j and (actual is None) == bool(j%h))
    counts['inputs'] += 2*D
    counts['false positives'] += final-legal
    if left is None:
        counts['empty with integral final'] += final != 0
        if len(word) == 2:
            check(final == 0)
    else:
        check(legal == 2*D//H and final == h*legal)

def run():
    A = (2,3,0)
    double = (2,1,0)
    half = (1,2,0)
    odd = (1,2,1)
    check(attach(line(A),line((5,6,4))) == (3,1,9,5))
    check(attach(line(A),line((3,4,2))) == (3,1,6,3))
    check(attach(line(A),line((3,4,1))) is None)
    check(attach(line(double),line(half)) == (0,0,1,1))
    check(attach(line(double),line(odd)) is None)
    check(direct((A,(3,4,2)),5) is None and (5-1)//2 == 2)
    print('EXACT | from A: 3+9j to 1+5j and 3+6j to 1+3j through 2+4j in the second case')
    pairs = [(m,n,c) for m in range(1,8) for n in range(1,8) if gcd(m,n) == 1
             for c in (-2,0,1,4)]
    steps = [double,half,odd,A,(4,3,1),(3,4,2),(3,4,1),(5,6,4)]
    for alphabet, length in ((pairs,2),(steps,3),(steps,4)):
        counts = Counter()
        for word in product(alphabet,repeat=length):
            test(word,counts)
        print('PASS | seam length',length,dict(counts))

if __name__ == '__main__':
    run()
