"""Independent finite checks for Chapters 18 and 19. All comparisons are exact."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, gcd, isqrt, prod


def require(test):
    if not test:
        raise ArithmeticError('Integrated volume comparison failed')


def greedy():
    # CH18 (6a). Index every candidate edit U by its bit string. Count
    # disagreements and beginnings of runs independently of the prefix walk.
    tests = 0
    for b in range(1,9):
        rows = list(product((0,1), repeat=b))
        prices = [sum(x>y for x,y in zip(u,(0,)+u)) for u in rows]
        for j,r in enumerate(rows):
            costs = [bin(j^k).count('1') for k in range(len(rows))]
            for a,d in ((0,1),(1,3),(1,2),(1,1),(3,2),(2,1),(7,3),(5,1),(9,1)):
                target = min(a*k+d*c for k,c in zip(prices,costs))
                p = score = 0
                for bit in r:
                    y = min(a,max(0,p+d*(2*bit-1)))
                    score += bit*(y-p)
                    p = y
                require(score==target)
                tests += 1
    return tests


def threshold(hist):
    # CH18 (30a). Positive ticks t, mass through t excluding zero,
    # mass from t to the last tick, and original total.
    m = sum(hist.values())
    A,B = 0,m-hist[0]
    safe = m
    for t in sorted(x for x in hist if x and hist[x]):
        A += hist[t]
        safe = min(safe,m-A/t,m-B/(1-t))
        B -= hist[t]
    return safe


def deletions():
    # All tick masses 0..3 at Q <= 5, plus binary masses at Q=6.
    # After each possible deletion vector, compute sector discrepancy by
    # the full prefix range before and after each jump, including ties.
    cases = cuts = 0
    for q in range(2,7):
        cap = 3 if q<6 else 1
        for row in product(range(cap+1),repeat=q):
            if not any(row[1:]):
                continue
            safe = threshold({F(i,q):v for i,v in enumerate(row)})
            failed = set()
            for left in product(*(range(v+1) for v in row)):
                m = sum(left)
                if m==0:
                    continue
                total = low = high = 0
                for j,v in enumerate(left):
                    low = min(low,total-j*m)
                    total += q*v
                    high = max(high,total-j*m)
                if high-low > q*left[0]:
                    failed.add(sum(row)-m)
                cuts += 1
            require(failed == {j for j in range(sum(row)) if j>safe})
            cases += 1
    for n,expected in [(100,(F(55,2),F(51,2))),(100000,(F(230923,3),F(230860,3)))]:
        for strict in (0,1):
            hist = Counter()
            for q in range(3,isqrt(2*n-strict-1)+1,2):
                if any(q%p==0 for p in range(3,isqrt(q)+1,2)):
                    continue
                start = max(n,q*q+strict)
                for i in range(q):
                    hist[F(i,q)] += (2*n-1-i)//q - (start-1-i)//q
            require(threshold(hist)==expected[strict])
    return cases,cuts


def distinct():
    # CH18 (38a). Every sign row up to an independent overall sign.
    # Compare sums before division by the number of ordered distinct tuples.
    tests = 0
    for b in range(2,6):
        alphabet = [(1,)+r for r in product((-1,1),repeat=b-1)]
        for k in range(1,min(b,4 if b<5 else 3)+1):
            points = list(permutations(range(b),k))
            den = (b-k+1)*(b-1)
            for rows in combinations_with_replacement(alphabet,k):
                s = sum(prod(r[x] for r,x in zip(rows,a)) for a in points)
                h = max(abs(sum(r)) for r in rows)
                require(den*b*b*s*s<=len(points)**2*(den*h*h+(k-1)*(b*b-h*h)))
                tests += 1
    return tests


def partners():
    # CH18 (40a). Enumerate directed regular loop-free masks by rows.
    # Track multiplicities and the minimum number of opposite-sign edges.
    tests = 0
    for m in range(1,4):
        b = 2*m
        for d in range(1,b):
            stats = {(0,)*b:(1,0)}
            for i in range(b):
                out = {}
                for col in combinations([x for x in range(b) if x!=i],d):
                    loss = sum((x<m)!=(i<m) for x in col)
                    for key,(count,score) in stats.items():
                        k = tuple(v+(j in col) for j,v in enumerate(key))
                        if max(k)>d:
                            continue
                        n,old = out.get(k,(0,b*b))
                        out[k] = (n+count,min(old,score+loss))
                stats = out
            count,score = stats[(d,)*b]
            require(count>0 and score==b*max(0,d-m+1))
            tests += count
    return tests


def digits():
    # CH18 (54a). Every nontrivial ternary character up to four digits,
    # every run length and every starting point on the periodic clock.
    tests = 0
    for a in range(1,5):
        h = 3**a
        for coef in product(range(3),repeat=a):
            if not any(coef):
                continue
            step = 3**next(i for i,v in enumerate(coef) if v)
            phase = [sum(v*(x//(3**i)) for i,v in enumerate(coef))%3 for x in range(h)]
            levels = [[0,0,0] for _ in range(h)]
            for length in range(1,h+1):
                best = certified = 0
                for j,u in enumerate(levels):
                    u[phase[(j+length-1)%h]] += 1
                    # Norm in the third roots of unity.
                    size = sum(t*t for t in u)-u[0]*u[1]-u[1]*u[2]-u[2]*u[0]
                    best = max(best,size)
                    if j%step==0 or (j+length)%step==0:
                        certified = max(certified,size)
                require(certified==best)
                tests += 1
    return tests


def triple_packing():
    # CH19 (6a). All feasible assignments of integer packet counts on
    # the specified six points. Sort the four loads by the S4 symmetry.
    points = [0,5,6,7,10,14]
    blocks = [t for t in combinations(points,3) if t[0]+t[2]==2*t[1]]
    incidence = [tuple(i for i,t in enumerate(blocks) if x in t) for x in points]
    require(sorted(incidence)==list(combinations(range(4),2)))
    tests = 0
    for c in range(21):
        best = 0
        for a in combinations_with_replacement(range(c+1),4):
            if all(a[i]+a[j]<=c for i,j in incidence):
                best = max(best,3*sum(a))
            tests += 1
        require(best==3*(2*c-c%2))
    return tests


def short_sides():
    # CH19 (20a). An arbitrary permutation allows any subset as a
    # nonempty tail. Include complete turns, empty tails, and clipped sides.
    tests = 0
    for q,depth in [(3,5),(9,2)]:
        tails = [v for k in range(q) for v in combinations(range(q),k)]
        for order in range(1,depth+1):
            # Up to permuting the axes, the sum law is determined by their tails.
            for sides in combinations_with_replacement(tails,order):
                row = [1]+[0]*(q-1)
                for i,v in enumerate(sides):
                    turns = 1 if not v or i%2 else 0
                    base = turns*sum(row)
                    row = [base+sum(row[(x-j)%q] for j in v) for x in range(q)]
                small = [min(len(v),q-len(v)) for v in sides]
                odd = sum(2*len(v)>q for v in sides)%2
                L = max(small)
                bound = prod(small)
                if odd:
                    bound = (bound//L)*(q-L)
                residual = sum(row)-q*min(row)
                require(residual<=bound and (q!=3 or residual<=2))
                tests += 1
    return tests


def trimming():
    # CH19 (32a). Fix the retained total n. When q divides n, the
    # ideal retained count n/q is integral, so an integer test can attain
    # the optimum of the fractional problem. Scale TV by q*n.
    tests = 0
    for q in range(2,6):
        for row in combinations_with_replacement(range(7),q):
            best = {}
            for keep in product(*(range(v+1) for v in row)):
                n = sum(keep)
                if n>0 and n%q==0:
                    val = sum(max(n-q*x,0) for x in keep)
                    best[n] = min(best.get(n,val),val)
            for n,val in best.items():
                require(val==sum(max(n-q*x,0) for x in row))
                tests += 1
    return tests


def periods():
    # CH19 (34a). Every binary pattern of length at most seven.
    # Work in units of 1/d to clear the original mean.
    tests = 0
    for d in range(1,8):
        for row in product((0,1),repeat=d):
            m = sum(row)
            p = [sum(row[:j])*d-j*m for j in range(1,d+1)]
            for q in range(2,17):
                delta = gcd(d,q)
                period = q//delta
                drift = [sum(p[j::delta]) for j in range(delta)]
                equal = len({sum(row[j::delta]) for j in range(delta)})==1
                require(equal==(len(set(drift))==1))
                history = [[0]*q]
                for L in range(1,2*period+2):
                    a,r = divmod(L,period)
                    nextrow = history[-1][:]
                    for j,v in enumerate(p):
                        nextrow[((L-1)*d+j)%q] += v
                    if a:
                        require(nextrow==[x+a*drift[t%delta] for t,x in enumerate(history[r])])
                        tests += 1
                    history.append(nextrow)
    return tests


def pooled():
    # CH19 (44a). Decode each binary class by trying both extra bits.
    # The leaf key uses the literal word, so the two equal leaves in a
    # class of exact cost m are counted once.
    def decode(m,y):
        w = ''
        while m>0:
            if y%2==0:
                w,m,y = 'A'+w,m-1,3*y//2
            elif y%4==1:
                w,m,y = 'C'+w,m-2,(3*y+1)//4
            else:
                w,m,y = 'V'+w,m-2,(y+1)//4
        return w

    tests = gains = 0
    for m in range(1,11):
        cells = [{decode(m,y),decode(m,y+2**m)} for y in range(2**m)]
        f = m//2
        for g in range(1,19):
            costs = [0]*(g+1)
            totals = []
            for ws in cells:
                fees = []
                for t in range(g+1):
                    fees.append(sum(comb(m+g-w.count('A')-w.count('C'),t-w.count('C'))
                                    for w in ws if t>=w.count('C')))
                if totals:
                    costs = list(map(min,costs,fees))
                else:
                    costs = fees
                totals.append(sum(fees))
            b = [sum(comb(g+c,j) for j in range(g-c+1)) for c in range(f+1)]
            require(all(v*v>=u*w for u,v,w in zip(b,b[1:],b[2:])))
            require(min(totals)==min(b[0],b[-1])>=sum(costs))
            if (m,g)==(3,4):
                require((min(totals),sum(costs))==(16,11))
            tests += 1
            gains += min(totals)>sum(costs)
    return tests,gains


if __name__ == '__main__':
    print('CH18 A,D |', greedy(), 'walks, %d histograms, %d cuts and four windows.' % deletions())
    print('CH18 E,G |', distinct(), 'products,', partners(), 'pair masks,', digits(), 'digit runs.')
    print('CH19 A,C,D |', triple_packing(), 'allocations,', short_sides(), 'boxes,', trimming(), 'trims.')
    print('CH19 E,F |', periods(), 'folds, %d pooled capacities with %d strict gains.' % pooled())
