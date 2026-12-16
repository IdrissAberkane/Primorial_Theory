"""Finite tests for CH16.THM005. Count mass units before normalizing."""
from collections import Counter
from itertools import combinations_with_replacement


def rows(n, m):
    if m == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for rest in rows(n-i, m-1):
                yield (i,)+rest


def bounds(c, beta, t):
    """The two sides of (36a), scaled by beta. Integral target here."""
    m = len(c)
    assert beta % m == 0 and beta > 0
    z = beta//m
    if not any(c) or t < max(0, beta-sum(c)):
        return None
    low = max(c.count(0)*z, sum(max(0,z-x) for x in c)-t)
    high = max(min(beta, sum(c[:k])+t)-k*z for k in range(1,m+1))
    return low, high


def enumerate_errors(c, beta):
    z = beta//len(c)
    for p in rows(beta,len(c)):
        if any(x and not y for x,y in zip(p,c)):
            continue
        price = sum(max(0,x-y) for x,y in zip(p,c))
        error = sum(max(0,x-z) for x in p)
        yield price, error, p


def example():
    row = [(v,(u+5*v)%12) for u in range(12) for v in range(12) if (u+v)%12 == 2]
    cells = (2,6,10)
    assert Counter(j for v,j in row) == {j:4 for j in cells}
    keep = {0,3,6,9,1,4,7,2}
    cap = Counter(j for v,j in row if v in keep)
    c = tuple(cap[j] for j in cells)
    beta = 9
    t = 4-max(0,144-beta-132)
    assert (c,t)==((4,3,1),1)
    opts = sorted((e,p) for price,e,p in enumerate_errors(c,beta) if price<=t)
    assert (opts[0],opts[-1])==((1,(4,3,2)),(2,(5,3,1)))
    assert bounds(c,beta,t)==(1,2)
    return c, opts[0], opts[-1]


def verify():
    laws = [p for p in rows(8,3) if p[2]<8]
    checked = hits = 0
    for x,u,v in laws:
        for y,w,r in laws:
            a,b = y+w,x+u
            cost = max(x-y,0)+max(u-w,0)+max(v-r,0)
            num = abs(a*x-b*y)
            assert num <= min(a*b,cost*min(a,b))
            checked += 1
            hits += int(0<num==cost*min(a,b))
    assert (checked,hits) == (1936,688)
    cases = 0
    for m in range(1,5):
        for raw in combinations_with_replacement(range(5),m):
            c = raw[::-1]
            for z in range(1,4):
                beta = z*m
                costs = list(enumerate_errors(c,beta))
                for t in range(-1,beta+1):
                    actual = {e for price,e,p in costs if price<=t}
                    result = bounds(c,beta,t)
                    expected = set() if result is None else set(range(result[0],result[1]+1))
                    assert actual==expected, (c,beta,t,actual,expected)
                    cases += 1
    example()
    print(f'PASS | CH16.THM005. {checked} pairs, {hits} nonzero equalities, '
          f'{cases} capacity and budget tests, Q=12 example.')


if __name__ == '__main__':
    verify()
