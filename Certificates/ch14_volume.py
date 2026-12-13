"""Independent finite tests for CH14.LEM005, THM005, PROP005 and COR005."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import isqrt


def check(ok):
    if not ok:
        raise ArithmeticError('CH14 volume check failed')


def move(z, i, amount=1):
    return z[:i] + (z[i]+amount,) + z[i+1:]


def boundary(chain):
    out = defaultdict(int)
    for (z, axes), weight in chain.items():
        for r, i in enumerate(axes):
            rem = axes[:r]+axes[r+1:]
            c = (-1)**r * weight
            out[move(z, i), rem] += c
            out[z, rem] -= c
    return {f: a for f, a in out.items() if a}


def flux(m, d, field):
    axes = tuple(range(d))
    faces = boundary({(z,axes): a for z,a in m.items()})
    check(not boundary(faces))
    total = 0
    for (z,rem),c in faces.items():
        i, = set(axes)-set(rem)
        jump = m.get(move(z,i,-1),0)-m.get(z,0)
        check(c*(-1)**i == jump)
        total += jump*field(i,z)
    direct = sum(a*(field(i,move(z,i))-field(i,z))
                 for z,a in m.items() for i in axes)
    check(total == direct)
    return len(faces), total


def cubes():
    cells = list(product(range(2),repeat=3))
    for mask in range(256):
        flux({z:1 for k,z in enumerate(cells) if (mask>>k)&1},3,
             lambda i,z: (z[i]+i)**2*(sum(z)+1))
    for d in range(1,7):
        m = {z:sum(z)-2 for z in product((-1,0), repeat=d)}
        flux(m,d,lambda i,z: (z[i]-i)**3+sum(z))
    box = {z:1 for z in product(range(3),repeat=3)}
    field = lambda i,z: z[0] if i==0 else 0
    check(flux(box,3,field)==(54,27))
    del box[1,1,1]
    check(flux(box,3,field)==(60,26))


def spin(n,q):
    r = n%q
    return 0 if r==0 else 1 if r<=q//2 else -1


@lru_cache(None)
def costs(q,h):
    # Directly sum all starts and lengths without invoking a primitive.
    sums = [0]*q
    best = [0]
    for i in range(q):
        sums = [x+spin(r+i*h,q) for r,x in enumerate(sums)]
        best.append(max(map(abs,sums)))
    return best


def cycles():
    count = 0
    for q in range(3,98,2):
        if any(q%p==0 for p in range(2,isqrt(q)+1)):
            continue
        for h in range(1,q):
            count += 1
            W = costs(q,h)
            check(all(w<=min(i,q-i) for i,w in enumerate(W)))
            P = [0]
            for i in range(q):
                P.append(P[-1]+spin(h*i,q))
            check(P[-1]==0 and max(P)-min(P)==max(W))
            if (2*h)%q in (1,q-1):
                check(W==[0]+[1]*(q-1)+[0])
            else:
                check(W[2]==2)
    check(max(costs(11,1))==5 and max(costs(11,5))==1)
    return count


def plus(t,v):
    return tuple(a+b for a,b in zip(t,v))


def lines(R,v):
    neg = tuple(-x for x in v)
    visited = set()
    for start in sorted(R):
        if plus(start,neg) in R:
            continue
        t = start
        row = []
        while t in R:
            row.append(t)
            check(t not in visited)
            visited.add(t)
            t = plus(t,v)
        yield row
    check(visited==R)


def amount(R,q,b,v):
    h = sum(a*c for a,c in zip(b,v))%q
    check(h!=0)
    return sum(costs(q,h)[len(row)%q] for row in lines(R,v))


def packet():
    diag = {(i,i+d) for i in range(5) for d in (0,1)}
    n = lambda z: 50+z[0]+2*z[1]
    check([sum(spin(n(t),7) for t in row) for row in lines(diag,(1,1))]==[0,1])
    check([amount(diag,7,(1,2),v) for v in [(1,0),(0,1),(1,1)]]==[10,10,2])
    check(all(spin(50+7*x+14*y,7)==1 for x,y in diag))

    # Nonprimitive and backwards directions on a clipped parameter volume.
    R = set(product(range(6),range(5),range(4)))-{(1,2,1),(3,2,2),(4,1,1)}
    b = (2,-3,4)
    q = 11
    label = lambda t: 150 + sum(x*d for x,d in zip(t,b))
    total = sum(spin(label(t),q) for t in R)
    for v in [(1,1,1),(-1,2,1),(2,-2,0),(-2,-2,2),(0,0,-1)]:
        h = sum(x*d for x,d in zip(v,b))
        P = {0:0}
        for k in range(q-1):
            P[((k+1)*h)%q] = P[(k*h)%q]+spin(k*h,q)
        path = []
        w = (0,0,0)
        for i,k in enumerate(v):
            sign = 1 if k>0 else -1
            for _ in range(abs(k)):
                end = move(w,i,sign)
                path.append((i,sign,w if sign>0 else end))
                w = end
        check(w==v)
        def field(i,t):
            return sum(sign*P[label(plus(t,offset))%q] for j,sign,offset in path if i==j)
        check(flux(dict.fromkeys(R,1),3,field)[1]==total)
        check(abs(total)<=amount(R,q,b,v))

    # Start on the legal odd input progression for the letter A.
    T = set(product(range(5),range(3)))
    outputs = {}
    for i,j in T:
        x = 5+6*(14+8*i+43*j)
        check(x%2==1 and x%3==2)
        outputs[i,j] = (2*x-1)//3
        check(outputs[i,j]==59+32*i+172*j)
    check(len(set(outputs.values()))==15 and min(outputs.values())>=49)
    for D in range(1,106):
        good = all((4*D)%q!=0 and max(costs(q,(4*D)%q))==1 for q in (3,5,7))
        check(good==(((8*D)**2-1)%105==0))
        if D in (8,43):
            check(good)
    for cut in (False,True):
        Tq = [T,T,T-{(2,1)} if cut else T]
        primes = (3,5,7)
        sums, budgets = [], []
        for R,q in zip(Tq,primes):
            sums.append(sum(spin(outputs[t],q) for t in R))
            budgets.append(min(amount(R,q,(32,172),v) for v in [(0,1),(1,0)]))
        check(sums==[0,0,-1-int(cut)] and budgets==[0,0,3+int(cut)])
        cells = {(x,y,j):1 for j,R in enumerate(Tq) for x,y in R}
        def prime_field(i,z):
            return sum(spin(outputs[z[:2]],q) for q in primes[:z[2]]) if i==2 else 0
        check(flux(cells,3,prime_field)[1]==sum(sums))


if __name__ == '__main__':
    cubes()
    count = cycles()
    packet()
    print(f'CH14 volume OK · 256 cube masks, signed dimensions 1–6, {count} prime-stride pairs, oblique paths and clipped ACV packet')
