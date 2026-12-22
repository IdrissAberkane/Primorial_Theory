"""Independent exact tests for matching distinct clocks on the basic Fibonacci lists.

The finite graphs are small enough to compare the actual product law (by
dynamic programming), the auxiliary row law and the signed cycle expansion.
No estimates about large X are assumed in these tests.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import isqrt, prod


def cycles(vertices, arrows):
    """Directed simple cycles, up to rotation. Start at the smallest vertex."""
    def follow(path):
        for j in arrows[path[-1]]:
            if j == path[0]:
                yield path
            elif j > path[0] and j not in path:
                yield from follow(path+(j,))
    for i in vertices:
        yield from follow((i,))


def edges(c):
    return zip(c, c[1:]+c[:1])


def disjoint_count(cycles_found):
    """Count all assignments represented by disjoint cycles of a given digraph."""
    ways=Counter({frozenset():1})
    for c in cycles_found:
        for used,count in list(ways.items()):
            if used.isdisjoint(c):
                ways[used.union(c)]+=count
    return sum(ways.values())


def actual(rows, owners, bans):
    # For each prime, only the mask of rows hit matters. A state of the
    # dynamic program is the set of row subsets with a matching so far.
    ways=Counter({frozenset([0]):1})
    den=1
    for q,I in owners.items():
        counts=Counter()
        for a in range(q):
            if a not in bans.get(q,()):
                counts[tuple(i for i in I if rows[i][q]==a)]+=1
        den*=sum(counts.values())
        after=Counter()
        for choices,count in ways.items():
            for hit,mass in counts.items():
                # At most one new row can use this prime.
                extra={c | (1<<i) for c in choices for i in hit}
                after[choices.union(extra)]+=count*mass
        ways=after
    assert sum(ways.values())==den
    full=(1<<len(rows))-1
    return Q(sum(m for S,m in ways.items() if full in S),den)


def signed_sum(V,short,owners,rows,opts):
    # Draw a functional graph using the small choices, regardless of phase.
    # A two-cycle needs no agreement. A longer cycle requires agreement
    # at every prime and is thinned by an independent fair coin.
    graph={i:{} for i in V}
    for q in short:
        i,j=owners[q]
        assert j not in graph[i]
        graph[i][j]=graph[j][i]=q
    events={}
    for c in cycles(V,graph):
        qs=[graph[i][j] for i,j in edges(c)]
        if len(c)>2 and any(rows[i][q]!=rows[j][q] for (i,j),q in zip(edges(c),qs)):
            continue
        p=prod(opts[i].get(q,Q(0)) for i,q in zip(c,qs))
        if p:
            events[c]=p if len(c)==2 else p/2
    for c,p in events.items():
        if len(c)>2:
            assert events[c[:1]+c[:0:-1]]==p
    # Inclusion and exclusion over pairwise disjoint cycles.
    coefficients=Counter({frozenset():Q(1)})
    for c,p in events.items():
        for subset,weight in list(coefficients.items()):
            if subset.isdisjoint(c):
                coefficients[subset.union(c)]-=weight*p
    R=sum(coefficients.values())
    assert R<=prod(1-p for p in events.values())
    mu=max(sum(2**len(c)*p for c,p in events.items() if i in c) for i in V)
    if mu<=Q(1,2):
        bound={c:p/(1-mu)**len(c) for c,p in events.items()}
        for c,p in events.items():
            assert bound[c]*prod(1-b for d,b in bound.items()
                                  if c!=d and not set(c).isdisjoint(d))>=p
        assert R>=prod(1-b for b in bound.values())
    return R,events,mu


def experiment(rows,short,bans=None):
    """Off-list bans are fixed before the experiment. Zero is always permitted."""
    bans=bans or {}
    V=range(len(rows))
    owners={q:[i for i in V if q in rows[i]] for q in sorted(set().union(*rows))}
    for q,I in owners.items():
        assert all(0<=rows[i][q]<q for i in I)
        assert all(0<a<q for a in bans.get(q,()))
    shared={q for q,I in owners.items() if len(I)>1}
    d={q:q-len(bans.get(q,())) for q in owners}
    w=[{q:Q(int(a not in bans.get(q,())),d[q]) for q,a in row.items()} for row in rows]
    opts=[]
    total=Q(1)
    sigma=[]
    for i,row in enumerate(w):
        a=1-prod(1-u for q,u in row.items() if q not in shared)
        option={q:(1-a)*u for q,u in row.items() if q in shared and u}
        sigma.append(sum(u for q,u in row.items() if q in shared))
        if a:
            option[None]=a
        b=sum(option.values())
        assert b>0
        total*=b
        opts.append({q:t/b for q,t in option.items()})
    R,events,mu=signed_sum(V,short,owners,rows,opts)
    expected=actual(rows,owners,bans)
    mass=small=upper=clean=strong=Q(0)
    ambiguous=large_cycles=changed=0
    seen={}
    by_row=Counter()
    for chosen in product(*opts):
        p=prod(opts[i][q] for i,q in enumerate(chosen))
        mass+=p
        need=tuple(i for i in V if chosen[i] is not None)
        chosen_small=[q for q in chosen if q in short]
        if len(chosen_small)!=len(set(chosen_small)):
            continue
        arrows={i:[j for j in owners[q] if j!=i and rows[j][q]==rows[i][q]]
                for i,q in enumerate(chosen) if q is not None}
        arrows.update({i:[] for i in V if i not in need})
        cyc=list(cycles(V,arrows))
        h=sum(all(chosen[i] in short for i in c) for c in cyc)
        z=Q(1,2**h)
        small+=p*z
        for i in need:
            by_row[i]+=p*z
        T={chosen[i] for i in need}
        if len(need)!=len(T):
            continue
        occupied={q:rows[i][q] for i,q in enumerate(chosen) if i in need}
        J=sum(all(rows[i].get(q)==occupied[q] for i,q in zip(need,perm))
              for perm in permutations(T))
        assert J==disjoint_count(cyc)
        assert J>=2**h
        if J>1:
            ambiguous+=1
        if h==len(cyc):
            assert J==2**h
        else:
            large_cycles+=1
        key=(need,tuple(sorted(occupied.items())))
        value=(p,J,seen.get(key,(None,None,0))[2]+1)
        if key in seen:
            assert seen[key][:2]==value[:2]
        seen[key]=value
        upper+=p/J

        def no_extra(I):
            return prod((1-Q(len({rows[i][q] for i in owners[q] if i in I and w[i][q]}),d[q])
                         for q in shared-T),start=Q(1))
        # Unchosen shared primes may still hit rows with a private hit.
        loose,tight=no_extra(need),no_extra(V)
        assert loose>=1-sum(sigma[i] for i in need)
        assert tight>=1-sum(sigma)
        assert tight<=loose
        changed+=int(tight<loose)
        clean+=p*loose/J
        strong+=p*tight/J
    assert mass==1 and small==R
    assert all(J==n for p,J,n in seen.values())
    assert upper==sum(p for p,J,n in seen.values())
    assert strong<=clean<=expected/total<=upper<=small
    assert upper-clean<=sum(by_row[i]*sigma[i] for i in V)
    if mu<=Q(1,2):
        for i in V:
            assert by_row[i]<=R*(1-opts[i].get(None,0))/(1-mu)
    if short==shared:
        assert upper==small
    return expected,small*total,ambiguous,large_cycles,changed


def fibonacci(n):
    a,b=0,1
    for i in range(n):
        a,b=b,a+b
    return a


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def small_primes(X):
    # Generate by progression, then check against a scan of all primes.
    V=[p for p in range(X+1,2*X+1) if prime(p)]
    N={p:fibonacci(p) for p in V}
    R={p:min(isqrt(N[p]),X*X-1) for p in V}
    request={p:{} for p in V}
    for p in V:
        for sign in (-1,1):
            for q in range(2*p+sign,R[p]+1,2*p):
                if prime(q):
                    request[p][q]=(-N[p]*pow(2*p,-1,q))%q
    pairs={}
    for q in range(2,X*X):
        if not prime(q):
            continue
        I=[p for p in V if q<=R[p] and q%(2*p) in [1,2*p-1]]
        assert I==[p for p in V if q in request[p]]
        if len(I)<2:
            continue
        p,r=I
        assert (q%(2*p)==1)!=(q%(2*r)==1)
        assert (p,r) not in pairs
        equal=request[p][q]==request[r][q]
        assert equal==((r*N[p]-p*N[r])%q==0)
        pairs[p,r]=equal
    return len(pairs),sum(pairs.values())


def main():
    tri=[{5:0,13:0,19:0},{7:0,13:0,17:0},{11:0,17:0,19:0}]
    s={13,17,19}
    exact,weighted,ambig,large,changed=experiment(tri,s)
    assert exact==Q(20231,1616615) and weighted==Q(1223,95095)
    assert ambig==2 and large==0 and changed>0
    cases=0
    mixed=0
    # Each edge can be absent, compatible or incompatible before exclusions.
    for pattern in product(range(3),repeat=3):
        rows=[{q:0} for q in (5,7,11)]
        edges=set()
        for i,t in enumerate(pattern):
            if t:
                q=(13,17,19)[i]
                rows[i][q]=0
                rows[(i+1)%3][q]=t-1
                edges.add(q)
        for bans in ({},{13:{1},17:{1},19:{1}}):
            for short in (edges,edges-{19}):
                mixed+=experiment(rows,short,bans)[3]
                cases+=1
    assert mixed>0
    # A common large prime can send two arrows. Two large choices may
    # overlap a small cycle and prevent the naive count 2**(number of cycles).
    wide=[{**row,23:0,29:1} for row in tri]
    wide[0][31]=2
    _,_,_,large,changed=experiment(wide,s)
    assert large>0 and changed
    doubled=tri+[{23:0,37:0,43:0},{29:0,37:0,41:0},{31:0,41:0,43:0}]
    d=experiment(doubled,s|{37,41,43})
    assert d[2]>2
    rows=[{59:44,173:127},{173:66,257:168}]
    assert experiment(rows,{173})[0]==Q(487,2623199)
    assert experiment(rows,{173},{59:{8},257:{160}})[0]==Q(485,2568704)
    census=[small_primes(x) for x in (40,80,160,320)]
    assert [t for t,c in census]==[7,9,47,112]
    print('PASS |',cases,'triangle variants, double triangle, large fans, both laws on 29 and 43')
    print('PASS | small shared Fibonacci primes and compatible phases',census)


if __name__=='__main__':
    main()
