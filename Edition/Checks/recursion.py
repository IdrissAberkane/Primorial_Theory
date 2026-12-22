"""Exact record calculation by independent primorial layers. Standard library only."""
from bisect import bisect_left
from fractions import Fraction
from itertools import accumulate
from math import prod
from decimal import Decimal as D, localcontext
from collections import Counter
import argparse
from operator import mul


def primes():
    ps = []
    q = 2
    while True:
        ok = True
        for p in ps:
            if p*p > q:
                break
            if q % p == 0:
                ok = False
                break
        if ok:
            ps.append(q)
            yield q
        q += 1


def support(limit):
    ps, P = [], 1
    for q in primes():
        if P*q > limit:
            return ps, q
        ps.append(q)
        P *= q


def price(p, j):
    # Multiplicative increase of sigma(n)/n at the j-th copy of p.
    d = (p**(j+1)-p)//(p-1)
    return d+1, d


def widths(ps, r):
    # The first prime absent from the largest possible first layer is r.
    # Return the width cap at each height down to the first zero.
    w = [len(ps)]
    j = 2
    while w[-1]:
        count = 0
        for i in range(w[-1]):
            if ps[i]**j >= r*(r+1):
                break
            size, a, b = 1, 1, 1
            for z in range(i, -1, -1):
                p = ps[z]
                c, d = price(p, j)
                size *= p
                a *= c
                b *= d
                if size > r:
                    break
            if size > r and a*r <= b*(r+1):
                break
            count += 1
        w.append(count)
        j += 1
    return w


def prefix_products(nums):
    return list(accumulate(nums, mul, initial=1))


def first(lo, stop, test):
    """First true in [lo,stop) for a nondecreasing predicate, or stop."""
    while lo < stop:
        mid = (lo + stop)//2
        if test(mid):
            stop = mid
        else:
            lo = mid+1
    return lo


