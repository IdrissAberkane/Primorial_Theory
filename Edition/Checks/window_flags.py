"""One hidden window, named prime tests, and the first distinguishable order."""
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET
from itertools import combinations
from math import gcd, isqrt, prod

Q = (2, 3, 5, 7)
subsets = [s for k in range(1,5) for s in combinations(Q,k)]


def record(a, length):
    """Use only the individual endpoints. No assumptions on the flag laws."""
    return [sum(gcd(n*(n+2), prod(s)) == 1 for n in range(a, a+length))
            for s in subsets]


def histogram(a, length):
    return Counter(tuple(q for q in Q if (n+2) % q and n % q)
                   for n in range(a, a+length))


def project(table, chosen):
    result = Counter()
    for row, mass in table.items():
        result[tuple(q for q in row if q in chosen)] += mass
    return result


def distance(a,b):
    return sum((a-b).values())


def adaptive(a,b,unused,depth):
    """Twice the largest unnormalised TV, retaining the entire answer history."""
    if not depth:
        return abs(sum(a.values())-sum(b.values()))
    def split(c,q,v):
        return {key:n for key,n in c.items() if (q in key) == v}
    return max(sum(adaptive(split(a,q,v),split(b,q,v),unused-{q},depth-1)
                   for v in (False,True)) for q in unused)


def classes():
    windows = {18:(72,[210,96,4,2,2]), 40:(8,[210,40,6,2,2])}
    for length,(a,sizes) in windows.items():
        rows = [record(i,length) for i in range(210)]
        assert all(row == rows[(-i-length-1)%210] for i,row in enumerate(rows))
        for k,last in enumerate((0,4,10,14,15)):
            group = [i for i,row in enumerate(rows) if row[:last] == rows[a][:last]]
            assert len(group) == sizes[k]
            if k == 2:
                assert group == ([2,72,119,189] if length==18 else [8,23,146,161,188,191])
                assert [rows[i][-1] for i in group] == ([2,0,0,2] if length==18 else [4,3,3,4,5,5])
            if k == 3:
                assert group == [a,(-a-length-1)%210]
    # Confirm the labelled stages of the printed plate, including the empty end.
    image = ET.parse(Path(__file__).resolve().parents[1]/'Figures/window-flags.svg')
    numbers = [int(t.text) for t in image.iter() if t.tag.endswith('text') and t.text.isdigit()]
    assert numbers == [n for a in (2,72) for m in (6,30,210)
                       for n in range(a,a+18) if gcd(n*(n+2),m)==1]
    for a in (2,72):
        names = [str(n) for n in range(a,a+18) if gcd(n*(n+2),42)==1]
        phrase = (' and '.join(names) if len(names)>1 else 'only '+names[0])
        assert 'At '+str(a)+', keep '+phrase in list(image.getroot().itertext())
    u,v = histogram(2,18),histogram(72,18)
    costs = [distance(project(u,s),project(v,s)) for s in subsets]
    assert costs == [0]*10+[0,4,0,4,8]
    assert [adaptive(u,v,set(Q),k) for k in range(1,4)] == [0,0,8]
    assert record(2,18) == [9,6,11,13,3,5,6,4,4,7,2,2,3,3,2]
    assert record(72,18) == [9,6,11,13,3,5,6,4,4,7,2,1,3,2,0]
    # The same ten counts as the actual forty, realized with distinct sites.
    counts = [2,0,0,4,6,2,1,3,0,0,1,2,3,9,7,0]
    available = defaultdict(list)
    for n in range(210):
        key, = histogram(n,1)
        available[key].append(n)
    chosen = [n for s,c in zip([()]+subsets,counts) for n in available[s][:c]]
    assert len(set(chosen)) == 40
    assert [sum(gcd(n*(n+2),prod(s))==1 for n in chosen) for s in subsets[:10]+[Q]] == record(8,40)[:10]+[0]
    # All lengths of the wheel. Equal keys can contain several final counts.
    previous = [[0]*15 for _ in range(210)]
    step = [record(i,1) for i in range(210)]
    first = []
    for length in range(1,211):
        for i,row in enumerate(previous):
            previous[i] = [x+y for x,y in zip(row,step[(i+length-1)%210])]
        for k,idx in enumerate((0,4,10,14,15)):
            counts = {}
            if all(counts.setdefault(tuple(row[:idx]),row[-1]) == row[-1] for row in previous):
                first.append(k)
                break
    assert first[17] == 3 and first[39] == 4 and first[-1] == 0
    assert Counter(first) == {0:1,1:2,2:24,3:78,4:105}
    assert first[:-1] == first[-2::-1]
    print('PASS 210 lengths, 44100 phases, adaptive queries and a 40-site void')


