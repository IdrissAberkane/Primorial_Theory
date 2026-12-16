"""Check (133a–b) and (172b) on the two bit classes by a direct census of CRT addresses."""
from fractions import Fraction as F
from collections import Counter
from math import gcd, prod

PRIMES = (3, 5, 7, 11, 13)
WHEELS = [2*prod(PRIMES[:k]) for k in range(len(PRIMES)+1)]


def bit(x, j, switches):
    return (x + sum(x % p == 0 for p in PRIMES[:j] if p in switches)) % 2


def check():
    total = cells = 0
    for n, size in enumerate(WHEELS):
        full = prod(F(p-2,p) for p in PRIMES[:n])
        twin = sum(gcd(x*(x+2), size) == 1 for x in range(size))
        assert full == F(2*twin, size)
        correction = prod((1-F(1,(p-1)**2) for p in PRIMES[:n]),start=F(1))
        odd = size//2
        units = F(sum(gcd(j,odd)==1 for j in range(odd)),odd)
        assert 2*F(twin,size)==correction*units**2
        if size == 210:
            assert correction == F(175,256) and units == F(16,35)
            assert twin == 15 and (1-full)/2 == F(3,7) and (1+full)/2 == F(4,7)
        for mask in range(1<<n):
            switches = {p for j,p in enumerate(PRIMES[:n]) if mask & (1<<j)}
            groups = [[], []]
            for x in range(size):
                groups[bit(x,n,switches)].append(x)
            assert len(groups[0]) == len(groups[1]) == size//2
            for k, small in enumerate(WHEELS[:n+1]):
                d = prod((F(p-2,p) for p in PRIMES[k:n] if p in switches),start=F(1))
                for b, group in enumerate(groups):
                    counts = Counter(x % small for x in group)
                    for x in range(small):
                        s = 1 if bit(x,k,switches)==b else -1
                        assert counts[x]*small*d.denominator == len(group)*(d.denominator+s*d.numerator)
                        cells += 1
            total += size
    print('PASS |',total,'address visits,',cells,'projected counts,',len(WHEELS),'twin wheels')


if __name__ == '__main__':
    check()