def intervals(primes, tails, j, limit):
    """For each tail (size, numerator, denominator) find its exact winning widths."""
    cap = len(primes)
    P = prefix_products(primes)
    sizes = [row[0] for row in tails]
    p_gain = [price(q, j) for q in primes]

    def lost(i, t, a, b, step):
        # Challenger uses h more or fewer columns.  z is the intervening
        # product, with gain c/d.  Strictly smaller sizes alone compete.
        z, c, d = 1, 1, 1
        for r in (range(i, cap) if step > 0 else range(i-1, -1, -1)):
            z *= primes[r]
            x, y = p_gain[r]
            c *= x
            d *= y
            bound = (t-1)//z+1 if step > 0 else t*z
            idx = bisect_left(sizes, bound)-1
            if idx < 0:
                break
            _, u, v = tails[idx]
            if step > 0:
                if u*b*c >= a*v*d:
                    return True
            else:
                if u*b*d >= a*v*c:
                    return True
                if idx == len(tails)-1:
                    break
        return False

    for t, a, b in tails:
        stop = bisect_left(P, limit//t+1)
        width = 0
        while width < cap and t % primes[width] == 0:
            width += 1
        low = first(width, stop, lambda i: not lost(i,t,a,b,1))
        high = first(low, stop, lambda i: lost(i,t,a,b,-1))
        if high > low:
            yield t, low, high-1, a, b


def brute_layer(ps, tails, j, limit):
    # Independent unrestricted convolution. Coalesce equal sizes before taking records.
    bucket = {}
    head = 1
    gain = Fraction(1)
    for i in range(len(ps)+1):
        for t, a, b in tails:
            n = t*head
            if n > limit:
                break
            bucket[n] = max(bucket.get(n, 0), gain*Fraction(a, b))
        if i < len(ps):
            head *= ps[i]
            gain *= Fraction(*price(ps[i], j))
    peak = 0
    for n, g in sorted(bucket.items()):
        if g > peak:
            yield n, g.numerator, g.denominator
            peak = g


def search(limit, verify=False):
    ps, r = support(limit)
    w = widths(ps, r)
    tails, counts = upper_layers(ps, w[1:], limit, verify)
    runs = list(intervals(ps, tails, 1, limit))
    return ps, r, w, counts, runs


def upper_layers(ps, widths, limit, verify=False):
    w = [0]+widths
    tails = [(1,1,1)]
    counts = [1]
    for j in range(len(w)-1, 1, -1):
        old = tails
        heads = ps[:w[j-1]]
        P = prefix_products(heads)
        G = prefix_products(Fraction(*price(q, j)) for q in heads)
        tails = []
        for t, lo, hi, a, b in intervals(heads, old, j, limit):
            for i in range(lo, hi+1):
                f = Fraction(a,b)*G[i]
                tails.append((t*P[i], f.numerator, f.denominator))
        tails.sort()
        if verify:
            assert tails == list(brute_layer(heads, old, j, limit))
        counts.append(len(tails))
    return tails, counts[::-1]

def index_key(n):
    # Sort by bit length, then most significant 80 bits. Reject ties below.
    b = n.bit_length()
    return b, n >> (b-80) if b >= 80 else n << (80-b)


def ordered(ps, runs):
    P = prefix_products(ps)
    rows = sorted((index_key(P[i]*t), i, t) for t,l,h,_,_ in runs for i in range(l,h+1))
    assert all(x[0] < y[0] for x,y in zip(rows, rows[1:]))
    return [(i,t) for key,i,t in rows]


# Decimal ln is correctly rounded. Round every endpoint out by a further ulp.
def ln(x):
    a,b = x if isinstance(x,tuple) else (x,x)
    return D(a).ln().next_minus(), D(b).ln().next_plus()


def add(x,y):
    return (x[0]+y[0]).next_minus(), (x[1]+y[1]).next_plus()


def sub(x,y):
    return (x[0]-y[1]).next_minus(), (x[1]-y[0]).next_plus()


def log_layers(ps):
    theta = [(D(0),D(0))]
    gain = [(D(0),D(0))]
    for q in ps:
        lq = ln(q)
        theta.append(add(theta[-1],lq))
        gain.append(add(gain[-1], sub(ln(q+1),lq)))
    return theta,gain


def score_interval(theta, gain, k, row):
    t,gn = row
    return sub(add(gain[k],gn),ln(ln(add(theta[k],t))))


def tail_logs(front):
    return {t:(ln(t),sub(ln(a),ln(b))) for t,a,b in front}


def bounds(ps, runs, rows):
    theta, gain = log_layers(ps)
    logs = tail_logs((t,a,b) for t,l,h,a,b in runs)
    return [score_interval(theta,gain,k,logs[t]) for k,t in rows[19:]]


def opt_front(N):
    upper = N*N
    while True:
        widths = []
        cost = 0
        ps = []
        for q in primes():
            a = q*q
            j = 0
            while a*(q.bit_length()-1) < upper*upper.bit_length():
                if len(widths) == j:
                    widths.append(0)
                widths[j] += 1
                cost += q.bit_length()
                j += 1
                a *= q
            if j == 0:
                break
            ps.append(q)
        new_bound = 3*N//2+1+cost
        if new_bound >= upper:
            break
        upper = new_bound
    # Every permitted purchase has residual log in base two at most cost.
    return upper, widths, upper_layers(ps, widths+[0], 1 << cost, True)[0]


def optimize(ps):
    upper, widths, options = opt_front(ps[-1])
    logs = list(tail_logs(options).values())
    theta,gain = log_layers(ps)
    winners = {}
    tested = 0

    def solve(lo,hi,left,right):
        nonlocal tested
        if lo > hi:
            return
        k = (lo+hi)//2
        table = [(score_interval(theta, gain, k, logs[r]), r)
                 for r in range(left,right+1)]
        tested += len(table)
        (a,b), idx = max(table)
        assert all(y < a or j == idx for (x,y),j in table)
        t = options[idx][0]
        winners[k] = t,(a,b)
        solve(lo,k-1,left,idx)
        solve(k+1,hi,idx,right)

    solve(6,len(ps),0,len(options)-1)
    return winners,(upper, widths, len(options), tested)

def panel(ps, runs):
    """Integer ranks use a two-character residual index. Width advances once per occurrence."""
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    rows = ordered(ps, runs)
    lookup = {t:i for i,(t,l,h,a,b) in enumerate(runs)}
    cursor = [l for t,l,h,a,b in runs]
    text = []
    for k,t in rows:
        i = lookup[t]
        assert cursor[i] == k
        cursor[i] += 1
        text.append(alphabet[i//64]+alphabet[i%64])
    assert cursor == [h+1 for t,l,h,a,b in runs]
    return [ps,[[str(t),l,h,a/b] for t,l,h,a,b in runs], ''.join(text),alphabet]


def plot(runs):
    # All endpoints are included. Give a one-pixel dot even to singletons.
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="570" viewBox="0 0 1040 570" role="img" aria-labelledby="tit des">',
             '<title id="tit">The supports on which each residual produces a strict record</title>',
             '<desc id="des">Rows in increasing residual order. The longest interval runs from support 172 to 274. The first 8436 records occupy 257 rows.</desc>',
             '<rect width="1040" height="570" fill="#fbfaf4"/>',
             '<g font-family="system-ui,sans-serif" fill="#153d48">',
             '<text x="54" y="46" font-size="26" font-weight="650">8,436 records in 257 intervals</text>',
             '<text x="54" y="77" font-size="18">Each horizontal line follows one residual t. The longest spans 103 supports.</text>']
    x = lambda k: 88+k*2.25
    y = lambda rank: 478-rank*1.45
    for i in range(0,401,50):
        lines += [f'<path d="M{x(i)} 105 V478" stroke="#d7dfdc"/>',
                  f'<text x="{x(i)}" y="504" text-anchor="middle" font-size="17">{i}</text>']
    for i in [1,64,128,192,257]:
        lines += [f'<path d="M88 {y(i)} H988" stroke="#d7dfdc"/>',
                  f'<text x="72" y="{y(i)+6}" text-anchor="end" font-size="17">{i}</text>']
    lines.append('<text x="535" y="546" text-anchor="middle" font-size="19">Number of primes in the first layer</text>')
    lines.append('<text x="174" y="168" text-anchor="middle" font-size="17">Rank of t ↑</text>')
    for i,(_,l,h,_,_) in enumerate(runs,1):
        col, width = ('#c24921',3.3) if h-l==102 else ('#106e79',1.2)
        lines.append(f'<path d="M{x(l)} {y(i):.2f} H{x(h)+0.4}" stroke="{col}" stroke-width="{width}" stroke-linecap="round"/>')
    lines += ['</g>','</svg>']
    return '\n'.join(lines)+'\n'


def column_check(ps, limit):
    """Second traversal, by increasing prime rather than by increasing height.

    At each support prune only against a smaller prefix of that support.
    A cheaper prefix with no loss would remain cheaper after appending the
    same later prime factors. The rival need not keep its exponents ordered.
    """
    def keep(pairs):
        previous, value = 1, 0
        for n,s,e in sorted(pairs):
            if s*previous > n*value:
                yield n,s,e
                previous,value = n,s

    # Use ROB.LEM003 and one independent square cutoff. Two distinct
    # square bases above sqrt(2r) can each lose a copy and buy the
    # first missing prime, since (1+1/(2r+1))^2 < 1+1/r.
    # A prefix with primes through q has sigma value s.
    r = next(q for q in primes() if q > ps[-1])
    table = [(1,1,limit.bit_length())]
    pool = list(table)
    first_large = next((q for q in ps if q*q>2*r),r)
    for q in ps:
        candidates = []
        for n,s,prev in table:
            power = factor = 1
            for e in range(1,(prev if q<=first_large else 1)+1):
                power *= q
                n *= q
                if power >= r*(r+1) or n > limit:
                    break
                factor = factor*q+1
                candidates.append((n,s*factor,e))
        table = list(keep(candidates))
        pool.extend(table)
    assert limit==10**1200 and len(pool)==240865
    print("Independently retained prime-column prefixes:",len(pool))
    return [(n,s) for n,s,_ in keep(pool)]


def explicit_check(ps, runs, rows, oeis):
    # Independent prime-power summation for the initial records.
    import robin
    P = prefix_products(ps)
    S = prefix_products(q+1 for q in ps)
    tail = {t: (a,b) for t,l,h,a,b in runs}
    exact = []
    u,v = 0,1
    for k,t in rows:
        a,b = tail[t]
        n = P[k]*t
        sigma,rem = divmod(S[k]*a*t,b)
        assert not rem and sigma*v > u*n
        u,v = sigma,n
        exact.append((n,sigma))
    assert [(n,s) for n,s in exact if n<=robin.LIMIT] == robin.enumerate_records()
    assert column_check(ps,10**1200) == exact
    if oeis:
        assert list(robin.oeis_rows(oeis)) == [(i,n) for i,(n,_) in enumerate(exact,1)]
    assert exact[18][0] == 5040 and exact[19][0] == 10080
    idx = {t:(l,h) for t,l,h,a,b in runs}
    assert idx[48]==(4,6) and tail[48]==(91,64)
    assert [idx[t] for t in (1440,2160,2880)] == [(7,12),(7,11),(8,12)]
    assert rows[94:97] == [(12,1440),(11,60480),(12,2880)]
    a,b = tail[2160]
    assert exact[95][0]<P[12]*2160 and exact[95][1]*b*P[12]>exact[95][0]*S[12]*a
    assert max((h-l+1,l,h,t) for t,(l,h) in idx.items()) == (103,172,274,134012601306010484774196480000)
    return exact


def opt_check(ps,r):
    winners,(upper, widths, count, tested) = optimize(ps)
    assert (upper,count,tested) == (35277,989,14025)
    assert len(set(t for t,x in winners.values())) == 81
    assert all(winners[i][0] <= winners[i+1][0] for i in range(6,len(ps)))
    assert [winners[i][0] for i in range(6,13)] == [24,720,720,720,1440,10080,30240]
    # The last few optima can exceed 10^10000. Cover them too.
    upper_n = prod(ps)*max(t for t,x in winners.values())
    *_, runs = search(upper_n)
    index = {t:(lo,hi) for t,lo,hi,a,b in runs}
    theta,_ = log_layers(ps)
    ps = ps+[r]
    bracket = Counter()
    for i,(t,x) in winners.items():
        assert index[t][0] <= i <= index[t][1]
        s = add(theta[i],ln(t))
        def test(p):
            g = sub(ln(p+1),ln(p))
            if s[0]*ln(s)[0]*g[0] > ln(p)[1]:
                return 1
            assert s[1]*ln(s)[1]*g[1] < ln(p)[0]
            return -1
        bracket[test(ps[i-1]),test(ps[i])] += 1
    assert bracket == {(1,1):2455,(1,-1):95,(-1,-1):29}
    assert all(prod(q for q in ps if q<=p)*3**p<8**p for p in ps[5:] if p<61)
    print("Optima on 2579 supports through 23159, all strict records.", bracket)

def main(oeis):
    from pathlib import Path
    import robin
    gamma_lo,_ = robin.gamma_bounds()
    for exponent in (1,2,4,8,18):
        x = 10**exponent
        ps,r,w,c,runs = search(x,True)
        tails,_ = upper_layers(ps,w[1:],x)
        P = prefix_products(ps)
        assert [P[k]*t for k,t in ordered(ps,runs)] == [n for n,_,_ in brute_layer(ps,tails,1,x)]
    for exponent in (1200,10000):
        ps,r,w,c,runs = search(10**exponent,True)
        rows = ordered(ps,runs)
        assert len(panel(ps,runs)[2])==2*len(rows)
        jumps = [j-i for (i,t),(j,u) in zip(rows,rows[1:])]
        scores = bounds(ps,runs,rows)
        assert all(b<gamma_lo and b-a<D("1e-27") for a,b in scores)
        assert all(x[1]<y[0] or x[0]>y[1] for x,y in zip(scores,scores[1:]))
        peak = max(range(len(scores)),key=scores.__getitem__)
        assert all(i==peak or b<scores[peak][0] for i,(a,b) in enumerate(scores))
        drops = sum(a>b for a,b in zip(scores,scores[1:]))
        print(exponent,len(ps),c[0],len(runs),len(rows),Counter(jumps),drops,peak+20,scores[peak])
        if exponent == 1200:
            assert (len(ps),c[0],len(runs),len(rows),drops,peak+20)==(408,372,257,8436,4549,8430)
            assert Counter(jumps)=={-1:1212,0:5614,1:1609}
            exact = explicit_check(ps,runs,rows,oeis)
            points = [(i,float(a)) for i,(a,b) in enumerate(scores,20)]
            assert robin.FIGURE.read_text()==robin.chart(points,drops)
            path = Path(__file__).resolve().parents[1]/'Figures'/'records.svg'
            assert path.read_text()==plot(runs)
        else:
            assert (len(ps),ps[-1],c[0],len(runs),len(rows),drops,peak+20)==(2584,23159,929,741,79161,41489,79139)
            assert Counter(jumps)=={-2:676,-1:17414,0:39906,1:21003,2:161}
            assert jumps.index(-2)==9718 and jumps.index(2)==18974
            assert [(rows[j][0],ps[rows[j][0]-1]) for j in (9718,9719,18974,18975)]==[
                (439,3067),(437,3049),(708,5351),(710,5387)]
            P = prefix_products(ps)
            assert [P[k]*t for k,t in rows[:8436]] == [n for n,s in exact]
            assert D('0.5766524579596')<scores[peak][0]<scores[peak][1]<D('0.5766524579597')
            opt_check(ps,r)


if __name__ == '__main__':
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--oeis',type=Path)
    with localcontext() as ctx:
        ctx.prec = 34
        main(parser.parse_args().oeis)
