"""Ordered waits, optimal reservations, and independent observations. Stdlib only."""
from itertools import product
from math import comb

def test(b):
    if not b:
        raise ArithmeticError("CH09 rank or terminal count")

def V(u):
    return 4*u-1

def hit(u):
    if u%3==2:
        return None
    return (2*u if u%3==0 else V(u))//3

def launch(u,t):
    return (4**t*(3*u-1)+1)//3

def ranked(u,j):
    t=j%2 + (u%3==2 if not j%2 else u%3!=1) + 3*(j//2)
    return t, hit(launch(u,t))

def bound(i,B):
    return sum(comb(i,h)*comb(i+(B-i-h)//3,i) for h in range(i+1) if i+h<=B)

def growth():
    T=[1,2,4]
    for _ in range(126):
        T.append(sum(T[-3:]))
    for B,x in enumerate(T):
        test(x==sum(bound(i,B) for i in range(B+1)))
    # Prefix-free cylinder test at each horizontal depth. Compare the exact
    # list of addresses to independent enumeration at charged budget <=10.
    count=0
    for u in range(3,30):
        slots=[(t,hit(launch(u,t))) for t in range(36) if hit(launch(u,t)) is not None]
        test(slots==[ranked(u,j) for j in range(24)])
        layer=[(u,0,())]
        for i in range(11):
            for B in range(11):
                test(sum(cost<=B for _,cost,_ in layer)==bound(i,B))
            test(len(layer)==len({a for a,_,_ in layer}))
            count+=len(layer)
            nxt=[]
            for a,c,w in layer:
                test(sum(w)<=c)
                for j in range(8):
                    paid=1+j%2+3*(j//2)
                    if c+paid<=10:
                        t,z=ranked(a,j)
                        test(z is not None and t<=paid)
                        nxt.append((z,c+paid,w+(t,)))
            layer=nxt
    print("PASS | 129 ranked coefficients, legal prefixes",count)

def gap_table(q):
    p=3*q
    pos={}
    u=0
    for t in range(p):
        pos[u]=t
        u=V(u)%p
    test(len(pos)==p and u==0)
    return [(pos[(3*b*pow(2,-1,p))%p]-pos[((3*b+1)*pow(4,-1,p))%p])%p
            for b in range(q)]

def observe(u,q,fixed=False):
    p=3*q
    found={}
    for t in range(p-1):
        a=hit(launch(u,t))
        if a is None:
            continue
        if fixed:
            a=launch(a,p-2-t)
        found.setdefault(a%q,(t,a))
    test(len(found)==q)
    return found

def tables():
    n=m=0
    for r in range(9):
        q=3**r
        p=3*q
        gaps=gap_table(q)
        test(sorted(gaps)==list(range(1,p,3)))
        for b,d in enumerate(gaps):
            a=pow(4,d-1,9*q)
            test((9*(2*a-1)*b-2*(a-1))%(9*q)==0)
        if r>4:
            continue
        observed=[0]*q
        for T in (p-3,p-2):
            worst=0
            for u in range(p,2*p):
                f=set()
                first={}
                for t in range(p):
                    y=hit(launch(u,t))
                    if y is None:
                        continue
                    first.setdefault(y%q,t)
                    if t<=T:
                        f.add(launch(y,T-t)%q)
                for b in range(q):
                    observed[b]=max(observed[b],first[b])
                worst=max(worst,q-len(f))
                n+=q
            test(worst==(1 if T==p-3 else 0))
        test(observed==[max(d,p-d)-1 for d in gaps])
        m+=q
    print("PASS | 9841 target gaps,",m,"worst waits and",n,"fixed slots with start and cell")

def transcripts():
    n=0
    for q,h in ((1,4),(3,5),(9,3),(27,2)):
        for fixed in (False,True):
            for u in (3,5,7,9,16):
                rows={():u}
                for _ in range(h):
                    rows={w+(b,):y for w,a in rows.items()
                          for b,(t,y) in observe(a,q,fixed).items()}
                test(set(rows)==set(product(range(q),repeat=h)))
                test(len(set(rows.values()))==q**h)
                n+=len(rows)
    print("PASS | complete joint transcripts and distinct integers",n)

if __name__=="__main__":
    growth()
    tables()
    transcripts()
