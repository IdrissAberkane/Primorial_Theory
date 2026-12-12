"""Exact checks for the phase-averaged word law and its entropy crossing."""
from fractions import Fraction as F
from itertools import product
from math import comb


def check(ok):
    if not ok:
        raise ArithmeticError('Phase ensemble check failed')


def schedules():
    """Compare direct formal addresses and every initial congruence, including loops."""
    rows = words = 0
    for k in range(6):
        for v in range(6):
            all_counts = [0]*(k+1)
            birth_counts = [0]*(k+1)

            def visit(u, a, b, c, birth=False):
                if a == b == 0:
                    all_counts[c] += 1
                    birth_counts[c] += birth
                    return
                if b:
                    visit(4*u-1, a, b-1, c)
                if a and u % 3 == 0:
                    visit(2*u//3, a-1, b, c, True)
                if a and u % 3 == 1:
                    visit((4*u-1)//3, a-1, b, c+1, True)

            for start in range(3**k):
                visit(start, k, v, 0)
            for c in range(k+1):
                check(all_counts[c] == comb(k+v, v)*comb(k, c))
                check(birth_counts[c] == (comb(k+v-1, v)*comb(k, c) if k else 0))
                rows += 1
                words += all_counts[c]
    return rows, words


def response():
    """Construct exact covariance numerators from length n and independent letters.
    Compare with the inverse matrix. The length factorial moments follow by
    differentiating (1-r)^(-1) inside its radius of convergence.
    """
    triples = cells = 0
    for i, j, l in product(range(1, 10), repeat=3):
        if i+j+l >= 12:
            continue
        p = [F(a, 12) for a in (i,j,l)]
        r = sum(p)
        d = 1-r
        mean_n, factorial_n = r/d, 2*r**2/d**2
        m = [mean_n*q/r for q in p]
        check(1/(1+sum(m)) == d)
        C = [[factorial_n*p[a]*p[b]/r**2+(a == b)*m[a]-m[a]*m[b]
              for b in range(3)] for a in range(3)]
        I = [[(a == b)/m[a]-d for b in range(3)] for a in range(3)]
        for a,b in product(range(3), repeat=2):
            check(C[a][b] == (a == b)*m[a]+m[a]*m[b])
            check(sum(C[a][k]*I[k][b] for k in range(3)) == (a == b))
            cells += 1
        check(C[0][2]+C[1][2] == (m[0]+m[1])*m[2])
        triples += 1
    return triples, cells


def digits():
    """Generate an exact initial phase via the reverse affine action on u.
    Here letter A acts as 2u/3 and C as (4u-1)/3.
    Truncating digits and renormalizing preserves the prefix probabilities.
    """
    n = 0
    for z in [F(1,2), F(1,3), F(1,4)]:
        for i in range(32):
            check((1-z)*(z**(2*i) + z**(2*i+1)) == (1-z*z)*(z*z)**i)
        law = {0: F(1)}
        weights = [z**j for j in range(6)]
        weights = [p/sum(weights) for p in weights]
        for k in range(1, 6):
            modulus = 3**k
            inv = pow(4, -1, modulus)
            nxt = [F(0)]*modulus
            for old, p in law.items():
                for j, w in enumerate(weights):
                    y = old
                    for _ in range(j//2):
                        y = (y+1)*inv % modulus
                    x = ((3*y+j%2)*pow(2**(1+j%2), -1, modulus)) % modulus
                    nxt[x] += p*w
            check(sum(nxt) == 1)
            for x in range(modulus):
                check(sum(nxt[x%len(law)::len(law)]) == law[x%len(law)])
            n += modulus
            law = dict(enumerate(nxt))
    return n


def log_bounds(q):
    """Enclose ln(q) by the odd-power series at u=(q-1)/(q+1)."""
    q = F(q)
    if q < 1:
        a,b = log_bounds(1/q)
        return -b,-a
    u = (q-1)/(q+1)
    n = 26
    low = 2*sum(u**(2*i+1)/(2*i+1) for i in range(n))
    return low, low+2*u**(2*n+1)/((2*n+1)*(1-u*u))


def crossing():
    t0,t1 = F(641794120,10**9), F(641794121,10**9)
    def h(t,a):
        return (1+t)*log_bounds(1+t)[a]-t*log_bounds(t)[1-a]
    check(h(t0,1)<log_bounds(3)[0] and h(t1,0)>log_bounds(3)[1])
    check(log_bounds(1+1/t1)[0] > F(135509,100000)*log_bounds(2)[1])
    check(log_bounds(1+1/t0)[1] < F(135510,100000)*log_bounds(2)[0])
    check(t0-log_bounds(F(3,2))[1]/log_bounds(2)[0] > F(5683,100000))
    check(8**8 < 5**5*3**8 and 3**5 < 2**8)
    return t0, t1


def working_point():
    """Enclose three irrational activities at 9/8 via eighth powers."""
    def root8(x):
        a,b = F(0),F(2)
        for _ in range(70):
            c = (a+b)/2
            if c**8 <= x:
                a = c
            else:
                b = c
        return (a,b)
    p = [root8(q**9) for q in [F(3,2),F(3,4),F(1,4)]]
    for i in (0,1):
        a,c,v = p[0][i]/3,p[1][i]/3,p[2][i]
        Z = 1/(1-a-c-v)
        for value, nearest, scale in [(Z,44225311,10**6),((a+c)*Z,33928085,10**6),
             (v*Z,92972,10**4),(c*Z,106658,10**4)]:
            check(abs(value*scale-nearest)<F(1,2))
    return True


if __name__ == '__main__':
    print('PASS | exact budget rows and words', *schedules())
    print('PASS | rational covariance triples and inverse entries', *response())
    print('PASS | digit law refinements', digits())
    crossing()
    working_point()
    print('PASS | t*, entropy crossing, height rate and four working-point enclosures')
