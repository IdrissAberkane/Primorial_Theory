"""Sharp bounded phase covers, quotient transfer and horizontal flight counts."""
from itertools import product
from math import comb
from ch09_roll import census


def check(ok):
    if not ok:
        raise ArithmeticError("CH09 wheel or flight calculation")


def walk(x, word):
    for op in word:
        if op == 'V':
            x = 4*x+1
        elif op == 'A' and x%3 == 2:
            x = (2*x-1)//3
        elif op == 'C' and x%3 == 1:
            x = (4*x-1)//3
        else:
            return None
    return x


def wheel(data, v, q):
    representatives = {}
    for x in sorted(data):
        if data[x][0] <= v:
            representatives.setdefault(x%q, x)
    return representatives


def covers(data):
    for q, expected in [(27,[0,0,0,0,149,149,149,149,53]), (81,[0]*6+[647,647,453])]:
        for v,h in enumerate(expected):
            z = wheel(data,v,q)
            check((max(z.values()) if len(z) == q else 0) == h)
    for v in range(4,8):
        check([x for x in range(1,54,2) if data[x][0]>v] == [27,31,41,47])
    check(55 not in data and walk(31,'VAA')==55)
    check([data[x][1] for x in (47,31,41,27)]==[37,38,39,40])
    check(len({x%729 for x in data if x>1})==729)
    check(len({x%729 for x in data if data[x][0]==8})==725)
    check(len({x%243 for x in data if data[x][0]==8})==243)
    w=wheel(data,6,81)
    for b,x in [(10,91),(40,283),(71,395),(80,161)]:
        check(x%81 == b)
        w[b]=x
    check(max(w.values())==513 and max(len(data[x][3]) for x in w.values())==42)
    check(max(data[x][0] for x in w.values())==8 and {31,41,27}.isdisjoint(w.values()))
    check(walk(121,'C')==161 and walk(121,'V')==485 and walk(121,'VA')==323)
    check([walk(y,'AAAA') for y in [161,323,485,647]]==[31,63,95,127])
    print("PASS | 27 and 81 phases, the 42-letter certificate, 725 exact versus 729 cumulative")


def layers(data):
    words = calls = 0
    for k in range(1,6):
        q=3**k
        for t in range(4):
            prices=[]
            for w in product('ACV',repeat=k+t):
                if w.count('V')!=t:
                    continue
                e=k+w.count('C')+2*t
                choices=[(x,walk(x,w)) for x in range(1,2*q,2)]
                (x,y),=[p for p in choices if p[1] is not None]
                check(0<y<2**(e+1) and y%2==1)
                for n in [0,1,2,7]:
                    a=x+2*q*n
                    b=y+2**(e+1)*n
                    check(walk(a,w)==b)
                    if b in data:
                        check(a in data and data[b][0]==data[a][0]+t)
                    if a in data and data[a][0]+t<=8:
                        check(b in data and data[b][0]==data[a][0]+t)
                    calls+=1
                if k==3:
                    prices.append(data[x][0]+t)
                words+=1
            if k==3:
                check(max(prices)==8+t and len(prices)==comb(t+3,3)*8)
    check(walk(47,'ACA')==27 and walk(101,'ACA')==59)
    for x in (47,101):
        check(walk(x,'A')==31+(x-47)*2//3)
    print("PASS |",words,"prescribed words,",calls,"layer transports, sharp prices at three Xs")


def flight(data):
    cases=[(1,3,'VCCC',257),(2,6,'VCCCAVCC',1217),(3,9,'VCCCAVCCACVA',2883),
           (2,10,'VCCCAVCCACCC',1921),(3,13,'VCCCAVCCACCCCAVC',9105),
           (3,13,'VCCCAVCCACCCVAAC',4553)]
    for v,k,w,y in cases:
        check(w.count('V')==v and len(w)==k+v and walk(27,w)==y and w[-1]!='V')
    check(data[27][:3]==(8,40,3077))
    print("PASS | six extensions from 27 at exact V counts")


def price():
    # Coordinates are u=(x+1)//2. X costs 32/43 and V costs 1/2.
    f=[10**7]
    for i in range(32):
        if i<10:
            f=f*3
        n=len(f)
        m=n//3
        top=list(map(max,f[:m],f[m:2*m],f[2*m:]))
        g=[f[(4*u-1)%n]//2 for u in range(n)]
        for a in range(m):
            g[3*a]+=32*top[2*a%m]//43
            g[3*a+1]+=32*top[(4*a+1)%m]//43
        f=g
    check((n,min(f),max(f),f[1])==(59049,4541892,15752800,14951865))
    # Lift each representative directly. This checks all ten-trit local tests.
    slack=[]
    for a in range(3*n):
        y=0 if a%3==2 else f[((2*a)//3 if a%3==0 else (4*a-1)//3)%n]
        slack.append(86*f[a%n]-43*f[(4*a-1)%n]-64*y)
    check(min(slack)==212764 and max(f)<4*min(f))
    check(2**4*43**5*10**4<29**4*32**5)
    # Absorb the common relative slack into the two letter weights.
    P = 86*max(f)
    D = P-min(slack)
    check(32*P < 43*D and P < 2*D)
    check(2**500*43**629*10**500*D**1129 < 29**500*32**629*P**1129)
    check(2**1000*43**1259*67409**1000*D**2259 < 195520**1000*32**1259*P**2259)
    print("PASS | short-flight cutoffs 629/500 and 1259/1000")
    print("PASS |",len(slack),"upper inequalities on trit lifts, minimum slack",min(slack))


if __name__=='__main__':
    d=census()
    covers(d)
    layers(d)
    flight(d)
    price()
