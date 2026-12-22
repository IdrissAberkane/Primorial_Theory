"""Exact cut and an attaining histogram for the two mirror allowances."""
from collections import deque
from itertools import accumulate, combinations


def prices(w):
    """Return q times each of the two prices in count units."""
    q = len(w)
    return (sum(abs(a-b) for a,b in combinations(w,2)),
            (q//2)*sum(max(a-w[(2*t-i) % q],0)
                       for t in (-2,2) for i,a in enumerate(w)))


def cut(w):
    """For an odd q >= 5 and integer histogram w, return (q times optimum, A part)."""
    q = len(w)
    assert q >= 5 and q%2 and all(isinstance(a,int) and a>=0 for a in w)
    # Node i,h is on the source side when threshold h is met in the A part.
    src, dst = 0,1
    base = list(accumulate(w,initial=1))
    edges = [[] for _ in range(base[-1]+1)]
    inf = 1+q*sum(w)  # all-A cuts cost at most (q-1) times total mass

    def link(i,j,c,d):
        edges[i].append([j,c,len(edges[j])])
        edges[j].append([i,d,len(edges[i])-1])

    for x,n in enumerate(w):
        for h in range(2,n+1):
            link(base[x]+h,base[x]+h-1,inf,0)
    for x,y in combinations(range(q),2):
        a,b = w[x],w[y]
        for h in range(1,max(a,b)+1):
            link(base[x]+h if h<=a else dst,base[y]+h if h<=b else dst,1,1)
        if (x+y)%q in (4%q,(-4)%q):
            for h in range(1,max(a,b)+1):
                link(base[x]+1+a-h if h<=a else src,
                     base[y]+1+b-h if h<=b else src,q//2,q//2)

    # Integral blocking flows. A positive residual path would augment the flow.
    flow = 0
    while True:
        level = [-1]*len(edges)
        level[src] = 0
        todo = deque([src])
        while todo:
            i = todo.popleft()
            for j,c,_ in edges[i]:
                if c and level[j]<0:
                    level[j]=level[i]+1
                    todo.append(j)
        if level[dst]<0:
            break
        pos = [0]*len(edges)

        def send(i,amount):
            if i==dst:
                return amount
            while pos[i]<len(edges[i]):
                edge = edges[i][pos[i]]
                j,c,rev = edge
                if c and level[j]==level[i]+1:
                    sent = send(j,min(c,amount))
                    if sent:
                        edge[1] -= sent
                        edges[j][rev][1] += sent
                        return sent
                pos[i] += 1
            return 0

        while sent := send(src,inf):
            flow += sent

    u = [sum(level[base[x]+h]>=0 for h in range(1,n+1)) for x,n in enumerate(w)]
    v = [a-b for a,b in zip(w,u)]
    assert prices(u)[0]+prices(v)[1]==flow
    return flow,u


def brute(w):
    # Directly exchange each tick with its reflected partner. The two
    # readings below use no level graph or path adjacency test.
    from itertools import product
    q = len(w)

    def loss(a,t):
        return sum(abs(a[i]-a[(2*t-i) % q]) for i in range(q))//2

    best = None
    ways = 0
    for u in product(*(range(1+n) for n in w)):
        v = [a-b for a,b in zip(w,u)]
        a = sum(loss(u,t) for t in range(q))
        b = q//2*(loss(v,-2)+loss(v,2))
        if best is None or a+b<best:
            best = a+b
        ways += 1
    return best,ways


if __name__ == '__main__':
    from itertools import product
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    rows = trials = 0
    for q,r in [(5,4),(7,3),(9,2)]:
        for w in product(range(r),repeat=q):
            optimum,u = cut(w)
            expected,n = brute(w)
            assert optimum==expected
            assert abs(q*(w[1]+w[-1])-2*sum(w))<=optimum<=min(prices(w))
            rows += 1
            trials += n
    print('PASS',rows,'histograms and',trials,'whole-vote assignments')

    centres = [x for x in range(19,17**2)
               if all((x*x-1)%q for q in (2,3,5,7,13))]
    failures = [x for x in centres if (x*x-1)%11==0]
    assert failures==[210,252]

    def count(sites):
        return [sum(x%17==i for x in sites) for i in range(17)]

    w = count(centres)
    assert w==[1,0,2,0,1,1,2,1,1,1,2,1,0,1,2,1,0]
    assert prices(w)==(104,88)
    assert prices(count(set(centres)-set(failures)))==(82,56)
    assert prices(count(failures))==(30,32)
    u = count([6,10,14])
    assert prices(u)[0]==42
    assert prices([a-b for a,b in zip(w,u)])[1]==40
    assert brute(w)==(82,41472) and cut(w)[0]==82
    assert [(2*sum(w)+c)//17 for c in (88,86,82)]==[7,7,6]
    print('PASS the two branches at eleven and all 41472 assignments at seventeen')

def label_orders():
    """Compare every unsplit order by subsets. Test all splits at 19 and selected larger paths."""
    from math import gcd,isqrt,prod
    from itertools import permutations

    def compare(p,order,expected,pairs,unsplit):
        primes=[q for q in range(5,p+1) if all(q%z for z in range(2,isqrt(q)+1))]
        assert sorted(order)==primes
        centres=[y for y in range(p+2,p*p) if y%6==0]
        dp={1:len(centres)}
        offers={}
        for i in range(len(primes)):
            for menu in combinations(primes,i):
                old=prod(menu)
                pop=[y for y in centres if gcd(y*y-1,old)==1]
                for q in primes:
                    if q in menu: continue
                    w=[0]*q
                    for y in pop: w[y%q]+=1
                    a,b=prices(w)
                    offers[old,q]=(w,a,b)
                    dp[old*q]=max(dp.get(old*q,0),((q-2)*dp[old]-min(a,b)+q-1)//q)
        assert dp[prod(primes)]==unsplit
        assert sum(gcd(y*y-1,prod(primes))==1 for y in centres)==pairs
        table={}
        def run(path):
            previous=1
            floor=len(centres)
            rows=[]
            for q in path:
                key=previous,q
                w,a,b=offers[key]
                if key not in table: table[key]=cut(w)[0]
                d=table[key]
                assert abs(q*(w[1]+w[-1])-2*sum(w))<=d<=min(a,b)
                floor=max(0,((q-2)*floor-d+q-1)//q)
                rows.append((sum(w),a,b,d,floor))
                previous*=q
            return rows

        witness=run(order)
        assert [x[-1] for x in witness]==expected
        if p==19:
            assert witness==[(57,0,0,0,51),(51,84,72,66,42),(46,96,84,78,30),
                             (41,22,27,21,19),(31,52,35,33,13),(27,10,6,6,7)]
            w=offers[19,17][0]
            u=[int(i not in (1,6,11)) for i in range(17)]
            assert prices(u)[0]==42 and prices([x-y for x,y in zip(w,u)])[1]==24
            assert max(run(v)[-1][-1] for v in permutations(primes))==7
        print('PASS',p,'unsplit maximum',unsplit,'labelled path',expected,'actual',pairs)

    compare(19,[19,17,13,7,11,5],[51,42,30,19,13,7],17,6)
    compare(23,[23,17,13,11,19,5,7],[72,60,47,37,27,16,9],21,9)
    compare(41,[41,37,19,23,29,31,11,13,7,17,5],[251,231,202,178,153,128,100,82,55,44,24],47,23)


if __name__=='__main__':
    label_orders()
