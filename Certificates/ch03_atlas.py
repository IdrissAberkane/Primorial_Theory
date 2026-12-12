"""Small affine atlases and the entire reduced ACV section v <= 8.

Integer enumeration. Every live node is expanded, including those above
the endpoint window. Hitting a guard is failure, never a successful cutoff.
"""
from itertools import product
from math import gcd, lcm, prod
from collections import defaultdict, Counter


def check(ok, *data):
    if not ok:
        raise ValueError(data)


def atlas(w):
    M, d, D, P, a = 1, 0, 1, 1, 0
    for m, c, q in w:
        M, d, D = M*m, m*d+D*c, D*q
        g = gcd(M, D)
        if d % g:
            return None
        L = D//g
        r = (d//g)*pow(M//g, -1, L) % L
        f = gcd(L, P)
        if (r-a) % f:
            return None
        t = ((r-a)//f)*pow(P//f, -1, L//f) % (L//f)
        a += t*P
        P = lcm(P, L)
        check(0 <= a < P)
    check(M*P % D == 0 and (M*a-d) % D == 0)
    return a, P, (M*a-d)//D, M*P//D


def evaluate(w, u):
    for m, c, q in w:
        u, r = divmod(m*u-c, q)
        if r:
            return None
    return u


def words():
    letters = [(2,0,1),(2,1,1),(2,0,3),(4,1,3),(4,1,1),
               (1,0,2),(1,1,2),(3,-1,2),(6,-2,3)]
    classes = Counter()
    for n in range(5):
        for w in product(letters, repeat=n):
            pair = atlas(w)
            Q = prod(q for m,c,q in w)
            classes[pair is None] += 1
            for u in range(-Q, Q+1):
                y = evaluate(w, u)
                if pair is None:
                    check(y is None)
                else:
                    a, P, b, H = pair
                    t, r = divmod(u-a, P)
                    check(y == (None if r else b+t*H), w, u, pair)
    check(sum(classes.values()) == 7381)
    pairs = 0
    for a, b in product(range(1,13), repeat=2):
        L = lcm(a,b)
        for i,j in product(range(a), range(b)):
            ok = (i-j) % gcd(a,b) == 0
            check(sum(t % a == i and t % b == j for t in range(L)) == int(ok))
            pairs += 1
    print('PASS | affine words', dict(classes), '(True means empty), CRT pairs', pairs)


def section():
    # A prefix with v waits is obtained uniquely by extending the prefix
    # immediately before its final V with that V and then a pure X string.
    layers = [{1: ''}]
    sizes = [1,2,6,18,41,130,399,1186,3591]
    depths = [0,1,5,9,12,21,31,34,40]
    winners = [1,3,9,57,135,897,993,4719,27]
    found = {1}
    for v in range(1,9):
        layer = {}
        for root, w in layers[-1].items():
            x, word = 4*root+1, w+'V'
            while True:
                check(x not in found and len(layer) < sizes[v], x, word)
                found.add(x)
                layer[x] = word
                if x % 3 == 0:
                    break
                a = x % 3 == 2
                x, r = divmod((2 if a else 4)*x-1, 3)
                check(r == 0 and x > 1 and x % 2)
                word += 'A' if a else 'C'
        layers.append(layer)
    by_k = defaultdict(list)
    for v, layer in enumerate(layers):
        check(len(layer) == sizes[v])
        k = max(map(len,layer.values()))-v
        check(depths[v] == k and [x for x,w in layer.items() if len(w)-v==k] == [winners[v]])
        for x,w in layer.items():
            n = len(w)-v
            check(w.count('V') == v)
            by_k[n].append((x,v,n+w.count('C')+2*v))
    check([by_k[k] for k in (38,39,40)] == [[(31,8,65)],[(41,8,67)],[(27,8,68)]])
    check(len(found) == sum(sizes))
    print('PASS | complete v <= 8 closure',len(found),'per exact v',sizes,'maxima',depths,'winners',winners)


if __name__ == '__main__':
    words()
    section()
