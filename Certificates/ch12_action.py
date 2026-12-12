"""Chapter 12, (9)-(16). Integer checks of the finite ingredients."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate, product
from math import comb


def require(ok):
    if not ok:
        raise ArithmeticError('Spin action test failed')


def bridges(m, d):
    if abs(d) > m or (m+d) % 2:
        return 0
    return comb(m, (m+d)//2)


@lru_cache(maxsize=None)
def weight(m, d):
    """exp(m*(I(d/m) - log 2)), interpreted as one at m=d=0."""
    require(bridges(m, d) > 0)
    j = (m+d)//2
    return F(j**j * (m-j)**(m-j), m**m)


def counts():
    tested = 0
    for m in range(1, 161):
        for j in range(m+1):
            d = 2*j-m
            mass = bridges(m, d) * weight(m, d)
            require(1 <= mass*(m+1) and mass <= 1)
            require(16*m*mass*mass >= 1)
            tested += 1
    print('PASS | exact action prefactors', tested)


def refinement():
    splits = 0
    for m in range(2, 26):
        for a in range(1, m):
            b = m-a
            for d in range(-m, m+1, 2):
                count = 0
                for x in range(-a, a+1, 2):
                    y = d-x
                    if not bridges(b, y):
                        continue
                    finer = weight(a, x)*weight(b, y)
                    coarse = weight(m, d)
                    require(finer >= coarse)
                    require((finer == coarse) == (x*b == y*a))
                    count += bridges(a, x)*bridges(b, y)
                    splits += 1
                require(count == bridges(m, d))
    print('PASS | refinement and bridge splits', splits)


def reflect(word, h):
    n = 1 + list(accumulate(word)).index(h)
    return word[:n] + tuple(-x for x in word[n:])


def reflections():
    cases = pairs = 0
    for m in range(1, 13):
        found = Counter()
        for word in product((-1, 1), repeat=m):
            d = sum(word)
            for h in range(max(d, 1), 1+max(accumulate(word))):
                image = reflect(word, h)
                require(sum(image) == 2*h-d and reflect(image, h) == word)
                found[h, d] += 1
                cases += 1
        for d in range(-m, m+1, 2):
            for h in range(max(d, 1), m+1):
                require(found[h, d] == bridges(m, 2*h-d))
                pairs += 1
    print('PASS | reflected pairs and crossing counts', cases, pairs)


def maxima():
    tested = equality = 0
    for m in range(2, 27):
        for d in range(-m, m+1, 2):
            for h in range(max(0, d)+1, (m+d)//2+1):
                r = 2*h-d
                lhs = F(bridges(m, r), bridges(m, d))
                # Exponential envelope weakened by (1+x/64)^64 <= exp(x).
                require(lhs*(1+F(2*h*(h-d), 64*(m+1)))**64 <= 1)
                for a in range(h, m-h+d+1, 2):
                    value = weight(a, h)*weight(m-a, d-h)
                    optimum = weight(m, r)
                    require(value >= optimum)
                    require((value == optimum) == (r*a == h*m))
                    tested += 1
                    equality += int(value == optimum)
    print('PASS | first-contact action comparisons and exact ties', tested, equality)


if __name__ == '__main__':
    counts()
    refinement()
    reflections()
    maxima()
