"""Recount the weighted packets at 12 and the signed pairs in Figures 18.3 and 18.5."""
from collections import Counter
from fractions import Fraction as F


def costs(counts):
    # Extract one vote of each still present label at a time.
    remaining = [counts[i] for i in range(3)]
    full = 0
    partial = F(0)
    while any(remaining):
        width = sum(x > 0 for x in remaining)
        full += int(width == 3)
        partial += width * (1-F(width,3))
        remaining = [max(0,x-1) for x in remaining]
    mean = F(sum(counts.values()),3)
    actual = sum(max(counts[i]-mean,0) for i in range(3))
    return full, 2*(mean-full), partial, actual


def divisors():
    labels = [i for i in range(1,13) if 12 % i == 0]
    equal = Counter(d%3 for d in labels)
    weighted = Counter(d%3 for d in labels for _ in range(12//d))
    assert equal == {0:3,1:2,2:1} and weighted == {0:7,1:15,2:6}
    assert costs(equal) == (1,2,F(4,3),1)
    assert costs(weighted) == (6,F(20,3),6,F(17,3))


def exchange(lo,hi,strict=False):
    cells = []
    for n in range(lo,hi):
        for q in (3,5,7,11,13,17,19):
            if q*q+strict <= n:
                r = 2*(n%q)
                s = 0 if r == 0 else (1 if r < q else -1)
                cells.append((n,q,s))
    answers = []
    for label in (lambda n,q: (),lambda n,q:q,lambda n,q:n,lambda n,q:(n,q)):
        direct, swapped, totals = Counter(), Counter(), Counter()
        for n,q,s in cells:
            key = label(n,q)
            direct[key,s,-s] += 1
            swapped[key,-s,s] += 1
            totals[key] += s
        loss = sum((direct-swapped).values())
        assert loss == sum(map(abs,totals.values()))
        answers.append(loss)
    return len(cells), answers


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    divisors()
    assert exchange(400,465) == (455,[6,14,128,394])
    assert exchange(100,200) == (410,[8,8,140,332])
    assert exchange(100,200,True) == (408,[8,8,140,332])
    print('PASS two divisor laws, 1273 spin cells and four choices of label in each window')
