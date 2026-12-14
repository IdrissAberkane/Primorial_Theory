"""Reproduce the Mersenne transform, overshoot, mirror and window plates."""
from fractions import Fraction as F
from math import gcd, isqrt, log2, prod
from ch04_geometry import center, text, line, dot, rect, require, navy, grey, teal, mint, blue, pale, gold, sand, rule
from ch23_plate import head, finish, verify


def mersenne(n):
    return (1 << n)-1


def transform():
    head(39,'Four clocks before and after the transform',
         'The exponent 11 gives 2,047. Each residue of the exponent determines one residue of the new integer.',
         'The labels 1, 2, 1, 4 encode as 1, 3, 1, 15. The transformed wheel has 82,677 sites and the image has 210.')
    qs=(2,3,5,7)
    moduli=tuple(map(mersenne,qs))
    labels=tuple(11%q for q in qs)
    ticks=tuple(mersenne(11)%m for m in moduli)
    require(ticks==(1,3,1,15) and ticks==tuple(map(mersenne,labels)))
    require(tuple((t+1).bit_length()-1 for t in ticks)==labels)
    for x,label in ((83,'PRIME  q'),(213,'11 mod q'),(412,'NEW TICK'),(553,'MODULUS')):
        center(x,173,label,14,grey,700)
    for i,(q,a,t,m) in enumerate(zip(qs,labels,ticks,moduli)):
        y=207+53*i
        center(83,y+6,q,19,navy,700)
        rect(166,y-19,94,38,pale,6)
        center(213,y+6,a,19,blue,700)
        line(274,y,349,y,grey,1.5)
        for k in (-1,1):
            line(274,y,281,y+4*k,grey,1.5)
            line(349,y,342,y+4*k,grey,1.5)
        rect(365,y-19,94,38,mint,6)
        center(412,y+6,t,19,teal,700)
        center(553,y+6,m,19,navy,700)
    line(638,156,638,406,rule)
    for i,(n,title,fg,bg) in enumerate(((prod(qs),'TICKS IN THE IMAGE',teal,mint),
                                       (prod(moduli),'SITES ON THE FULL WHEEL',navy,pale))):
        y=162+122*i
        rect(676,y,278,105,bg,8)
        text(696,y+32,title,14,fg,700,sp=.4)
        text(696,y+81,f'{n:,}',34,fg,700)
    rect(44,417,910,60,sand,7)
    center(499,454,'Forward    z = 2ᵃ − 1                     Inverse on the image    a = log₂(1 + z)',20,navy,600)
    finish('The four ticks give 2,047 modulo 82,677. Recovering their labels gives 11 modulo 210.')


