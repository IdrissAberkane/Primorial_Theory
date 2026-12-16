"""Book VII. Prime lifts, inverse second differences and last failures at thirteen."""
from fractions import Fraction as Q
from itertools import accumulate, combinations
from math import gcd, prod, ceil
from collections import Counter

primes = (2, 3, 5, 7, 11, 13)
P = prod(primes)
m = prod(q - 1 for q in primes)
rho = Q(m, P)
lengths = (156, 169, 390, 1000)
bits = [int(gcd(i, P) == 1) for i in range(P)]
pref = list(accumulate(bits * 2, initial=0))
surplus = [P * n - m * i for i, n in enumerate(pref[:P + 1])]
span = max(surplus) - min(surplus)
cuts = (2, 4, 8, 16)


def histogram(D, L):
    flag = [int(gcd(i, D) == 1) for i in range(D)]
    s, r = divmod(L, D)
    b = list(accumulate(flag * 2, initial=0))
    return Counter(s*b[D]+b[i+r]-b[i] for i in range(D))


def variance(H, D):
    assert sum(H.values()) == D
    return Q(sum(x*x*n for x, n in H.items()), D) - Q(sum(x*n for x, n in H.items()), D)**2


def contributions(L):
    D, v, out = 1, Q(0), []
    for q in primes:
        D *= q
        H = histogram(D, L)
        now = variance(H, D)
        J = now - Q(q-1, q)**2 * v
        assert J >= 0
        out.append(J * prod(Q(t-1, t)**2 for t in primes if t > q))
        v = now
    assert sum(out) == variance(H, P)
    return out


def lift_test():
    for L, pair in zip(lengths, [(898560,26930720),(973440,31602622),
                                (2246400,168083256),(5760000,1104875072)]):
        D = 1
        for q in primes:
            # Surviving offsets at a parent start, grouped by the prospective prime.
            lifted = Counter()
            ss = 0
            good = [gcd(i,D)==1 for i in range(D)]
            for a in range(D):
                n = [0]*q
                for j in range(L):
                    n[j%q] += good[(a+j)%D]
                S = sum(n)
                ss += q * sum(x*x for x in n) - S*S
                lifted.update(S-x for x in n)
            assert lifted == histogram(D*q,L)
            assert Q(ss, D*q*q) * prod(Q(t-1,t)**2 for t in primes if t>q) == contributions(L)[primes.index(q)]
            D *= q
        assert tuple(sum(x**k*n for x,n in lifted.items()) for k in (1,2)) == pair
        h = P//2
        odds = list(accumulate([bits[2*i+1] for i in range(h)]*2, initial=0))
        assert lifted == Counter(odds[i+j]-odds[i] for i in range(h) for j in (L//2,(L+1)//2))


def inverse_test():
    # Build W from the independent count of two-point collisions.
    ds = [prod(c) for i in range(len(primes)+1) for c in combinations(primes,i)]
    def mu(d):
        return (-1)**sum(d%q==0 for q in primes)
    c = [prod(q - 1 - int(h % q != 0) for q in primes) for h in range(P+1)]
    # m*P*W(L) = P*sum counts squared - (mL)^2
    W = [0, P*m-m*m]
    for j in range(1,P+1):
        W.append(2*W[j]-W[j-1]+2*(P*c[j]-m*m))
    assert W[P:] == W[:2]
    for j in (*lengths, 1, P-1):
        assert Q(W[j],P*m)==variance(histogram(P,j),P)/rho
    def mass(d):
        return sum(mu(d//t)*(rho+Q(W[t+1]-2*W[t]+W[t-1],2*m*P)) for t in ds if d%t==0)
    for d in ds:
        assert mass(d)==prod(Q(1 if d%q==0 else q-2,q-1) for q in primes)
    assert sum(map(mass,ds))==1 and mass(2)==mass(6)==Q(33,128)


def envelope():
    # Beyond this bound the prefix oscillation alone rules out any failure.
    out = [0]
    for j in range(1, ceil(Q(max(cuts)*span,m))+1):
        row = [pref[a+j]-pref[a] for a in range(P)]
        out.append(max(P*max(row)-m*j, m*j-P*min(row)))
    assert max(out) <= span
    return out


def last(d, tab):
    return max((j for j,v in enumerate(tab) if d*v>m*j),default=0)


def last_linear(word, eps):
    """Last strict error above eps in a periodic binary word, in O(period) operations."""
    M, c = len(word), sum(word)
    assert c > 0 and eps > 0
    B = list(accumulate((M*f-c for f in word), initial=0))
    N = ceil(Q(max(B)-min(B),c)/eps)-1
    if N < 1:
        return 0
    step, scale = c*eps.numerator, eps.denominator
    best = 0
    for sign in (-1, 1):
        def height(i):
            return sign*scale*B[i%M]-step*i
        low = []
        for i in range(M):
            if not low or height(i)<height(low[-1]):
                low.append(i)
        for k in range(N+M-1, max(1,N-M+1)-1, -1):
            v = height(k)
            while low and height(low[-1])<v:
                best = max(best,k-low.pop())
    return best


def last_residues(word, eps):
    M, c = len(word), sum(word)
    b = list(accumulate((M*f-c for f in word), initial=0))
    best = 0
    for j in range(1,M):
        bound = max(abs(b[(a+j)%M]-b[a]) for a in range(M))
        turns = ceil((Q(bound,c)/eps-j)/M)-1
        best = max(best, j+M*turns)
    return best


def threshold_test():
    j = last_linear(bits, Q(1,10000))
    turns, rem = divmod(j,P)
    assert (j,turns,rem)==(352389,11,22059)
    extremes = [(a, turns*m+pref[a+rem]-pref[a]) for a in range(P)
                if 10000*abs(P*(turns*m+pref[a+rem]-pref[a])-m*j)>m*j]
    assert extremes==[(19001,67598)]
    assert ceil(63/(rho*Q(1,2)))==657
    assert min(histogram(P,657))*2>=rho*657 and max(histogram(P,657))*2<=3*rho*657
    for L in range(1,2*13*13):
        assert pref[14+L]-pref[14]-(pref[2+L]-pref[2])==pref[14+L]-pref[2+L]
    for k in range(1,9):
        for mask in range(1,1<<k):
            word = [(mask>>j)&1 for j in range(k)]
            for eps in (Q(1,2),Q(1,4),Q(3,5),Q(1,10000),Q(1),Q(3)):
                assert last_linear(word,eps)==last_residues(word,eps)
    for d, j in zip(cuts,(39,119,233,520)):
        assert last_linear(bits,Q(1,d))==j


if __name__ == '__main__':
    threshold_test()
    lift_test()
    inverse_test()
    t = envelope()
    print('Prefix span', span, 'last failures', [last(d,t) for d in cuts])
    assert span == 207300
    for d, j, s in zip(cuts, (39,119,233,520), (3,17,39,106)):
        assert last(d,t)==j and s in histogram(P,j) and abs(P*s-m*j)==t[j]
        assert d*t[j]>m*j and d*t[j+1]<=m*(j+1)
    assert Q(t[520],520*m)==Q(241,3840)
    assert all(2**(j+c)<3**(j+1) and 2**(j-1+c)>=3**j for j,c in [(5,4),(8,6)])
