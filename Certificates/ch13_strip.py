"""Independent integer and rational tests of Chapter 13, equations (33)–(40)."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd


def require(ok):
    if not ok:
        raise AssertionError("Strip balance mismatch")


def divisors(n):
    return [d for d in range(1, n+1) if n%d == 0]


def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


def layers(masses):
    # Parseval on every divisor, with lower exact conductors subtracted.
    layers = {}
    for d in divisors(len(masses)):
        vals = [sum(masses[i::d]) for i in range(d)]
        layers[d] = d*sum(x*x for x in vals) - sum(v for a, v in layers.items() if d%a == 0)
    return layers


def spread(masses, P, offset):
    hist = [0]*(len(masses)*P)
    for t, m in enumerate(masses):
        hist[(offset+P*t)%len(hist)] += m
    return hist


def example():
    row = [F(a, 6) for a in (3,1,0,1,1,0)]
    inp = [3+6*t for t in range(6)]
    out = [(3*(2*x//3)-2)//4 for x in inp]
    require(out == [1+3*t for t in range(6)])
    res = layers(row)
    require(res == {1:1, 2:F(1,9), 3:F(2,3), 6:F(2,9)})
    both = [layers(spread(row,P,a)) for P,a in ((6,3),(3,1))]
    require([sum(d.values()) for d in both] == [12,6])
    return res, both


def conductors():
    count = n = 0
    for R,P in product(range(1,19), range(1,13)):
        row = [(i**2+3*i+1)%7 for i in range(R)]
        for vals in (row, [row[i-1]-x for i,x in enumerate(row)]):
            base = layers(vals)
            for offset in (-11,0,5):
                actual = layers(spread(vals,P,offset))
                for d,z in actual.items():
                    e = d//gcd(d,P)
                    require(z*phi(e) == base[e]*phi(d))
                    count += 1
                for e,v in base.items():
                    require(sum(z for d,z in actual.items() if d//gcd(d,P)==e) == P*v)
                    n += 1
    example()
    return count, n


def costs(cells):
    # Each entry is (reference coefficient, delivered relative density).
    a = b = c = F(0)
    for entries in cells:
        if not entries:
            continue
        w = sum(t for t,x in entries)
        a += sum(t*(x-1)**2 for t,x in entries)
        b += sum(t*(x-1) for t,x in entries)**2/w
        c += sum(t*u*(x-y)**2 for (t,x),(u,y) in combinations(entries,2))/w
    return tuple(x/len(cells) for x in (a,b,c))


def overlap():
    # A, C, V, AA in the half-coordinate. The A coefficient is 1/2.
    cells = [[] for _ in range(4)]
    for P,H,d,coefficient in ((3,2,0,F(1,2)),(3,4,1,F(1)),(1,4,1,F(1)),(9,4,0,F(1))):
        for x in range(P*4//H):
            if (H*x-d)%P:
                continue
            y = (H*x-d)//P
            cells[y%4].append((coefficient, 2*((y//2)%2) if H == 2 else 1))
    require([sum(t for t,x in z) for z in cells] == [F(3,2),1,F(1,2),1])
    require(all(sum(t*x for t,x in z)==1 for z in cells))
    require(costs(cells)==(F(1,4),F(1,6),F(1,12)))
    n = 0
    for a in product(range(4),repeat=5):
        row = [(F(i+1,5),x) for i,x in enumerate(a)]
        x,y,z = costs([row])
        require(x==y+z and ((z==0)==(len(set(a))==1)))
        n += 1
    return n


def contrast():
    n = nmin = nmax = 0
    # True odd representatives, no modular inverse used.
    bundles = [[] for _ in range(3)]
    for u in range(1,18,2):
        for b in (2,4):
            if (b*u-1)%3==0:
                bundles[((b*u-1)//3)%3].append(u%9)
    require([sum(i+1 for i in z) for z in bundles]==[14,5,14])
    for f in product(range(1,4),repeat=9):
        L,U=min(f),max(f)
        y=[sum(f[x] for x in z) for z in bundles]
        floor=any(all(f[x]==L for x in z) for z in bundles)
        peak=any(all(f[x]==U for x in z) for z in bundles)
        require(3*min(y)==6*L+3*min(sum(f[x]-L for x in z) for z in bundles))
        require((3*min(y)==6*L) == floor)
        require(L*max(y)<=U*min(y) and ((L*max(y)==U*min(y))==(floor and peak)))
        n+=1
        nmin+=floor
        nmax+=floor and peak
    return n,nmin,nmax


def forward(q):
    # Independently build a sparse forward matrix using actual V waits.
    one = [[] for _ in range(q)]
    for x in range(q):
        t = x if x%2 else q+x
        for j in range(3):
            for b in (2,4):
                if (b*t-1)%3==0:
                    one[((b*t-1)//3)%q].append(x)
            if j<2:
                for _ in range(q):
                    t=(4*t+1)%(3*q)
    return one


def blocks(q,h):
    step = forward(q)
    mat = [[x] for x in range(q)]
    for _ in range(h):
        mat = [[x for z in adj for x in mat[z]] for adj in step]
    return mat


def energy(f):
    return F(len(f)*sum(x*x for x in f),sum(f)**2)-1


def power_example():
    q=27
    rows=blocks(q,2)[:3]
    require([sorted(row) for row in rows] == [[4,8,11,19],[1,2,17,22],[10,13,20,26]])
    f=[1]*q
    for i,row in enumerate(rows):
        for x in row:
            f[x]=i
    g=[sum(f[x] for x in row) for row in blocks(q,2)]
    end=[sum(f[x] for x in row) for row in blocks(q,3)]
    require(g==[0,4,8]*9 and energy(f)==F(8,27) and energy(g)==F(2,3))
    require(end==[12]*q)
    return f,rows,g,end


def powers():
    count = row_count = 0
    for r in range(1,7):
        q=3**r
        step=forward(q)
        matrix=[[x] for x in range(q)]
        for h in range(1,r+1):
            matrix=[[x for z in adj for x in matrix[z]] for adj in step]
            s=q//3**h
            key=[sorted(row) for row in matrix[:s]]
            require([sorted(row) for row in matrix] == key*(3**h))
            require(all(len(row)==2**h for row in key))
            act={x for row in key for x in row}
            require(len(act)==s*2**h)
            # Each all-ones block has square singular value 6^h.
            require(len(key[0])*(q//s)==6**h)
            row_count+=q
            c=F(len(act),q)
            other=[x for x in range(q) if x not in act]
            for a in range(1,9):
                f=[1+((x*x+7*a*x+a*a+3)%17) for x in range(q)]
                g=[sum(f[x] for x in row) for row in matrix]
                p=F(sum(f[x] for x in act),sum(f))
                require(sum(g)==3**h*p*sum(f))
                loss=sum(sum(f[x]**2 for x in row)-F(sum(f[x] for x in row)**2,len(row))
                         for row in key+[other])
                require(energy(f)==(p-c)**2/(c*(1-c))+p*p/c*energy(g)+F(q,sum(f)**2)*loss)
                count+=1
    power_example()
    return row_count,count


if __name__ == '__main__':
    print("PASS | ambient conductor comparisons and grouped layers",*conductors())
    print("PASS | five-density overlap checks",overlap())
    print("PASS | contrast tests, sharp floors and sharp contrasts",*contrast())
    print("PASS | matrix rows and rational energy identities",*powers())