def overshoot():
    head(40,'A small modulus detects cofactor overshoot',
         'Test a = 1 + 2pk and b = 1 + 2pℓ with a ≤ b. Both exponents use the same two clocks, 3 and 7.',
         'Modulo 21 only candidate 23 admits a cofactor within its allowed range. Candidates 53 and 79 require too large an index.')
    centers=(73,165,251,377,576,809)
    for x,label in zip(centers,('p','TRIAL  a','k','ALLOWED  ℓ','FIRST  ℓ  ≥  k','RESULT')):
        center(x,172,label,14,grey,700)
    tests=[]
    D=mersenne(2)*mersenne(3)
    for p in (11,13):
        N=mersenne(p)
        T=(N-1)//(2*p)
        require(2*p*T==N-1)
        for k in range(1,(isqrt(N)-1)//(2*p)+1):
            a=1+2*p*k
            limit=(T-k)//a
            ell=next((x for x in range(k,k+D) if (a*x-T+k)%D==0),None)
            if gcd(a,D)>1:
                require(ell is None and gcd(a,N)==1)
            tests.append((p,a,k,limit,ell))
    require(tests==[(11,23,1,4,4),(11,45,2,2,None),(13,27,1,11,None),
                    (13,53,2,5,17),(13,79,3,3,9)])
    for i,(p,a,k,limit,ell) in enumerate(tests):
        y=202+46*i+(13 if i>=2 else 0)
        if i==2:
            line(43,y-30,955,y-30,rule)
        if ell is None:
            fg,bg,why=grey,'#EAF0F2','3 divides a'
        elif ell>limit:
            fg,bg,why=gold,sand,f'Overshoot by {ell-limit}'
        else:
            b=1+2*p*ell
            require(a*b==mersenne(p))
            fg,bg,why=teal,mint,f'{a} × {b} = {a*b:,}'
        values=(p,a,k,str(k) if k==limit else f'{k} to {limit}',ell if ell else 'None',why)
        for j,(x,v) in enumerate(zip(centers,values)):
            if j in (4,5):
                w=100 if j==4 else 282
                rect(x-w//2,y-18,w,36,bg,5)
            center(x,y+6,v,18,fg if j>=4 else navy,700 if j!=3 else 500)
    rect(43,435,912,44,pale,7)
    center(499,463,'Solve   aℓ ≡ T − k   (mod 21)      with   T = (2ᵖ − 2) / (2p)   and   k ≤ ℓ ≤ (T − k) / a.',18,blue,600)
    finish('The search stops at the square root for a. The cofactor b can be larger, as 89 is for 2,047.')


def orbit():
    head(41,'One factor pair gives eight mirror leaves',
         'Choose a residue of 23 or 89 at each new modulus. They already agree modulo 3.',
         'The three active axes 7, 31 and 127 produce eight leaves. Six mixed leaves occur in pairs that sum to 82,789.')
    for x,v in ((80,'MOD 3'),(253,'MOD 21'),(451,'MOD 651'),(666,'MOD 82,677'),(875,'CHOICES')):
        center(x,162,v,14,grey,700)
    layers=[[(2,'')]]
    D=3
    for m in (7,31,127):
        layer=[]
        for z,path in layers[-1]:
            for r,letter in ((23,'A'),(89,'B')):
                u=z+D*((r-z)*pow(D,-1,m)%m)
                require(0<=u<D*m and u%D==z and (u-r)%m==0)
                layer.append((u,path+letter))
        layers.append(layer)
        D*=m
    leaves=[u for u,_ in layers[-1]]
    require(leaves==[23,13043,10691,23711,59078,72098,69746,89])
    for i in range(4):
        require(leaves[i]+leaves[-i-1]==112+(D if i else 0))
    def Y(level,i):
        return 175+38*(i+.5)*(8>>level)
    xs=(80,253,451,666)
    for j in range(1,4):
        for i in range(1<<j):
            line(xs[j-1],Y(j-1,i//2),xs[j],Y(j,i),
                 blue if i%2==0 else teal,1.55,'5 3' if i%2 else '')
    for j,layer in enumerate(layers):
        for i,(u,path) in enumerate(layer):
            x,y=xs[j],Y(j,i)
            mixed='A' in path and 'B' in path
            fg,bg=(gold,sand) if mixed else ((teal,mint) if 'B' in path else (blue,pale))
            w=106 if j==3 else 68
            rect(x-w//2,y-15,w,30,bg,5)
            center(x,y+6,f'{u:,}',17,fg,700)
            if j==3:
                for a,c in enumerate(path):
                    center(843+32*a,y+5,c,16,blue if c=='A' else teal,700)
    finish('A selects 23 and B selects 89. Each mixed leaf and its complement sum to 82,677 + 112.')


def variation(L,m,step=1):
    g=gcd(m,step)
    if g>1:
        return 1-F(min(L,m//g),m)
    r=L%m
    return F(r*(m-r),L*m)


def windows():
    head(42,'The same prime index gives two different errors',
         'At p = 257 each dot compares one window with uniform counts on its own residue axis.',
         'Legendre errors on q remain below 0.001. The Mersenne progression on modulus 2 to the q minus one changes near q = 119.5.')
    p=257
    L=p*p-p
    K=(isqrt(mersenne(p))-1)//(2*p)
    qs=[q for q in range(2,p) if all(q%i for i in range(2,isqrt(q)+1))]
    vals={q:(variation(L,q),variation(K,mersenne(q),2*p)) for q in qs}
    require(len(qs)==54 and all(gcd(2*p,mersenne(q))==1 for q in qs))
    require(max(v[0] for v in vals.values())<F(1,1000))
    require(vals[113][1]<F(2,1000) and vals[127][1]>F(994,1000))
    X=lambda q:round(85+540*q/257,3)
    Y=lambda v:round(430-223*float(v),3)
    threshold=log2(K+1)
    dot(62,163,4,blue)
    text(75,168,'Legendre  ·  modulus q',16,blue,600)
    dot(325,163,4,gold)
    text(515,168,'Mersenne  ·  modulus 2',16,gold,600,'end')
    text(516,160,'q',12,gold,600)
    text(528,168,'− 1',16,gold,600)
    for j in range(5):
        y=Y(j/4)
        line(85,y,625,y,rule)
        text(72,y+4,f'{j/4:.2f}',13,grey,500,'end')
    line(X(threshold),199,X(threshold),437,teal,1.5,'5 4')
    text(X(threshold)-11,265,f'log₂(K + 1) ≈ {threshold:.1f}',15,teal,600,'end')
    for j in (2,50,100,150,200,250):
        center(X(j),453,j,13,grey)
    center(355,479,'Prime index q',16,navy,600)
    for q,(v,w) in vals.items():
        dot(X(q),Y(w),4.6,gold)
        dot(X(q),Y(v),2.6,blue)
    rect(652,183,306,278,pale,8)
    text(671,214,'TOTAL VARIATION',14,navy,700,sp=.45)
    for x,h in ((691,'q'),(784,'Legendre'),(895,'Mersenne')):
        center(x,249,h,14,grey,600)
    for j,q in enumerate((109,113,127,131)):
        y=284+35*j
        center(691,y,q,16,navy,700)
        for x,v,c in zip((784,895),vals[q],(blue,gold)):
            center(x,y,f'{float(v):.6f}',15,c,600)
    center(805,436,'54 prime indices below 257',15,navy,500)
    finish('All Legendre errors are below 0.001. At q = 127 the Mersenne window covers under 1% of its classes.')


def joint_ticks():
    p,a,b=29,2089,256999
    require(a*b==mersenne(p))
    head(43,'When do both factors lie in the image?',
         'For p = 29 we have 536,870,911 = 2,089 × 256,999. Write a and b for the two factors.',
         'Among products of the four nonzero image ticks modulo 31, only 1 times 15 and 15 times 1 give 15. '
         'The actual residues are 12 and 9. Both factors lie in the image only on the axes 2 and 3.')
    line(491,151,491,476,rule)
    text(43,170,'PRODUCTS OF IMAGE TICKS MODULO 31',15,navy,700,sp=.4)
    text(43,197,'At q = 5 the target is 15, since 29 mod 5 = 4.',16,grey)
    ticks=[mersenne(i) for i in range(1,5)]
    center(79,233,'×',19,grey,600)
    for i,t in enumerate(ticks):
        center(152+84*i,233,t,17,blue,700)
        center(79,276+43*i,t,17,blue,700)
    hits=[]
    for i,u in enumerate(ticks):
        for j,v in enumerate(ticks):
            z=u*v%31
            x,y=152+84*j,270+43*i
            if z==a*b%31:
                hits.append((u,v))
            rect(x-39,y-19,78,38,teal if z==15 else pale,5)
            center(x,y+6,z,18,'#FFFFFF' if z==15 else navy,700 if z==15 else 500)
    require(hits==[(1,15),(15,1)] and (a%31,b%31)==(12,9))
    rect(43,437,405,39,sand,6)
    center(245,462,'The actual pair (12, 9) falls outside this grid.',16,gold,600)
    text(518,170,'RESIDUES OF THE TWO FACTORS',15,navy,700,sp=.4)
    text(921,170,'modulo 2',16,grey,500,'end')
    text(922,162,'q',12,grey,500)
    text(933,170,'− 1',16,grey,500)
    xs=(548,643,749,885)
    for x,label in zip(xs,('q','a','b','BOTH IN IMAGE')):
        center(x,201,label,14,grey,700)
    rows=[q for q in range(2,p) if all(q%i for i in range(2,isqrt(q)+1))]
    shared=[]
    for i,q in enumerate(rows):
        m=mersenne(q)
        u,v=a%m,b%m
        image={mersenne(j) for j in range(1,q)}
        joint=u in image and v in image
        require(joint==(sorted((u,v))==[1,mersenne(p%q)]))
        y=225+i*30
        if joint:
            shared.append(m)
            rect(518,y-14,439,28,mint,4)
        for x,label in zip(xs,(q,f'{u:,}',f'{v:,}','Yes' if joint else 'No')):
            center(x,y+5,label,16,teal if joint else grey,700 if joint else 500)
    require(shared==[3,7] and (a-1)*(b-1)==prod(shared)*25552944<a*b)
    finish('Only q = 2 and 3 qualify. The product of their moduli, 3 × 7 = 21, divides (a − 1)(b − 1) = 536,611,824.')


if __name__=='__main__':
    transform()
    overshoot()
    orbit()
    windows()
    joint_ticks()
    verify()
