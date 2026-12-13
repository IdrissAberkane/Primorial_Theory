"""Finite witness checks for the change from ACV to SG, (25)–(32)."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb


def words(pattern, waits):
    return ''.join('V'*v+x for v,x in zip(waits,pattern+' ')).strip()


def odd(x, w):
    for a in w:
        if a == 'V':
            x = 4*x+1
        else:
            x, r = divmod((2 if a=='A' else 4)*x-1,3)
            if r:
                return None
    return x


def runs(b):
    return 1+sum(a!=z for a,z in zip(b,b[1:]))


def periods():
    n = 0
    for r in range(7):
        p = 3**r
        for a in range(1, p+1):
            B, rem = divmod((4**p-1)*(3*a-1), 3*p)
            assert rem == 0 and 0 < B < 4**p
            b = format(B, f'0{2*p}b')
            assert runs(b+b)-runs(b) == p+(-1)**r
            n += 1
    return n


def cuts():
    count = 0
    for length in range(6):
        for letters in product('ACV', repeat=length):
            w = ''.join(letters)
            p = 3**(length-w.count('V'))
            e = 2*length-w.count('A')
            a, = [u for u in range(1,p+1) if odd(2*u-1,w) is not None]
            B = (4**p-1)*(3*a-1)//(3*p)
            for n in range(6):
                x = 2*(a+p*n)-1
                z = odd(x,w)//2
                t = odd(x,'V'*p+w)//2
                assert z>>e == n and t>>e == 4**p*n+B
                assert z%(2**e) == t%(2**e)
                count += 1
    return count


def vectors(n, v):
    if n==1:
        yield (v,)
        return
    for j in range(v+1):
        for rest in vectors(n-1,v-j):
            yield (j,)+rest


def census():
    checked = 0
    size = 0
    for k in range(5):
        periods = [3**r for r in range(k,-1,-1)]
        for letters in product('AC', repeat=k):
            pattern = ''.join(letters)
            for v in range(1, (44,43,32,19,12)[k]+1):
                direct = Counter()
                via = Counter()
                actual = set()
                for waits in vectors(k+1,v):
                    if waits[0]==0:
                        continue
                    x = odd(1, words(pattern, waits))
                    residual = [t if t<p else p+t%p for t,p in zip(waits,periods)]
                    y = odd(1, words(pattern,residual))
                    assert (x is None)==(y is None)
                    if y is None:
                        continue
                    assert x not in actual
                    actual.add(x)
                    b = bin(x//2)[2:]
                    b0 = bin(y//2)[2:]
                    inc = 0
                    for t,t0,p in zip(waits,residual,periods):
                        r = periods.index(p)
                        inc += (t-t0)//p*(p+(-1)**(k-r))
                    assert len(b)==len(b0)+2*(v-sum(residual))
                    assert runs(b)==runs(b0)+inc
                    direct[len(b),runs(b)] += 1
                    via[len(b0)+2*(v-sum(residual)), runs(b0)+inc] += 1
                    reading = sum(F(p+(-1)**(k-i),p)*waits[i] for i,p in enumerate(periods))
                    assert abs(runs(b)-reading)<=8*3**k and abs(len(b)-2*v)<=8*3**k
                    checked += 1
                assert via==direct
                if pattern=='A' and v==10:
                    assert sorted(direct)==[(19,t) for t in (7,10,14,18)]
                if v>=3*k:
                    assert comb((v-3*k)//3+k,k)<=len(actual)<=comb(v//3+k,k)
                    size += 1
    return checked,size


def moments():
    for k in range(1,102):
        a = [F(1+F(-1,3)**j,2) for j in range(k+1)]
        assert sum(a)/(k+1)==F(1,2)+F(3,8*(k+1))*(1-F(-1,3)**(k+1))
        assert sum((b-F(1,2))**2 for b in a)==F(9,32)*(1-F(1,9)**(k+1))
        assert F(3,4)*F(1,3)**3==F(1,36)
    return k


if __name__ == '__main__':
    a,b=census()
    print(f'PASS CH24 D | {periods()} binary blocks, {cuts()} cuts, {a} legal witnesses, '
          f'{b} simplex bounds and {moments()} moment pairs')