def candidates(primes):
    """Store the passing offsets as bits, one row per prime. Intersect by AND."""
    p = primes[-1]
    length = p*p-p-2
    full = (1<<length)-1
    target = p+1
    ideal = []
    live = {0:()}
    modulus = 1
    peak = 1
    for q in primes:
        # Ones at 0, q, 2q, ... up to the last offset. Compute each row directly.
        base = ((1<<(((length+q-1)//q)*q))-1)//((1<<q)-1)
        def row(u):
            return full & ~((base<<(-u%q)) | (base<<((-u-2)%q)))
        physical = row(target)
        want = physical.bit_count()
        pairs = [(old & physical).bit_count() for old in ideal]
        inverse = pow(modulus,-1,q)
        next_live = {}
        for u in range(q):
            mask = row(u)
            if mask.bit_count()!=want:
                continue
            for z,old in live.items():
                if all((x & mask).bit_count()==n for x,n in zip(old,pairs)):
                    lift = z + modulus*((u-z)*inverse % q)
                    assert lift not in next_live
                    next_live[lift] = old+(mask,)
        live = next_live
        ideal.append(physical)
        modulus *= q
        peak = max(peak,len(live))
    actual = target%modulus
    def reverse(z):
        return (-z-length-1)%modulus
    assert actual in live and all(reverse(z) in live for z in live)
    assert reverse(actual)!=actual
    def total(rows):
        bits = full
        for row in rows:
            bits &= row
        return bits.bit_count()
    def triples(rows):
        return [(x&y&z).bit_count() for x,y,z in combinations(rows,3)]
    result = {z:total(rows) for z,rows in live.items()}
    final = {actual,reverse(actual)}
    if len(live)>2:
        control = triples(ideal)
        final = {z for z,rows in live.items() if triples(rows)==control}
    assert {result[z] for z in final} == {result[actual]}
    def prime(n):
        return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    near = {target}
    if prime(p+2) and prime(p*p-2):
        near.add(p)
        if prime((p*p-3)//2):
            near.add(p-1)
    if p in (5,17):
        near.add(p+2)
    assert near == {z for z in live if abs(z-target)<p-2}
    assert final == near | {reverse(z) for z in near}
    for z in near:
        leaving,entering = sorted((z,target))
        def words(u):
            return [gcd(n*(n+2),modulus) for n in range(u,u+entering-leaving)]
        assert words(leaving) == words(leaving+length)
    if p==7:
        assert [triples(live[z]) for z in (8,23,188)] == [
            [5,5,9,6],[4,5,9,6],[5,5,9,7]]
    if p==17:
        for z,rows in live.items():
            n = (rows[0]&rows[1]&rows[primes.index(13)]).bit_count()
            assert n == (39 if z in final else 38)
    assert result[actual] == sum(gcd(n*(n+2),modulus)==1 for n in range(target,target+length))
    assert min(result.values())>0
    return len(live),min(result.values()),max(result.values()),result[actual],len(final),peak


def legendre():
    primes = [q for q in range(2,314) if all(q%j for j in range(2,isqrt(q)+1))]
    outcomes = {p:candidates(primes[:i+1]) for i,p in enumerate(primes) if p>=5}
    assert len(outcomes)==63 and max(r[5] for r in outcomes.values())==2310
    assert {p:r[:5] for p,r in outcomes.items() if r[0]>2} == {
        5:(4,2,2,2,4), 7:(6,3,5,4,2), 17:(12,12,15,15,4),
        29:(6,28,28,28,6), 71:(4,120,120,120,4), 107:(4,217,217,217,4),
        191:(4,540,540,540,4), 239:(6,763,763,763,6)}
    assert outcomes[313][3]==1183
    print('PASS 63 Legendre windows, 55 phase pairs, 61 rigid counts at order two, 63 at three')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    classes()
    legendre()
