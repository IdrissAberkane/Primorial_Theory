"""CH15.7. Outward integer brackets for the physical renewal and trit extrema."""
from itertools import product
from fractions import Fraction as F

S = 10**18


def require(b):
    if not b:
        raise ArithmeticError("renewal certificate mismatch")


def root9(p, q):
    """Floor of S(p/q)^(9/8)."""
    l, h = 0, 4*S
    while h-l > 1:
        mid = (l+h)//2
        if mid**8 * q**9 <= p**9 * S**8:
            l = mid
        else:
            h = mid
    require(l**8*q**9 <= p**9*S**8 < (l+1)**8*q**9)
    return l


a, c, r, f = [root9(*pq) for pq in ((3,2),(3,4),(1,4),(6148,6147))]


def kernels(n, up):
    """Integer arrays of K and G scaled by S, rounded down or up."""
    g = [S]
    def div(x,d):
        return (x + (d-1 if up else 0))//d
    for j in range(1,n+1):
        m = len(g)
        k = [0]*(3*m)
        for t in range(m):
            # x=3t+1 maps by C to 4t+1,  x=3t+2 maps by A to 2t+1
            k[3*t+1] = div((c+up)*g[(4*t+1)%m],S-r-up)
            k[3*t+2] = div((a+up)*g[(2*t+1)%m],S-r-up)
        # G=(1-rho)K+rho G after shifting the second term by V.
        # Initialize from zero or a constant dominating every convex average.
        g = [max(k) if up else 0]*len(k)
        add = [(S-r-1+up)*x+(S-1)*up for x in k]
        v = [(4*i+1)%len(k) for i in range(len(k))]
        for _ in range(34):
            g = [(x+(r+up)*g[y])//S for x,y in zip(add,v)]
        yield k,g


def optimum(w,b,up):
    """TV cap b/100, three children. Mean plus b/100 times the range."""
    while len(w)>1:
        m = len(w)//3
        w = [(100*(x+y+z)+3*b*(max(x,y,z)-min(x,y,z))+299*up)//300
             for x,y,z in zip(w[:m],w[m:2*m],w[2*m:])]
    return w[0]


def tables(n=10,b=3):
    """Return rigorous [lower,upper] brackets (in units of S) at each depth."""
    out = []
    for j,((kl,gl),(kh,gh)) in enumerate(zip(kernels(n,0),kernels(n,1)),1):
        cells = []
        for lo,hi in ((kl,kh),(gl,gh)):
            x,y = optimum(lo,b,0),optimum(hi,b,1)
            require(x<=y)
            scaled = (x*f**j//S**j,(y*(f+1)**j+S**j-1)//S**j)
            require(0<=scaled[1]-scaled[0]<10**7)
            cells.append(scaled)
        out.append(cells)
    return out


def checks():
    # All actual positive odds <2049, independent of any asymptotic statement.
    entries = []
    for x in range(1,2049,2):
        u,d,h = (x+1)//2,0,0
        while u!=1:
            h+=1
            require(h<=3000)
            d += (u%4!=3)
            u = 3*u//2 if u%2==0 else ((3*u+1)//4 if u%4==1 else (u+1)//4)
        entries.append(d)
    require(a>c>0 and 0<r<S and 3*(S-r-1)>a+c+2)
    require((3*11+1)==34 and 3*((2*11-1)//3)+1==22)
    # All 6^4 permutations of the corner probabilities of the two-level tree.
    probs = [p for p in product((91,100,109),repeat=3) if len(set(p))==3]
    for k,g in list(kernels(2,0))[-1:]:
        for w in [k,g,[7*S,0,S,0,3*S,4*S,0,S,2*S]]:
            best = max(sum(p[i]*q[i][h]*w[i+3*h] for i in range(3) for h in range(3))
                       for p,*q in product(probs,repeat=4))
            require(optimum(w,3,0)*90000 <= best <= optimum(w,3,1)*90000)
    # Telescoping cost of local excesses, worked rational example.
    p = (F(1,3)-F(1,20),F(1,3),F(1,3)+F(1,20))
    require(sum(p)==1 and sum(t*x for t,x in zip(p,[0,1,3]))-F(4,3)-F(9,100)==F(3,50))
    data=tables()
    for j,(b,g) in enumerate(data,1):
        print('depth',j,'raw, smoothed per S',b,g)
    require(data[0][0][0]>1031*S//1000 and data[0][1][0]>1013*S//1000)
    require(optimum(next(kernels(1,0))[0],3,0)>1031*S//1000)
    require(data[8][1][0]>10074*S//10000 and data[9][0][0]>1039*S//1000)
    require(999196*S//10**6<data[9][1][0]<=data[9][1][1]<999197*S//10**6)
    require((f+1)**10*1000<1002*S**10)
    for lo,hi in ((0,1),):
        x=list(kernels(1,lo))[0][1]
        y=list(kernels(1,hi))[0][1]
        require([i*1000//S for i in x]==[223,1065,1625]==[i*1000//S for i in y])
    print("RenewalProtection verified",len(entries),"initial odds, maximum X depth",max(entries),
          "three exhaustive tests of",len(probs)**4,"two-level assignments, ten renewal bounds")


if __name__=="__main__":
    checks()
