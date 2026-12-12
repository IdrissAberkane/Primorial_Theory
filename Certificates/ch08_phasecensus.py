"""Independent integer checks for the two ACV budget sections of Chapter 8.

The recurrence uses u. The word test and the prefix atlas use odd x=2u−1.
No code here uses a floating-point height or a numerical cutoff on ancestors.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb


def require(test):
    if not test:
        raise ArithmeticError('Phase census mismatch')


def forced(u):
    if u % 3 == 0:
        return 2*u//3, 1
    if u % 3 == 1:
        return (4*u-1)//3, 2
    return None


def shifted(counts, cost):
    return Counter({(e+cost, a): n for (e, a), n in counts.items()})


@lru_cache(None)
def spectrum(u, k, v, r, cap=False):
    """Exact k and terminal X. 'cap' distinguishes v at most from v exactly."""
    if k == 0:
        return Counter({(0, u % 3**r): 1}) if cap or v == 0 else Counter()
    out = Counter()
    if v:
        y = (4*u-1) % 3**(k+r)
        out.update(shifted(spectrum(y, k, v-1, r, cap), 2))
    step = forced(u)
    if step:
        y, cost = step
        out.update(shifted(spectrum(y % 3**(k+r-1), k-1, v, r, cap), cost))
    return out


def root(k, v, r=0):
    """Reduced u=1. The empty word is the only k=0 word."""
    if k == 0:
        return spectrum(1, k, v, r)
    return shifted(spectrum(3, k, v-1, r), 2) if v else Counter()


def first_vertical(u, k, v, r):
    """Partition by the first V in an ending-X word. No calls on the X prefix."""
    out = Counter()
    cost = 0
    for j in range(k):
        if v:
            out.update(shifted(spectrum(4*u-1, k-j, v-1, r, True), 2+cost))
        branch = forced(u)
        if not branch:
            return out
        u, delta = branch
        cost += delta
    out[cost, u % 3**r] += 1
    return out


def delays(k, v):
    if k == 1:
        yield (v,)
        return
    for i in range(v+1):
        for later in delays(k-1, v-i):
            yield (i,) + later


def odd_run(x, waits):
    """Execute a schedule on integers without reducing any intermediate state."""
    word = ''
    for wait in waits:
        x = (4**wait*(3*x+1)-1)//3
        if not x % 3:
            return None
        b, letter = (2, 'A') if x % 3 == 2 else (4, 'C')
        x, remainder = divmod(b*x-1, 3)
        require(remainder == 0)
        word += 'V'*wait + letter
    return x, word


def direct(u, k, v, r):
    out = Counter()
    for waits in delays(k, v):
        path = odd_run(2*u-1, waits)
        if path:
            x, w = path
            out[k+w.count('C')+2*v, ((x+1)//2) % 3**r] += 1
    return out


def prefixes(x, n):
    if not n:
        return ['']
    answer = ['V'+w for w in prefixes(4*x+1, n-1)]
    if x % 3:
        b, letter = (2, 'A') if x % 3 == 2 else (4, 'C')
        answer += [letter+w for w in prefixes((b*x-1)//3, n-1)]
    return sorted(answer)


def three_trits():
    return [prefixes(x, 3) for x in range(27)]


def atlas():
    rows = three_trits()
    require(list(map(len, rows)) == [4,6,6,4,5,4,3,5,4, 4,6,5,4,6,4,3,5,5, 4,5,6,4,6,4,3,5,5])
    require([w for w in rows[1] if w[0] == 'V'] == ['VAV', 'VVV'])
    require(sum(map(len, rows)) == 125)
    for n in range(7):
        words = Counter(w for x in range(3**n) for w in prefixes(x, n))
        require(sum(words.values()) == 5**n)
        require(len(words) == 3**n)
        require(all(count == 3**w.count('V') for w, count in words.items()))
    print('PASS | 27 rows, 125 prefixes, all formal words through length six')


def cuts():
    inputs = tests = schedules = legal = 0
    for k in range(1, 5):
        for r in range(3):
            modulus = 3**(k+r)
            for u in range(modulus):
                inputs += 1
                cumulative = Counter()
                for v in range(6):
                    exact = spectrum(u, k, v, r)
                    require(exact == direct(u+2*modulus, k, v, r))
                    cumulative.update(exact)
                    require(cumulative == spectrum(u, k, v, r, True))
                    require(cumulative == first_vertical(u, k, v, r))
                    if v == 0:
                        require(exact[k, 0] == int(u == 0))
                    tests += 1
                    schedules += comb(k+v-1, v)
                    legal += sum(exact.values())
    print('PASS | two cuts and odd-integer lifts', inputs, 'input classes,', tests,
          'spectra,', schedules, 'schedules,', legal, 'legal')


def templates(u, k, r, v=0, e=0):
    if not k:
        yield v, e, u % 3**r
        return
    for j in range(3**(k+r)):
        act = forced(u)
        if act:
            y, cost = act
            yield from templates(y, k-1, r, v+j, e+2*j+cost)
        u = 4*u-1


def rational_check():
    """Multiply a complete numerator by all geometric series through a fixed V budget."""
    limit = 15
    cells = terms = 0
    for k, r in [(1, 0), (2, 0), (3, 0), (1, 1), (2, 1), (1, 2)]:
        Q = 3**(r+k)
        for u in range(Q):
            data = list(templates(u, k, r))
            require(len(data) == 2**k*3**(r*k+k*(k-1)//2))
            terms += len(data)
            rows = [Counter() for _ in range(limit+1)]
            for v, e, a in data:
                if v <= limit:
                    rows[v][e, a] += 1
            for i in range(1, k+1):
                period = 3**(r+i)
                for v in range(period, limit+1):
                    rows[v].update(shifted(rows[v-period], 2*period))
            for v, row in enumerate(rows):
                require(row == spectrum(u, k, v, r))
                cells += 1
    num = Counter(v+1 for v, _, _ in templates(3, 3, 0))
    require([num[v] for v in range(36)] ==
            [0,0,1,1,3,4,4,6,5,8,9,7,7,7,10,9,7,8,8,8,8,9,8,7,8,7,9,8,7,8,7,6,3,3,4,2])
    require(sum(num.values()) == 216)
    print('PASS | geometric reconstruction', terms, 'templates,', cells, 'cells, 216 reduced templates at k=3')


def reduced_rows():
    return [[sum(root(k, v).values()) for v in range(9)] for k in range(1, 9)]


def check_reduced():
    rows = reduced_rows()
    require(rows[2] == [0,0,1,1,3,5,5,9,10])
    require([row[5] for row in rows] == [0,2,5,7,9,9,9,9])
    require(sum(rows[2][:6]) == 10)
    hits = set()
    for k, row in enumerate(rows, 1):
        for v, total in enumerate(row):
            words = []
            for waits in delays(k, v):
                if waits[0] == 0:
                    continue
                path = odd_run(1, waits)
                if path:
                    x, w = path
                    require(x not in hits)
                    hits.add(x)
                    words.append(w)
            require(total == len(words))
            if (k, v) == (3, 5):
                require(sorted(words) == sorted(['VVVVAAVA','VVVCVVCA','VVVCAVVA','VAVVAVVC','VAVCVVVA']))
                print('EXACT | k=3, v=5, terminal X, u mod 9', sorted(root(k, v, 2).items()))
    print('PASS | 72 reduced cells,', len(hits), 'distinct endpoints')


def under_height(x, k, H):
    """Exactly k X, all terminal V tails and multiplier height at most H."""
    u = (x+1)//2
    total = 0
    for v in range(20):
        if 2**(k+2*v) > 2**H*3**k:
            return total
        for rail in range(v+1):
            for (e, _), n in spectrum(u, k, v-rail, 0).items():
                if 2**(e+2*rail) <= 2**H*3**k:
                    total += n
    raise ArithmeticError('Need more vertical steps')


def height_check():
    # One odd positive representative for each of the 27 phase strings.
    phases = [2*i+1 for i in range(27)]
    for H in range(11):
        actual = sum(under_height(x,k,H) for k in range(4) for x in phases)
        all_phases = sum(3**(3-k)*comb(k+v, v)*comb(k,c)
                         for k in range(4) for c in range(k+1) for v in range(15)
                         if 2**(k+c+2*v) <= 2**H*3**k)
        require(actual == all_phases)
    values = [[under_height(x, 4, H) for H in range(1, 4)] for x in (107, 53, 161)]
    require(values == [[3,4,5], [1,2,4], [2,3,4]])
    require(sum(under_height(53, k, 2) for k in range(4)) == 8)
    for m in range(7):
        for u in range(1, 28):
            for seq in product((0, 1), repeat=m):
                y, e = u, 0
                for target in seq:
                    steps = (y-target) % 3
                    for _ in range(steps):
                        y = 4*y-1
                    require(y % 3 == target)
                    y, cost = forced(y)
                    e += 2*steps+cost
                require(e <= 5*m+sum(seq))
    print('PASS | 11 height ceilings, three fourth-trit refinements, 3429 prescribed continuations')


if __name__ == '__main__':
    atlas()
    cuts()
    rational_check()
    check_reduced()
    height_check()
