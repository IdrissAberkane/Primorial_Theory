"""Exact independent checks for CH15 (1)–(8)."""
from itertools import product
from fractions import Fraction as F

def check(ok):
    if not ok:
        raise ArithmeticError('protection inequality')

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def tv(x,p):
    return sum(abs(F(u,sum(x))-v) for u,v in zip(x,p))/2

def events(n):
    return list(product((0,1),repeat=n))

def laws(C):
    return [F(c,sum(C)) for c in C]

def capacities():
    cases=0
    for C in product(range(1,4),repeat=3):
        p=laws(C)
        for L in product(*(range(v+1) for v in C)):
            if not sum(L):
                continue
            values={}
            for x in product(*(range(a,b+1) for a,b in zip(L,C))):
                T=sum(x)
                delta=tv(x,p)
                values[T]=max(values.get(T,0),delta)
                core=min(t/q for t,q in zip(x,p))
                check(delta<=(1-min(p))*(1-core/T))
            def bound(T,e):
                a,b=dot(C,e),sum(L)-dot(L,e)
                return (F(a,a+b) if T is None else F(min(a,T-b),T))-dot(p,e)
            check(max(values.values())==max(bound(None,e) for e in events(3)))
            for T in values:
                check(values[T]==max(bound(T,e) for e in events(3)))
            cases+=1
    return cases

def transitions():
    choices=[[(2,1),(1,1)],[(0,1)]]
    pops=set(product(range(1,4),range(2,5)))
    boxes=[[(1,3),(2,4)]]
    systems=[]
    count=0
    for t in range(4):
        for event in [(0,1),(1,0)]:
            for a in range(11):
                # Signed terminal test multiplied by ten.
                v=[10*x-5-a for x in event]
                actual=max(dot(v,x) for x in pops)
                for i in range(t-1,-1,-1):
                    v=[max(dot(v,z) for z in col) for col in systems[i]]
                upper=sum(max(l*score,h*score) for score,(l,h) in zip(v,boxes[0]))
                check(upper==actual)
                count+=1
        if t==1:
            check(max(F(x,x+y) for x,y in pops)==F(6,11))
            check(max(tv(p,[F(1,2)]*2) for p in pops)==F(1,3))
        systems.append(choices)
        pops={(x*i+y*j,x*h+y*k) for x,y in pops for (i,h),(j,k) in product(*choices)}
        choices=[[(0,1),(1,2)],[(1,1),(1,0)]]
    # Two stages with nonzero injections. Maximize over all matrices,
    # additions and inputs independently.
    bounds=[[(1,2),(2,3)],[(0,2),(0,1)],[(1,2),(0,2)]]
    pops=set(product(range(1,3),range(2,4)))
    for i,cols in enumerate(systems[:2]):
        additions=list(product(*(range(l,h+1) for l,h in bounds[i+1])))
        pops={(x*a+y*b+u,x*c+y*d+z) for x,y in pops for (a,c),(b,d) in product(*cols)
              for u,z in additions}
    for v in product(range(-5,6),repeat=2):
        actual=max(dot(v,x) for x in pops)
        score=0
        for i in range(2,-1,-1):
            score+=sum(max(l*y,h*y) for y,(l,h) in zip(v,bounds[i]))
            if i:
                v=[max(dot(v,z) for z in col) for col in systems[i-1]]
        check(actual==score)
        count+=1
    return count

def packets():
    n=0
    for q in (3,4,5):
        p=[F(1,q)]*q
        for r in (F(1,4),F(1,2),F(3,4)):
            g=lambda i,j:(1-r)*r**((j-i)%q)/(1-r**q)
            for unit in (1,2,3):
                M=[F(unit,4*q)]*q
                worst=max(tv([p[j]-sum(d[i]*g(i,j) for i in range(q)) for j in range(q)],p)
                          for d in product(*[(0,m) for m in M]))
                def test(e,eps):
                    return sum(M[i]*max(0,dot(p,e)+eps-sum(e[j]*g(i,j) for j in range(q)))
                               for i in range(q))-eps
                check(max(test(e,worst) for e in events(q))==0)
                check(max(test(e,worst/2) for e in events(q))>0)
                n+=1
    check(tv([F(1,3)-F(u,28) for u in (4,2,1)],[F(1,3)]*3)==F(5,63))
    return n

if __name__=='__main__':
    print('PASS | protected mixing',capacities(),'floor boxes,',transitions(),'backward tests,',packets(),'ray boxes')
