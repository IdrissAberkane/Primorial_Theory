"""Physical factor laws at 97. Integer sieve, rational tags and exact marginals.

No asymptotic threshold is tested. For the information comparison we check
the constant likelihood ratio on the original support, without logarithms.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, isqrt, prod

P = 97
X = P**2
EXPECTED = {
    # Centre: (prime factors in increasing order, k, j).
    5082: ((13,17,23),2,2), 5862: ((11,13,41),3,3),
    6720: ((11,13,47),3,2), 6918: ((11,17,37),2,1),
    7578: ((11,13,53),3,1), 7842: ((11,23,31),2,0),
    8040: ((11,17,43),2,0), 8670: ((13,23,29),3,0),
    9060: ((13,17,41),2,0), 9138: ((13,19,37),2,0)
}


def log_bounds(t):
    """Truncate the positive atanh series and add a geometric remainder."""
    assert isinstance(t, Q) and t >= 1
    z = (t-1)/(t+1)
    a = 2*sum(z**i/i for i in range(1,16,2))
    return a, a + 2*z**17/(17*(1-z*z))


def mark(row):
    a,b,c = row
    gap = min(Q(b,a), Q(c,b))
    lo, hi = log_bounds(gap)
    k = 0
    while lo * 2**k <= 1:
        assert hi * 2**k < 1  # strict here for all ten rows
        k += 1
    lo, hi = log_bounds(Q(X,a*b*c))
    j = lo*2**k//1
    assert hi*2**k < j+1
    special = 4*X <= 5*a*b*c and gap > Q(5,4)
    return k, j, special


def physical():
    # Build the integer factor table first. Test every centre in the window.
    prime = [True]*(X+1)
    prime[:2] = [False,False]
    for q in range(2,isqrt(X)+1):
        if prime[q]:
            for n in range(q*q,X+1,q):
                prime[n] = False
    factors = [[] for _ in prime]
    for q in range(2,X+1):
        if prime[q]:
            for n in range(q,X+1,q):
                factors[n].append(q)
    assert prime[P] and 8**25 < X**6 < 9**25 and 12**25 < X**7 < 13**25
    B = {}
    for y in range(P+2,X):
        m = y+1
        row = tuple(factors[m])
        if not prime[m-2] or prod(row) != m:
            continue
        if row[0] <= 8 or sum(q <= 12 for q in row) >= 2:
            continue
        if len(row) == 2 and row[-1] <= P:
            continue
        B[y] = row
    counts = Counter(sum(q <= P for q in row) for row in B.values())
    assert counts == {0:187,1:102,3:10} and len(B) == 299
    singles = [row for row in B.values() if len(row)==2]
    assert all(a <= P < b for a,b in singles)
    assert all(len(row) <= 3 for row in B.values())
    triples = {y:row for y,row in B.items() if len(row)==3}
    assert all(max(row) <= P for row in triples.values())
    tags = {y:mark(row) for y,row in triples.items()}
    assert {y:(r,*tags[y][:2]) for y,r in triples.items()} == EXPECTED
    assert [y for y,t in tags.items() if t[2]] == [7842,8040,8670,9060,9138]
    print('PASS | 299 filtered centres at 97, degrees', sorted(counts.items()),
          '10 directed markers and 5 default triples')
    return singles,list(triples.values())


def reduce_support(triples):
    """Check all subfamilies by deleting vertices of incidence degree one."""
    alive = list(triples)
    trace = []
    while alive:
        degree = Counter(q for row in alive for q in row)
        nxt = [row for row in alive if all(degree[q]>1 for q in row)]
        assert len(nxt)<len(alive)
        alive = nxt
        trace.append(len(alive))
    return trace


def M(n,k):
    return prod((n+i)//k for i in range(k))


def extremal(rows):
    assert reduce_support(rows)==[4,2,0]
    for r in range(1,len(rows)+1):
        for family in combinations(rows,r):
            reduce_support(family)
    letters = sorted(set().union(*rows))
    assert len(letters)==12
    N=0
    for n in range(3,8):
        best=0
        for line in combinations_with_replacement(letters,n):
            counts=Counter(line)
            score=sum(counts[a]*counts[b]*counts[c] for a,b,c in rows)
            best=max(best,score)
            N+=1
        assert best==M(n,3)
    print('PASS | 1023 nonempty supports and',N,'factor multisets through length 7')


def compare(rows,n):
    """Balanced repetition or iid readout of one uniformly chosen row."""
    k=len(rows[0])
    base=Counter(w for row in rows for w in permutations(row))
    observed=Counter()
    for row in rows:
        mult=[1]*k if n is None else [(n+i)//k for i in range(k)]
        for w in product(range(k),repeat=k):
            copies=mult.copy()
            weight=1
            for i in w:
                weight*=copies[i]
                if n is not None:
                    copies[i]-=1
            observed[tuple(row[j] for j in w)]+=weight
    a,b=sum(base.values()),sum(observed.values())
    expected=Q(1,2) if k==2 else Q(2,9)
    if n is None:
        assert b==len(rows)*k**k
    else:
        expected=Q(M(n,k),comb(n,k))
        assert b==len(rows)*prod(n-i for i in range(k))
    assert all(Q(observed[w]*a,base[w]*b)==expected for w in base)
    assert sum(abs(base[w]*b-observed[w]*a) for w in base.keys()|observed.keys())==2*a*b*(1-expected)


def signed(rows):
    # The full set at 97 has six supported pairs on these four letters.
    # A null signed combination of product cubes saves some negative mass.
    a,b,c,d=13,41,11,17

    def atom(*indices):
        return tuple(sorted((i,Q(1,len(indices))) for i in indices))

    def cube(weights):
        result=Counter()
        for atom_law,mass in weights.items():
            assert sum(v for i,v in atom_law)==1
            for line in product(atom_law,repeat=3):
                result[tuple(i for i,v in line)]+=mass*prod(v for i,v in line)
        return result

    base=Counter()
    for row in rows:
        for i in range(1,4):
            for subset in combinations(row,i):
                base[atom(*subset)]+=Q((-1)**(3-i)*i**3,6*len(rows))
    corrected=base.copy()
    delta=Counter()
    delta[tuple(sorted(zip((a,b,c,d),(Q(1,3),Q(1,3),Q(1,6),Q(1,6)))))] = Q(1)
    delta[atom(a,b,c)]=delta[atom(a,b,d)]=-Q(1,2)
    delta[atom(a,c,d)]=delta[atom(b,c,d)]=-Q(1,4)
    delta[atom(c,d)]=Q(1,9)
    for i,j in product((a,b),(c,d)):
        delta[atom(i,j)]=Q(2,3)
        delta[tuple(sorted(((i,Q(8,15)),(j,Q(7,15)))))] = -Q(125,224)
    for i in (a,b):
        delta[atom(i)]=Q(1,84)
    for j in (c,d):
        delta[atom(j)]=-Q(5,144)
    residual=cube(delta)
    assert len(residual)==64 and all(v==0 for v in residual.values())
    for law,v in delta.items():
        corrected[law]+=v/5
    target=Counter({w:Q(1,60) for row in rows for w in permutations(row)})
    assert cube(corrected)==cube(base)==target
    assert sum(map(abs,base.values()))==9
    assert sum(map(abs,corrected.values()))==9-Q(23,1260)
    print('PASS | 64 zero coefficients, 60 target words, signed norm 9-23/1260')


def main():
    singles,triples=physical()
    extremal(triples)
    signed(triples)
    tests=0
    for rows in (singles,triples,triples[-5:]):
        k=len(rows[0])
        for n in [None,*range(k,19)]:
            compare(rows,n)
            tests+=1
    print('PASS |', tests,'full ordered marginals, exact variation and likelihood ratios')


if __name__=='__main__':
    main()
