"""Exact cell and relabelling tests for the FINOGA projections.

Finite windows verify the identities on their own empirical envelopes. The
large-window envelope is an analytic input, not a finite-length assertion.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod


@lru_cache(None)
def power_ceiling(base, a, b):
    """Least integer at least base**(a/b), using no floating point."""
    target = base**a
    left, right = 0, 1 << ((target.bit_length()+b-1)//b)
    while right-left > 1:
        middle = (right+left)//2
        if middle**b < target:
            left = middle
        else:
            right = middle
    assert (right-1)**b < target <= right**b
    return right


def endpoints():
    # Minimal H at each of the indicated rational exponents. The largest
    # tested prime y may exceed every queried prime, or be smaller.
    axes = (2,3,5,7,11,13,17,19,23,29)
    checked = 0
    for a,b in [(64,15),(4267,1000),(1707,400),(1067,250),(8539,2000),
                (427,100),(5,1),(8,1),(2,1)]:
        for j in (1,2,3):
            for unseen in combinations(axes,j):
                d = prod(unseen)
                for y in axes:
                    if y in unseen:
                        continue
                    p = max(y, max(unseen))
                    h = power_ceiling(p,a+j*b,b)
                    w = p**j
                    B = power_ceiling(p,a,b)
                    c = power_ceiling(y,a,b)
                    n = h//d
                    assert d <= w and w*(B-1) < h < d*(n+1)
                    if y == p:
                        assert p*d <= (p-1)*w and p <= B
                        assert n >= B
                    else:
                        assert n >= B-1 >= c
                    assert n >= c
                    checked += 1
    return checked


def compare(leaves,n):
    """Each leaf records its denominator d and survivor count k.

    After scaling by n, its density against the CRT law is d*k.
    Its reference weight 1/d may vary over the leaves.
    """
    assert n > 0 and sum(k for d,k in leaves) == n
    blocks = defaultdict(list)
    for d,k in leaves:
        blocks[d].append(k)
    assert sum(F(len(block),d) for d,block in blocks.items()) == 1
    l = min(d*k for d,k in leaves)
    u = max(d*k for d,k in leaves)
    assert l <= n <= u
    haar = sum(F(max(0,n-d*k),n*d) for d,k in leaves)
    # Opposite ranks maximize the sum of absolute changes in each block.
    moved = 0
    for block in blocks.values():
        a = sorted(block)
        moved += sum(max(0,i-j) for i,j in zip(a,reversed(a)))
    change = F(moved,n)
    assert change <= F(min(n-l,u-n),n) <= F(u-l,u+l)
    if l == u:
        assert haar == change == 0
    else:
        bound = F((u-n)*(n-l),n*(u-l))
        assert haar <= bound
        # Compare with (sqrt(u)-sqrt(l))/(sqrt(u)+sqrt(l)) exactly.
        assert l*(1+bound)**2 <= u*(1-bound)**2
    return haar,change


def menus(q):
    return [frozenset(c) for size in range(min(q,3))
            for c in combinations(range(q),size)]


def histories():
    axes=(2,3,5,7)
    profiles = fixed = adaptive = hits = 0
    # Check every choice of active singleton or doubleton at one or two
    # primes. Include empty menus and every order of exposure.
    for length in (18,39,210):
        sites = tuple(range(73,73+length))
        for t in (1,2):
            for tested in permutations(axes,t):
                unread = tuple(p for p in axes if p not in tested)
                for masks in product(*(menus(p) for p in tested)):
                    E = sites
                    removed = 0
                    for q,mask in zip(tested,masks):
                        counts = Counter(x%q for x in E)
                        before = len(E)
                        E = tuple(x for x in E if x%q not in mask)
                        loss = sum(counts[i] for i in mask)
                        assert before == len(E)+loss
                        removed += loss
                        hits += 1
                    assert removed+len(E)==length
                    profiles += 1
                    if not E:
                        continue
                    for j in (1,2):
                        for chosen in combinations(unread,j):
                            d = prod(chosen)
                            counts = Counter(x%d for x in E)
                            leaves=[]
                            for r in range(d):
                                start = 73+(r-73)%d
                                N = len(range(start,73+length,d))
                                assert N in (length//d,-(-length//d))
                                reduced=[{(a-start)*pow(d,-1,p)%p for a in mask}
                                         for p,mask in zip(tested,masks)]
                                assert all(len(s)==len(m) for s,m in zip(reduced,masks))
                                pulled=sum(all(i%p not in s for p,s in zip(tested,reduced))
                                           for i in range(N))
                                assert pulled==counts[r]
                                leaves.append((d,pulled))
                            assess=compare(leaves,len(E))
                            if length==210:
                                assert assess==(0,0)
                            fixed += 1
                    if t == 1:
                        for first in unread:
                            if first > 3:
                                continue
                            # Stop, or read one of the other unused axes.
                            options = (1,)+tuple(q for q in unread if q != first)
                            for policy in product(options,repeat=first):
                                def answer(x):
                                    a=x%first
                                    return a,x%policy[a]
                                actual=Counter(map(answer,E))
                                ref=Counter(map(answer,range(210)))
                                leaves=[]
                                for a,q in enumerate(policy):
                                    for b in range(q):
                                        assert ref[a,b]*first*q == 210
                                        leaves.append((first*q,actual[a,b]))
                                assess=compare(leaves,len(E))
                                if length==210:
                                    assert assess==(0,0)
                                adaptive += 1
    return profiles,hits,fixed,adaptive


def example():
    for length,even,odd,h,m in [
        (18,[1,0,0,1,1],[0,0,0,1,1,1,0],F(17,35),F(5,6)),
        (39,[1,1,1,2,1],[1,1,1,1,1,1,1],F(6,65),F(1,13)),
    ]:
        E=[x for x in range(73,73+length) if x%3==0]
        leaves=[]
        worst=0
        for parity,q,counts in ((0,5,even),(1,7,odd)):
            actual=[sum(x%2==parity and x%q==r for x in E) for r in range(q)]
            assert actual==counts
            leaves.extend((2*q,k) for k in actual)
            worst+=max(sum(max(0,x-y) for x,y in zip(actual,other))
                       for other in permutations(actual))
        assert F(worst,len(E))==m
        assert compare(leaves,len(E))==(h,m)


if __name__ == '__main__':
    example()
    print('PASS | adaptive centres at lengths 18 and 39, Haar and relabelling costs')
    print('PASS |',endpoints(),'joint endpoint inequalities')
    print('PASS | %d histories, %d first-hit counts, %d joint tables, %d adaptive trees'
          % histories())
