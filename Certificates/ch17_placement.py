"""Chapter 17, Part H. Exact lift averages, placement costs and packet examples."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd
from random import Random


def require(test):
    if not test:
        raise ArithmeticError("placement check failed")


def divisors(n):
    return [d for d in range(1,n+1) if n % d == 0]


def place(packets, starts):
    p = len(packets[0])
    out = [0]*p
    for v,t in zip(packets,starts):
        for i,x in enumerate(v):
            out[(i+t) % p] += x
    return out


def energy(v,q):
    """Integer numerator of energy with denominator (sum of packet masses)^2."""
    return q*sum(sum(v[x::q])**2 for x in range(q)) - sum(v)**2


def excess(v,q):
    """Integer numerator of TV with denominator q times total mass."""
    return sum(max(q*sum(v[x::q])-sum(v),0) for x in range(q))


def choose(packets, fixed, a, b, budget):
    """Choose one packet at a time using the weighted cross terms of (60)."""
    placed = [0]*len(packets[0])
    shifts = []
    for packet, x in zip(packets, fixed):
        def cost(t):
            row = place([placed, packet], [0, t])
            def cross(q):
                return energy(row,q)-energy(placed,q)-energy(packet,q)
            return sum(F(cross(e)-cross(d), k) for (d,e), k in budget.items() if k)
        t = min(range(x,b,a), key=cost)
        require(cost(t) <= 0)
        shifts.append(t)
        placed = place([placed, packet], [0, t])
    require(placed == place(packets, shifts))
    require(sum(F(energy(placed,e)-energy(placed,d), k)
                for (d,e), k in budget.items() if k) <= sum(k>0 for k in budget.values()))
    return shifts


def check_lifts():
    rng = Random(1708)
    steps = lifts = signals = 0
    for p in range(1,13):
        ds = divisors(p)
        for m in range(1,4):
            for mode in range(3):
                packets = []
                for i in range(m):
                    v = [rng.randrange(5) for _ in range(p)]
                    v[i % p] += 1
                    if mode == 0:
                        v = [1]*p
                    if mode == 1:
                        v = [i+1]+[0]*(p-1)
                    packets.append(v)
                diag = {q:sum(energy(v,q) for v in packets) for q in ds}
                for b in ds:
                    for a in divisors(b):
                        steps += 1
                        fixed = [rng.randrange(a) for _ in packets]
                        old = place(packets,fixed)
                        pairs = {(gcd(q,a),gcd(q,b)) for q in ds}
                        budget = {(d,e):diag[e]-diag[d] for d,e in pairs}
                        active = sum(k>0 for k in budget.values())
                        signals += active
                        require(all(k>=0 for k in budget.values()))
                        choose(packets, fixed, a, b, budget)
                        totals = dict.fromkeys(pairs,0)
                        count = 0
                        success = False
                        # All independent lifts. Duplicate observations use just one pair.
                        for t in product(*(range(x,b,a) for x in fixed)):
                            count += 1
                            v = place(packets,t)
                            values = {q:energy(v,q) for q in divisors(b)}
                            require(values[a] == energy(old,a))
                            good = True
                            for (d,e), k in budget.items():
                                diff = values[e]-values[d]
                                totals[d,e] += diff
                                require(0 <= diff <= m*k)
                                good = good and diff <= min(m,active)*k
                            success = success or good
                        require(success and count == (b//a)**m)
                        require(all(totals[pair] == count*k for pair,k in budget.items()))
                        lifts += count
    return steps, lifts, signals


def rail(p,l,h=1):
    v = [0]*p
    for i in range(l):
        v[(h*i) % p] += 1
    return v


def check_rails():
    rng = Random(1718)
    tests = 0
    for chain in ([1,2,6,30],[1,3,15,30],[1,5,10,30],[1,2,4,8,24],[1,3,9,27]):
        p = chain[-1]
        units = [h for h in range(1,p) if gcd(h,p)==1]
        for m in (1,2,3):
            for _ in range(10):
                tests += 1
                lengths = [rng.randrange(1,2*p+1) for _ in range(m)]
                packets = [rail(p,l,rng.choice(units)) for l in lengths]
                starts = [0]*m
                prev = 0
                for a,b in zip(chain,chain[1:]):
                    bound = sum((l % b)*(b-l % b) for l in lengths)
                    require(bound == sum(energy(v,b) for v in packets))
                    base = energy(place(packets,starts),a)
                    starts = choose(packets, starts, a, b, {(a,b):bound-prev})
                    v = place(packets,starts)
                    require(energy(v,b)-base <= bound-prev)
                    prev = bound
                v = place(packets,starts)
                for q in chain:
                    k = sum((l % q)*(q-l % q) for l in lengths)
                    require(energy(v,q) <= k)
                    require(4*excess(v,q)**2 <= q*q*k)
                    require(4*k <= m*q*q)
    return tests


def threshold_checks():
    # Partial sums of exp(x) for positive rational x are rigorous lower bounds.
    def lower_exp(x):
        return sum(x**i/factorial(i) for i in range(20))
    log4_upper = F(13863,10000)
    require(lower_exp(log4_upper)>4)
    for r,n,m,bound,lower in [(24,2704156,4,3200,2086),(32,601080390,5,7100,77000)]:
        require(comb(r,r//2) == n and 6**(2*m) <= n < 6**(2*m+2))
        require(m*r*r*log4_upper < bound and n > lower*6**m)
        if r==32:
            require(bound < lower)
        if r==24:
            primes = [x for x in range(2,90) if all(x%k for k in range(2,x))]
            require(len(primes)==r and primes[-1]==89 and lower_exp(F(9,2))>89)
            require(m*r*F(9,2) < lower)
    for d in range(3,2001):
        require((2*(d//6)+1)*6 >= d)
    # m active packets among M, the others uniform. Cancel epsilon and square.
    for total in range(1,65):
        for m in range(1,total+1):
            v = F(m,2*total**2)
            require(F(m*m,8*total**2) > F(m,5)*v)
            require(F(m*m,64*total**2) > F(m,40)*v)
    # With all 15 nontrivial divisors of 210 and 16 packets the logarithmic
    # option beats 15, since log 30 < 7/2 and (1+sqrt(7))^2 < 15.
    require(lower_exp(F(7,2))>30 and 4*7 < 7**2)
    v = [1]*16+[0]*194
    for q in divisors(210):
        require(energy(v,q) <= 16*(q-1))


def examples():
    packets = [rail(6,3)]*3
    vals = [place(packets,t) for t in product((0,2,4),repeat=3)]
    require(all(energy(x,2) == 9 for x in vals))
    require(sum(energy(x,6)-energy(x,2) for x in vals) == len(vals)*24)
    require(energy(place(packets,(0,2,4)),6)==9)
    profile = [14,6,2,0,2,6]
    rates = []
    for t in range(6):
        x = place([profile]*2,[0,t])
        rates.append([F(energy(x,q),60**2) for q in [2,3,6]])
    require(rates[0] == [F(1,25),F(2,25),F(21,25)])
    require([i for i,row in enumerate(rates) if 2*row[0]<=rates[0][0]] == [1,3,5])
    require([i for i,row in enumerate(rates) if 2*row[1]<=rates[0][1]] == [1,2,4,5])
    require(rates[1][2] == rates[5][2] == F(14,25))
    require(2*max(rates[2][2],rates[3][2]) <= rates[0][2])
    require(all(any(2*x>base for x,base in zip(row,rates[0])) for row in rates))
    p = 30
    packets = [rail(p,15)]*16
    complementary = place(packets,[0,15]*8)
    aligned = place(packets,[0]*16)
    require(all(energy(complementary,q)==0 for q in divisors(p)))
    require(F(excess(aligned,p),p*sum(aligned)) == F(1,2))
    require(F(sum(energy(v,p) for v in packets),4*sum(aligned)**2) == F(1,8)**2)
    # Greedy construction of (60) with the smallest lift at a tie.
    mixed = [rail(30,l,h) for l,h in zip((13,16,14,17),(1,7,11,13))]
    t = [0]*4
    for a,b,expected,limit in [(1,2,[0,0,0,1],2), (2,6,[0,2,2,3],26),
                               (6,30,[0,8,26,15],890)]:
        inc = sum(energy(v,b)-energy(v,a) for v in mixed)
        t = choose(mixed,t,a,b,{(a,b):inc})
        require(t == expected and sum(energy(x,b) for x in mixed) == limit)
    for shifts,square,tv in [(t,660,F(3,20)), ([0,12,23,25],600,F(2,15))]:
        y = place(mixed,shifts)
        require(energy(y,2) == energy(y,6) == 0)
        require(energy(y,30) == square and F(excess(y,30),1800) == tv)
    # Replace each vote by a disjoint translate of a full period plus one.
    for p in (6,12,30):
        orig = [(x*x+1)%5 for x in range(p)]
        starts = [x for x,v in enumerate(orig) for _ in range(v)]
        expanded = place([rail(p,p+1)]*len(starts),starts)
        require(sum(expanded) == (p+1)*sum(orig))
        for q in divisors(p):
            require(energy(expanded,q)==energy(orig,q) and excess(expanded,q)==excess(orig,q))


if __name__ == '__main__':
    steps, lifts, signals = check_lifts()
    chains = check_rails()
    threshold_checks()
    examples()
    print(f'PASS CH17 placement | {steps} stages, {lifts} lifts, {signals} active pairs, '
          f'{chains} rail chains')
