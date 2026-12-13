"""Finite tests of Chapter 24, Part H. All assertions use exact arithmetic.

The first-hit census covers the first 100,000 positive odd integers only.
The finite mass experiments do not presume eventual coverage outside that range.
"""
from fractions import Fraction as F


def z(x):
    return 3*x+1


def cell_tests():
    ntests=roots=0
    # Finite analogues. Keep zero-weight cells in the observation.
    examples = [{1:F(3),3:F(1),7:F(2)}]
    for s in (2,3):
        examples.append({x:F(1,z(x)**s) for x in range(1,16,2)})
    for weights in examples:
        H=sum(weights.values())
        for mask in range(1,1<<len(weights)):
            R={x for i,x in enumerate(weights) if mask>>i & 1}
            W=sum(weights[x] for x in R)
            U=H-W
            delta=U/H
            assert sum(abs(w/H-(w/W if x in R else 0))
                       for x,w in weights.items())==2*delta
            seen={}
            for q in (1,3,5,7,9,15):
                inside=[F(0)]*q
                outside=[F(0)]*q
                for x,w in weights.items():
                    (inside if x in R else outside)[x%q]+=w
                cells=list(zip(inside,outside))
                E=sum(abs(r/W-(r+u)/H) for r,u in cells)/2
                assert delta-E==sum(min(U*r/W,u) for r,u in cells)/H
                tail=sum(w for x,w in weights.items() if x>=2*q+1)
                assert 0<=delta-E<=max(1,U/W)*tail/H
                assert all(E>=value for d,value in seen.items() if q%d==0)
                seen[q]=E
                ntests+=1
                if 1 not in R:
                    continue
                r,u=cells[1%q]
                eta=1-((r+u)/H)/(r/W)
                t=(r+u)/weights[1]-1
                upper=(eta+t)/(1+t)
                assert eta<=delta<=upper and upper-eta<=t
                assert (eta==delta)==(u==0)
                assert (delta==upper)==(r==weights[1])
                if R=={1}:
                    assert delta-eta==weights[1]*t/H
                if len(weights)==3 and R=={1,3}:
                    if q==3:
                        assert (delta,E,eta,t)==(F(1,3),F(1,12),-F(1,9),F(2,3))
                    if q==9:
                        assert E==delta==eta
                roots+=1
    # Compare each summand to the elementary zeta(2) majorant.
    for q in (1,3,5,9,27,81,243):
        for j in range(1,101):
            assert F(4,4+6*q*j)**2<=F(4,9*q*q)*F(1,j*j)
            if j>1:
                assert F(1,j*j)<F(1,j-1)-F(1,j)
    assert F(8,9*81**2)<F(1,7000)
    return ntests,roots


def seed(x):
    while x%8==5:
        x=(x-1)//4
    return x


def rays():
    # Omit an arbitrary subfamily from the first seeds other than 1,
    # retaining every other ray in the infinite population.
    starts=[x for x in range(3,26,2) if seed(x)==x]
    for x in range(1,20000,2):
        assert seed(4*x+1)==seed(x) and seed(x)<=x
        assert (seed(x)==x)==(x%8!=5)
    checks=0
    for s in (2,3):
        rho=F(1,4**s)
        total={x:F(1,z(x)**s)/(1-rho) for x in starts}
        for a in starts:
            x=a
            incurred=F(0)
            for _ in range(8):
                assert incurred+F(1,z(x)**s)/(1-rho)==total[a]
                incurred+=F(1,z(x)**s)
                x=4*x+1
        if s==2:
            assert total[3]==F(4,375)>F(1,100)
        for mask in range(1<<len(starts)):
            omitted={x for i,x in enumerate(starts) if mask>>i & 1}
            cost=sum(total[x] for x in omitted)
            if omitted:
                assert cost>=total[min(omitted)]
            for N in range(3,26):
                b=max(x for x in starts if x<=N)
                missing=[x for x in range(1,N+1,2) if seed(x) in omitted]
                if missing:
                    assert cost>=total[b] and min(missing)==min(omitted)
                    assert (cost==total[b])==(omitted=={b})
                if omitted=={b}:
                    assert missing and cost==total[b]
                checks+=1
    return checks


def parent_depth(x,memo):
    """Count A and C letters in the reduced address by their image classes."""
    path=[]
    y=x
    while y not in memo:
        if y%8==5:
            path.append((y,0))
            y=(y-1)//4
        elif y%8==1:
            path.append((y,1))
            y=z(y)//4
        else:
            assert y%4==3
            path.append((y,1))
            y=z(y)//2
        assert y>0 and y%2==1 and len(path)<=1000
    count=memo[y]
    for point,increment in reversed(path):
        count+=increment
        memo[point]=count
    return count


def late_hits():
    # Independent first-hit iteration with no memoization, including 1.
    parents={1:0}
    times=[]
    minimum={}
    scaled={}
    scale=10**24
    for x in range(1,200000,2):
        y=x
        count=0
        while y!=1:
            t=3*y+1
            y=t//(t&-t)
            count+=1
            assert count<=1000
        times.append(count)
        k=parent_depth(x,parents)
        assert k==max(count-1,0)
        minimum.setdefault(k,x)
        scaled[k]=scaled.get(k,0)+scale//z(x)**2
    peak=max(times)
    maximizers=[2*i+1 for i,c in enumerate(times) if c==peak]
    assert len(times)==100000 and peak==141 and maximizers==[156159]
    star=maximizers[0]
    depth=peak-1
    assert z(star)==468478 and minimum[depth]==star
    # For each positive depth it suffices to test its smallest point.
    # This proves the unique finite maximum of k/log Z without logarithms.
    for k,x in minimum.items():
        if k<depth:
            assert z(x)**depth>z(star)**k
    # Finite analogue of late mass using weights rounded down at scale 10^24.
    # At every nonempty tail the next smallest late integer witnesses a
    # lower bound. Integral comparison bounds the tail above by 1/(Z-1).
    for k in range(depth):
        b=min(x for j,x in minimum.items() if j>k)
        late=sum(w for j,w in scaled.items() if j>k)
        assert z(b)**depth>z(star)**k
        assert late>=scale//z(b)**2>0
        assert (late+len(times))*(z(b)-1)<=scale
    assert sum(w for j,w in scaled.items() if j>depth)==0
    assert (F(9,8)-1)/16==F(1,128)
    return depth,peak,maximizers


if __name__=='__main__':
    a,b=cell_tests()
    d,m,x=late_hits()
    print(f'PASS CH24 H | {a} cell identities, {b} root bounds, {rays()} ray thresholds, '
          f'{d} late tails, first 100000 positive odds: maximum odd first-hit count {m} '
          f'at {x}, maximum reduced depth {d}')
