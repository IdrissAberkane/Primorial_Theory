"""Finite exact-V thermodynamics. All comparisons use integer enclosures."""
from fractions import Fraction as F
from math import isqrt

S = 2**112
POWER = S**8
MAXIMA = (0,1,5,9,12,21,31,34,40,46,53,57,64,70)
TOTALS = (1,2,6,18,41,130,399,1186,3591,10684,32132,96907,290511,869805)


def check(test):
    if not test:
        raise ArithmeticError('Muhammad comparison failed')


def atoms(v):
    """Odd coordinate, depth. Every row arises by appending V then forced Xs."""
    if v == 0:
        yield 1, 0
        return
    for x, k in atoms(v-1):
        y = 4*x+1
        while True:
            check(k <= MAXIMA[v])
            yield y, k
            if y % 3 == 0:
                break
            y = ((2 if y%3 == 2 else 4)*y-1)//3
            k += 1


def row(v):
    counts = [0]*(MAXIMA[v]+1)
    lo = [0]*len(counts)
    for x,k in atoms(v):
        counts[k] += 1
        z9 = (3*x+1)**9
        q = isqrt(isqrt(isqrt(POWER//z9)))
        check(q > 0 and q**8*z9 <= POWER < (q+1)**8*z9)
        lo[k] += q
    check(sum(counts)==TOTALS[v] and all(counts))
    return counts, lo, [n+a for n,a in zip(counts, lo)]


def tails(rows):
    stats = []
    negs = {}
    for v in range(1,len(rows)):
        a,b = rows[v-1][0],rows[v][0]
        D = [0]*(len(a)+len(b)-1)
        for i in range(len(b)-1,0,-1):
            for j in range(len(a)):
                D[i+j] += b[i]*a[j]
                if i < len(a):
                    D[i+j] -= a[i]*b[j]
            if i < len(a):
                for j in range(len(a),len(b)):
                    D[i+j] -= a[i]*b[j]
            p = D[:]
            r = 0
            while min(p)<0:
                check(r < 94 and v==7)
                p = [a+b for a,b in zip([0]+p,p+[0])]
                r += 1
            if r:
                negs[i] = r
            check(max(p)>0)
            stats.append(len(p))
    check(negs == {21:3,22:15,23:21,24:66,25:94,26:91,27:68,28:47,29:13})
    return len(stats),sum(stats),len(negs)


def determinant(a,b):
    _,al,au=a
    _,bl,bu=b
    lo=[0]*(len(al)+len(bl)-1)
    hi=lo[:]
    for i,x in enumerate(al):
        for j,y in enumerate(bl):
            c=(j-i)*x*y
            d=(j-i)*au[i]*bu[j]
            lo[i+j]+=min(c,d)
            hi[i+j]+=max(c,d)
    return lo,hi


def evalp(p,t):
    """Polynomial times the denominator of t raised to its degree."""
    x,y=t.numerator,t.denominator
    e=0
    d=1
    for u in reversed(p):
        e=e*x+u*d
        d*=y
    return e


def interval_mean(a,t,tail=None):
    _,lo,hi=a
    def numerator(p):
        return evalp([v*(i if tail is None else int(i>=tail)) for i,v in enumerate(p)],t)
    return F(numerator(lo),evalp(hi,t)),F(numerator(hi),evalp(lo,t))


def response(rows):
    pairs=terms=0
    d={}
    for b in range(1,len(rows)):
        for a in range(b):
            pairs+=1
            lo,hi=determinant(rows[a],rows[b])
            check(lo[0]==hi[0]==0)
            for i in range(1,len(lo)):
                if i==1 and b==a+1 and b%3==2:
                    # No new one-X birth. The old one-X endpoints and root
                    # are multiplied by the same physical V factor.
                    check(lo[i] <= 0 <= hi[i])
                    lo[i]=hi[i]=0
                elif (a,b)==(6,7) and 45<=i<=54:
                    check(hi[i]<0)
                else:
                    check(lo[i]>0)
                terms+=1
            d[a,b]=lo,hi
    lo,hi=d[6,7]
    check(len(lo)==66)
    check(all(lo[i]+3*d[5,8][0][i]>0 for i in range(45,55)))
    for n,sign in ((1312,1),(1313,-1),(1481,-1),(1482,1)):
        check(sign*evalp((lo if sign>0 else hi),F(n,1000))>0)
    for v,t,j,n in ((6,F(7,5),None,26714927),(7,F(7,5),None,26390280),
                   (6,F(1),27,19692),(7,F(1),27,18898)):
        bot,top=interval_mean(rows[v],t,j)
        check(n < bot*10**6 <= top*10**6 < n+1)
    return pairs,terms


if __name__ == '__main__':
    rows=[row(v) for v in range(14)]
    print('PASS | exact-V endpoints and physical eighth roots',sum(TOTALS))
    print('PASS | tail comparisons, cleared coefficients and corrected rows',*tails(rows))
    print('PASS | physical pairs and positive-degree coefficient signs',*response(rows))
