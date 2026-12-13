"""Chapter 14. Mixed differences and exact constants via rational cyclic inversion."""
from fractions import Fraction as F
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError('mixed difference certificate')


def centered(v):
    c = F(sum(v), len(v))
    return [x-c for x in v]


def step(v, a):
    return [v[(i+a)%len(v)]-x for i,x in enumerate(v)]


def inverse(v, a):
    q = len(v)
    u = [0]*q
    require(sum(v)==0)
    for i in range(q-1):
        u[((i+1)*a)%q] = u[(i*a)%q]+v[(i*a)%q]
    require(step(u,a)==v)
    return centered(u)


def norm(v):
    return sum(map(abs,v))


def adjoint(w, q):
    for i in range(len(next(iter(w)))):
        w = {t:w[t[:i]+((t[i]-1)%q,)+t[i+1:]]-x for t,x in w.items()}
    return w


def push(w, P, q):
    a = [0]*q
    for t,x in w.items():
        a[P[t]] += x
    return a


def grids():
    count = 0
    for q,A in [(3,(1,1)),(4,(1,3)),(5,(2,4,3)),(6,(5,1,1)),(8,(3,5)),(9,(2,7))]:
        R = range(q)
        P = {t:(2+sum(a*i for a,i in zip(A,t)))%q for t in product(R, repeat=len(A))}
        K = centered([1]+[0]*(q-1))
        f = centered([(i**2+3*i)%7 for i in R])
        g = f
        for a in A:
            K, g = inverse(K,-a), inverse(g,a)
        costs = [norm(step(K,h))/4 for h in R]
        def audit(w):
            diff = adjoint(w,q)
            V = norm(diff.values())
            J = push(diff,P,q)
            law = centered(push(w,P,q))
            require(norm(J)<=V)
            require(law==[sum(K[i-y]*J[y] for y in R) for i in R])
            test = sum(x*y for x,y in zip(law,f))
            require(test==sum(x*g[P[t]] for t,x in diff.items()))
            require(2*abs(test)<=V*(max(g)-min(g)))
            require(norm(law)<=2*V*max(costs))
            return test, V, norm(law)/2
        if q==3:
            for bits in product(range(2),repeat=len(P)):
                audit(dict(zip(P,bits)))
                count += 1
        audit({t:F(1,1+sum((j+2)*i for j,i in enumerate(t))) if sum(t)%3 else F() for t in P})
        count += 1
        for r,s in [(g.index(max(g)),g.index(min(g))),(0,costs.index(max(costs)))]:
            w = {t:1+2*norm(K)+K[y-r]-K[y-s] for t,y in P.items()}
            test,V,TV = audit(w)
            require(V==2*q**(len(A)-1))
            require(test*2==V*(g[r]-g[s]) and TV==V*costs[(r-s)%q])
            count += 1
    return count


def odd_cycles():
    total = 0
    for q in range(3,44,2):
        R = range(q)
        m = q//2
        b = (m+1)//2
        K = centered([1]+[0]*(q-1))
        spin = [0]+[1]*m+[-1]*m
        test = spin
        for p in range(1,7):
            old = K
            K = inverse(inverse(old,1),-1)
            require(all(K[i]==K[-i] for i in R))
            drops = [K[k]-K[k+1] for k in range(m)]
            require(all(c>0 and 2*c==sum(old[j] for j in range(-k,k+1))
                        for k,c in enumerate(drops)))
            costs = [norm(step(K,h))/4 for h in range(m+1)]
            require(all(x<y for x,y in zip(costs,costs[1:])))
            C = costs[-1]
            require(2*C==sum(c*min(2*k+1,q-2*k-1) for k,c in enumerate(drops)))
            test = inverse(inverse(test,1),1)
            Y = [K[i-b]-K[(i+b)%q] for i in R]
            require(4*C==sum(a*b for a,b in zip(spin,Y))==norm(Y)==max(test)-min(test))
            if p==1:
                require(C==F(m*(m+1),16)+F(b,8*q))
                for h in range(1,m+1):
                    l = q-h
                    ramp = [F(l*(2*i-h),2*q) for i in range(1,h+1)]
                    ramp += [F(h*(2*j-l),2*q) for j in reversed(range(l))]
                    require(sum(ramp)==0 and norm(ramp)==4*costs[h])
                    require(step(step(ramp,-1),-1)==[int(i==0)-int(i==h) for i in R])
            if q==7 and p==2:
                require([7*k for k in K[:4]]==[4,2,-1,-3] and C==F(15,14))
            total += 1
    return total


def weights():
    for d in range(1,6):
        axes = range(1,d+1)
        w = {t:F(1,(7+sum(a*i for a,i in zip(axes,t)))**2)
             for t in product(range(3),repeat=d)}
        diff = adjoint(w,3)
        interior = sum(abs(x) for t,x in diff.items() if 0 not in t)
        bound = F(1,49)
        for j in axes:
            bound *= F(4*j*(1+j),7)
        require(norm(diff.values())==2**d*interior<=bound)


def labels():
    q = 7
    P, outputs = {}, set()
    for i,j in product(range(q),repeat=2):
        x = 7+72*(i+8*j)
        require((4*x-1)%3==0)
        x = 4*((4*x-1)//3)+1
        require((4*x-1)%3==0)
        y = (4*x-1)//3
        require(y==49+512*(i+8*j) and y%q==(i+j)%q)
        outputs.add(y)
        P[i,j] = y%q
    require(len(outputs)==49)
    mask = {(i,j):int(i<5 and j<4 and (i<2 or j==0)) for i,j in P}
    spin = [0,1,1,1,-1,-1,-1]
    require(push(mask,P,q)==[1,2,3,3,2,0,0])
    v = [9,0,-9,-11,-6,6,11]
    require(step(step(v,1),1)==[7*x for x in spin])
    turns = adjoint(mask,q)
    require(norm(turns.values())==6)
    require(sum(v[P[t]]*x for t,x in turns.items())==42)
    w = {t:[6,9,12,8,4,0,3][y] for t,y in P.items()}
    z = sum(w.values())
    require(z==294 and norm(adjoint(w,q).values())==98)
    require(norm(centered(push(w,P,q)))/(2*z)==F(11,42))
    require(F(sum(x*spin[P[t]] for t,x in w.items()),z)==F(11,21))
    R = {(i,j):(2*i+3*j)%6 for i,j in product(range(6),repeat=2)}
    w = {(i,j):int(j==0) for i,j in R}
    require(len(set(R.values()))==6 and norm(adjoint(w,6).values())==0)
    require(push(w,R,6)==[2,0,2,0,2,0])


if __name__ == '__main__':
    labels()
    weights()
    print(f'CH14 mixed | {grids()} weighted grids | {odd_cycles()} odd-cycle kernels | 49 CVC labels | OK')
