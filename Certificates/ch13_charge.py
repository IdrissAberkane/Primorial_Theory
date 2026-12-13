"""Finite checks for the trit shells and signed numerical windows of Chapter 13."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def require(b):
    if not b:
        raise ValueError('CH13 charge check failed')


def clock(x):
    return 4*x+1


def table(pattern, bound):
    """Number of legal placements by root residue. Split at the first literal letter."""
    if not pattern:
        return [[1] for v in range(bound+1)]
    tail = table(pattern[1:], bound)
    q = 3**len(pattern)
    b = 2 if pattern[0]=='A' else 4
    prev = [0]*q
    data = []
    for row in tail:
        prev = [prev[clock(x)%q] + (row[(b*x-1)//3 % (q//3)] if (b*x-1)%3==0 else 0)
                for x in range(q)]
        data.append(prev)
    return data


def prefix(pattern, row, budget):
    if not pattern:
        yield row, budget
        return
    b = 2 if pattern[0]=='A' else 4
    for wait in range(budget+1):
        if (b*row[0]-1)%3 == 0:
            require(all((b*x-1)%3==0 for x in row))
            yield from prefix(pattern[1:], [(b*x-1)//3 for x in row], budget-wait)
        row = [clock(x) for x in row]


def signed_rows(pattern, v, r):
    # All initial representatives positive odd, in the order r+3^(k-1)t
    q = 3**len(pattern)
    xs = [a if a%2 else q+a for a in range(r,q,q//3)]
    ans = []
    c = 2 if pattern[-1]=='A' else 1
    for row, left in prefix(pattern[:-1],xs,v):
        cycles,s = divmod(left+1,3)
        base = cycles + (s==2)
        h = [(c-x)%3 for x in row]
        require(sorted(h)==[0,1,2])
        charge = [int(s==1 and d==0) - int(s==2 and d==2) for d in h]
        ans.append((left, base, charge))
    return ans


def top(pattern):
    """Solve (I-D)h = g with zero mean along the full V-cycle."""
    q = 3**len(pattern)
    b = 2 if pattern[0]=='A' else 4
    sub = [F(1)] if q==3 else top(pattern[1:])
    rhs = [(sub[(b*x-1)//3 % (q//3)] if (b*x-1)%3==0 else F(0))
           - (F(1,3) if q==3 else 0) for x in range(q)]
    x = 0
    z = F(0)
    h = [None]*q
    for i in range(q):
        require(h[x] is None)
        h[x] = z
        z -= rhs[x]
        x = clock(x)%q
    require(x==0 and z==0)
    mean = sum(h)/q
    return [t-mean for t in h]


def detail(row,j):
    """Detail multiplied by the number of root trit classes."""
    p = 3**j
    a = [sum(row[t::p]) for t in range(p)]
    b = [sum(a[t::p//3]) for t in range(p//3)]
    return [p*x-p//3*b[t%(p//3)] for t,x in enumerate(a)]


def shell_tests():
    signed = levels = placements = 0
    for k in range(1,5):
        q = 3**k
        for word in product('AC', repeat=k):
            P = ''.join(word)
            rows = table(P, 2*q+k+1)
            for v,row in enumerate(rows):
                require(sum(row)==comb(v+k,k))
                placements += sum(row)
                if v<=11:
                    for r in range(q//3):
                        src = signed_rows(P,v,r)
                        charges = [sum(u[2][i] for u in src) for i in range(3)]
                        a = row[r::q//3]
                        require([sum(u[1] for u in src)+c for c in charges]==a)
                        require(sum(u[0]+1 for u in src)==sum(a))
                        require(sum(a)-3*min(a)<=2*len(src))
                        signed += 1
            for j in range(1,k+1):
                p,d = 3**j,k-j
                H = top(P[:j])
                require(any(H))
                a = [detail(row,j) for row in rows]
                if d==0:
                    require(a[p:]==a[:-p])
                    require(all(not any(a[t]) for t in range(p-k,p)))
                    require([F(sum(seq),p*q) for seq in zip(*a[:p])]==H)
                else:
                    # Remove the periodic part, then take d-1 ordinary differences.
                    x = [[v-u for u,v in zip(a[i],a[i+p])] for i in range(len(a)-p)]
                    for _ in range(d-1):
                        x = [[v-u for u,v in zip(urow,vrow)] for urow,vrow in zip(x,x[1:])]
                    expect = [p*p*h for h in H]
                    require(all(row==expect for row in x))
                levels += 1
    require(table('AA',4)[4]==[1,2,2,1,2,2,1,1,3])
    require(table('AA',7)[7]==[3,4,5]*3)
    print('PASS | signed sibling groups, trit levels and underlying placements', signed, levels, placements)


def parent(i):
    if i%2==0:
        return 3*i//2,1
    if i%4==1:
        return (3*i+1)//4,1
    return (i+1)//4,0


def missing(i,k):
    while k>=0 and i>1:
        i,t = parent(i)
        k -= t
    return int(k<0)


def costs(b):
    for x in range(1,b,2):
        t,n = x,0
        for _ in range(500):
            if t==1:
                yield n-1 if x>1 else 0, x
                break
            t=3*t+1
            while t%2==0:
                t//=2
            n+=1
        else:
            raise ValueError(x)


def windows(k,b):
    arr = [[0,0,0]]
    for i in range(1,3*b+1):
        z = arr[-1].copy()
        z[(2*i-1)%3] += missing(i,k)
        arr.append(z)
    total,next_m = 0, []
    for n in range(1,b+1):
        total += missing(n,k+1)
        next_m.append(total)
    for n in range(1,b+1):
        a,c,v = n//2,(n+3)//4,(n+1)//4
        require(a+c+v==n)
        left,right = arr[3*a],arr[3*c]
        e3 = 3*(left[2]+right[1])-sum(left)-sum(right)
        require(3*next_m[n-1]==sum(left)+sum(right)+e3+(3*next_m[v-1] if v else 0))
        yield e3


def window_tests():
    b=1024
    for k in range(65):
        charges=list(windows(k,b))
        if k==1:
            require(charges[7]==2 and charges[17]==-1)
        # Exact Abel test on a finitely truncated weight. Drop at the last point included.
        w=[F(1,(6*n-2)**2) for n in range(1,97)]+[F(0)]
        a=sum((w[i]-w[i+1])*charges[i] for i in range(96))
        def cell(i):
            return w[min(i-1,96)]
        triples=[tuple(missing(3*j+i,k) for i in (1,2,3)) for j in range(48)]
        expected=sum(cell(2*j+2)*(3*z[2]-sum(z))+cell(4*j+1)*(3*z[0]-sum(z))
                     for j,z in enumerate(triples))
        total=sum(w[i-1]*missing(i,k+1) for i in range(1,97))
        tails=sum(cell(4*i-1)*missing(i,k+1) for i in range(1,26))
        main=sum((cell(2*j+2)+cell(4*j+1))*sum(z) for j,z in enumerate(triples))
        require(a==expected and 3*(total-tails)==main+a)
    require(max(costs(121))==(42,97))
    require(all(missing(i,42)==0 for i in range(1,61)))
    for a,d,t in ((376,250,1583),(376,484,753),(1,4,211)):
        require(a**9*1000**8<d**9*t**8)
    require(3*(1000-211-10)>1583+753)
    print('PASS | numerical windows, Abel sums, small odds and power bounds',65*b,65,60,3)


def multiply(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c-b*d


def packet_tests():
    packets=0
    for d in range(1,6):
        for signs in product([1,-1],repeat=d):
            ratios=[F(i+1,i+3) for i in range(d)]
            unit=(1,0)
            for r,sgn in zip(ratios,signs):
                h=(1-r*r,r-r*r) if sgn==1 else (1-r,r*r-r)
                unit=multiply(unit,h)
            terms=[F(0)]*3
            for point in product(range(3),repeat=d):
                j=sum(s*a for s,a in zip(signs,point))%3
                terms[j]+=prod(t**i for t,i in zip(ratios,point))
            z,w=unit
            require((terms[0]-terms[2],terms[1]-terms[2])==(z,w))
            require(z*z-z*w+w*w==prod((1-t)**2*(1+t+t*t) for t in ratios))
            packets+=1
    print('PASS | exact ternary mixed transform checks',packets)


if __name__=='__main__':
    shell_tests()
    window_tests()
    packet_tests()
