"""Independent exact tests for CH15 (9)–(16), with rational phase laws."""
from fractions import Fraction as F
from itertools import product
from math import comb

def require(test):
    if not test:
        raise ArithmeticError('inverse clock check failed')

def parse(bits):
    i = j = 0
    while i < len(bits):
        if not bits[i]:
            i += 1
            j += 1
        elif i+1 == len(bits):
            break
        else:
            j += 1 - bits[i+1]
            i += 2
    return j

def words():
    count = 0
    for m in range(13):
        b = [0]*(m+1)
        for word in product((0,1),repeat=m):
            j = parse(word)
            count += 1
            require(j == word.count(0))
            b[j] += 1
        require(b == [comb(m,k) for k in range(m+1)])
        if m == 6:
            require(F(sum(b[:3]),64)==F(11,32))
            require(F(sum((3-i)*b[i] for i in range(3)),64)==F(15,32))
    return count

def inverse_v(y,m):
    return ((y-1)*pow(4,-1,m))%m

def ordinary_weights(p):
    # p is an array of numerators. Return numerators rescaled by 4^m - 1.
    m = len(p)
    M = 4**m-1
    z = [None]*m
    v = 0
    n = 0
    for _ in range(m):
        n = 4*n + 3*p[v]
        v = (4*v+1)%m
    z[0] = n
    for _ in range(m):
        u = inverse_v(v,m)
        n = 3*M*p[u]+z[v]
        require(n%4==0)
        if z[u] is not None:
            require(n == 4*z[u])
        z[u] = n//4
        v = u
    require(sum(z)==M*sum(p))
    return z

def branch(z):
    m = 3*len(z)
    a = [0]*m
    for j,c in enumerate(z):
        a[(3*j+1)*pow(2,-1,m)%m] += 2*c
        a[(3*j+1)*pow(4,-1,m)%m] += c
    return a

def embed(p):
    return branch(ordinary_weights(p))

def direct(p):
    # Direct geometric weighting over a whole period of 2 modulo 3^r.
    m = len(p)
    q = 3*m
    S = [0]*q
    for i,c in enumerate(p):
        t = 3*i+1
        for g in range(1,2*m+1):
            t = t*pow(2,-1,q)%q
            S[t] += (1<<(2*m-g))*c
        require(t == 3*i+1)
    return S

def rank(a):
    rows = [list(map(F,row)) for row in a]
    k = 0
    for j in range(len(rows[0])):
        idx = next((i for i in range(k,len(rows)) if rows[i][j]),None)
        if idx is None:
            continue
        rows[k],rows[idx] = rows[idx],rows[k]
        for i in range(k+1,len(rows)):
            if rows[i][j]:
                q = rows[i][j] / rows[k][j]
                rows[i] = [x-q*y for x,y in zip(rows[i],rows[k])]
        k += 1
    return k

def ranks():
    nr = 0
    for r in range(1,5):
        m = 3**r
        cols = [[int(i==j) for j in range(m)] for i in range(m)]
        for t in range(r+1):
            require(rank(cols)==3**(r-t))
            nr += 1
            if t==r:
                require(len(set(tuple(a) for a in cols))==1)
                break
            def coarse(c):
                return [sum(c[i::m//3]) for i in range(m//3)]
            dcols = []
            for v in cols:
                a = coarse(v)
                d = direct(a)
                require(3*sum(d)==sum(embed(a)) and [3*x for x in d]==embed(a))
                dcols.append(d)
            cols = dcols
    return nr

def norm(p):
    return sum(map(abs,p))

def lower_bound():
    c = 0
    for i,j in product(range(-7,8),repeat=2):
        a=[i,j,-i-j]
        require(5*norm(direct(a))>=3*norm(a)*(4**3-1))
        c += 1
    a=[4,1,-5]
    require(5*norm(direct(a))==3*norm(a)*(4**3-1))
    return c

def energy(p):
    return F(len(p)*sum(x*x for x in p),sum(p)**2)

def clocks():
    p = [1]
    values = []
    for r in range(8):
        m = 3**r
        o = ordinary_weights(p)
        n = branch(o)
        E, H = energy(p), energy(o)
        require(E>=1 and energy(n)*3==5*H and max(p)*m <= 2**r*sum(p))
        if r==1:
            require([F(x,sum(p)) for x in p]==[0,F(1,3),F(2,3)])
            require([F(x,sum(o)) for x in o]==[F(a,21) for a in [2,8,11]])
        # Directly apply one ordinary step and test physical-clock invariance.
        test = [0]*m
        for y,w in enumerate(o):
            for d,z in ((2,2),(4,1)):
                test[(3*y+1)*pow(d,-1,m)%m] += z*w
            test[inverse_v(y,m)] += w
        require(test==[4*x for x in o])
        if r:
            require([sum(p[i::m//3]) for i in range(m//3)]==
                    [x*(sum(p)//sum(prev)) for x in prev])
        require(m*m * sum(x**3 for x in p)*7**r >= sum(p)**3*9**r)
        if r<=4:
            v = list(range(m))
            val = 0
            for _ in range(m):
                v = [inverse_v(x,m) for x in v]
                val = val*4+sum(x*p[y] for x,y in zip(p,v))
            require(energy(n)==E+F(2*m*val,(4**m-1)*sum(p)**2))
        if r<=5:
            require(energy(n)-E >= F(1,4**(1+E.numerator//E.denominator)))
        values.append((E,H))
        prev,p = p,n
    require(values[0]==(F(1),F(1)) and values[1]==(F(5,3),F(9,7)) and values[2][0]==F(15,7))
    return values

if __name__=='__main__':
    count = words()
    n = ranks()
    diffs = lower_bound()
    values = clocks()
    print('CH15 inverse verified',count,'codes,',n,'matrix ranks,',diffs,'signed contrasts and',len(values),'stationary resolutions.')
    print('Stationary mean squares',[(round(float(a),6),round(float(b),6)) for a,b in values])
