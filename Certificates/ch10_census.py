"""CH10 (45)–(48). Exact schedules, multiplicities and first-trit bias."""
from fractions import Fraction as F
from math import comb, prod


def require(test):
    if not test:
        raise ArithmeticError('Incorrect phase census')


def walk(u, k, v):
    """Count legal unpruned paths recursively, including C at u = 1."""
    if k == 0:
        return int(v == 0)
    count = walk(4*u-1, k, v-1) if v else 0
    if u % 3 == 0:
        count += walk(2*u//3, k-1, v)
    if u % 3 == 1:
        count += walk((4*u-1)//3, k-1, v)
    return count


def row(k, v):
    g = [comb(k+v-j-2, v-j) for j in range(v+1)]
    a, b, c = (sum(g[i::3]) for i in range(3))
    h = comb(k+v-1, v)
    require(a+b+c == h)
    p = (a+c, a+b, b+c)
    if k >= 3:
        require(all(g[j]+g[j+2] >= 2*g[j+1] for j in range(v-1)))
        require(a > b >= c and 3*p[0] >= 2*h and 3*p[1] > 2*h and 3*p[2] < 2*h)
        require(3*a-h == 2*h-3*p[2])
        t = F(v, v+k-2)
        require(F(a, h)*(1+t+t*t) >= 1)
    return p


def check():
    cells = words = rows = 0
    for k in range(2, 8):
        for v in range(6):
            q = 3**k
            counts = [walk(a+q, k, v) for a in range(q)]
            expected = 2**k*comb(k+v-1, v)
            require(sum(counts) == expected)
            require(tuple(sum(counts[i::3]) for i in range(3)) ==
                    tuple(2**(k-1)*x for x in row(k, v)))
            if v == 1:
                require(max(counts) == 2 and counts.count(2) == 2**k-k-1)
            if k <= 4 and v <= 3:
                # The exponentiated conditional entropy and phase deficit.
                mass = prod(m**m for m in counts)
                require(mass*q**expected == prod((q*m)**m for m in counts))
                require(F(mass, 1)/F(mass*q**expected, expected**expected) ==
                        F(expected, q)**expected)
            cells += q
            words += expected
    for k in range(3, 83):
        for v in range(81):
            row(k, v)
            rows += 1
    require(row(2, 2) == (2, 2, 2))
    require(row(3, 1) == (2, 3, 1))
    w = row(40, 8)
    require(w == (268965906, 307387782, 52561302))
    require(F(1, 3)-F(w[2], sum(w)) == F(3414718, 13672065))
    t = F(1, 6)
    require((1/(1+t+t*t)-F(1, 3))/2 == F(65, 258))
    print('PASS | ACV phase census, starting cells, paths and first-trit rows', cells, words, rows)


if __name__ == '__main__':
    check()
