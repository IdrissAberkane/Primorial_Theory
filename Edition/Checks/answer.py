"""Exchange at a digit, sharp integral siblings and every order on the 210-wheel."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
from xml.etree import ElementTree as ET


def price(row):
    return sum(max(0,x-y) for x in row for y in row)


def optimal(q,n,k):
    r = (n-k)%(q-1)
    return abs(q*k-n)+r*(q-1-r)


def finite_rows():
    count = 0
    for q in range(2,8):
        m = 4
        best = {}
        for row in product(range(m+1),repeat=q):
            n, k = sum(row), row[0]
            c = price(row)
            # Counts of both (yes,i,j) and (no,i,j) under the two orders,
            # with common total q^2 m. The fresh digit is uniform.
            assert sum(max(a-b,0)+max((m-a)-(m-b),0)
                       for a in row for b in row)==2*c
            # Disagreement difference times q^2 m^2, directly from probabilities.
            vd = 2*(n*(q*m-n)-q*sum(a*(m-a) for a in row))
            assert vd==sum((a-b)**2 for a in row for b in row)
            assert 6*c*c <= (q*q-1)*vd and vd<=2*m*c
            assert (vd==2*m*c)==(len(set(row))==1 or set(row)<={0,m})
            s=sorted(row)
            assert (6*c*c==(q*q-1)*vd)==(len({a-b for a,b in zip(s,s[1:])})<=1)
            assert c>=optimal(q,n,k)
            best[n,k]=min(best.get((n,k),c),c)
            count+=1
        for k in range(m+1):
            for n in range(k,k+(q-1)*m+1):
                assert best[n,k]==optimal(q,n,k)
    print('PASS',count,'digit rows, both sharp constants and the minimum at each count')


def masks():
    # Build all path records on a smaller wheel independently of the recurrence.
    tests=0
    for q,r in [(2,3),(3,2),(2,5),(5,2),(3,5),(5,3)]:
        attainable={}
        for bits in product(range(2),repeat=q*r):
            n=sum(bits)
            a=price([sum(bits[i::q]) for i in range(q)])
            b=price(bits[::q])
            attainable.setdefault((n,a,b),set()).add(bits[0])
        for (n,a,b) in attainable:
            want=set().union(*(s for (m,x,y),s in attainable.items() if m==n and x<=a and y<=b))
            first={k for k in range(r+1) if 0<=n-k<=(q-1)*r and optimal(q,n,k)<=a}
            got={j for k in first for j in (0,1) if 0<=k-j<=r-1 and optimal(r,k,j)<=b}
            assert got==want
            tests+=1
    print('PASS all masks on six ordered wheels and',tests,'observed caps')


marks=[i for i in range(210) if gcd(i,210)==gcd(i+2,210)==1]
hits={s for n in marks for s in ((n-j)%210 for j in range(18))}


@lru_cache(None)
def follow(ns,q,m,cap,whole):
    return tuple(sorted({k for n in ns for k in range(max(0,n-(q-1)*m),min(n,m)+1)
                         if (optimal(q,n,k) if whole else abs(n-q*k))<=cap}))


def trace(mark,order):
    modulus=1
    exact=weak=(len(hits),)
    result=[]
    for q in order:
        counts=Counter(x%q for x in hits if (x-mark)%modulus==0)
        row=tuple(counts[i] for i in range(q))
        cap=price(row)
        modulus*=q
        exact=follow(exact,q,210//modulus,cap,True)
        weak=follow(weak,q,210//modulus,cap,False)
        assert row[mark%q] in exact and set(exact)<=set(weak)
        result.append((row,cap,exact,weak))
    assert int(mark in hits) in exact
    return result


def examples():
    assert len(marks)==15 and len(hits)==186
    first=trace(2,(5,7,3,2))
    assert [r[:3] for r in first]==[
        ((38,38,37,36,37),10,(36,37,38)),
        ((4,6,5,6,6,4,6),22,(3,4,5,6)),
        ((1,2,2),2,(1,2)),
        ((1,1),0,(1,))]
    assert [min(r[3]) for r in first]==[36,2,0,0]
    assert optimal(7,36,2)==30
    second=trace(72,(2,3,5,7))
    assert second==trace(102,(2,3,5,7))
    assert [r[1] for r in second]==[0,0,10,6] and second[-1][2]==(0,1)
    assert 72 not in hits and {2,102}<=hits
    revealed,loose,distributions=set(),set(),Counter()
    for order in permutations((2,3,5,7)):
        for a in range(210):
            _,_,x,y=trace(a,order)[-1]
            if len(x)==1:revealed.add(a)
            if len(y)==1:loose.add(a)
            distributions[x,y]+=1
    assert distributions=={((1,),(1,)):3002, ((0,1),(0,1)):2022, ((1,),(0,1)):16}
    assert revealed==loose==hits
    print('PASS',sum(distributions.values()),'marked paths',distributions)
    print('Some order forces an answer at',len(revealed),'launches, excluding',sorted(set(range(210))-revealed))
    print('Weaker information gives',len(loose),'launches')


def recovery():
    # An unordered pair of opposite answers gives the smaller line count.
    void=set(range(210))-hits
    assert void==set(range(72,84))|set(range(108,120))
    active={}
    switches={}
    for q in (2,3,5,7):
        m=210//q
        failures=Counter(i%m for i in void)
        marks=[price([int(i in hits) for i in range(s,210,m)]) for s in range(m)]
        minima=[next(j for j in range(q) if j*(q-j)==a) for a in marks]
        assert sum(minima)==len(void)
        assert all(minima[i]==failures[i] for i in range(m))
        active[q]={i for i in range(m) if marks[i]}
    assert active[2]==set(range(3,15))|set(range(72,84))
    assert active[5]==set(range(24,42))
    candidates={x for x in range(210) if x%105 in active[2]}
    assert len(candidates)==48 and max(Counter(i%42 for i in candidates).values())<5
    assert {x for x in candidates if x%42 in active[5]}==void
    for q,r in combinations((2,3,5,7),2):
        m=210//(q*r)
        count=0
        for line in range(m):
            rows=[{x%r for x in void if x%m==line and x%q==i} for i in range(q)]
            count+=sum(len(a-b)*len(b-a) for a,b in combinations(rows,2))
        switches[q,r]=count
    assert list(switches.values())==[11,0,3,4,12,24]
    alternate=(void-{73,108})|{3,178}
    for q in (2,3):
        m=210//q
        assert Counter(s%m for s in alternate)==Counter(s%m for s in void)
    # Verify the nesting criterion by comparing all margins on small rectangles.
    total=0
    for q,r in [(2,3),(3,3),(3,4),(3,5)]:
        tables=Counter()
        unique={}
        for bits in product(range(2),repeat=q*r):
            rows=[bits[i*r:(i+1)*r] for i in range(q)]
            key=tuple(map(sum,rows)),tuple(map(sum,zip(*rows)))
            tables[key]+=1
            sets=[{j for j,v in enumerate(row) if v} for row in rows]
            unique[key]=all(a<=b or b<=a for a,b in combinations(sets,2))
            total+=1
        assert all((n==1)==unique[key] for key,n in tables.items())
    print('PASS',switches,'switches and',total,'binary rectangles')


def plates():
    directory=Path(__file__).resolve().parents[1]/'Figures'
    for name,key,want in [('answer-path','votes',[2,5,5,6,6,6,6]),
                          ('empty-lines','launch',[3,72,108,177])]:
        svg=ET.parse(directory/(name+'.svg'))
        values=[int(el.attrib['data-'+key]) for el in svg.iter() if 'data-'+key in el.attrib]
        assert values==want


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    finite_rows()
    masks()
    examples()
    recovery()
    plates()
