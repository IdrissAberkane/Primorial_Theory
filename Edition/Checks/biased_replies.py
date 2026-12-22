"""Nonuniform reference coupling for CHOICE.THM004 on three squared starts."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

P = (3, 5, 7)
words = Counter(tuple((-u*u) % q for q in P) for u in range(105))
target = Counter(tuple((-u*u) % q for q in P) for u in range(105)
                 if all(gcd(u*u+j, 105) > 1 for j in (19, 20, 21)))
assert target == {(2,1,5):8, (0,4,6):4, (2,4,0):4, (0,0,5):2}
ref = [Counter((-u*u) % q for u in range(q)) for q in P]
for w in words:
    assert words[w] == ref[0][w[0]]*ref[1][w[1]]*ref[2][w[2]]


def visit(xs, x, y, mass, budget):
    if len(x) == 3:
        a, b = tuple(map(x.get, range(3))), tuple(map(y.get, range(3)))
        joint[a,b] += mass
        orders.add(tuple(x))
        loss[0] += mass * budget
        return
    i = next(j for j in ((0,1,2) if x.get(0) == 0 else (0,2,1)) if j not in x)
    q = P[i]
    S = ref[i]
    mu = {a: F(sum(k for w,k in xs.items() if w[i] == a), sum(xs.values())) for a in S}
    nu = {a: F(k,q) for a,k in S.items()}
    tv = sum(abs(mu[a]-nu[a]) for a in S)/2
    swap = sum(abs(mu[a]*nu[b]-nu[a]*mu[b]) for a,b in product(S, repeat=2))/2
    assert tv <= swap <= 2*tv
    # For 0<=b<=1, E exp(bI) <= 1+(e-1)b*tv <= exp((e-1)b*swap).
    assert 0 < F(3,q) <= 1
    common = {a: min(mu[a],nu[a]) for a in S}
    for a,b in product(S, repeat=2):
        m = common[a] if a == b else 0
        if tv:
            m += (mu[a]-common[a])*(nu[b]-common[b])/tv
        if m:
            visit({w:k for w,k in xs.items() if w[i]==a}, x|{i:a}, y|{i:b},
                  mass*m, budget+swap*F(3,q))


joint, orders, loss = Counter(), set(), [F(0)]
visit(target, {}, {}, F(1), F(0))
assert orders == {(0,1,2), (0,2,1)}
assert all(sum(joint[x,y] for y in words) == F(k,18) for x,k in target.items())
assert all(sum(joint[x,y] for x in target) == F(k,105) for y,k in words.items())
bill = sum(m*sum(F(3,q) for q,a,b in zip(P,x,y) if a != b) for (x,y),m in joint.items())
assert bill == loss[0] == F(717,1225)
# The weighted enlargement is measured on the Y marginal. Integer units
# of 1/35 allow an exact check at every possible threshold.
def distance(x,y):
    return sum(105//q for q,a,b in zip(P,x,y) if a != b)


nearest = {y:min(distance(x,y) for x in target) for y in words}
for radius in range(72):
    outside = F(sum(words[y] for y in words if nearest[y] > radius), 105)
    tail = sum(m for (x,y),m in joint.items() if distance(x,y) > radius)
    assert outside <= tail and F(radius,35)*tail <= bill
    assert all(nearest[y] <= radius or distance(x,y) > radius for x,y in joint)

print("PASS | two adaptive orders, 18 conditioned and 105 reference roots,",
      "weighted disagreement", bill, "exchange", loss[0])
