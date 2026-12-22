"""Two reflections, from primitive clock readings to actual Legendre windows."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd, isqrt, prod
from pathlib import Path
from xml.etree import ElementTree as ET


def loss(w, t):
    return sum(max(n-w[(2*t-x) % len(w)], 0) for x, n in enumerate(w))


def path(d, a, b):
    # Traverse the actual edges, stopping when the next mirror fixes a point.
    xs, t = [a], b
    while True:
        y = (2*t-xs[-1]) % d
        if y == xs[-1]:
            break
        assert y not in xs
        xs.append(y)
        t = a+b-t
    assert xs[-1] == b and len(xs) == d//gcd(d, b-a)
    return xs


def check_clocks():
    arcs = cuts = laws = 0
    for d in range(3, 32, 2):
        one_half = (d+1)//2
        for step in range(1, d):
            if gcd(d, step)>1:
                continue
            c = (step*step+1) % d  # translations merely relabel the clock
            for k in range(1, d):
                g = gcd(k,d)
                q, r = d//g, k//g
                a = (c-step*one_half)%d
                b = (a+k*step)%d
                F = {(c+j*step)%d for j in range(k)}
                left, right = {}, {}
                for j in range(d):
                    x = (c+j*step)%d
                    left[x] = j//g-q//2
                    right[x] = (j//g-r)%q-q//2
                for x in range(d):
                    assert left[x]+left[(2*a-x)%d]==0
                    assert right[x]+right[(2*b-x)%d]==0
                    assert right[x]-left[x] == q*(x in F)-r
                xs = path(d,a,b)
                assert len(xs)==q
                prefix = [q*sum(z in F for z in xs[:i])-i*r for i in range(1,q)]
                assert max(map(abs,prefix[::2]))==max(map(abs,prefix[1::2]))==q//2
                arcs += 1
        if d>11:
            continue
        for k in range(1,d):
            if gcd(k,d)>1:
                continue
            # The anchored path must span the clock, since k/d is reduced.
            exact = {}
            for a,b in combinations(range(d),2):
                xs = path(d,a,b)
                if len(xs)!=d:
                    assert k*len(xs)%d
                    continue
                for F in combinations(range(d),k):
                    prefixes=[]
                    cum=0
                    for x in xs:
                        cum += d*(x in F)-k
                        prefixes.append(cum)
                    assert prefixes[-1]==0
                    x,y = [max(map(abs,prefixes[j:-1:2])) for j in (0,1)]
                    assert min(x,y)>=d//2
                    if max(x,y)==d//2:
                        exact.setdefault(F,set()).add((a,b))
                    cuts += 1
            by_arc = {}
            for step in range(1,d):
                if gcd(d,step)==1:
                    for c in range(d):
                        F=tuple(sorted((c+i*step)%d for i in range(k)))
                        a = (c-step*one_half)%d
                        b = (a+k*step)%d
                        by_arc.setdefault(F,set()).add(tuple(sorted((a,b))))
            assert exact == by_arc
            if 1<k<d-1:
                assert all(len(t)==1 for t in exact.values())
        if d<=9:
            for w in product(range(3),repeat=d):
                v=[loss(w,t) for t in range(d)]
                for k in range(1,d):
                    g=gcd(k,d)
                    delta=d*sum(w[:k])-k*sum(w)
                    assert 2*abs(delta)<=(d-g)*(v[d//2]+v[(d//2+k)%d])
                    laws += 1
    print('PASS',arcs,'clock arcs,',cuts,'path tests,',laws,'weighted comparisons')


def drawing():
    q=7
    xs=path(q,5,2)
    counts=[sum(n%q==x for n in range(9,49) if gcd(n*n-1,30)==1) for x in xs]
    prefix=[q*sum(z in (1,6) for z in xs[:i])-2*i for i in range(1,7)]
    charges=[p*(u-v) for p,u,v in zip(prefix,counts,counts[1:])]
    assert charges==[0,0,0,-1,0,-2]
    assert sum(charges)==7*sum(n for n,x in zip(counts,xs) if x in (1,6))-2*sum(counts)
    img=ET.parse(Path(__file__).resolve().parents[1]/'Figures/two-pivots.svg')
    for key,seq in [('tick',xs),('count',counts),('prefix',prefix),('charge',charges)]:
        cells=[el for el in img.iter() if 'data-'+key in el.attrib]
        assert [int(el.attrib['data-'+key]) for el in cells]==seq
        assert [int(el.text.replace('−','-')) for el in cells]==seq
    print('PASS the four rows of the two-pivot illustration')


def physical(p):
    primes=[q for q in range(5,p+1) if all(q%z for z in range(2,isqrt(q)+1))]
    centres=[y for y in range(p+2,p*p) if y%6==0]
    goal=(1<<len(primes))-1
    scores={0:[len(centres)]*3}
    comparisons=0
    # Propagate integers only. Check each local comparison against a direct strike.
    for mask in range(goal):
        old=[q for i,q in enumerate(primes) if mask>>i&1]
        pop=[y for y in centres if all((y*y-1)%q for q in old)]
        assert max(scores[mask])<=len(pop)
        for i,q in enumerate(primes):
            if mask>>i&1:
                continue
            w=[0]*q
            for y in pop:
                w[y%q]+=1
            a,b=loss(w,-2),loss(w,2)
            price=q//2*(a+b)
            mean=sum((2*j+1-q)*n for j,n in enumerate(sorted(w)))
            assert q*(w[1]+w[-1])-2*sum(w)<=min(price,mean)
            if p==11:
                if (old,q)==([],7):
                    assert (a,b,w)==(2,1,[2,3,3,3,3,2,2])
                if (old,q)==([7],11):
                    assert (a,b)==(3,2)
                if (old,q)==([7,11],5):
                    assert (a,b)==(0,1)
            target=scores.setdefault(mask+(1<<i),[0]*3)
            for j,cost in enumerate((mean,price,min(mean,price))):
                candidate=((q-2)*scores[mask][j]-cost+q-1)//q
                target[j]=max(target[j],candidate)
            comparisons+=1
    def prime(n):
        return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    count=sum(prime(y-1) and prime(y+1) for y in centres)
    assert max(scores[goal])<=count
    return (*scores[goal],count,comparisons)


def order_at_23():
    """Recount opposing classes from pair starts, then try all seven-factor orders."""
    primes = (5,7,11,13,17,19,23)
    starts = [n for n in range(24,528) if gcd(n*(n+2),6)==1]
    assert len(starts)==84

    @lru_cache(None)
    def charges(previous,q):
        w = [0]*q
        for n in starts:
            if gcd(n*(n+2),previous)==1:
                w[(n+1)%q] += 1
        J = [sum(abs(w[(t+i)%q]-w[(t-i)%q]) for i in range(1,q//2+1)) for t in range(q)]
        return sum(w),sum(J),q//2*(J[-2]+J[2])

    ways = [0]*10
    for order in permutations(primes):
        seen, values, steps = 1,[len(starts)]*3,[]
        for q in order:
            actual,a,b = charges(seen,q)
            assert max(values)<=actual
            values = [max(0,-((c-(q-2)*v)//q)) for c,v in zip((a,b,min(a,b)),values)]
            steps.append((q,actual,a,b,values[-1]))
            seen *= q
        assert seen==prod(primes)
        ways[values[-1]] += 1
        if values[-1]==9:
            assert values==[5,7,9]
            assert steps==[(23,84,120,154,72),(17,77,72,64,60),(13,69,64,66,46),
                           (11,60,50,25,36),(19,49,184,126,26),(5,46,4,2,16),(7,28,28,21,9)]
    assert ways==[2812,500,481,358,296,317,187,81,7,1]
    print('PASS all 5040 orders at 23 and the unique guarantee of nine')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    check_clocks()
    order_at_23()
    drawing()
    cases={7:(2,2,2,4),11:(3,5,5,7),17:(4,6,6,15),23:(6,7,9,21),
           29:(11,15,16,28),41:(16,22,23,47)}
    for p,want in cases.items():
        *values,n=physical(p)
        print(p,values,n,'subset edges')
        assert tuple(values)==want
    print('PASS six Legendre windows, three choices of price and independent prime counts')
