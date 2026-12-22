"""One fresh bit in Figure 13.3. Count visits before any normalization."""
from collections import Counter
from fractions import Fraction as F
from math import gcd


def check():
    # Figure 13.3, rows indexed modulo three and columns modulo five.
    even = [[1,1,1,1,1], [1,2,2,0,0], [1,0,0,2,2]]
    odd = [[1,1,1,1,1], [1,0,0,2,2], [1,2,2,0,0]]
    sites = range(210)
    labels = (0, 1)
    draws = [x for x in sites for _ in range((even,odd)[x%2][x%3][x%5])]
    assert len(draws) == 210
    trials = [(z,(x+105*z)%210) for z in labels for x in draws]
    law = Counter(trials)
    assert len(trials) == 420
    for z,n in law:
        assert n%2 != (n+105)%2 and n%105 == (n+105)%105

    def spin(n,q):
        r = n%q
        return 0 if r == 0 else 1 if 2*r < q else -1

    def h(n):
        return (-1)**n*spin(n,3)*spin(n,5)

    def defect(p, flip):
        # TV against the law obtained by this involution.
        return F(sum(max(0,v-p[flip(k)]) for k,v in p.items()),sum(p.values()))

    for n in sites:
        assert (law[0,n],law[1,n]) == (1+h(n),1-h(n))
        assert abs(h(n)) == h(n)**2 == int(gcd(n,15)==1)
    for z in labels:
        cells = Counter(law[z,n] for n in sites)
        assert cells == {2:56, 1:98, 0:56}
        assert F(sum((law[z,n]-1)**2 for n in sites),210) == F(8,15)
        # Entropy gain in units of log(2), by counting the doubled cells.
        assert F(2*cells[2],210) == F(8,15)
    for d in range(1,211):
        if 210%d:
            continue
        projected = Counter((z,n%d) for z,n in trials)
        seen = defect(projected, lambda a: (1-a[0],a[1]))
        assert seen == (0 if d%30 else F(8,15))
    assert Counter(n for z,n in trials) == Counter({n:2 for n in sites})

    def test(n,primes):
        return all(n%p and (n+2)%p for p in primes)

    def through_five(a,b):
        return [(z,n) for z,n in trials if a<=n<b and test(n,(2,3,5))]

    def rows(observations):
        visits = Counter(observations)
        names = sorted(set(n for z,n in visits))
        return names, [[visits[z,n] for n in names] for z in labels]

    left = through_five(72,90)
    assert rows(left) == ([77,89], [[2,0],[0,2]])
    assert not any(test(n,(7,)) for z,n in left)
    marked = Counter((z,(n+1)%7,(-1-n)%7) for z,n in left)
    assert marked == {(0,1,6):2, (1,6,1):2}
    assert defect(marked,lambda a: (a[0],a[2],a[1])) == 1
    assert defect(Counter((a,b) for z,a,b in marked.elements()),lambda a: a[::-1]) == 0

    physical = through_five(8,48)
    passed = [(z,n) for z,n in physical if test(n,(7,))]
    assert rows(physical) == ([11,17,29,41,47], [[2,2,0,2,2],[0,0,2,0,0]])
    assert rows(passed) == ([11,17,29,41], [[2,2,0,2],[0,0,2,0]])
    old,new = [Counter(z for z,n in obs) for obs in (physical,passed)]
    assert old == {0:8,1:2} and new == {0:6,1:2}
    rates = [F(new[i],old[i]) for i in labels]
    posterior = [F(old[i],len(physical)) for i in labels]
    assert rates == [F(3,4),1] and posterior == [F(4,5),F(1,5)]
    assert sum(rates)/2 == F(7,8)
    for obs, pooled_tv, kept_tv in ((physical,F(2,5),F(4,5)),(passed,F(1,4),F(3,4))):
        marked = Counter((z,(n+1)%7,(-1-n)%7) for z,n in obs)
        pooled = Counter((a,b) for z,a,b in marked.elements())
        assert defect(marked,lambda a: (a[0],a[2],a[1])) == kept_tv
        assert defect(pooled,lambda a: a[::-1]) == pooled_tv
    assert [(n+1)%7 for n in rows(physical)[0]] == [5,4,2,0,6]
    assert sum(p*r for p,r in zip(posterior,rates)) == F(len(passed),len(physical)) == F(4,5)

    # Sum signed weights by independent modular and endpoint tests.
    live = {n for n in sites if test(n,(2,3,5,7))}
    assert Counter(n%30 for n in live) == {11:5,17:5,29:5}
    assert [h(n) for n in (11,17,29)] == [1,1,-1]
    d = F(sum(h(n) for n in live),210)
    assert d == F(1,42)
    B = [F(0)]
    for n in sites:
        B.append(B[-1]+d-(h(n) if n in live else 0))
    assert B[8] == F(4,21) and B[48] == -F(6,7) and B[210] == 0
    assert 40*d+B[8]-B[48] == F(new[0]-new[1],2) == 2
    for a in sites:
        signed = 0
        for L in range(1,211):
            n = (a+L-1)%210
            if gcd(n*(n+2),210) == 1:
                signed += law[0,n]-law[1,n]
            assert F(signed,2) == L*d+B[a]-B[(a+L)%210]
    print('PASS 420 labelled visits, all 16 divisors, mirror TV 0 and 1, seven at 4/5, 44100 signed cut identities')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    check()
