"""Independent counts for the opening example, Chapter 25 (4b)."""
from collections import Counter
from math import gcd


def positions(start, length, modulus):
    return [n for n in range(start, start+length) if gcd(n*(n+2), modulus) == 1]


def verify():
    survivors = positions(0, 210, 210)
    assert survivors == [11,17,29,41,59,71,101,107,137,149,167,179,191,197,209]
    counts = Counter()
    empty = []
    pairs = Counter()
    for a in range(210):
        prior = positions(a, 30, 30)
        assert len(prior) == len({n%7 for n in prior}) == 3
        kept = positions(a, 30, 210)
        lost = sorted(set(prior)-set(kept))
        if len(lost) == 2:
            x,y = lost
            assert y-x == 12 and x%7 == 0 and y%7 == 5
            pairs[x%210] += 1
        counts[len(kept)] += 1
        if not positions(a, 29, 210):
            empty.append(a)
    assert pairs == {77:18,119:18}
    assert counts == {1:36,2:108,3:66}
    assert empty == [72,108]
    # Reverse the order of selection. A window is counted once for each passing site.
    incidences = Counter((n-offset)%210 for n in survivors for offset in range(30))
    conditioned = Counter(a for a in range(210) for t in range(30)
                          if (a+t)%210 in survivors)
    assert conditioned==incidences and sum(conditioned.values())*14==210*30
    assert len(incidences)==210 and sum(incidences.values())==450
    assert all(incidences[a]==len(positions(a,30,210)) for a in range(210))
    marked = Counter()
    for j in incidences.values():
        marked[j] += j
    assert marked=={1:36,2:216,3:198}
    assert [25*marked[j] for j in (1,2,3)]==[450*n for n in (2,12,11)]
    assert sum(marked[j]//j for j in marked)==210
    for h in range(1,212):
        direct = [len(positions(a,h,210)) for a in range(210)]
        assert sum(direct) == h*len(survivors)
        gaps = [b-a for a,b in zip(survivors,survivors[1:]+[survivors[0]+210])]
        assert direct.count(0) == sum(max(g-h,0) for g in gaps)
    print('PASS 210 starts, 211 lengths, two double removals,', sorted(counts.items()))


if __name__ == '__main__':
    verify()
