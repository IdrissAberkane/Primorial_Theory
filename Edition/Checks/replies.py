"""Exact conditional coupling on 210, with the next prime chosen from past X replies."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


PRIMES = (2, 3, 5, 7)
P = prod(PRIMES)


def target():
    """Both translated intervals of twin centres must be empty."""
    event = [x for x in range(P)
             if all(gcd((n + shift + x)**2 - 1, P) > 1
                    for n in range(73, 91) for shift in (0, 6))]
    assert event == list(range(6)) + list(range(36, 42))
    return event


def kernel(mu):
    """Swap defect of the product pair and a separate maximal coupling."""
    q = len(mu)
    u = F(1, q)
    assert min(mu) >= 0 and sum(mu) == 1
    tv = sum(abs(p - u) for p in mu) / 2
    swap = sum(abs(p*u - u*t) for p, t in product(mu, repeat=2)) / 2
    assert tv <= swap <= 2*tv
    shared = [min(p, u) for p in mu]
    assert sum(shared) == 1 - tv
    joint = Counter()
    for r, s in product(range(q), repeat=2):
        mass = shared[r] if r == s else 0
        if tv:
            mass += (mu[r] - shared[r]) * (u - shared[s]) / tv
        if mass:
            assert mass > 0
            joint[r, s] = mass
    for r in range(q):
        assert sum(joint[r, s] for s in range(q)) == mu[r]
        assert sum(joint[s, r] for s in range(q)) == u
    assert sum(m for (r, s), m in joint.items() if r != s) == tv
    return joint, tv, swap


def distance(x, y):
    """Reciprocal-prime distance in integer units of 1/210."""
    return sum(P // q for q in PRIMES if x % q != y % q)


def couple(event):
    """Read 5 first. The last X reply indexes the sorted list of unread primes."""
    pairs, orders = Counter(), set()
    tv_bill = swap_bill = F(0)

    def visit(xs, ys, order, index, prob):
        nonlocal tv_bill, swap_bill
        remaining = [q for q in PRIMES if q not in order]
        if not remaining:
            assert len(xs) == len(ys) == 1
            pairs[xs[0], ys[0]] += prob
            orders.add(order)
            return
        q = remaining[index % len(remaining)]
        x_parts = [[x for x in xs if x % q == r] for r in range(q)]
        y_parts = [[y for y in ys if y % q == s] for s in range(q)]
        assert all(len(part)*q == len(ys) for part in y_parts)
        # Q is uniform on the successful words consistent with the X history.
        joint, tv, swap = kernel([F(len(part), len(xs)) for part in x_parts])
        tv_bill += prob * tv / q
        swap_bill += prob * swap / q
        for (r, s), mass in joint.items():
            visit(x_parts[r], y_parts[s], order + (q,), r, prob*mass)

    visit(event, range(P), (), PRIMES.index(5), F(1))
    assert len(orders) == 5 and len(pairs) == 616 and sum(pairs.values()) == 1
    assert all(sum(pairs[x, y] for y in range(P)) == F(1, len(event)) for x in event)
    assert all(sum(pairs[x, y] for x in event) == F(1, P) for y in range(P))
    expected = sum(mass * distance(x, y) / P for (x, y), mass in pairs.items())
    assert expected == tv_bill <= swap_bill <= 2*tv_bill
    assert expected == swap_bill == F(105067, 264600)
    return pairs, orders, expected, swap_bill


def enlarged(event, pairs, expected):
    nearest = [min(distance(x, y) for x in event) for y in range(P)]
    assert Counter(nearest) == {0: 12, 30: 72, 42: 36, 70: 20, 72: 70}
    integral = F(0)
    # Check the inclusion even at equality, then the tail and Markov bounds.
    # The integer radii include every possible change of either event.
    for radius in range(max(distance(0, y) for y in range(P)) + 1):
        near = {y for y in range(P) if nearest[y] <= radius}
        tail = F(0)
        for (x, y), mass in pairs.items():
            if distance(x, y) <= radius:
                assert x in event and y in near
            else:
                tail += mass
        assert 1 - F(len(near), P) <= tail
        assert F(radius, P)*tail <= expected
        integral += (1 - F(len(near), P)) / P
    assert integral == F(sum(nearest), P*P) == F(2528, 11025) <= expected
    return Counter(nearest)


if __name__ == '__main__':
    # A two-valued reply can give equality. These three-valued laws approach
    # the factor two and exercise the strict inequality as well.
    for q in (3, 5, 7, 31):
        _, tv, swap = kernel([F(0), F(2, q)] + [F(1, q)]*(q-2))
        assert tv == F(1, q) and swap == F(2*(q-1), q*q)
    event = target()
    pairs, orders, expected, swap_bill = couple(event)
    shells = enlarged(event, pairs, expected)
    print(f"PASS | {len(event)} conditioned words, {P} uniform words, "
          f"{len(orders)} adaptive orders, {len(pairs)} coupled pairs, "
          f"mean disagreement {expected}, swap bill {swap_bill}, "
          f"nearest shells {sorted(shells.items())}.")
