"""Exact centred convolution, trim optima, legal schedules and ninth-eighth powers."""
from itertools import permutations, product
from math import prod, isqrt
from fractions import Fraction as F

def require(test):
    if not test:
        raise ValueError('physical exchange certificate failed')

def histogram(axes):
    q=len(axes[0])
    for h in product(range(1,q),repeat=len(axes)):
        sides=[u[:k] for u,k in zip(axes,h)]
        short=[u[:k] if 2*k<q else u[k:] for u,k in zip(axes,h)]
        sign=(-1)**sum(2*k>q for k in h)
        def charge(box):
            v=[0]*q
            for t in product(*box):
                v[sum(t)%q]+=1
            return [q*x-sum(v) for x in v]
        a,b=charge(sides),charge(short)
        require(a==[sign*z for z in b])
        sizes=list(map(len,short))
        cost=2*(q-max(sizes))*prod(sizes)
        require(sum(map(abs,a))<=cost)
        if sum(l>1 for l in sizes)<=1:
            require(sum(map(abs,a))==cost)
        yield 1

def trimming(q):
    for masses in product(range(4),repeat=q):
        top=sorted(masses,reverse=True)
        best=[0]*(sum(top)+1)
        for rem in product(*(range(v+1) for v in masses)):
            k=sum(rem)
            best[k]=max(best[k],sum(max(0,q*a-k) for a in rem))
        for k in range(1,len(best)):
            require(best[k]==max(q*min(k,sum(top[:j]))-j*k for j in range(q+1)))
            yield 1

def advance(x,n):
    require(n>=0)
    return ((3*x+1)*4**n-1)//3

def apply(x,b):
    require(b*x%3==1)
    return (b*x-1)//3

def ac(i,j):
    x=apply(advance(5,9*i),2)
    return advance(apply(advance(x,19+3*j-9*i),4),6-3*j)

def enclose(z,h):
    n=10**54
    p=h**9*n**8
    q=z**9
    a=isqrt(isqrt(isqrt(p//q)))
    require(q*a**8<=p<q*(a+1)**8)
    return a

def square():
    grid=list(product(range(3),repeat=2))
    y={t:ac(*t) for t in grid}
    require(len(set(y.values()))==9 and y[0,0]==5003999585965397)
    h=3*y[0,0]+1
    w={}
    for i,j in grid:
        z=3*y[i,j]+1
        require(z==h+F(8,9)*(4**25-4**(25-9*i))+F(4,3)*(4**6-4**(6-3*j)))
        require(y[i,j]%3==(2-i+j)%3)
        w[i,j]=enclose(z,h)
    total=sum(w.values())
    rows={r:sum(w[t] for t in grid if y[t]%3==r) for r in range(3)}
    pl=F(rows[2], total+9)
    ph=F(rows[2]+3,total)
    require(F(40431,10**19)<pl-F(1,3)<ph-F(1,3)<F(40432,10**19))
    require(all(3*(rows[r]+3)<total for r in (0,1)))
    corners=[w[i,j]-w[i+1,j]-w[i,j+1]+w[i+1,j+1] for i,j in product(range(2),repeat=2)]
    require(min(corners)>2)
    c=sum(corners)
    require(c==w[0,0]-w[0,2]-w[2,0]+w[2,2])
    require(63*(corners[0]-2)>62*(c+2))
    require(F(2*(c+2),3*total)<F(40746,10**19))
    require(F(4,100)<1-F(20,7)*ph<1-F(20,7)*pl<F(5,100))
    require(all(100*rows[r]>37*(total-w[0,0]+8) for r in (0,1)))
    require(3*rows[2]-total==2*corners[0]+corners[1]+corners[2]+2*corners[3])

def schedules(q,t):
    # q settings on each seat. Two complete rails of displacements, distinct outputs.
    end=t+(q-1)*3
    outputs=[]
    for i,j in product(range(q),repeat=2):
        x=apply(advance(5,9*i),2)
        y=advance(apply(advance(x,t+3*j-9*i),4),end-t-3*j)
        outputs.append(y)
    require(len(set(outputs))==q*q)
    for i in range(q):
        require(len(set(y%q for y in outputs[i*q:(i+1)*q]))==q)
        require(len(set(y%q for y in outputs[i::q]))==q)
    return q*q

if __name__=='__main__':
    count=sum(sum(histogram(axes)) for m in (1,2,3) for axes in product(permutations(range(3)),repeat=m))
    for q in (9,27):
        for a,b in product([1,2,4,5,7,8],repeat=2):
            count+=sum(histogram([[a*t%q for t in range(q)],[b*t%q for t in range(q)]]))
    trims=sum(sum(trimming(q)) for q in (3,5))
    visits=sum(schedules(q,9*(q-1)+1+3*j) for q in (3,9,27) for j in range(6))
    square()
    print(f'PASS | {count} prefix comparisons, {trims} deletion optima, {visits} legal AC visits and 9 eighth-root enclosures')
