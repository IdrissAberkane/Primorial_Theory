"""Arithmetic checks for the marked populations in Alignment. No asymptotic verification."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import xml.etree.ElementTree as ET


def hit(x, t, q):
    return (x - t) ** 2 % q == 1


def subsets(a):
    for k in range(len(a)+1):
        yield from combinations(a, k)


def small():
    xs, qs = (168, 318, 360), (11, 13, 19)
    assert all(21 <= x <= 360 and gcd(x*x-1, 210*17) == 1 for x in xs)
    labels = [tuple(q for q in qs if hit(x, 0, q)) for x in xs]
    assert labels == [(13,), (11,), (19,)] and all((x+1) % d[0] == 0 for x, d in zip(xs, labels))
    def rows(t):
        return [[x for x in xs if hit(x, t, q)] for q in qs]
    assert rows(13) == [[168], [168], [318]]
    assert rows(-2) == [[318,360],[168],[168,360]]
    assert [t for t in range(-60,61) if all(rows(t))] == [-57,-44,-42,-2,0,13,57]
    assert [x for x in range(21,361) if gcd(x*x-1,210*17*prod(qs)) == 1]
    figure = ET.parse(Path(__file__).resolve().parents[1]/'Figures'/'alignment.svg')
    marked = {(int(n.get('data-t')), int(n.get('data-q')), int(n.get('data-x')))
              for n in figure.iter() if n.get('data-x')}
    assert marked == {(t,q,x) for t in (0,-2,13) for q in qs for x in xs if hit(x,t,q)}
    def score(u):
        return sum(set(d) <= set(u) for d in labels) * prod(F(q-2,q)**2 for q in u)
    assert score(qs) == max(map(score, subsets(qs)))


def thin():
    ps = (11,13,17,19,23)
    labels = [set(d) for d in subsets(ps) if d] + [{11,17}, {19}]
    for a in range(2,7):
        weights = {q:F(q-2,q)**a for q in ps}
        average = sum(sum(d <= set(u) for d in labels) * prod(weights[q] for q in u)
                      * F(1,a)**len(u) * F(a-1,a)**(len(ps)-len(u)) for u in subsets(ps))
        factored = prod((a-1+w)/a for w in weights.values()) * sum(
            prod(weights[q]/(a-1+weights[q]) for q in d) for d in labels)
        assert average == factored
    degrees = [1,2,3,4,5,6,7,8,2,5,3]
    for d in range(1,9):
        assert sum(prod(F(k-j,d-j) for j in range(1,9) if j!=d)
                   for k in degrees) == degrees.count(d)


def turns():
    xs, qs = list(range(17,162,4)), (11,13,17)
    for sign, d, length in product((1,-1), (1,2,3,6,10), (7,27,93)):
        for v in range(d):
            load = sum(hit(x + sign*j,0,q) for x in xs for j in range(1,length+1)
                       if (x + sign*j)%d == v for q in qs)
            via_turns = 0
            for u in range(d):
                group = [x for x in xs if x%d==u]
                offsets = [sign*j for j in range(1,length+1) if (u+sign*j)%d==v]
                for q in qs:
                    full, tail = divmod(len(offsets),q)
                    via_turns += 2*full*len(group)
                    via_turns += sum(hit(x+j,0,q) for x in group for j in offsets[:tail])
            assert load == via_turns
    for A in (range(87), range(-250,500,18), [0,1,13,26,78,100]):
        lhs = sum(F(sum(k*k for k in Counter(t%q for t in A).values()), q) for q in qs)
        assert lhs == sum(F(1,q) for q in qs for t in A for u in A if (t-u)%q==0)


def square():
    ps = (2,3,5,7)
    p = {q:F(1 if q==2 else 2,q) for q in ps}
    V = prod(1-p[q] for q in ps)
    for limit in [1,2,5,8,10,20,210]:
        terms = [d for d in subsets(ps) if prod(d)<=limit]
        P = V * sum(prod(p[q]/(1-p[q]) for q in d) for d in terms)
        total = 0
        for x in range(prod(ps)):
            A = sum(prod((p[q]-int(hit(x,0,q)))/(1-p[q]) for q in d) for d in terms)
            U = (V*A/P)**2
            assert U >= int(not any(hit(x,0,q) for q in ps))
            total += U
        assert total == prod(ps)*V/P


if __name__ == '__main__':
    small()
    thin()
    turns()
    square()
    print('PASS | three-site shifts, eight degrees, thinning, collision pairs, progression turns and upper squares')
