"""Chapter 19, Part B. Exact checks in odd coordinates. No orbit assumption."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def require(ok):
    if not ok:
        raise ArithmeticError('Sibling check failed')


def orbit(y,k):
    gs=[]
    for _ in range(k):
        n=3*y+1
        g=(n & -n).bit_length()-1
        y=n>>g
        gs.append(g)
    return y, tuple(gs)


def base(gs):
    a,d,B=1,1,0
    for g in gs:
        B=3*B+a
        d*=3
        a<<=g
    b=B*pow(a,-1,d)%d
    b+=d*(b%2==0)
    z,r=divmod(a*b-B,d)
    require(not r and z%2==1 and 0<z<2*a)
    return b,z


def fibres(k,E):
    table=defaultdict(list)
    for e in range(k,E+1):
        for breaks in combinations(range(1,e),k-1):
            gs=tuple(y-x for x,y in zip((0,)+breaks,breaks+(e,)))
            b,z=base(gs)
            table[e,b].append((z,gs))
    return table


def tail(k,E):
    return sum(comb(E,j) for j in range(k))


def slot_test(k,E,table):
    expected={}
    for (e,b),row in table.items():
        for z,gs in row:
            for j in range(1<<(E-e)):
                y=z+(j<<(e+1))
                require(y not in expected)
                expected[y]=b+2*3**k*j,gs
    for y in range(1,2<<E,2):
        x,gs=orbit(y,k)
        require((sum(gs)<=E)==(y in expected))
        if y in expected:
            require(expected[y]==(x,gs))
    require(len(expected)==(1<<E)-tail(k,E))
    return 1<<E


def prices(zs,q):
    h=Counter(z%q for z in zs)
    n=len(zs)
    return F(sum(abs(q*h[i]-n) for i in range(q)),2*q), n-q*min(h[i] for i in range(q))


def merge(table,next_table,E,q):
    sources=defaultdict(list)
    for (e,b),row in table.items():
        for g in range(1,E-e+1):
            t,_=base(row[0][1]+(g,))
            x=((t<<g)-1)//3
            j,r=divmod(x-b,2*3**len(row[0][1]))
            require(not r and j>=0)
            sources[e+g,t].append([z+(j<<(e+1)) for z,_ in row])
    require(set(sources)==set(next_table))
    for f,groups in sources.items():
        zs=[z for z,_ in next_table[f]]
        require(sorted(zs)==sorted(z for group in groups for z in group))
        D,R=prices(zs,q)
        costs=[prices(g,q) for g in groups]
        require(D<=sum(x for x,_ in costs) and R<=sum(x for _,x in costs))
    return len(sources)


def mask_test(k,E,table,q,w,offset):
    n=len(w)
    W=sum(w)
    J=sum(max(0,a-b) for a,b in zip(w,w[1:]+[0]))
    d=r=F(tail(k,E),1<<E)
    for (e,b),row in table.items():
        D,R=prices([z for z,_ in row],q)
        d+=D/(1<<e)
        r+=F(R,1<<e)
    ends=2*comb(E,k)*J
    orbits=[orbit(2*(offset+i)+1,k) for i in range(n)]
    left=w.copy()
    # Deduct one vote at each of Q colours, separately for every level set.
    for h in range(1,max(w)+1):
        for (e,b),row in table.items():
            step=1<<e
            for j in range(offset//step,(offset+n-1)//step+1):
                indices=[(z-1)//2+j*step-offset for z,_ in row]
                if not all(0<=i<n and w[i]>=h for i in indices):
                    continue
                require(len({orbits[i][0] for i in indices})==1)
                ticks=[[] for _ in range(q)]
                for i in indices:
                    ticks[(2*(offset+i)+1)%q].append(i)
                for packet in zip(*ticks):
                    for i in packet:
                        left[i]-=1
    require(min(left)>=0 and sum(left)<=W*r+ends)
    for rule in (lambda x:x%2, lambda x:(x//3)%2, lambda x:F(x%5,4)):
        totals=[0]*q
        for i,(x,gs) in enumerate(orbits):
            totals[(2*(offset+i)+1)%q]+=w[i]*rule(x)
        dev=sum(abs(v-F(sum(totals),q)) for v in totals)/2
        require(2*dev<=W*d+ends+F(q*J,4))
    return 3


def main():
    E=12
    data=[fibres(k,E) for k in range(1,7)]
    slots=sum(slot_test(k,E,t) for k,t in enumerate(data,1))
    groups=sum(merge(t,u,E,q) for t,u in zip(data,data[1:]) for q in (3,5,9,15))
    require(sorted(z for z,_ in data[2][10,47])==[1749,1763,1777])
    require(sum(3*min(Counter(z%3 for z,_ in row)[i] for i in range(3))*(1<<(11-e))
                for (e,b),row in data[2].items() if e<=11)==15)
    trials=0
    for q in (3,5,9):
        for k in (2,3,4):
            t=fibres(k,10)
            for offset in (0,145,1311):
                for w in ([1]*2300,[3]*1010+[1]*256+[2]*2050):
                    trials+=mask_test(k,10,t,q,w,offset)
    costs=[F(tail(3,e),1<<e)+F(2*comb(e,3),1<<15) for e in range(3,25)]
    require(min(costs)==F(940,1<<15) and [3+i for i,v in enumerate(costs) if v==min(costs)]==[13,14])
    print(f'CH19 siblings: {slots} odd slots, {groups} translated fibre comparisons, {trials} weighted label tests')


if __name__=='__main__':
    main()
