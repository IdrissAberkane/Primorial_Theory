"""Finite exact checks for Chapter 17, Part B. No external packages."""
from fractions import Fraction as F
from itertools import product

def require(test):
    if not test:
        raise ArithmeticError("transport check")

def simplex(n, total):
    if n==1:
        yield (total,)
        return
    for i in range(total+1):
        for rest in simplex(n-1,total-i):
            yield (i,)+rest

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def updates():
    cases=chains=0
    for k in product(range(3),repeat=4): # entries are twice the probability of 0
        for mu in simplex(4,4):
            # Histogram with four equal votes. Store defect in eighths.
            p=[sum(mu[i::2]) for i in range(2)]
            g=2*sum(k)-8
            f=sum((p[i%2]-2)*k[i] for i in range(4))
            z=sum((2*mu[i]-p[i%2])*k[i] for i in range(4))
            d=2*dot(mu,k)-8
            require(f+g+z==d)
            require(z*z<=sum((2*mu[i]-p[i%2])**2 for i in range(4))*
                    sum((2*k[i]-k[i%2]-k[i%2+2])**2 for i in range(4))//4)
            if not g:
                loss=sum((k[i]*(8*(m-1)-d)**2 + (2-k[i])*(8*(m-1)+d)**2)
                         for i,m in enumerate(mu))
                require(loss==128*sum((m-1)**2 for m in mu)-8*d*d)
                require((loss==0)==all(len({m for m,u in zip(mu,k) if u!=excluded})<=1
                                        for excluded in (0,2)))
            cases+=1
            for a,b in product(range(3),repeat=2):
                out=dot(mu,k)*a+(8-dot(mu,k))*b
                terms=[(a-b)*v for v in (f,g,z)]+[8*(a+b-2)]
                pos=sum(max(0,x) for x in terms)
                neg=sum(max(0,-x) for x in terms)
                require(sum(terms)==2*out-16)
                require(abs(2*out-16)==pos+neg-2*min(pos,neg))
                require((2*out-16)**2==dot(terms,terms)+
                        2*sum(x*y for j,y in enumerate(terms) for x in terms[:j]))
                chains+=1
    return cases,chains

def cuts():
    count=0
    for k in product(range(3),repeat=4):
        for p in (0,2,4,6,8):
            b=[p//2,(8-p)//2]*2
            # Integer grid with total mass eight. Twice the threshold move
            # before clipping equals t times the difference of the two scores.
            for t in (0,2,4,8):
                x=min(b[0],max(-b[0], t*(k[0]-k[2])//2))
                y=min(b[1],max(-b[1], t*(k[1]-k[3])//2))
                gain=(k[0]-k[2])*x+(k[1]-k[3])*y
                best=max((k[0]-k[2])*i+(k[1]-k[3])*j
                         for i in range(-b[0],b[0]+1) for j in range(-b[1],b[1]+1)
                         if i*i+j*j<=x*x+y*y)
                require(gain==best)
                count+=1
    return count

def policy(x):
    if x%3==0: return 4*x+1
    if x%3==1: return (4*x-1)//3
    return (2*x-1)//3

def lifts(q):
    groups=[[] for _ in range(q//3)]
    compulsory=[]
    for a in range(q):
        ys=[policy(a+q*t)%q for t in range(3)]
        if a%3==0:
            require(len(set(ys))==1)
            compulsory.append(ys[0])
        else:
            z=ys[0]%(q//3)
            require(sorted(ys)==[z+j*(q//3) for j in range(3)])
            groups[z].append(a)
    require(sorted(compulsory)==list(range(1,q,3)))
    require(all(len(row)==2 for row in groups))
    return groups

def prepared():
    for k in range(1,7):
        lifts(3**k)
    rows=list(simplex(3,6))
    # Given an excess inside one outside triple, find its least energy
    # directly from the two input rows, before any convexity argument.
    costs={}
    for p,s in product(rows,repeat=2):
        c=sum((a-2)**2 for a in p+s)
        d=[p[j]+s[j]-6 for j in range(3)]
        v=sum(max(x,0) for x in d)
        costs[v]=min(costs.get(v,c),c)
        # Input budget at Q=3 is c/36. Compare (15) after squaring.
        tv=sum(max(0,x) for x in (d[0],d[1]+6,d[2]))
        require(tv<=12 and 3*(tv-4)**2<=4*c)
    require(costs[0]==0 and costs[2]==12 and costs[6]==48)
    count=0
    for q in (9,27,81):
        # Exhaust the attainable total excesses on the six-vote grid.
        table={0:0}
        for _ in range(2*q//9):
            new={}
            for v,c in costs.items():
                for w,b in table.items():
                    new[v+w]=min(new.get(v+w,c+b),c+b)
            table=new
        for excess,c in table.items():
            if excess:
                # The least continuous cost from (16), in grid units.
                lower=min(F(3*(2*m+excess)**2,4*m) for m in range(1,2*q//9+1)
                          if excess<=6*m)
                require(c>=lower)
            count+=1
        require(table[2]==12 and table[6*(2*q//9)]==48*(2*q//9))
    q=9
    groups=lifts(q)
    for a0,target in [(2,F(2,9)),(3,F(2,9)),(4,F(7,27))]:
        visits=[0]*q
        counts=[]
        for a in range(q):
            for t in range(3):
                y=policy(a+q*t)%q
                wt=(2*a0 if y==0 else 6-a0) if a in groups[0] else 4
                counts.append(wt)
                visits[y]+=wt
        require(sum(visits)==108 and F(sum(abs(v-12) for v in visits),216)==target)
        require(F(sum((n-4)**2 for n in counts),27*16)==F((a0-2)**2,36))
    return len(rows)**2,count

if __name__=="__main__":
    one,two=updates()
    tests=cuts()
    pairs,levels=prepared()
    print(f"PASS CH17 B | {one} updates, {two} chains, {tests} threshold optima, "
          f"{pairs} row pairs, {levels} grid extrema, legal lifts through 729.")
