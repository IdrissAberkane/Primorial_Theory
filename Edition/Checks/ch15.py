"""Independent finite checks for Chapter 15.

Run python3 -B ch15.py. Every new numerical ceiling uses integers or
rational arithmetic. The parity calculation takes (57) and the outward
ceilings in (64), (68) as inputs. Their certificates are separate.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt


def reserve():
    """Enumerate kernels, residual laws and all events on two outputs."""
    c = [F(1, 2), F(1, 3), F(1, 6)]
    basis = [v for v in product(range(4), repeat=3) if sum(v) == 3 and not min(v)]
    tests = 0
    for entries in product(range(3), repeat=6):
        rows = [entries[:3], entries[3:]]
        if not all(map(sum, rows)):
            continue
        def dot(u, v):
            return sum(x*y for x, y in zip(u, v))
        x = [dot(row, c) for row in rows]
        rate = sum(x)
        ref = [y / rate for y in x]
        cols = list(zip(*rows))
        totals = list(map(sum, cols))
        floor = [min(v[j] / ref[j] for j in range(2)) for v in cols]
        for gap in (F(0), F(1, 3), F(1, 2), F(1)):
            def errors(z):
                out = [dot(z, row) for row in rows]
                if not sum(out):
                    return
                p = [h/sum(out) for h in out]
                return (1-min(h/y for h, y in zip(p, ref)), ref[0]-p[0], ref[1]-p[1])
            measured = []
            for v in basis:
                z = [(1-gap)*x + gap*t/3 for x, t in zip(c, v)]
                assert 1-min(x/y for x, y in zip(z, c)) == gap
                d = errors(z)
                if d is not None:
                    measured.append(d)
            column = []
            for mass, a, v in zip(totals, floor, cols):
                den = (1-gap)*rate+gap*mass
                if den:
                    column.append(tuple(gap*h/den for h in (
                        mass-a, mass*ref[0]-v[0], mass*ref[1]-v[1])))
            assert list(map(max, zip(*column))) == list(map(max, zip(*measured)))
            tests += 1
    return tests


def void_prices():
    """Check the exponentiated entropy inequality on every small survivor set."""
    checks = 0
    for q in range(2, 9):
        for mask in product((0, 1), repeat=q):
            B = [F(0)]*((q-1).bit_length())
            def split(xs, j=0):
                if len(xs) < 2:
                    return
                n = len(xs)//2
                diff = sum(xs[:n])-F(n*sum(xs), len(xs))
                B[j] = max(B[j], abs(diff))
                split(xs[:n], j+1)
                split(xs[n:], j+1)
            split(mask)
            d = F(sum(mask), q)
            for m in range(1, 7):
                if gcd(q, m) > 1:
                    continue
                good = [sum(mask[(m*x+j) % q] for j in range(m)) for x in range(q)]
                for weights in ([1]*q, [1]*(q-1)+[4], [0]*(q-1)+[1]):
                    total = sum(weights)
                    alpha = F(q*min(weights), total)
                    # product^(1/total) / m = exp(-B_void), also zero for an impossible void.
                    avoid = 1
                    for y, w in zip(good, weights):
                        avoid *= (m-y)**w
                    mean = F(sum((m-y)*w for y,w in zip(good,weights)), total)
                    assert avoid <= mean**total
                    assert mean <= m*(1-d)+(1-alpha)*2*sum(B)
                    checks += 1
    return checks


def stationary():
    """Use complete geometric periods, without an inverse matrix or simulation."""
    assert 3174**3 < 32*1000**3 and 2081**3 > 9*1000**3
    assert (93*4174)**6 * 30**5 > (2174*3000)**6
    law = [1]
    den = 1
    energy = F(1)
    for r in range(1, 8):
        n = len(law)
        old = law
        law = [0]*(3*n)
        for x, num in enumerate(old):
            if not num:
                continue
            y = 3*x+1
            for g in range(1, 2*n+1):
                y = (y + (3*n if y % 2 else 0))//2
                law[y] += num << (2*n-g)
            assert y == 3*x + 1
        factor = (1 << (2*n))-1
        den *= factor
        assert sum(law)==den
        assert all(sum(law[i::n]) == factor*old[i] for i in range(n))
        new = F(3*n*sum(x*x for x in law), den**2)
        assert new-energy > F(1, 30)
        energy = new
    return r, len(law)


def sections(k, height):
    """Generate reached half-coordinates directly, including earlier excursions."""
    seen=set()
    todo=[(1,0)]
    while todo:
        u,j=todo.pop()
        if u * 2**(k-j) > (1<<height)*3**(k-j):
            continue
        if u <= 1<<height:
            assert u not in seen
            seen.add(u)
        todo.append((4*u-1,j))
        if j<k and u>1:
            if u%3==0:
                todo.append((2*u//3,j+1))
            elif u%3==1:
                todo.append(((4*u-1)//3,j+1))
    return seen


def cuts(u, m):
    used = 0
    while used < m:
        v = 3*u-1
        h = (v & -v).bit_length()-1
        used += h+1
        if used <= m:
            yield used
        u = (1 + (v >> h))//2


def last_cells():
    """Compare binary classes beyond depth K with explicit root-rail reconstruction."""
    examined = cells = 0
    for k in range(1, 5):
        row = sections(k, 36)
        for m in range(1, 15):
            actual = {u for u in row if len(tuple(cuts(u, m)))>k}
            assert len({u % (1<<m) for u in actual}) == len(actual)
            expected = []
            for positions in combinations(range(1, m+1), k):
                gaps = [b-a-1 for a,b in zip((0,)+positions, positions)]
                for t in range((m-positions[-1])//2):
                    u = (1+2*4**t)//3
                    for h in reversed(gaps):
                        u, residue = divmod(1+(2*u-1)*2**h, 3)
                        if residue:
                            break
                    else:
                        expected.append(u)
            assert len(expected) == len(set(expected))
            assert set(expected) == actual
            examined += 1
            cells += len(actual)
    return examined, cells


def seed_ceiling(q, cap, paired, stop=45):
    """Outward upper bound by independent choices at parity prefixes.

    Store costs as integers in units 10^-40. A first-hit budget of
    377+cap suffices for all prefixes with at most cap odd inputs.
    """
    scale = 10**40
    base = (1<<31)-15

    @lru_cache(None)
    def upper(num, den):
        # z = num / den. Three integer square roots produce the lower eighth root.
        x = scale**8 * den**9 // num**9
        b = isqrt(isqrt(isqrt(x)))
        assert b**8 <= x < (b+1)**8
        return b+1

    @lru_cache(None)
    def price(n,j,h):
        # T = num / den. Y = (2*num + den*step) / (2*den).
        step = q << n
        num, den = base << j, 3**h
        y = 2*num+den*step
        head = upper(3*num,den)
        tail = upper(3*y,2*den)
        return head+(4*y*tail + den*step-1)//(den*step)

    def peak(n,c,j,h):
        if c<=cap and (3**h << n) > (3**c << j):
            return n,c
        return j,h

    @lru_cache(None)
    def visit(n,c,j,h):
        here = price(n,j,h)
        if n==stop or c>cap:
            return here
        finer = sum(visit(n+1,a,*peak(n+1,a,j,h)) for a in (c,c+1))
        return min(here, finer)

    def start(n,x):
        j=h=c=0
        for i in range(1,n+1):
            c += x%2
            j,h = peak(i,c,j,h)
            x = (3*x+1)//2 if x%2 else x//2
        return visit(n,c,j,h)

    if paired:
        # Split by v2(x+1) until the last two covered residues.
        total = sum(start(a+2,(1<<a)*(1 if a%2 else 3)-1) for a in range(1,stop-1))
        total += sum(start(stop,(1<<a)-1) for a in (stop-1,stop))
    else:
        total = sum(start(3,x) for x in (1,3,7))
    return F(total,scale), visit.cache_info().currsize


def cover_check():
    for m in range(3,14):
        classes=Counter()
        for a in range(1,m-1):
            first=(1<<a)*(1 if a%2 else 3)-1
            classes.update(range(first,1<<m,1<<(a+2)))
        classes[(1<<(m-1))-1] += 1
        classes[(1<<m)-1] += 1
        assert set(classes.values()) == {1}
        for z in range(1,1<<m,2):
            v=z+1
            a=(v & -v).bit_length()-1
            lower = 3**a*(v>>a)%4==3
            assert bool(classes[z])==(lower or a>=m-1)
        assert len(classes)==(1<<(m-2))+1


def physical():
    cover_check()
    for k,rays,lower,mass,ray_tv,root_tv in (
            (391,12437,347,96200,840,390),
            (395,11441,318,96500,770,357)):
        a,n=seed_ceiling(3,k-377,False)
        b,m=seed_ceiling(81,k-380,True)
        assert a<F(rays,10**6) and b<F(lower,10**6)
        H=F(12516,10000)
        # Compare with (64) and (68). We only lower the tested tolerance.
        assert F(3*rays,10**6)/F(7897,10000) < H*(1-F(mass,10**5))
        assert F(ray_tv,10**5) <= F(86,10000)
        assert F(rays,12690)*F(10645,10**6)<H*F(ray_tv,10**5)
        assert F(root_tv,10**5) <= F(39,10000)
        assert F(lower,10**6)*F(1404,100) < H*F(root_tv,10**5)
        def ceiling(t):
            return -(-t.numerator*10**12//t.denominator)
        print("PASS parity bounds",k,"prefix states",n,m,"ceilings times 10^12",ceiling(a),ceiling(b))


def leaves(m, code="", rev=""):
    if len(code) >= m:
        yield (code, rev[::-1])
        return
    for piece, letter in (("0","A"), ("10","C"), ("11","V")):
        yield from leaves(m, code+piece, rev+letter)


def prepared_seeds(m, q):
    """Use the V placement itself to generate the seeds in ternary precision."""
    n = 3**m * q
    v_count = 3*n-2
    P = 3**(m+1)
    for j in range(n):
        start = pow(4,2+3*j,3*P)  # Z after 1+3j Vs
        assert (start-1)%3 == 0
        z = (2*((start-1)//3) * pow(4,v_count-1-3*j,P)) % P
        Y = (z+2)%P
        assert Y%3 == 0
        # The comparison seed has denominator 32*64^j, a unit at three.
        a = (16*pow(64,j,3*P)-1)//3
        b = 32*pow(64,j,P)
        assert (a-(Y-2)*b)%P == 0
        yield Y//3-1


def forward_checks():
    """Check all stopping words, their initial A runs and tilted moments."""
    tested = legal = moments = 0
    for m in range(1,8):
        for q in (1, 3):
            if q==3 and m>5:
                continue
            seeds = list(prepared_seeds(m,q))
            table = []
            for code,word in leaves(m):
                complete = code[:m-1] if len(code)>m else code
                h = len(complete)-len(complete.rstrip("0"))
                start = int(len(code)>m)
                assert word[start:].startswith("A"*max(0,h-1))
                k = sum(x!="V" for x in word)
                count = 0
                for j,seed in enumerate(seeds):
                    x = seed
                    for letter in word:
                        if letter=="V":
                            x = 4*x+1
                            continue
                        x, rem=divmod((2 if letter=="A" else 4)*x-1,3)
                        if rem:
                            break
                    else:
                        count += 1
                        assert 3**h <= (864 << (6*j))
                assert count == len(seeds)//3**k
                table.append((len(code),k,h,count))
                tested += 1
                legal += count
            def H(w):
                return (1-w)/(2-w)*(1-(-(1-w))**m)
            for t in (-4,-1,0,1,2,4,11):
                p=F(3)**(t-1)/(1+F(3)**(t-1))
                K=1+2*p
                v=3*p/K
                b=(1+F(3)**(t-1))/F(2)**t
                Z=1+(b-1)*H(p)
                weights = [n*F(3**k, 2**e)**t for e,k,h,n in table]
                exact=sum(w*3**k for w,(_,k,_,_) in zip(weights, table))/sum(weights)
                assert exact == K**m*(1+(b*K-1)*H(v))/Z
                if t<=1:
                    assert H(v)<=3*H(p)
                    assert exact<=7*K**m
                if t>=1:
                    avg=sum(w*F(3)**(k-m-h) for w,(_,k,h,_) in zip(weights,table))/sum(weights)
                    def A(n):
                        return sum((1-v)*(v/3)**j for j in range(n))+(v/3)**n
                    bound=((K/3)**m*A(m)+b*(1-p)*(K/3)**(m-1)*A(m-1))/Z
                    assert avg<=bound and Z>=F(1,2)
                    assert bound <= F(15,m)
                moments += 1
    return tested, legal, moments


def exchange():
    """Run the short one-X exchange with the three-line template at 25."""
    packets = 0
    for q in (3,9,27):
        Q=27
        T=3*Q*(q-3+1)-1
        for start in range(3,57,2):
            for mult in (2,4):
                first = next(t for t in range(3) if (mult*((4**t*(3*start+1)-1)//3)-1)%3==0)
                def proposal(index):
                    s=first+3*index
                    assert 0<=s<=T
                    x=(4**s*(3*start+1)-1)//3
                    x, remainder = divmod(mult*x-1, 3)
                    assert not remainder
                    return (4**(T-s)*(3*x+1)-1)//3
                choices=[i for i in range(Q) if proposal(i)%Q==25]
                assert len(choices)==1
                out=[]
                for h in range(q//3):
                    x = proposal(choices[0]+Q*3*h)
                    t,rem=divmod(x-25,54)
                    assert not rem
                    out.extend(945+2*i+2048*t for i in range(3))
                assert sorted(out)==out
                assert len({x%q for x in out})==q
                diameter=3*(out[-1]-out[0])
                assert 81*(diameter-12)<4096*4**T
                if q==3:
                    assert diameter==12
                for i,j in combinations(range(q),2):
                    a,b=out[j]-out[i], j-i
                    while b%3==0:
                        assert a%3==0
                        a,b=a//3,b//3
                    assert a%3
                packets += 1
    return packets


def main():
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    print("PASS reserve comparisons", reserve())
    print("PASS void tests", void_prices())
    print("PASS stationary levels and final modulus", stationary())
    print("PASS final-cut sections and extra cells", last_cells())
    print("PASS forward words, legal starts, moment tests", forward_checks())
    print("PASS shortened exchange packets", exchange())
    physical()


if __name__ == "__main__":
    main()
