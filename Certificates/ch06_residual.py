"""CH06. Independent evaluation of the coprime construction and positive remainder.
No external packages. Scaled physical weights have certified outward 8th-root bounds.
"""
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt
from collections import Counter
BITS=360
SCALE=1<<BITS

def check(ok):
    if not ok: raise ArithmeticError('failed CH06 mixed check')

def vert(y,n,B):
    a=pow(B,n)
    return y*a+(a-1)//(B-1)

def padded(B,x,letters,lengths,periods):
    """First build low path. Then replay every high path by actual divisions."""
    R=B-1
    Z=R*x+1
    seats=[]
    costs=[]
    terms=[]
    y=x
    D=M=1
    t=0
    for (b,c,r),q,p in zip(letters,lengths,periods):
        v=next(v for v in range(r) if (b*vert(y,v,B)-c)%r==0)
        cost=r-1+(q-1)*p
        seats.append(v)
        costs.append(cost)
        t+=v
        # subtractive term as a fraction of the homothetic endpoint
        terms.append(F((b+R*c-r)*D,b*M*Z*B**t))
        M*=b
        D*=r
        y=vert((b*vert(y,v,B)-c)//r,cost-v,B)
        t+=cost-v
    H=F(Z*B**t*M,D)
    check(H*(1-sum(terms))==R*y+1)
    rows={}
    for js in product(*map(range,lengths)):
        y=x
        for i,((b,c,r),j) in enumerate(zip(letters,js)):
            v=seats[i]+periods[i]*j
            check(0<=v<=costs[i])
            num=b*vert(y,v,B)-c
            check(num%r==0 and num>0)
            y=vert(num//r,costs[i]-v,B)
        check(H*(1-sum(a/B**(p*j) for a,p,j in zip(terms,periods,js)))==R*y+1)
        rows[js]=y
    return rows,H,terms,seats,costs

def coprime():
    count=0
    # Concrete two-axis model. D_i varies with the chosen word.
    letters=[(2,1,3),(4,3,5)]
    for x in range(1,20,2):
        all_y=set()
        for word in product(letters,repeat=2):
            r,t=[v[2] for v in word]
            ys,H,a,v,cost=padded(16,x,word,[3,5],[r*t*5,t*3])
            check(len(set(y%15 for y in ys.values()))==15)
            for i,j in ys:
                check(ys[i,j]%3==ys[i,0]%3 and ys[i,j]%5==ys[0,j]%5)
            if x==1 and word==tuple(letters):
                print('3 and 5 | waits, costs, residues',v,cost, [y%15 for y in ys.values()])
            count+=len(ys)
            # To compare different word lengths equality of endpoints would
            # require ancestry of the root. 1 has no predecessor in this model.
            if x==1:
                check(all_y.isdisjoint(ys.values()))
                all_y.update(ys.values())
    # General construction, including the binary clock. One complete axis
    # for each factor. Disjoint output codes are 1 for V and c for X.
    groups=0
    for R,qs in [(12,(2,3)),(12,(4,3)),(15,(3,5)),(21,(7,3)),(4,(8,)),(9,(9,))]:
        Q=prod(qs)
        d=len(qs)
        seen=set()
        for cs in product((0,2,3),repeat=d):
            word=[(R+1,c,R) for c in cs]
            ps=[R**(d-i)*(Q//q) for i,q in enumerate(qs)]
            ys,*_=padded(R+1,1,word,qs,ps)
            check(len(set(y%Q for y in ys.values()))==Q)
            for js,y in ys.items():
                for i,q in enumerate(qs):
                    col=tuple(j if i==k else 0 for k,j in enumerate(js))
                    check(y%q==ys[col]%q)
            check(seen.isdisjoint(ys.values()))
            seen.update(ys.values())
            groups+=1
            count+=Q
    print('EXACT | general code tables',groups,'and mixed vertices incl 3/5 model',count)

def floorweight(v):
    """Floor of 2^BITS * v^(-9/8), v>0 rational."""
    n= (v.denominator**9 << (8*BITS)) // (v.numerator**9)
    z=isqrt(isqrt(isqrt(n)))
    check(z**8<=n<(z+1)**8)
    return z

def actual(w,m,q):
    d=len(w)
    letters=[(2 if a=='A' else 4,1,3) for a in w]
    ps=[3**(d-i) if i>=d-m else 0 for i in range(d)]
    ys,H,a,slots,costs=padded(4,5,letters,[1]*(d-m)+[q]*m,ps)
    Hom=H*(1-sum(a[:d-m]))
    co=[u*H/Hom for u in a[d-m:]]
    return {js[-m:]:y for js,y in ys.items()},Hom,co,ps[-m:],slots,costs

def residual(w,m,q):
    ys,H,a,ps,seats,costs=actual(w,m,q)
    e=q**m
    check(len(set(ys.values()))==len(ys)==e)
    for i in range(m):
        cnt=Counter((js[:i]+js[i+1:],y%q) for js,y in ys.items())
        check(len(cnt)==e)
    check(sum(costs)==2*len(w)+(q-1)*(3**(m+1)-3)//2)
    beta=sum(a)
    check(beta < F(1,15))
    s=F(9,8)
    k=F(3,32)
    lam=F(3,2*4**(2+3*(q-1)))
    for i,c in enumerate(a):
        check(c<=k**(len(w)-m)*lam**i/14)
    origin=(0,)*m
    r0=ys[origin]%q
    W=[0]*q
    rem=[0]*q
    leading=prod(s+j for j in range(m))*prod(a)
    mask=list(product([0,1],repeat=m))
    eps=2**(m-1)
    residuals={}
    for js,y in ys.items():
        v=[u/4**(p*j) for u,p,j in zip(a,ps,js)]
        check(H*(1-sum(v))==3*y+1)
        weight=floorweight(1-sum(v))
        W[y%q]+=weight
        res=sum((-1)**(m-sum(bits))*floorweight(1-sum(x for bit,x in zip(bits,v) if bit))
                for bits in mask)
        rem[y%q]+=res
        residuals[js]=res
    zero=residuals[origin]
    check(leading*SCALE<=zero-eps)
    check(zero+eps <= leading*F(floorweight(1-beta)+1,1)/(1-beta)**m)
    # Inclusion-exclusion removes terms with at least one free digit exactly,
    # even with the floor approximations used consistently at identical inputs.
    check(62*(sum(rem)-zero+(e-1)*eps)<zero-eps)
    upper=F(63,62)*leading*(F(floorweight(1-beta)+1,SCALE))/(1-beta)**m/e
    for r in range(q):
        z=q*W[r]-sum(W)
        check(z==q*rem[r]-sum(rem))
        check(abs(z)+e< (q-1)*upper*sum(W))
        if q==3: check(z>e if r==r0 else z < -e)
    return r0,[F(q*n-sum(W),sum(W)) for n in W],upper, F(zero,sum(W)),e

def compare_lines():
    ys,H,a,P,_,_=actual('AA',2,3)
    check(a==[F(1,16),F(3,2**45)])
    intervals=[]
    for axis in (0,1,2):
        ws=[0]*3
        n=0
        for js,y in ys.items():
            if axis in [0,1] and js[1-axis]: continue
            ws[y%3]+=floorweight((3*y+1)/H)
            n+=1
        W=sum(ws)
        # Each numerator 3W_r-W changes by at most n least units.
        height=max(abs(3*t-W) for t in ws)
        intervals.append((F(height-n,W+n),F(height+n,W)))
    for (lo,hi),a,b in zip(intervals,['.0489749','6.76708e-14','3.03237e-15'],
                                     ['.0489750','6.76709e-14','3.03238e-15']):
        check(F(a)<lo<=hi<F(b))
    return intervals

def test_threshold():
    E=F(8,117)
    check((1+2*E)*(1+E/2)**2-1<F(1,4))
    check(F(1024,1023)**2/3<F(7,20))
    total=0
    for m in range(1,7):
        N=2**m
        for indices in product('AC',repeat=m):
            # One complete primitive binary cube per horizontal pattern.
            word=[(2 if a=='A' else 4,1,3) for a in indices]
            ys,H,*_=padded(4,5,word,[2]*m,[3**k for k in range(m,0,-1)])
            hist=Counter(y%3 for y in ys.values())
            check(3*max(hist.values())==N+(1 if m%2 else 2))
            weights=[0,0,0]
            for y in ys.values(): weights[y%3]+=floorweight((3*y+1)/H)
            W=sum(weights)
            if m>=5: check(20*(max(weights)+N)<7*W)
            else: check(20*max(weights)>7*(W+N))
            total+=1
    print('PASS | exact 9/8 five-switch threshold on',total,'binary cubes')

def run():
    compare_lines()
    test_threshold()
    coprime()
    n=cnt=0
    for q,depth,mmax in [(3,5,3),(9,3,2),(27,2,1)]:
        for d in range(1,depth+1):
            for word in product('AC',repeat=d):
                w=''.join(word)
                for m in range(1,min(d,mmax)+1):
                    r,errs,u,main,e=residual(w,m,q)
                    n+=1
                    cnt+=e
                    if q==3 and w in ['A','AA','AAA','AC','CA','CC','AAAA'] and m<=3:
                        print(w,m,r,*(f'{float(v):+.8g}' for v in errs),
                              'U, leading share',f'{float(u):.8g}',f'{float(main):.8g}')
    print('PASS | exact projections and dyadic 9/8 enclosures',n,'boxes',cnt,'addresses')

if __name__=='__main__': run()
