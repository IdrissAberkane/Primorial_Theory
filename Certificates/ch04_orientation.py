"""Finite integer checks of the relative spectrum and orientation laws in CH04."""
from math import gcd, prod
from collections import Counter


def check(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def centre(a, m):
    b = a % m
    return b if 2*b <= m else b-m


def sign_of_permutation(xs):
    n = len(xs)
    check(sorted(xs) == list(range(n)))
    seen = set()
    sign = 1
    for i in range(n):
        if i not in seen:
            sign *= -1
            while i not in seen:
                sign *= -1
                seen.add(i)
                i = xs[i]
    return sign


def gauss(r, m):
    return (-1)**sum(centre(r*i, m) < 0 for i in range(1, (m+1)//2))


def prime_powers(n):
    q = 2
    while q*q <= n:
        if n % q == 0:
            h = 0
            while n % q == 0:
                n //= q
                h += 1
            yield q,h
        q += 1
    if n > 1:
        yield n,1


def valuation(n, q):
    check(n > 0)
    h = 0
    while not n % q:
        h += 1
        n //= q
    return h


def order(a, m):
    u = 1
    for d in range(1, m+1):
        u = a*u % m
        if u == 1:
            return d
    raise ArithmeticError((a,m))


def lift(a, q, h):
    if q == 2 and h == 1:
        return 1
    b = 4 if q == 2 else q
    d = order(a, b)
    return d*q**max(0, h-valuation(a**d-1, q))


def rotations():
    counts = Counter()
    for q in (2,3,5,7,11,13,17,19,23,29,31,109):
        for a in range(2, 35):
            if a % q == 0:
                continue
            h = 1
            while q**h <= 1500:
                m = q**h
                d = lift(a, q, h)
                check(d == order(a, m), a,q,h)
                check(centre(centre(a,q*m),m) == centre(a,m))
                check(-m < 2*centre(a,m) <= m)
                counts['towers'] += 1
                for x in range(m):
                    if x:
                        p = m//gcd(x,m)
                        check(pow(a,lift(a,q,valuation(p,q)),m)*x % m == x)
                    if m <= 128:
                        c, y = divmod(a*x-3, m)
                        check(sorted((c+a*j) % q for j in range(q)) == list(range(q)))
                        for j in range(q):
                            check((a*(x+m*j)-3) % (m*q) == y+m*((c+a*j) % q))
                            counts['child edges'] += 1
                if m <= 300:
                    for b in (-1,0,1,2):
                        observed = sign_of_permutation([(a*i+b) % m for i in range(m)])
                        if q != 2:
                            prediction = gauss(a,q)**h
                        else:
                            prediction = (-1)**(b+(a-1)//2*(h>=2))
                        check(observed == prediction, q,h,a,b)
                        counts['affine signs'] += 1
                h += 1
    check([order(3,11**h) for h in range(1,4)] == [5,5,55])
    check(order(4,109) == 18)
    print('PASS | rotation, order and sign checks', dict(counts))


def reciprocal():
    pairs = 0
    for d in range(3, 104, 2):
        check(gauss(2,d) == (-1)**((d*d-1)//8))
        for r in range(3, 104, 2):
            if gcd(d,r) != 1:
                continue
            u = sum(i*r//d for i in range(1,d//2+1))
            v = sum(j*d//r for j in range(1,r//2+1))
            check(u+v == (d//2)*(r//2))
            check(gauss(r,d) == (-1)**u and gauss(d,r) == (-1)**v)
            check(sign_of_permutation([i*r % d for i in range(d)]) == gauss(r,d))
            pairs += 1
    count, tests = 0, 0
    for N in range(2, 341):
        factors = list(prime_powers(N))
        axes = [q**a for q,a in factors]
        check(prod(axes) == N)
        # Recombine the contragredient CRT labels in a common integer order.
        e = [(N//m)*pow(N//m,-1,m) for m in axes]
        A = sum(z*pow(N//m,-1,m) for m,z in zip(axes,e)) % N
        obs = sign_of_permutation([A*i % N for i in range(N)])
        if N % 2:
            t = sum(q%4 == 3 and a%2 for q,a in factors)
            pred = (-1)**(t*(t-1)//2)
        else:
            two = axes[0]
            pred = 1 if two == 2 else (-1)**((N//two-1)//2)
        check(obs == pred,N,obs,pred)
        for k in range(N):
            # Character equality for x=1 implies it for every x.
            check(sum((A*k % m)*(N//m) for m in axes) % N == k)
            tests += 1
        count += 1
    print('PASS |',pairs,'odd ordered pairs,',count,'CRT permutations,',tests,'dual labels')


def chords():
    # Exact first and second moments after formal collection in powers of z.
    rows = 0
    for R in range(2,37):
        # (R-j+jz)(R-j+j/z), summed over j.
        check(6*sum(j*(R-j) for j in range(R)) == R*(R**2-1))
        for L in range(1,3*R+1):
            M,s = divmod(L,R)
            gathered = [Counter() for _ in range(R)]
            for delta in range(1-L,L):
                j = -delta % R
                gathered[j][(delta+j)//R] += L-abs(delta)
            for j in range(R):
                g = gathered[j]
                check(g == Counter({t:max(0,L-abs(t*R-j)) for t in range(-4,5)}))
                if not s:
                    check(g == Counter({t:(R-j)*max(0,M-abs(t))+j*max(0,M-abs(t-1))
                                        for t in range(-4,5)}))
                if j == 1 and s:
                    check(all(g[t]-g[-t] == (2 if t<=M else 0) for t in range(1,5)))
                rows += 1
    print('PASS |',rows,'formal triangular moment identities')


if __name__ == '__main__':
    rotations()
    reciprocal()
    chords()
