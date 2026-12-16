"""Independent exact checks for Chapter 24, G and H (session 061)."""
from fractions import Fraction as F
from math import isqrt


def address(x):
    letters=[]
    while x!=1:
        assert len(letters)<1000
        if x%8==5:
            x=(x-1)//4
            letters.append('V')
        elif x%8==1:
            x=(3*x+1)//4
            letters.append('C')
        else:
            assert x%4==3
            x=(3*x+1)//2
            letters.append('A')
    return ''.join(reversed(letters))


def run_clock():
    def order(w):
        p=w.rstrip('V')
        n=sum(c!='V' and (not j or c!=p[j-1]) for j,c in enumerate(p))
        return n+int(p!='' and p!=w)
    w=address(667)
    assert w[-1]=='A' and w.count('V')==13 and len(w)==64
    ws=[address(x) for x in range(1,2049,2)]
    assert max(len(w)-w.count('V') for w in ws)==65
    for w in ws:
        for x in 'AC':
            for t in (0,1,3,7):
                assert order(w+x+'V'*t)<=order(w)+2
    # Compare a product of complete colour rays with (50a) at every order.
    r=F(1,5)
    lam=1-r
    born=[(order(w),int(w!=''),1+i%3,F(1,i+5)) for i,w in enumerate(ws) if not w.endswith('V')]
    for j in range(1,max(z[0] for z in born)+1):
        col=[F(0)]*3
        total=F(0)
        for k,nonroot,i,p in born:
            if k>j:continue
            if not nonroot:p=r
            col[i%3]+=p
            total+=p if k==j else p/lam
            if k<j:
                for t in (1,2,3):
                    col[(i+t)%3]+=p*r**t/(1-r**3)
        assert sum(col)==total
    return len(ws),len(born)


