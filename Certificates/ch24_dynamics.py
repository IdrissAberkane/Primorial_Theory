"""Stationary tables, actual trees and finite records for (33)–(40)."""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from fractions import Fraction


def inverse(v,j,B,D):
    return (D*v+(-D*j)%B)


def first_tables():
    # Exhaust every label assignment, including those outside the Haar family.
    B,D = 16,9
    tables = Counter()
    checks = 0
    for ds in product([1,9],repeat=15):
        if D not in ds:
            continue
        d = ds+(1,)
        # Image counts modulo nine under one step on 9 × 16 uniform cells.
        bins = [d.count(1)]*9
        for j,q in enumerate(d):
            if q==D:
                bins[inverse(0,j,B,q)*pow(B,-1,D)%D] += D
        stable = bins == [16]*9
        offsets = Counter(inverse(0,j,B,q)%D for j,q in enumerate(d) if q==D)
        assert stable == (offsets == Counter(range(9)))
        checks += 1
        if not stable:
            continue
        roots = [x for x in range(1,B+1) if inverse(x,x%B,B,d[x%B])==B*x]
        assert roots in [[1],[1,2]]
        tables[len(roots)] += 1
        yield d,roots
    assert checks==32767 and tables == Counter({1:32, 2:32})


def layers():
    total = 0
    for d, roots in first_tables():
        for root in roots:
            level = {root}
            for h in range(1,4):
                nxt = []
                for x in level:
                    children = [(16*x-(-j*q)%16)//q for j,q in enumerate(d)
                                if (16*x-(-j*q)%16)%q==0]
                    assert len(children)==8
                    nxt.extend(y for y in children if y!=x)
                assert len(nxt)==len(set(y%16**h for y in nxt))==7*8**(h-1)
                level = set(nxt)
                total += len(level)
    return total


def stationary():
    B,D = 256,243
    labels = [(-pow(D,-1,B)*x)%B for x in range(B)]
    families=Counter()
    for bits in product([0,1],repeat=12):
        picks = [labels[i+(bits[i-1]*D if 1<=i<=12 else 0)] for i in range(D)]
        assert 255 not in picks and len(set(picks))==D
        assert {(-j*D)%B%D for j in picks}==set(range(D))
        d = [1]*B
        for j in picks:
            d[j] = D
        roots = [x for x in range(1,B) if inverse(x,x,B,d[x])//B==x]
        assert roots==list(range(1,len(roots)+1))
        families[len(roots)]+=1
    assert families==Counter({18:2048,19:2048})
    return sum(families.values())


def record_check():
    tests=0
    for swap in [2,3]:
        ds = [9 if j in {0,1,swap,5,7,8,10,12,14} else 1 for j in range(16)]
        for t in (1,2,3):
            records=defaultdict(list)
            # Record an inverse affine composition by its numerator parameters.
            for labels in product(range(16), repeat=t):
                p,s=1,0
                for i,j in enumerate(labels):
                    p,s=ds[j]*p,ds[j]*s+((-ds[j]*j)%16)*16**i
                records[tuple(j if ds[j]==1 else None for j in labels)].append((p,s))
            for Q in (3,9,27,81,243):
                total = Fraction()
                multiplier = pow(16**t,-1,Q)
                for record,actions in records.items():
                    k=record.count(None)
                    assert len(actions)==9**k
                    # Distinct output images exactly reproduce the old coarse partition.
                    cells = Counter((s*multiplier)%Q for p,s in actions)
                    assert len(cells)==min(Q,9**k)
                    assert len(set(cells.values()))==1
                    if 9**k<=Q:
                        assert len({i%(9**k) for i in cells})==9**k
                    for y in range(min(Q,11)):
                        shift=y*9**k*multiplier%Q
                        assert any((x+shift)%Q in cells for x in cells) == (y%max(1,Q//9**k)==0)
                        tests+=1
                    total += Fraction(len(actions),16**t)*(1-Fraction(len(cells),Q))
                exact=sum(Fraction(comb(t,k)*7**(t-k)*9**k,16**t)*(1-Fraction(min(9**k,Q),Q))
                          for k in range(t+1))
                assert total==exact
                if Q==27 and t==2:
                    assert total==Fraction(1771,3456)
    return tests


if __name__=='__main__':
    print(f'PASS CH24 E | 32767 radix-16 tables, {layers()} descendants, '
          f'{stationary()} radix-256 tables, {record_check()} inverse comparisons')
