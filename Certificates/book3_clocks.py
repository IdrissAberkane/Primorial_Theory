"""CH09.THM005, THM017. Count actual V costs on finite clocks."""
from itertools import product


def require(cond):
    if not cond:
        raise ArithmeticError('Phase-clock mismatch')


def suffixes(m):
    """Work outwards from the endpoint. Stop on the first bit crossing."""
    if m <= 0:
        yield ''
        return
    for letter,bits in zip('ACV',(1,2,2)):
        for pre in suffixes(m-bits):
            yield pre+letter


def apply(u,w):
    for c in w:
        if c=='V':
            u=4*u-1
        else:
            u,r=divmod(2*u if c=='A' else 4*u-1,3)
            if r:
                return None
    return u


def joint(m,q):
    N = 3**m*q
    # Keep every compatible stopping leaf, including nonminimal completions.
    # An additional input multiple of N changes no requested output digit.
    costs = {}
    u = 0
    leaves = list(suffixes(m))
    for t in range(N):
        for w in leaves:
            y = apply(u,w)
            if y is None:
                continue
            cell = (y % 2**m,y % q)
            a = costs.setdefault(cell,{})
            a[t] = min(a.get(t,m+1),w.count('V'))
        u=(4*u-1)%N
    require(u==0 and len(costs)==q*2**m)
    # From tick t, launch now or wait a tick and use the minimum from t+1.
    # Scanning a second lap accounts for wrap-around.
    worst = [0]*N
    for a in costs.values():
        best=N+m
        for t in range(2*N-1,-1,-1):
            best=min(a.get(t%N,N+m),1+best)
            if t<N:
                worst[t]=max(worst[t],best)
    require(max(worst)==N-1)
    if q>=3:
        require(all(worst[t]==(q-1)*3**m+(-t)%3**m for t in range(N)))
    return N * len(costs)


def matching(q):
    """Every unordered pair determines one C start. Test both launch orders."""
    n = 9*q
    h = (q-1)//2
    table = [pow(64,i,n) for i in range(q)]
    first = {}
    tested = 0
    for j in range(q):
        for i in range(j+1):
            Z=5*pow(4*(table[i]+table[j]),-1,n)%n
            require(Z%9==4)
            first.setdefault(Z,j)
            for a,b in ((i,j),(j,i)):
                x=(Z*table[a]%n-1)//3
                y=(Z*table[b]%n-1)//3
                c=(4*x-1)//3
                t=(2*(4*y+1)-1)//3
                require((3*t+1-pow(4,h+1,3*q)*(3*c+1))%(3*q)==0)
                require(max(3*a+h,3*b+1+h-1)==3*j+h)
                tested+=1
        if len(first)==q:
            break
    require(len(first)==q and all(z%9==4 for z in first))
    require((j+1)*(j+2)//2 >= q and max(first.values())==j)
    return h+3*j,tested


if __name__=='__main__':
    cells = sum(joint(m,q) for m,q in product(range(6),(1,3,9)))
    prices,tests=zip(*(matching(3**r) for r in range(1,11)))
    require(prices[:6]==(4,16,43,100,229,580))
    print('PASS | joint start/target pairs',cells,'two orientations',sum(tests),'C-start worst prices',prices)
