"""Independent finite tests for Chapter 13, (1) to (8)."""
from itertools import product, permutations
from fractions import Fraction

def push(g, a):
    out=[0]*len(g)
    for i,j in enumerate(g):
        out[j]+=a[i]
    return tuple(out)

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def defect(g,a):
    return sub(push(g,a),a)

def compose(g,h):
    return tuple(g[i] for i in h)

def variation(b):
    assert sum(b)==0
    return sum(max(0,x) for x in b)

def checks():
    n=3
    maps=list(product(range(n),repeat=n))
    acts=list(product(range(3),repeat=n))
    total=0
    for a in acts:
        for h in maps:
            b=defect(h,a)
            assert max(abs(sum(x*y for x,y in zip(b,f))) for f in product((0,1),repeat=n))==variation(b)
            for g in maps:
                c=defect(g,a); d=push(g,b); e=defect(compose(g,h),a)
                assert sub(e,d)==c and variation(e)<=variation(b)+variation(c)
                nocancel=all(b[i]*b[j]>=0 for i in range(n) for j in range(n) if g[i]==g[j])
                aligned=all(x*y>=0 for x,y in zip(c,d))
                assert (variation(e)==variation(b)+variation(c))==(nocancel and aligned)
                total+=1
    return total

def recover(perms, charges, mass):
    # Connected case, signed differences with arbitrary integer data.
    n=len(perms[0])
    adj=[[] for _ in range(n)]
    for g,b in zip(perms,charges):
        for i,j in enumerate(g):
            adj[i].append((j,-b[j]))
            adj[j].append((i,b[j]))
    data={0:0}; todo=[0]
    while todo:
        i=todo.pop()
        for j,c in adj[i]:
            if j in data:
                if data[j]!=data[i]+c:
                    return None
            else:
                data[j]=data[i]+c; todo.append(j)
    assert len(data)==n
    delta=mass-sum(data.values())
    if delta%n or min(data.values())+delta//n<0:
        return None
    return tuple(data[i]+delta//n for i in range(n))

def inverse():
    t=(1,2,0)
    count=0
    for g in permutations(range(3)):
        for mass in range(7):
            table={(defect(t,a),defect(g,a)):a for a in product(range(mass+1),repeat=3) if sum(a)==mass}
            for data,sol in table.items():
                assert recover([t,g],data,mass)==sol
            for z in product(range(-1,2), repeat=6):
                d=(z[:3],z[3:])
                assert recover([t,g],d,mass)==table.get(d)
                count+=1
    assert recover([t],[(2,-1,-1)],6)==(1,2,3)
    assert recover([t],[(2,-1,-1)],4) is None
    assert recover([t,compose(t,t)],[(2,-1,-1),(0,0,0)],6) is None
    return count

def cuts(n,steps):
    for a in product((0,1),repeat=n):
        k=sum(a)
        if 0<k<n:
            out=sum(1 for j in range(n) for d in steps if a[j] and not a[(j+d)%n])
            yield k,out,Fraction(k*(n-k),n*out)

def examples():
    a=(1,1,1,0,0,0,0)
    r=tuple(-i%7 for i in range(7))
    g=tuple((i+2)%7 for i in range(7))
    rows=[defect(r,a),push(g,defect(r,a)),defect(g,a),defect(compose(g,r),a),defect(compose(r,g),a)]
    assert rows[0]==(0,-1,-1,0,0,1,1)
    assert rows[1]==(1,1,0,-1,-1,0,0)
    assert rows[3]==(0,)*7 and rows[4]==(-1,-1,-1,1,1,1,0)
    return rows

if __name__=='__main__':
    examples()
    print('PASS | map pairs with equality tests and inverse cases', checks(), inverse())
    for steps,num in (((4,6),4),((4,6,3),2)):
        assert sum(all(a[i]==a[(i+j)%12] for i in range(12) for j in steps)
                   for a in product((0,1),repeat=12))==num
    ncuts=nineq=0
    for n in range(2,9):
        for steps in [(1,), (1,2), (1,3)]:
            data=list(cuts(n,steps))
            C=max(j[2] for j in data)
            if n==7 and steps!=(1,3):
                assert C==Fraction(12 if len(steps)==1 else 4,7)
            ncuts+=len(data)
            for a in product(range(3),repeat=n):
                cost=sum(abs(a[i]-a[(i+d)%n]) for i in range(n) for d in steps)
                dev=sum(abs(n*x-sum(a)) for x in a)
                assert dev*C.denominator<=cost*n*C.numerator
                nineq+=1
    print('PASS | component indicators, cuts, level inequalities',8192,ncuts,nineq)
