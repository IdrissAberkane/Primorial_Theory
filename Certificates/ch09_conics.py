"""Integer checks for the cone, parabolic sections and ACV word multiplicities."""
from collections import Counter
from itertools import product
from ch09_geometry import row_data, require


def visit(cap):
    """Scan ordinary words, keeping all terminal V strings."""
    work = [(1, '', 0, 0)]
    while work:
        x, w, k, v = work.pop()
        require(k <= 70)
        yield x,w,k,v
        if v < cap:
            work.append((4*x+1,w+'V',k,v+1))
        if x % 3 == 2:
            work.append(((2*x-1)//3,w+'A',k+1,v))
        if x > 1 and x % 3 == 1:
            work.append(((4*x-1)//3,w+'C',k+1,v))


def tests():
    n = 0
    for k,v in product(range(41), repeat=2):
        t,d,q = k+v,k-v,4*k*v
        require(d*d+q == t*t and t+d == 2*k and t-d == 2*v)
        require(4*k*(k-d) == q == 4*v*(d+v))
        require((4*k)*(-4*v)+4*q == 0)
        for a,b in product(range(-4,5), repeat=2):
            c = a*k+b*v
            require((a+b)*t+(a-b)*d == 2*c)
            require((a*k-b*v)**2+a*b*q == c*c)
            require(4*a*b*d*d+(a+b)**2*q+4*c*(a-b)*d == 4*c*c)
            n += 1
    cells = Counter()
    witnesses = []
    unique = set()
    for x,word,k,v in visit(9):
        require(x not in unique)
        unique.add(x)
        before = sum(word[:j].count('V') for j,op in enumerate(word) if op != 'V')
        after = sum(word[j:].count('V') for j,op in enumerate(word) if op != 'V')
        require(before + after == k*v)
        cells[k,v] += 1
        if k == v == 2:
            witnesses.append((word,x))
    require(witnesses == [('VAVC',17)])
    rows = row_data(9)
    require(cells == Counter((sum(h),v) for v,row in enumerate(rows) for h in row))
    for v in range(1,10):
        for k in range(1,v+1):
            require(cells[k,v] >= 2**min(k-1,v-k))
    for k in range(2,5):
        require(cells[k,3*k-4] >= 2**min(k-1,2*k-4))
    require(set((k,v) for k,v in cells if k+3*v == 8) == {(2,2)})
    print('PASS  Budget conics',n,'plane identities,',len(unique),'words,',len(cells),'cells, 45 lower bounds.')


if __name__ == '__main__':
    tests()
