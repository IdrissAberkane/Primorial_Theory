"""Finite exact checks for the fractional packet certificates in Chapter 19."""
from fractions import Fraction as F
from itertools import combinations, product


def require(test):
    if not test:
        raise ValueError('Packet coverage identity failed')


def cost(w):
    mean=F(sum(w),len(w))
    return sum(abs(x-mean) for x in w)/2


def residual():
    cases=0
    for q in range(2,5):
        for v in product(range(3),repeat=q):
            for r in product(range(3),repeat=q):
                size=sum(r)
                def final(extra):
                    return cost([a+b for a,b in zip(v,extra)])
                worst=max(final([size*int(t==j) for j in range(q)]) for t in range(q))
                require(final(r)<=worst<=cost(v)+F(q-1,q)*size)
                cases+=1
    require(cost([1,1,1])==0 and cost([2,1,0])==1)
    return cases


def vertices(inequalities):
    """Intersect all independent pairs of lines in dimension two."""
    for (a,b,c),(d,e,f) in combinations(inequalities,2):
        det=a*e-b*d
        if det:
            x,y=F(c*e-b*f,det),F(a*f-c*d,det)
            if all(s*x+t*y<=h for s,t,h in inequalities):
                yield x,y


def prices():
    cases=0
    # Two atoms, each with a distinct label. The third label stays empty.
    for p,r in product(range(5),repeat=2):
        # Packet weights describe four units per packet. Variables count copies.
        g,h=(F(8,3)-cost([t,4-t,0]) for t in (p,r))
        base=[(-1,0,0),(0,-1,0)]
        dual=set(vertices(base+[(-p,p-4,-g),(-r,r-4,-h)]))
        for w,v in product(range(5),repeat=2):
            if w+v==0:
                continue
            primal=vertices(base+[(p,r,w),(4-p,4-r,v)])
            lo=max(x*g+y*h for x,y in primal)
            hi=min(a*w+b*v for a,b in dual)
            require(lo==hi and cost([w,v,0])<=F(2,3)*(w+v)-lo)
            cases+=1
    require(cost([2,1,1])==F(2,3))
    return cases


def progressions():
    s={0,5,6,7,10,14}
    def triples(T):
        return {(a,b,2*b-a) for a,b in combinations(sorted(T),2) if 2*b-a in T}
    rows=triples(s)
    require(rows=={(5,6,7),(6,10,14),(0,5,10),(0,7,14)})
    require(all({n%3 for n in row}=={0,1,2} for row in rows))
    require(all(len(set(r)&set(t))==1 for r,t in combinations(rows,2)))
    require(all(sum(n in t for t in rows)==2 for n in s))
    E=[sorted(row) for row in rows]
    def optimum(allowed,den):
        return max(F(3*sum(v),den) for v in product(range(den+1),repeat=len(allowed))
                   if all(sum(x for x,t in zip(v,allowed) if n in t)<=den for n in s))
    require([optimum([t for t in E if (t[1]-t[0]<=4)==short],2) for short in (0,1)]==[3,3])
    require(optimum(E,1)==3 and optimum(E,2)==6)
    for h in range(1,33):
        t={int(format(i,'b'),3) for i in range(h)}
        S={30*j+n for j in t for n in s}
        require(triples(S)=={tuple(30*j+n for n in row) for j in t for row in rows})
    return 32


def layers():
    cases=0
    for q in range(2,7):
        for n in product(range(5),repeat=q):
            if sum(n)==0:
                continue
            # One integer unit per occupied label per layer.
            sizes=[sum(a>=h for a in n) for h in range(1,max(n)+1)]
            charge=sum(k*(q-k) for k in sizes)
            pairs=sum(abs(a-b) for a,b in combinations(n,2))
            full=q*min(n)
            require(full==sum(k for k in sizes if k==q))
            require(charge==pairs and charge<=(q-1)*(sum(n)-full))
            error2q=sum(abs(q*a-sum(n)) for a in n)
            require(error2q<=2*charge and q*charge<=(q-1)*error2q)
            cases+=1
    return cases


if __name__=='__main__':
    print(f'PASS CH19 cover | {residual()} residual comparisons, {prices()} price optima, '
          f'{progressions()} separated families, {layers()} layer decompositions')