def pow98(x):
    D=10**24
    u,v=x.numerator**9*D**8,x.denominator**9
    a=isqrt(isqrt(isqrt(u//v)))
    assert a**8*v<=u<(a+1)**8*v
    return F(a,D),F(a+1,D)


def thresholds():
    def band(z,N=20000):
        K=z+18*N
        L=sum(pow98(F(1,t))[0] for t in range(z,K,18))
        lower,upper=pow98(F(1,K))
        return (L+lower*(F(4*K,9)+F(1,2)),
                L+F(N,10**24)+upper*(F(4*K,9)+F(1,2)+F(81,32*K)))
    masses=[band(z) for z in (16,10,4)]
    Hlo,Hhi=map(sum,zip(*masses))
    A,B,C=masses
    a,c,r,f=[pow98(x) for x in [F(3,2),F(3,4),F(1,4),F(6148,6147)]]
    lo=(a[0]*A[0]+c[0]*C[0])/Hhi
    hi=(a[1]*A[1]+c[1]*C[1])/Hlo
    q=(1-r[1])/f[1]-hi
    Q=(1-r[0])/f[0]-lo
    assert F('0.05394396262')<q<=Q<F('0.05394396265')
    assert F('0.03418536170')<q/a[1]<=Q/a[0]<F('0.03418536172')
    assert f[1]*(hi+F('0.034')*a[1])/(1-r[1])<F('0.999629577')
    S=F('0.9495945828322')
    assert (1-r[0]-lo)*(Hhi-S)/S<F('0.017206')
    return 3*20000


def finite_defect():
    # Test the signed cancellation on an independent finite birth forest.
    # A launch is allowed after 0,...,3 Vs. The test is on all 81 residues.
    def offspring(x):
        for t in range(4):
            if x%3 and x!=1:
                yield ((2 if x%3==2 else 4)*x-1)//3
            x=4*x+1
    layers=[[1]]
    for _ in range(7):
        layers.append([u for x in layers[-1] for u in offspring(x)])
    assert len({x for row in layers for x in row})==sum(map(len,layers))
    # Multiply by the test and charge all incoming edges of the next set.
    h=lambda x: F((x%81)-50,1000*(3*x+1)**2)
    sums=list(map(lambda row:sum(map(h,row)),layers))
    for k in range(1,len(layers)):
        selected=layers[k:]
        outgoing=sum(h(y) for row in selected[:-1] for x in row for y in offspring(x))
        assert outgoing-sum(sums[k:])==-sums[k]
    return len(layers),sum(map(len,layers))


def finite_colour():
    # A second calculation of LOW_A, with a different tail cutoff.
    h=[
        404, 807, 781, 334, 463, 93, 389, 679, -336,
        410, 782, 614, 361, 599, 176, 390, 608, 528,
        393, 734, 673, 326, 721, 150, 383, 652, 673,
        410, 798, 723, 375, 547, 57, 389, 680, -159,
        398, 778, 579, 372, 725, 179, 383, 634, 740,
        392, 750, 442, 344, 625, 164, 376, 620, -577,
        407, 781, 761, 302, 519, 98, 381, 690, -163,
        406, 691, 534, 378, 359, 168, 388, 630, 601,
        413, 727, 668, 336, 692, 155, 380, 650, 571,
    ]
    assert len(h)==81 and max(h)==807
    a,c,r,f=[pow98(x) for x in [F(3,2),F(3,4),F(1,4),1+F(1,3*2**31)]]
    for i in range(243):
        score=F('0.27771')-r[0]**((2-i)%3)/(1+r[1]+r[1]**2)-F(h[i%81],1000)
        y=i
        for t in range(13):
            if y%3:
                d=2 if y%3==2 else 4
                v=F(h[((d*y-1)//3)%81],1000)
                k=int(v>=0)
                score+=r[k]**t*(a if d==2 else c)[k]*(f[1] if k else 1)*v
            y=(4*y+1)%243
        assert score+r[1]**13*a[1]*f[1]/(1-r[1])<0
    assert F('0.27771')-F('0.27211')==F('0.0056')
    assert 1-F(6,8070)<F('0.99926')
    return 243


def cell_loss():
    n=0
    for q in range(1,80,2):
        pairs=[(x,x+2*q) for x in range(1,2*q,2)]
        assert len({x%q for x,y in pairs})==q
        for x,y in pairs:
            assert x%q==y%q and x%4!=y%4 and 3*y+1<12*q
            n+=1
    w=[F(1,(6*j+4)**2) for j in range(12)]
    H=sum(w)
    for q in (1,3,5,7,9,11,13):
        t=sum(w[q::q])/w[0]
        gap=F(0)
        for mask in range(1,1<<len(w),2):
            W=sum(x for j,x in enumerate(w) if mask>>j&1)
            C=sum(x for j,x in enumerate(w) if j%q==0 and mask>>j&1)
            eta=1-sum(w[::q])*W/(H*C)
            gap=max(gap,1-W/H-eta)
        assert gap==(1-w[0]*t/H)*t
    return n,7*(1<<(len(w)-1))


def root_ray():
    rho=F(1,16)
    for q in range(1,112,2):
        x=1
        length=0
        while True:
            x=(4*x+1)%q
            length+=1
            if x==1%q:break
            assert length<=3*q
        assert pow(4,length,3*q)==1
        assert all(pow(4,k,3*q)!=1 for k in range(1,length))
        full=F(1,1-rho**length)
        assert full==1+rho**length*full
        for ratio in [F(1,3),F(2,3),F(1)]:
            t=full-1+F(1,100)
            h=1-ratio*(1+t)/full
            assert 1-(1-h)/((1+t)*(1-rho**length))==1-ratio
    return 56


def branch_table():
    first=('100 000 000 100 100 010 200 100 001 '
           '100 000 010 100 000 010 200 010 000 '
           '110 010 000 200 000 020 110 100 000').split()
    extra={15:['110','201'],18:['101','111'],24:['120','210']}
    seen=set()
    for x in range(3,27*16,2):
        if x%8==5:continue
        r=x%27
        for index,triple in enumerate([first[r]]+extra.get(r,[])):
            y=x
            E=0
            for t in map(int,triple):
                for _ in range(t):
                    y=4*y+1
                    E+=2
                assert y%3
                d=3-y%3
                y=((1<<d)*y-1)//3
                E+=d
                assert y>1 and y%2==1 and y%8!=5
            assert E<=8 if r not in extra else E==9+int(index>0)
            assert 27*(3*y+1)<(1<<E)*(3*x+1)
            assert y not in seen
            seen.add(y)
    return len(first),sum(map(len,extra.values())),len(seen)


if __name__=='__main__':
    for check in (run_clock,thresholds,finite_defect,finite_colour,cell_loss,root_ray,branch_table):
        print(check.__name__,check())
