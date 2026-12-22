"""Arithmetic of the ancestor exchange. All comparisons are exact.

The two-step tests use complete descendant lists, not a truncated tree.
The report tests use small separate probability tables to check (M4).
"""
from fractions import Fraction as F
from collections import Counter
from itertools import product


def children(y):
    # Include the parent loop for clipping at the root.
    result = {'V': 4*y+1}
    for letter, b in [('A', 2), ('C', 4)]:
        z, r = divmod(b*y-1, 3)
        if r == 0:
            result[letter] = z
    return result


def two_steps(y):
    rows = {a+b: z for a, x in children(y).items() for b, z in children(x).items()}
    assert len(set(rows.values())) == len(rows)
    return rows


def ratios():
    assert F(1, 16)**2+2*F(2, 5)**2+F(11, 14)**4 < F(3, 4)
    path = (1, 5, 3, 13, 17, 11)
    assert all(z in children(y).values() for y, z in zip(path, path[1:]))
    assert two_steps(1) == {'VV': 21, 'VA': 3, 'CV': 5, 'CC': 1}
    h = {1: 'CC', 2: 'AC', 4: 'CA', 8: 'AA'}
    earlier = {}
    observed = {}
    for y in range(3, 18003, 2):
        r = y % 9
        rows = two_steps(y)
        horizontal = [w for w in rows if 'V' not in w]
        assert horizontal == ([h[r]] if r in h else [])
        terms = {w: F(3*y+1, 3*z+1) for w, z in rows.items()}
        if r in earlier:
            assert terms.keys() == earlier[r].keys()
            assert all(v <= earlier[r][w] for w, v in terms.items())
        earlier[r] = terms
        score = sum(v*v for v in terms.values())
        if r in {2, 4, 8}:
            assert terms[h[r]] > F(9, 8)
        else:
            assert score < F(3, 4)
        if y in (5, 11):
            observed[y] = score
    assert observed == {5: F(1049, 6400), 11: F(2470521, 1517824)}
    lower = F(2, 256)*min(F(1, 4)*F(4, 16)**2, F(17, 64)*F(4, 34)**2)
    assert lower == F(1, 34816)
    print('PASS 9000 nonroot comparisons, clipping at 1 and loss at 5 and 11')


def reports():
    # Keep integer masses. For each of three labels, m is its count
    # among true answers, n its frequency among all original answers.
    count = 0
    for v in product(range(4), repeat=6):
        m, other = v[:3], v[3:]
        t = sum(m)
        total = sum(v)
        if not 0 < t < total:
            continue
        n = [u+w for u, w in zip(m, other)]
        def loss(labels):
            tab = Counter()
            mu, nu = Counter(), Counter()
            for i, z in enumerate(labels):
                mu[z] += m[i]
                nu[z] += n[i]
                for b in (0, 1):
                    for fresh in (0, 1):
                        tab[z, b, fresh] += (m[i] if b else other[i]) * (t if fresh else total-t)
            raw = sum(max(0, p-tab[z, b, a]) for (z, a, b), p in tab.items())
            assert raw == sum(abs(total*mu[z]-t*nu[z]) for z in nu)
            return raw
        full = loss(range(3))
        assert loss([0, 0, 0]) == 0
        assert loss([t*n[i] > total*m[i] for i in range(3)]) == full
        for i in range(3):
            assert loss([j==i for j in range(3)]) <= full
        count += 1
    print('PASS', count, 'binary tables with three labels and independent copies')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    ratios()
    reports()
