"""A prime retained on the doubling window, with both square conventions."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt


def primes(y):
    return [q for q in range(3,y+1,2) if all(q%j for j in range(3,isqrt(q)+1,2))]


def whole_row(n,old):
    # The range of the two one-sided values at every angular jump.
    cost = F(0)
    for i in range(len(old)):
        ticks = Counter()
        for j in range(i,len(old)):
            q = old[j]
            ticks[F(n%q,q)] += 1
            count = 0
            low = high = 0
            for x in sorted(ticks):
                low = min(low,count-(j+1-i)*x)
                count += ticks[x]
                high = max(high,count-(j+1-i)*x)
            cost = max(cost,high-low)
    return cost


def visit_count(a,b,q):
    # Positive residues 1 through (q-1)/2 in the runs [0,a) and [0,b).
    # Subtract the counts, double and subtract the total nonzero count.
    def positive(y):
        return (y//q)*((q-1)//2)+min((q-1)//2,max(0,y%q-1))
    nonzero = b-a-((b-1)//q-(a-1)//q)
    return 2*(positive(b)-positive(a))-nonzero


def experiment(n,strict):
    old = []
    m = spin = marked = estimate = 0
    for q in primes(isqrt(2*n-1-strict)):
        a = max(n,q*q+strict)
        m += 2*n-a
        c = visit_count(a,2*n,q)
        if n <= 512:
            assert c == sum(0 if y%q == 0 else (1 if 2*(y%q) < q else -1)
                            for y in range(a,2*n))
        spin += c
        marked += abs(c)
        if a == n:
            old.append(q)
            triangle = max(0,q-3*abs(2*(n%q)-q))
            assert abs((abs(c)-c)-triangle) <= 2
            estimate += triangle
        else:
            assert c >= 0
    if n <= 512:
        price = max(old,default=0)*whole_row(n,old)
        assert abs(estimate-F(sum(old),6)) <= price
        assert abs(marked-spin-F(sum(old),6)) <= price+min(2*len(old),4*whole_row(n,old))
    return m,spin,marked


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    ticks = 0
    for q in range(3,1200,2):
        for r in range(q):
            def height(j):
                return max(0,min(j-1,q-j))
            actual = 2*max(0,height(r)-height((2*r)%q))
            adjustment = 2*((3*q<6*r<=4*q)-(2*q<6*r<3*q))
            assert actual == max(0,q-3*abs(2*r-q))+adjustment
            ticks += 1
    print('PASS',ticks,'exact rounding corrections')
    for n in range(1,513):
        assert experiment(n,0)[1:] == experiment(n,1)[1:]
    assert experiment(10**6,0) == (198142185,16205,28605)
    assert experiment(10**6,1) == (198142130,16205,28605)
    print('PASS 1024 exact boundary tests and both conventions at one million')
