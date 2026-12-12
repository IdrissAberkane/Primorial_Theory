"""Finite models with explicit boundary terms for the all-depth occupation law."""
from fractions import Fraction as Q
from collections import defaultdict
from math import log, fsum


def check(ok):
    if not ok:
        raise ArithmeticError('occupation identity failed')


def parent(y):
    u = (y+1)//2
    z = 3*u//2 if u%2 == 0 else ((3*u+1)//4 if u%4 == 1 else (u+1)//4)
    return 2*z-1


def entropy(ps):
    return -fsum(float(p)*log(float(p)) for p in ps if p)


def verify(N,a,b,g):
    # Markers exp(-alpha), exp(-beta), exp(-gamma), with s=2.
    d = b/16
    addr = {1:(0,0,0)}
    queue = [1]
    for y in queue:
        k,v,c = addr[y]
        if k+v == N:
            continue
        def add(z, counts):
            check(z not in addr and y == parent(z))
            queue.append(z)
            addr[z] = counts
        add(4*y+1,(k,v+1,c))
        if y%3 == 2:
            add((2*y-1)//3,(k+1,v,c))
        if y%3 == 1 and y != 1:
            add((4*y-1)//3,(k+1,v,c+1))
    w = {y:a**k*b**v*g**c/(3*y+1)**2 for y,(k,v,c) in addr.items()}
    T = sum(w.values())
    joint = defaultdict(Q)
    hcell = defaultdict(Q)
    lifts = defaultdict(Q)
    parents = defaultdict(list)
    flux = {}
    for y,(k,v,c) in addr.items():
        parents[parent(y)].append(w[y])
        joint[k,v] += w[y]
        h = Q(0)
        if k+v<N:
            lifts[k,v] += w[y]*d
            if y!=1 and y%3:
                factor = 2 if y%3 == 2 else 4
                h = a*Q(3*y+1,factor*y)**2*(g if factor==4 else 1)
            hcell[k,v] += w[y]*h
        flux[y] = w[y]*(int(k+v<N)*d+h+int(y==1))
    check(sum(flux.values())==T)
    check(all(sum(parents[y])==flux[y] for y in addr))
    tested = 0
    for i in range(N+1):
        for j in range(N+1-i):
            check(joint[i,j]==(i+j==0)*w[1]+lifts[i,j-1]+hcell[i-1,j])
            tested += 1
    for j in range(1,N+1):
        fx = sum(w[y]-flux[y] for y,(k,v,c) in addr.items() if k>=j)
        fv = sum(w[y]-flux[y] for y,(k,v,c) in addr.items() if v>=j)
        check(fx == sum(hcell[j-1,v] for v in range(N+1)))
        check(fx == sum(w[y]*(1-d*int(k+v<N)) for y,(k,v,c) in addr.items() if k==j))
        check(fv == sum(w[y]*d for y,(k,v,c) in addr.items() if k+v<N and v==j-1))
    if a==b==g==1:
        loss = entropy([p/T for p in w.values()])-entropy([p/T for p in flux.values()])
        binary = fsum(float(flux[y]/T)*entropy([p/flux[y] for p in masses])
                      for y,masses in parents.items() if masses)
        div = fsum(float(F/T)*log(float(F/w[y])) for y,F in flux.items() if F)
        cov = fsum(float((F-w[y])/T)*log(3*y+1) for y,F in flux.items())
        check(0 < loss and max(abs(loss-binary),abs(loss+2*cov-div))<1e-12)
    return len(addr),tested,2*N


if __name__ == '__main__':
    runs = [verify(n,*fields) for n in range(1,10)
            for fields in [(Q(1),Q(1),Q(1)),(Q(1,2),Q(2,3),Q(3,5))]]
    print('PASS | exact endpoint, joint and tail checks including boundary terms',
          *[sum(col) for col in zip(*runs)])
    print('PASS | nine finite entropy comparisons at s=2 within 1e-12')
